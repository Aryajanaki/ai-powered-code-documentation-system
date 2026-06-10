"""
analyzer.py — Entry point for all source analysis.
Accepts: Git URL / local folder / single file.
Returns a flat list of JSON-serialisable records.
"""

import os, stat, subprocess, tempfile, shutil

from analysis.tree_sitter_adapter import extract_tree_sitter_features
from analysis.ast_graph import (build_semantic_ast_graph, extract_function_name,
                                 extract_imported_names, get_node_text, is_valid_identifier,
                                 analyze_graph)
from analysis.text_features   import extract_text_features
from analysis.language_config import EXTENSION_TO_LANGUAGE, get_node_types


# ── Helpers ────────────────────────────────────────────────────────────────────

def safe_rmtree(path):
    def _force_writable(fn, p, _): os.chmod(p, stat.S_IWRITE); fn(p)
    if path and os.path.exists(path):
        shutil.rmtree(path, onerror=_force_writable)

def is_supported_file(fp):
    return os.path.splitext(fp)[1][1:].lower() in EXTENSION_TO_LANGUAGE

def _in_git_folder(path):
    return ".git" in path.replace("\\", "/").split("/")

def _build_record(fn, file_path, language, metadata, graph, metrics):
    fname = fn["name"]
    # Derive calls and call_relationships directly from graph edges.
    # graph is the single source of truth for all relationship data.
    # Strings are only generated here for printing in doc_generator.
    calls_from_graph = list(graph.successors(fname))
    call_rels_from_graph = [f"{fname} -> {callee}"
                            for callee in calls_from_graph]
    return {
        "type":               "function",
        "file":               file_path,
        "language":           language,
        "class":              fn["class"],
        "namespace":          fn.get("namespace"),
        "function":           fname,
        "params":             fn["params"],
        "returns":            fn["returns"],
        "calls":              calls_from_graph,        # from graph
        "external_calls":     fn["external_calls"],
        "local_variables":    fn["local_variables"],
        "string_literals":    fn["string_literals"],
        "imports":            metadata["imports"],
        "metrics":            metrics,
        "call_relationships": call_rels_from_graph,    # from graph
        "graph":              analyze_graph(graph),
    }

def _build_global_known_names(file_list):
    """Pre-pass: collect function/class/import symbols across all project files."""
    known = set()
    for fp in file_list:
        try:
            ts  = extract_tree_sitter_features(fp)
            cfg = get_node_types(ts["language"])
            def _collect(node):
                if node.type in cfg.get("functions", []):
                    nm = extract_function_name(ts["code"], node, cfg)
                    if nm and is_valid_identifier(nm): known.add(nm)
                if node.type in cfg.get("classes", []):
                    nn = node.child_by_field_name("name")
                    cn = get_node_text(ts["code"], nn)
                    if cn and is_valid_identifier(cn): known.add(cn)
                if node.type in cfg.get("imports", []):
                    known.update(extract_imported_names(
                        get_node_text(ts["code"], node),
                        strip_keywords=cfg.get("import_keywords", []),
                        skip_tokens=cfg.get("import_skip_tokens", [])))
                for child in node.children: _collect(child)
            _collect(ts["tree"].root_node)
        except Exception:
            pass
    return known


def _analyze_single_file(file_path, global_known_names=None):
    """Parse one source file and return a list of records. Never raises."""
    try:
        ts              = extract_tree_sitter_features(file_path)
        graph, metadata = build_semantic_ast_graph(
            ts["tree"], ts["code"], ts["language"],
            global_known_names=global_known_names)
        metrics = extract_text_features(file_path)

        return (
            [_build_record(fn, file_path, ts["language"], metadata, graph, metrics)
             for fn in metadata["functions"]]
            + [{"type": "field",  "file": file_path, "language": ts["language"],
                "class": f["class"], "name": f["name"], "field_type": f.get("type", "")}
               for f in metadata.get("fields", [])]
            + [{"type": "namespace", "file": file_path, "language": ts["language"], "name": ns}
               for ns in metadata.get("namespaces", [])]
            + [{"type": "inheritance", "file": file_path, "language": ts["language"],
                "class": inh["class"], "base": inh["base"]}
               for inh in metadata.get("inheritance", [])]
        )
    except Exception as e:
        print(f"[Analyzer] Error — {file_path}: {e}")
        return [{"type": "error", "file": file_path, "error": str(e)}]


# ── Git history ────────────────────────────────────────────────────────────────

def extract_git_commits(repo_path):
    try:
        result = subprocess.run(
            ["git", "log", "--pretty=format:%an||%s", "--no-merges"],
            cwd=repo_path, capture_output=True, text=True, check=True)
        return [{"author": a.strip(), "message": m.strip()}
                for line in result.stdout.strip().splitlines()
                if "||" in line
                for a, m in [line.split("||", 1)]]
    except Exception:
        return []


# ── Public API ─────────────────────────────────────────────────────────────────

def analyze_file(file_path):
    """Analyze a single supported source file."""
    if not os.path.isfile(file_path):
        raise ValueError(f"File not found: {file_path}")
    if not is_supported_file(file_path):
        ext = os.path.splitext(file_path)[1]
        raise ValueError(f"Unsupported file type: {ext}. "
                         f"Supported: {', '.join('.' + e for e in EXTENSION_TO_LANGUAGE)}")
    return _analyze_single_file(file_path)


def analyze_project(project_path):
    """Walk a folder, collect all supported files, then analyze with global symbols."""
    all_files = []
    for root, dirs, files in os.walk(project_path):
        if _in_git_folder(root): continue
        dirs[:] = [d for d in dirs if d != ".git"]
        for fname in files:
            fp = os.path.join(root, fname)
            if is_supported_file(fp) and os.path.getsize(fp) > 0:
                all_files.append(fp)

    global_known = _build_global_known_names(all_files)
    print(f"[Analyzer] Project symbols: {sorted(global_known)}")

    records = []
    for fp in all_files:
        print(f"[Analyzer] Processing: {fp}")
        records.extend(_analyze_single_file(fp, global_known_names=global_known))
    return records


def analyze_path(path_or_url):
    """Universal entry point: Git URL | local folder | single source file."""
    if path_or_url.startswith(("http://", "https://")):
        tmp_dir = tempfile.mkdtemp()
        try:
            subprocess.run(["git", "clone", path_or_url, tmp_dir], check=True)
            records = analyze_project(tmp_dir)
            commits = extract_git_commits(tmp_dir)
            if commits:
                records.append({"type": "git_history", "commits": commits})
            return records
        finally:
            safe_rmtree(tmp_dir)

    if os.path.isdir(path_or_url):  return analyze_project(path_or_url)
    if os.path.isfile(path_or_url):
        print(f"[Analyzer] Single file mode: {path_or_url}")
        return analyze_file(path_or_url)

    raise ValueError(f"Invalid input: '{path_or_url}' is not a URL, folder, or file.")