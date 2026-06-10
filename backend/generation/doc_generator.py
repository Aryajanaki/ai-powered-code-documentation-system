import json, os, re, requests
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from analysis.language_config import NODE_TYPES, EXTENSION_TO_LANGUAGE

OLLAMA_URL      = "http://localhost:11434/api/generate"
MODEL_NAME      = "qwen2.5-coder:1.5b"
_TOP_LEVEL      = "__module__"

# ── Shared noise set for project-name & tech-stack filtering ──────────────────
_PATH_NOISE = frozenset({
    "tmp","temp","var","usr","home","users","appdata","local","roaming",
    "desktop","downloads","documents","src","lib","app","pkg","bin",
    "dist","build","source","sources","main","test","tests",
} | set(EXTENSION_TO_LANGUAGE.keys()))


# ── Utilities ──────────────────────────────────────────────────────────────────

def short_name(fp):   return fp.replace("\\", "/").split("/")[-1]
def module_name(fp):  return re.sub(r"\.\w+$", "", short_name(fp))
def _display_lang(lang):
    return ", ".join(NODE_TYPES.get(l.strip(), {}).get("display_name", l.strip())
                     for l in lang.split(","))

def _func_records(records):      return [r for r in records if r.get("type") == "function"]
def _field_records(records):     return [r for r in records if r.get("type") == "field"]
def _namespace_records(records): return [r for r in records if r.get("type") == "namespace"]
def _git_record(records):        return next((r for r in records if r.get("type") == "git_history"), None)

def _file_imports(func_records, fp):
    seen, result = set(), []
    for r in func_records:
        if r["file"] != fp: continue
        for imp in r.get("imports", []):
            imp = imp.strip().split("\n")[0].strip()
            if imp and imp not in seen: seen.add(imp); result.append(imp)
    return result

def _is_cross_file(rel, fp, func_records):
    callee = rel.split("->")[1].strip()
    files  = {r["file"] for r in func_records if r["function"] == callee}
    files |= {r["file"] for r in func_records if r.get("class") == callee}
    return bool(files) and fp not in files

def _build_skip_tech(languages):
    skip = set()
    for lang in languages:
        cfg = NODE_TYPES.get(lang, {})
        skip.update(cfg.get("skip_tech_imports", []))
        skip.update(cfg.get("keyword_identifiers", []))
    return skip

def _skip_tech(pkg, skip_set):
    return (pkg in skip_set
            or (len(pkg) <= 3 and pkg.islower())
            or (pkg.startswith("__") and pkg.endswith("__")))

def _lang_noise():
    """Language display names as lowercase noise tokens."""
    return {n.lower().replace(" ", "").replace("#", "sharp").replace("+", "p")
            for n in (NODE_TYPES.get(l, {}).get("display_name", "") for l in NODE_TYPES)
            if n and len(n) <= 10}


# ── LLM helpers ───────────────────────────────────────────────────────────────

def _call_ollama(prompt):
    r = requests.post(OLLAMA_URL, json={"model": MODEL_NAME, "prompt": prompt,
                                        "stream": False, "temperature": 0.1})
    if r.status_code != 200: raise RuntimeError(r.text)
    return r.json()["response"].strip()

def _clean(raw, max_s=2):
    raw = re.sub(r"```.*?```", "", raw, flags=re.DOTALL)
    raw = re.sub(r"[_`#]|(?<![\\n])\*(?!\s)", "", raw).strip()
    raw = re.sub(r"^(Sure[,!]?\s*|Certainly[,!]?\s*|Of course[,!]?\s*|Here('s| is)[^:]*?:\s*)",
                 "", raw, flags=re.IGNORECASE).strip()
    raw = re.sub(r"^[Tt]he function ['\"]?\w+['\"]?\s+(is\s+)?", "", raw).strip()
    raw = re.sub(r"(?m)^\d+\.\s*", "", raw)
    raw = re.sub(r"^[^\n]+:\s*\n+", "", raw).strip()
    lines = []
    for line in raw.split("\n"):
        line = re.sub(r"^\s*-?\s*[\w.]+\.\w+:\s*", "", line).strip()
        line = re.sub(r"^-\s+", "", line).strip()
        if line: lines.append(line)
    raw = " ".join(lines)
    sentences = re.split(r"(?<=[.!?])\s+", raw)
    result = " ".join(s.strip() for s in sentences[:max_s] if s.strip())
    result = re.sub(r'[".]+$', ".", result)
    if result and result[-1] not in ".!?": result += "."
    return result

def _clean_arch(raw, n_files):
    """Parse arch/summary response into up to n_files sentences."""
    raw = re.sub(r"```.*?```", "", raw, flags=re.DOTALL)
    raw = re.sub(r"[_`#*]", "", raw).strip()
    raw = re.sub(r"^(Sure[,!]?\s*|Here[^:]*:\s*)", "", raw, flags=re.IGNORECASE)
    raw = re.sub(r"(?m)^\d+\.\s*", "", raw)
    lines = []
    for line in raw.split("\n"):
        line = re.sub(r"^\s*-?\s*[\w.]+\.[\w]+:\s*", "", line).strip()
        line = re.sub(r"^-\s+", "", line).strip()
        if line: lines.append(line)
    sentences = [s.strip() + ("" if s.strip()[-1:] in ".!?" else ".")
                 for s in re.split(r"(?<=[.!?])\s+", " ".join(lines))
                 if s.strip() and len(s.strip()) > 10]
    result = " ".join(sentences[:n_files])
    return result or " ".join(lines)[:400]

def _patch_missing_files(text, file_names):
    """Append stub sentences for any files not mentioned in text."""
    missing = [fn for fn in file_names if fn.lower().split(".")[0] not in text.lower()]
    if missing:
        text = text.rstrip(".") + " " + " ".join(
            f"The {fn} file contains the {module_name(fn).title()} class." for fn in missing)
    return text


# ── Intent generation ──────────────────────────────────────────────────────────

def _fact_block(r):
    parts = [f"Function: {r['function']}"]

    # ── AST features — what the function does ─────────────────────────────
    if r.get("class"):
        parts.append(f"Class: {r['class']}")
    if r.get("params"):
        parts.append(f"Params: {', '.join(map(str, r['params']))}")
    if r.get("returns") not in ("", "unknown", None):
        parts.append(f"Returns: {r['returns']}")
    if r.get("calls"):
        parts.append(f"Calls: {', '.join(map(str, r['calls']))}")
    if r.get("external_calls"):
        parts.append(f"Ext calls: {', '.join(map(str, r['external_calls']))}")
    if r.get("local_variables"):
        parts.append(f"Vars: {', '.join(map(str, r['local_variables']))}")

    # ── Text features — complexity context ────────────────────────────────
    metrics = r.get("metrics", {})
    if metrics.get("complexity"):
        parts.append(f"File size: {metrics['complexity']}")
    if metrics.get("comment_ratio"):
        parts.append(f"Code style: {metrics['comment_ratio']}")

    # ── Graph features — role and importance in the system ────────────────────
    graph      = r.get("graph", {})
    fname      = r["function"]
    ext_called = r.get("_called_from_other_files", set())

    # only label as entry point if truly not called from anywhere
    if fname in graph.get("entry_points", []) and fname not in ext_called:
        parts.append("Role: entry point")
    if fname in graph.get("dead_functions", []):
        if fname in ext_called:
            parts.append("Role: exported — used by other files")
        else:
            parts.append("Role: unused — never called")
    critical = dict(graph.get("most_critical", []))
    if fname in critical and critical[fname] > 1:
        parts.append(f"Importance: depended on by {critical[fname]} functions")
    if fname in graph.get("direct_recursion", []):
        parts.append("Mechanism: direct recursion")
    if any(fname in c for c in graph.get("cycles", [])):
        parts.append("Warning: circular call chain")

    return " | ".join(parts)

def _is_echoed(s): return bool(re.search(r"Function:\s*\w+\s*\|", s))
def _fallback(fn):  return f"{fn} handles {fn.replace('_', ' ')}."

def _intents_batch(language, func_list):
    if not func_list: return {}
    numbered = [f"{i}.\nFacts: {_fact_block(r)}" for i, r in enumerate(func_list, 1)]
    prompt = (
        f"You are a {_display_lang(language)} documentation assistant.\n"
        f"Write ONE plain English sentence for each of the {len(func_list)} functions.\n\n"
        "RULES:\n"
        "- Each answer line: N. <sentence starting with EXACTLY that function name>\n"
        "- Answer ONLY for the function named in that numbered fact block.\n"
        "- The function name is in 'Function: <name>' — describe ONLY that function.\n"
        "- Do NOT describe a different function. Do NOT mix up functions.\n"
        "- Use only the facts provided. Do NOT copy the facts line in your answer.\n"
        "- No markdown, no backticks, no bullets. constructor -> '<n> initializes a new <n> instance.'\n\n"
        + "\n".join(numbered)
    )
    try:
        raw, result = _call_ollama(prompt), {}
        for line in raw.split("\n"):
            m = re.match(r"^(\d+)\.\s+(.+)", line.strip())
            if not m: continue
            idx = int(m.group(1)) - 1
            if not (0 <= idx < len(func_list)): continue
            s = m.group(2).strip().replace("`", "")
            if _is_echoed(s): continue
            if s and s[-1] not in ".!?": s += "."
            result[func_list[idx]["function"]] = s
        # Retry missing individually
        for r in [r for r in func_list if r["function"] not in result]:
            fname = r["function"]
            try:
                raw = _call_ollama(
                    f"You are a {_display_lang(language)} documentation assistant.\n"
                    f"Write ONE plain English sentence describing what '{fname}' does.\n"
                    f"Start with '{fname}'. No markdown.\n\nFacts: {_fact_block(r)}"
                ).strip()
                raw = re.sub(r"^Facts:.*?\n", "", raw, flags=re.DOTALL).strip().replace("`", "")
                if _is_echoed(raw): raw = _fallback(fname)
                if raw and raw[-1] not in ".!?": raw += "."
                result[fname] = raw
            except Exception:
                result[fname] = _fallback(fname)
        return result
    except Exception:
        return {r["function"]: _fallback(r["function"]) for r in func_list}


# ── README.md ──────────────────────────────────────────────────────────────────

def _derive_project_name(all_files, all_records):
    """Derive project name from namespace, parent folder, or file path."""
    # 1. Unique namespace
    ns_names = [r["name"] for r in all_records
                if r.get("type") == "namespace" and r.get("name")]
    if len(set(ns_names)) == 1:
        return ns_names[0]

    noise = _PATH_NOISE | _lang_noise()

    def norm(p): return p.replace("\\", "/")

    # 2. Single file use the filename itself not the folder
    if len(all_files) == 1:
        fname = norm(all_files[0]).split("/")[-1].rsplit(".", 1)[0]
        return fname.replace("_", " ").replace("-", " ").title() or "Project"

    # 3. Common parent folder skip hash-like temp names
    if all_files:
        folders = [norm(f).rsplit("/", 1)[0].split("/")[-1] for f in all_files]
        folder  = folders[0] if len(set(folders)) == 1 else ""
        if (folder and len(folder) > 2 and folder.lower() not in noise
                and not folder.lower().startswith(("tmp", "temp"))
                and not re.match(r"^[a-z0-9]{8,}$", folder, re.IGNORECASE)):
            return folder.replace("_", " ").replace("-", " ").title()

    # 3b. Walk all path segments skip temp/hash-like names
    if all_files:
        for fp in all_files:
            for part in reversed(norm(fp).split("/")[:-1]):
                part = part.strip()
                if (part and len(part) > 2
                        and part.lower() not in noise
                        and not part.lower().startswith(("tmp", "temp"))
                        and not re.match(r"^[a-z0-9]{7,}$", part, re.IGNORECASE)):
                    return part.replace("_", " ").replace("-", " ").title()

    # 4. Path-derived common segment
    if not all_files:
        return "Project"
    paths = [norm(f) for f in all_files]
    parts_list = [p.split("/") for p in paths]
    min_d = min(len(p) for p in parts_list)
    common = [parts_list[0][d] for d in range(min_d)
              if all(p[d] == parts_list[0][d] for p in parts_list)]
    for seg in reversed(common):
        s = seg.strip()
        if (s and s.lower() not in noise
                and not s.lower().startswith(("tmp", "temp"))
                and not re.match(r"^[a-z0-9]{7,}$", s, re.IGNORECASE)
                and len(s) > 2):
            return s.replace("_", " ").replace("-", " ").title()
    return paths[0].split("/")[-1].rsplit(".", 1)[0].replace("_", " ").replace("-", " ").title() or "Project"



def _build_readme(func_records, git_record, language, input_type,
                  total_fns, total_cls, file_names, all_imports, all_files, all_records=None):
    all_records  = all_records or func_records
    facts_lang   = _display_lang(language)
    project_name = _derive_project_name(all_files, all_records)

    facts = (f"Language: {facts_lang}\nFiles: {', '.join(file_names)}\n"
             f"Imports: {', '.join(all_imports[:10]) or 'none'}\n"
             f"Total functions: {total_fns}, Total classes: {total_cls}\n"
             f"Function names: {', '.join(r['function'] for r in func_records[:15])}")

    file_func_map = defaultdict(list)
    for r in func_records: file_func_map[short_name(r["file"])].append(r["function"])
    file_summary = "; ".join(f"{fn}: {', '.join(fns[:5])}" for fn, fns in sorted(file_func_map.items()))
    per_file     = "\n".join(f"{i+1}. {fn}: write ONE sentence about its responsibility."
                              for i, fn in enumerate(file_names))

    def _llm(instruction, extra="", max_s=2, fallback=""):
        try:
            return _clean(_call_ollama(
                f"You are a {facts_lang} documentation assistant.\n{instruction}\n\n"
                f"Facts (use ONLY these):\n{facts}{chr(10) + extra if extra else ''}"
            ), max_s)
        except Exception:
            return fallback

    with ThreadPoolExecutor(max_workers=2) as pool:
        fut_desc = pool.submit(_llm,
            f"Write exactly 2 sentences describing what this project does.\n"
            f"This is a {facts_lang} project. Use the name '{facts_lang}' exactly.\n"
            "Base on file names and function names only. No speculation. No code, no bullets.",
            max_s=2, fallback=f"A {facts_lang} project with {total_fns} functions across {len(file_names)} files.")
        fut_arch = pool.submit(_llm,
            f"Write exactly {len(file_names)} plain English sentences — one per file below.\n"
            + per_file + "\nOutput ONLY the sentences, no numbering, no bullets, no headers.",
            extra=f"Per-file functions: {file_summary}", max_s=len(file_names),
            fallback=f"The project is split across {len(file_names)} modules: {', '.join(file_names)}.")
        desc, arch = fut_desc.result(), fut_arch.result()

    # Fix LLM shortening display_name (e.g. "C#" → "C")
    first_word = re.split(r"[^A-Za-z0-9]", facts_lang)[0]
    if first_word and first_word != facts_lang and len(first_word) <= 3:
        desc = re.sub(r"\b" + re.escape(first_word) + r"\b(?!" + re.escape(facts_lang[len(first_word):]) + r")",
                      facts_lang, desc)

    lang_list  = [l.strip() for l in language.split(",")]
    lang_kw    = set(NODE_TYPES.keys())
    skip_set   = _build_skip_tech(lang_list)
    imp_kw     = set()
    builtin_cls = set()
    for l in lang_list:
        imp_kw.update(NODE_TYPES.get(l, {}).get("import_keywords", []))
        builtin_cls.update(NODE_TYPES.get(l, {}).get("builtin_classes", []))
    imp_kw_pat  = "|".join(re.escape(k) for k in sorted(imp_kw, key=len, reverse=True)) or r"\w+"
    local_mods  = {module_name(f) for f in all_files}

    seen, pkgs = set(), []
    for imp in all_imports:
        cleaned = re.sub(rf"^\s*(?:{imp_kw_pat})\s*", "", imp).strip()
        pkg = re.split(r'[\s,{;/<>"\']+', cleaned)[0].strip().split(".")[0].split("::")[0]
        if (pkg and len(pkg) > 1 and re.match(r"^[a-zA-Z][a-zA-Z0-9_]*$", pkg)
                and pkg not in seen and pkg not in local_mods
                and not _skip_tech(pkg, skip_set) and pkg.lower() not in lang_kw
                and pkg not in builtin_cls):
            seen.add(pkg); pkgs.append(pkg)

    lang_display = ", ".join(NODE_TYPES.get(l, {}).get("display_name", l) for l in lang_list if l)
    doc = f"# {project_name}\n\n{desc}\n\n## Tech Stack\n- **Language:** {lang_display}\n"
    for pkg in pkgs: doc += f"- {pkg}\n"
    if not pkgs:
        doc += f"- {NODE_TYPES.get(language, {}).get('stdlib_label', 'Standard library only')}\n"

    arch = _patch_missing_files(arch, file_names)
    doc += f"\n## Architecture\n{arch}\n\n## Project Structure\n```\n"
    for fp in sorted(all_files): doc += f"    {short_name(fp)}\n"
    doc += "```\n\n"

    exts    = {f.replace("\\", "/").rsplit(".", 1)[-1] for f in all_files if "." in f}
    run_cfg = NODE_TYPES.get(language, {}).get("run_cmd", "")
    doc += "## Running\n"
    if len(exts) > 1:
        doc += "_Mixed-language project — see individual module docs._\n\n"
    elif run_cfg:
        entry = next((short_name(f) for f in sorted(all_files)
                      if os.path.splitext(short_name(f))[0].lower()
                      in ("main", "app", "index", "server", "program")),
                     short_name(all_files[0]) if all_files else "main")
        doc += f"```bash\n{run_cfg.format(src=entry, stem=os.path.splitext(entry)[0])}\n```\n\n"
    else:
        doc += "```bash\n# See module docs for run instructions\n```\n\n"
    return doc


# ── architecture_overview.md ───────────────────────────────────────────────────

def _build_architecture(func_records, git_record, language, input_type,
                        total_fns, total_cls, file_names, all_imports, all_rels, all_records=None):
    all_records = all_records or func_records
    class_names = ", ".join({r["class"] for r in func_records if r.get("class")})
    prompt = (
        f"You are a {_display_lang(language)} code documentation assistant.\n"
        f"Write exactly {len(file_names)} plain English sentences — one per file below.\n"
        "You MUST write a sentence for EVERY numbered file. Do not skip any.\n"
        + "\n".join(f"{i+1}. {fn}: write ONE sentence about its role." for i, fn in enumerate(file_names)) + "\n"
        "Output ONLY the sentences. No numbering, bullets, or headers.\n\n"
        f"Classes: {class_names or 'none'}\n"
        f"Key imports: {', '.join(all_imports[:10])}\n"
        f"Cross-file calls: {', '.join(all_rels[:15])}\n"
    )
    try:
        summary = _clean_arch(_call_ollama(prompt), len(file_names))
    except Exception:
        summary = f"This {language} {input_type} contains {total_fns} functions across {len(file_names)} files."

    summary = _patch_missing_files(summary, file_names)
    file_map = defaultdict(list)
    for r in func_records: file_map[r["file"]].append(r)

    doc = f"# Architecture Overview\n\n## Summary\n{summary}\n\n## Component Responsibilities\n"
    for fp in sorted(file_map):
        funcs = file_map[fp]
        ns_set = {r["name"] for r in all_records if r.get("type") == "namespace" and r.get("file") == fp}
        classes = [c for c in {r["class"] for r in funcs if r.get("class")} if c not in ns_set]
        fnames  = [r["function"] for r in funcs if r["function"] != _TOP_LEVEL]
        imps    = _file_imports(func_records, fp)
        fields  = [r for r in all_records if r.get("type") == "field" and r.get("file") == fp]
        doc += f"\n### {short_name(fp)}\n"
        if ns_set:    doc += f"- **Namespaces:** {', '.join(ns_set)}\n"
        if classes:   doc += f"- **Classes:** {', '.join(classes)}\n"
        doc += f"- **Functions ({len(fnames)}):** {', '.join(fnames)}\n"
        if fields: doc += "- **Fields:** " + ", ".join(f["name"] for f in fields[:8]) + "\n"
        if imps:   doc += "- **Imports:** " + ", ".join(f"`{i}`" for i in imps[:5]) + "\n"

    doc += "\n## Data Flow (Cross-File Calls)\n"
    cross = defaultdict(list)
    for r in func_records:
        for rel in r.get("call_relationships", []):
            if _is_cross_file(rel, r["file"], func_records):
                sn = short_name(r["file"])
                if rel not in cross[sn]: cross[sn].append(rel)
    if cross:
        for sn in sorted(cross):
            doc += f"\n### {sn}\n"
            for rel in cross[sn]: doc += f"- `{rel}`\n"
    else:
        doc += "No cross-file call relationships detected.\n"

    # Module dependencies
    callee_file_map: dict = {}
    for r in func_records:
        fn, fp = r.get("function", ""), r.get("file", "")
        if fn and fp: callee_file_map.setdefault(fn, set()).add(fp)

    doc += "\n## Module Dependencies\n"
    found = False
    for fp in sorted(file_map):
        imps    = _file_imports(func_records, fp)
        int_imp = [i for i in imps if any(module_name(f) in i for f in file_map if f != fp)]
        other_cls = {r.get("class") for r in func_records if r["file"] != fp and r.get("class")}
        used_cls  = set()
        for r in file_map[fp]:
            for call in r.get("calls", []) + r.get("external_calls", []):
                if call in other_cls: used_cls.add(call)
            for v in r.get("local_variables", []):
                if v in other_cls: used_cls.add(v)
        inh_cls = {r["base"] for r in func_records
                   if r.get("type") == "inheritance" and r["file"] == fp
                   and any(r2.get("class") == r["base"] and r2["file"] != fp for r2 in func_records)}
        call_file_deps: dict = {}
        for r in file_map[fp]:
            for call in r.get("calls", []):
                for dep_fp in callee_file_map.get(call, set()) - {fp}:
                    call_file_deps.setdefault(dep_fp, set()).add(call)
        if int_imp or used_cls or inh_cls or call_file_deps:
            found = True
            doc += f"\n**{short_name(fp)}** depends on:\n"
            for i in int_imp: doc += f"- `{i}`\n"
            for cls in sorted(used_cls | inh_cls):
                cls_file = next((short_name(r["file"]) for r in func_records if r.get("class") == cls), cls)
                doc += f"- uses class `{cls}` from `{cls_file}`\n"
            for dep_fp in sorted(call_file_deps):
                doc += f"- calls `{', '.join(sorted(call_file_deps[dep_fp]))}` from `{short_name(dep_fp)}`\n"
    if not found: doc += "No internal module dependencies detected.\n"
    return doc + "\n"


# ── recent_changes.md ──────────────────────────────────────────────────────────

def _build_recent_changes(git_record):
    doc = "# Recent Changes\n\n"
    if not git_record or not git_record.get("commits"):
        return doc + "No git history available.\n\n> Git history requires a repository URL.\n"
    commits = git_record["commits"]
    doc += f"Total commits: **{len(commits)}**\n\n## Commit Log\n\n"
    for i, c in enumerate(commits, 1):
        doc += f"### {i}. {c['message']}\n- **Author:** {c['author']}\n\n"
    return doc


# ── modules/<file>.md ──────────────────────────────────────────────────────────

def _build_module_doc(fp, func_records, all_records=None):
    all_records = all_records or func_records
    lang_raw = next((r["language"] for r in func_records if r["file"] == fp), "unknown")
    lang     = NODE_TYPES.get(lang_raw, {}).get("display_name", lang_raw)
    imps     = _file_imports(func_records, fp)
    funcs    = [r for r in func_records if r["file"] == fp]
    ns_names = {r["name"] for r in all_records if r.get("type") == "namespace" and r.get("file") == fp}

    cls_map = defaultdict(list)
    for r in funcs:
        if r["function"] == _TOP_LEVEL: continue
        scope = r.get("class") or r.get("namespace")
        key   = (f"namespace {scope}" if scope and scope in ns_names else scope or "Module-level Functions")
        cls_map[key].append(r)

    intra = []
    for r in funcs:
        for rel in r.get("call_relationships", []):
            rel_display = re.sub(rf"^{re.escape(_TOP_LEVEL)}\s*->\s*", "", rel)
            if rel_display and rel_display not in intra:
                intra.append(rel_display)

    fields  = [r for r in all_records if r.get("type") == "field" and r.get("file") == fp]
    doc = f"# {short_name(fp)}\n\n**Path:** `{short_name(fp)}`\n\n**Language:** {lang}\n\n"
    if ns_names: doc += "## Namespaces\n" + "".join(f"- `{ns}`\n" for ns in ns_names) + "\n"
    if imps:     doc += "## Imports\n"    + "".join(f"- `{i}`\n"  for i in imps)       + "\n"
    if fields:
        cls_fields = defaultdict(list)
        for fld in fields: cls_fields[fld["class"]].append(fld)
        doc += "## Member Variables\n"
        for cls_name, flds in cls_fields.items():
            doc += f"\n### {cls_name}\n"
            for fld in flds:
                ftype = f" `{fld['field_type']}`" if fld.get("field_type") else ""
                doc += f"- **{fld['name']}**{ftype}\n"
        doc += "\n"

    # Inject cross-file awareness into each record before passing to _fact_block.
    # _fact_block uses r["_called_from_other_files"] to correctly label
    # exported functions instead of wrongly marking them as dead/entry points.
    called_from_other_files = {
        callee
        for r in func_records
        if r["file"] != fp
        for callee in r.get("calls", [])
    }
    for r in funcs:
        r["_called_from_other_files"] = called_from_other_files

    intent_map = _intents_batch(lang, funcs)
    doc += "## Functions\n"
    for cls, cls_funcs in cls_map.items():
        doc += f"\n### {cls}\n\n"
        for r in cls_funcs:
            fname   = r["function"]
            _intent = intent_map.get(fname, _fallback(fname)).strip().strip('"\'')
            doc += (f"#### {fname}\n"
                    f"- **Intent:** {_intent}\n"
                    f"- **Parameters:** {', '.join(map(str, r.get('params', []))) or 'None'}\n"
                    f"- **Returns:** {r['returns']}\n"
                    f"- **Calls:** {', '.join(map(str, r.get('calls', []))) or 'None'}\n"
                    f"- **Variables:** {', '.join(map(str, r.get('local_variables', []))) or 'None'}\n\n")

    if intra:
        doc += "## Internal Call Relationships\n"
        for rel in intra: doc += f"- `{rel}`\n"

    # ── Graph-based analysis sections ───────────────────────────────────────────────────────────────────────────────
    # Pull graph data from the first function record of this file
    graph_data = next((r["graph"] for r in funcs if r.get("graph")), {})

    # Cross-file fix:
    # A function with in_degree==0 in the LOCAL graph may still be called
    # from another file. Build the set of all functions called from OTHER
    # files so we never wrongly mark them as dead or entry points.
    called_from_other_files = {
        callee
        for r in func_records        # all records across ALL files
        if r["file"] != fp           # from a DIFFERENT file
        for callee in r.get("calls", [])
    }

    # Entry points — not called locally AND not called from any other file
    raw_entry_points = graph_data.get("entry_points", [])
    entry_points = [fn for fn in raw_entry_points
                    if fn not in called_from_other_files]
    if entry_points:
        doc += "\n## Entry Points\n"
        doc += "> These functions are never called from anywhere in the project.\n\n"
        for fn in entry_points:
            doc += f"- `{fn}`\n"

    # Dead functions — not called locally AND not called from any other file
    raw_dead = graph_data.get("dead_functions", [])
    true_dead = [fn for fn in raw_dead
                 if fn not in called_from_other_files]
    if true_dead:
        doc += "\n## Unused Functions\n"
        doc += "> Never called from anywhere in the project — potential dead code.\n\n"
        for fn in true_dead:
            doc += f"- `{fn}` — never called\n"

    # Exported functions — called from other files (not dead, not local-only)
    exported = [fn for fn in raw_dead + raw_entry_points
                if fn in called_from_other_files]
    if exported:
        doc += "\n## Exported Functions\n"
        doc += "> Not called within this file but used by other files in the project.\n\n"
        for fn in exported:
            doc += f"- `{fn}`\n"

    # Most critical functions — highest in-degree within this file
    critical = graph_data.get("most_critical", [])
    if critical:
        doc += "\n## Most Critical Functions\n"
        doc += "> Ranked by how many other functions depend on them.\n\n"
        for fn, count in critical:
            if count > 0:
                doc += f"- `{fn}` — called by {count} function(s)\n"

    # Direct recursion — functions that call themselves
    recursive = graph_data.get("direct_recursion", [])
    if recursive:
        doc += "\n## Recursive Functions\n"
        doc += "> These functions call themselves directly.\n\n"
        for fn in recursive:
            doc += f"- `{fn}` — calls itself directly\n"

    # Circular calls — mutual/chain cycles in the call graph
    cycles = graph_data.get("cycles", [])
    if cycles:
        doc += "\n## Circular Call Warnings\n"
        doc += "> These functions form mutual or chain circular call chains.\n\n"
        for cycle in cycles:
            doc += f"- `{' → '.join(cycle)}`\n"

    # Longest execution path
    longest = graph_data.get("longest_path", [])
    if len(longest) > 1:
        doc += "\n## Longest Execution Path\n"
        doc += f"- `{' → '.join(longest)}`\n"
    return doc + "\n"


# ── Orchestrator ───────────────────────────────────────────────────────────────

def _build_all(records, total_fns, total_cls):
    func_records = _func_records(records)
    git_record   = _git_record(records)
    all_files    = sorted({r["file"] for r in func_records})
    language     = ", ".join(sorted({r["language"] for r in func_records}))
    input_type   = "single file" if len(all_files) == 1 else ("git repository" if git_record else "folder")
    file_names   = sorted({short_name(f) for f in all_files})

    seen, all_imports = set(), []
    for r in func_records:
        for imp in r.get("imports", []):
            imp = imp.strip().split("\n")[0].strip()
            if imp and imp not in seen: seen.add(imp); all_imports.append(imp)

    seen_rels, all_rels = set(), []
    for r in func_records:
        for rel in r.get("call_relationships", []):
            if rel not in seen_rels: seen_rels.add(rel); all_rels.append(rel)

    shared = (func_records, git_record, language, input_type, total_fns, total_cls, file_names, all_imports)
    tasks = {
        "README.md":                lambda: _build_readme(*shared, all_files, records),
        "architecture_overview.md": lambda: _build_architecture(*shared, all_rels, records),
        "recent_changes.md":        lambda: _build_recent_changes(git_record),
        **{f"modules/{short_name(fp)}.md": (lambda fp=fp: _build_module_doc(fp, func_records, records))
           for fp in all_files}
    }

    docs = {}
    print(f"[DocGen] Building {len(tasks)} documents …")
    with ThreadPoolExecutor(max_workers=min(len(tasks), 6)) as pool:
        futures = {pool.submit(fn): key for key, fn in tasks.items()}
        for fut in as_completed(futures):
            key = futures[fut]
            try:
                docs[key] = fut.result()
                print(f"[DocGen]   ✓ {key}")
            except Exception as e:
                print(f"[DocGen]   ✗ {key} — {e}")
                docs[key] = f"# {key}\n\nGeneration failed: {e}\n"
    return docs


# ── Entry point ────────────────────────────────────────────────────────────────

def generate_docs(semantic_records_path):
    print(f"[DocGen] Loading {semantic_records_path}")
    with open(semantic_records_path, encoding="utf-8") as f:
        records = json.load(f)
    funcs = _func_records(records)
    if not funcs:
        supported = ".py .js .ts .java .c .cpp .go .rs .php .rb .kt .cs"
        return {
            "README.md":                f"# Documentation\n\nNo supported files found.\nSupported: {supported}\n",
            "architecture_overview.md": "# Architecture Overview\n\nNo source files found.\n",
            "recent_changes.md":        _build_recent_changes(_git_record(records)),
        }
    total_fns = len(funcs)
    total_cls = len({r["class"] for r in funcs if r.get("class")})
    clean_recs = funcs + _field_records(records) + _namespace_records(records)
    if _git_record(records): clean_recs.append(_git_record(records))
    print(f"[DocGen] Language(s): {', '.join({r['language'] for r in funcs})}")
    print(f"[DocGen] Functions: {total_fns}  |  Classes: {total_cls}")
    return _build_all(clean_recs, total_fns, total_cls)