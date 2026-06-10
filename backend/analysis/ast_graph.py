"""
ast_graph.py — Language-agnostic AST extraction.

Supports all 13 languages in language_config.py.
All language knowledge lives in language_config.py — the only
language check here is the unavoidable C/C++ declarator chain.
"""

import re
import networkx as nx
from analysis.language_config import get_node_types

# Sentinel name for the synthetic record capturing top-level (file-scope) code.
# Single definition — no magic strings scattered through the codebase.
_TOP_LEVEL_RECORD = "__module__"


# ══════════════════════════════════════════════════════════════════════════════
# UTILITIES
# ══════════════════════════════════════════════════════════════════════════════

def get_node_text(code, node):
    """Extract UTF-8 text from an AST node (handles bytes or str source)."""
    if not node:
        return ""
    if hasattr(node, "text") and node.text is not None:
        return node.text.decode("utf-8", errors="replace").strip()
    raw = code[node.start_byte:node.end_byte]
    return (raw.decode("utf-8", errors="replace") if isinstance(raw, bytes) else raw).strip()


def is_valid_identifier(name):
    """Accept any legal identifier across all 13 languages. Allows $ for JS/TS."""
    return bool(name and len(name) <= 120 and re.match(r"^[a-zA-Z_$][a-zA-Z0-9_$]*$", name))


def is_valid_type(name):
    """
    Accept return-type annotations — more permissive than is_valid_identifier.
    Strips leading annotation punctuation (: -> ? &) that any language may
    include in the raw node text before the actual type name.
    Allows: :: <> * & . []  and spaces inside generics.
    Rejects: expressions, operators, parenthesised values.
    """
    if not name:
        return False
    # Strip leading annotation punctuation generically:
    #   ":"  — PHP/TS return type colon
    #   "->" — Rust/Python return arrow
    #   "?"  — nullable prefix (PHP, Kotlin, Swift, TS)
    #   "&"  — reference prefix (Rust, C++)
    name = re.sub(r"^\s*(-\s*>|:)\s*", "", name)  # strip ":" or "->"
    name = name.lstrip("?& ").strip()              # strip nullable/ref prefix
    if not name or len(name) > 120:
        return False
    # Accept char arrays like char[25], char[]
    if re.match(r'^char\s*\[', name):
        return True
    if not re.match(r"^[a-zA-Z_]", name):
        return False
    if re.search(r"[(){}+=%!|^~?;@#]", name):
        return False
    return True


# ══════════════════════════════════════════════════════════════════════════════
# FUNCTION NAME EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════

def extract_function_name(code, node, node_cfg):
    """
    Extract the bare function/method name from a function node.
    Fully config-driven — no hardcoded language checks.

    Strategy 1 — direct `name` field (works for most languages).
    Strategy 2 — declarator chain walk, driven by `declarator_chain_nodes`
                 and `skip_name_nodes` from language_config.py.
    Strategy 3 — first identifier child (shallow).
    Strategy 4 — deep scan up to 4 levels, skipping skip_name_nodes subtrees.
    """
    DECL_CHAIN_NODES = frozenset(node_cfg.get("declarator_chain_nodes", []))
    SKIP_NAME_NODES  = frozenset(node_cfg.get("skip_name_nodes", []))

    # Strategy 1 — direct name field
    name_node = node.child_by_field_name("name")
    if name_node:
        return get_node_text(code, name_node)

    # Strategy 2 — config-driven declarator chain walk
    _ID_TYPES = frozenset({"identifier", "field_identifier"})
    if DECL_CHAIN_NODES:
        decl = node.child_by_field_name("declarator")
        for _ in range(8):
            if not decl:
                break
            if decl.type == "destructor_name":
                break
            # Skip entire subtrees that are parameter lists
            if decl.type in SKIP_NAME_NODES:
                break
            if decl.type in _ID_TYPES:
                n = get_node_text(code, decl)
                if is_valid_identifier(n):
                    return n
            # Prefer the inner declarator field
            inner = decl.child_by_field_name("declarator")
            if inner:
                if inner.type in SKIP_NAME_NODES:
                    break
                if inner.type in _ID_TYPES:
                    n = get_node_text(code, inner)
                    if is_valid_identifier(n):
                        return n
                decl = inner
                continue
            # Fall back to first non-skip identifier child
            for child in decl.children:
                if child.type in SKIP_NAME_NODES:
                    continue
                if child.type in _ID_TYPES:
                    n = get_node_text(code, child)
                    if is_valid_identifier(n):
                        return n
            break

    # Strategy 3 — first identifier child (shallow)
    for child in node.children:
        if child.type in SKIP_NAME_NODES:
            continue
        if child.type in _ID_TYPES:
            n = get_node_text(code, child)
            if is_valid_identifier(n):
                return n

    # Strategy 4 — deep scan up to 4 levels, respecting skip nodes
    def _first_id(n, depth=0):
        if depth > 4:
            return ""
        if n.type in SKIP_NAME_NODES:
            return ""
        if n.type in _ID_TYPES:
            nm = get_node_text(code, n)
            return nm if is_valid_identifier(nm) else ""
        for child in n.children:
            r = _first_id(child, depth + 1)
            if r:
                return r
        return ""

    return _first_id(node)


# ══════════════════════════════════════════════════════════════════════════════
# PARAMETER & RETURN-TYPE EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════

def extract_params(code, node, node_cfg):
    """
    Extract parameter list. Config-driven: walks declarator chain for any
    language that defines `declarator_chain_nodes` in language_config.py.
    """
    param_node = node.child_by_field_name("parameters")
    if param_node is None and node_cfg.get("declarator_chain_nodes"):
        decl = node.child_by_field_name("declarator")
        while decl:
            param_node = decl.child_by_field_name("parameters")
            if param_node:
                break
            decl = decl.child_by_field_name("declarator")

    if not param_node:
        return []
    _skip_toks = frozenset(node_cfg.get("skip_param_tokens", []))
    _structural = frozenset(("", "(", ")", ",", ";"))
    params, _skip_next = [], False
    for c in param_node.children:
        txt = get_node_text(code, c)
        if txt in _structural:
            continue
        if _skip_next:
            _skip_next = False
            continue
        if txt in _skip_toks:
            _skip_next = True  # skip the default value token after '='
            continue
        params.append(txt)
    return params


def infer_return_type(func_node, code, expr_body_field=""):
    """
    Infer return type by scanning `return_statement` descendants in the function body.
    Fully language-agnostic.
    """
    has_return   = False
    return_value = "unknown"

    def scan(node):
        nonlocal has_return, return_value
        if node.type == "return_statement":
            has_return = True
            children = [c for c in node.children if c.type not in ("return", "comment", ";")]
            if not children:
                return_value = "None"
            else:
                val = get_node_text(code, children[0])
                if val in ("True", "False", "true", "false"):
                    return_value = "bool"
                elif val in ("None", "null", "nil", "NULL"):
                    return_value = "None"
                elif val.startswith(('"', "'", "`")):
                    return_value = "str"
                elif val.startswith("["):
                    return_value = "list"
                elif val.startswith("{"):
                    return_value = "dict"
                elif val.replace("-", "").replace(".", "").isdigit():
                    return_value = "int"
                else:
                    return_value = "inferred"
        for child in node.children:
            scan(child)

    body = func_node.child_by_field_name("body")
    if body is None and expr_body_field:
        body = func_node.child_by_field_name(expr_body_field)
    if body:
        scan(body)
    return "void" if not has_return else return_value


# ══════════════════════════════════════════════════════════════════════════════
# CALL NAME EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════

def _unwrap_callee(code, node, member_access_nodes=frozenset()):
    """
    Recursively unwrap member-access / scoped chains to the rightmost name.
    e.g.  self.tasks.append → "append"   std::mem::swap → "swap"
    """
    if node is None:
        return ""
    t = node.type

    if t in ("identifier", "field_identifier", "name", "simple_identifier", "property_identifier", "variable_name"):
        n = get_node_text(code, node).lstrip("$@")
        return n if is_valid_identifier(n) else ""

    if t in member_access_nodes:
        for field in ("name", "attribute", "field", "right"):
            child = node.child_by_field_name(field)
            if child:
                r = _unwrap_callee(code, child, member_access_nodes)
                if r:
                    return r
        children = [c for c in node.children if c.type not in (".", "::", "->", "?")]
        if children:
            return _unwrap_callee(code, children[-1], member_access_nodes)

    if t in ("parenthesized_expression", "as_expression", "cast_expression",
             "await_expression", "yield_expression", "named_type",
             "union_type", "intersection_type"):
        for child in node.children:
            r = _unwrap_callee(code, child)
            if r:
                return r

    return ""


def extract_call_name(code, node, member_access_nodes=frozenset(),
                      extra_call_fields=()):
    """
    Extract the bare callee name from any call node.
    Tries fields: `function` `name` `method` `callee` then extra_call_fields
    (language-specific, e.g. "type" for C# object_creation_expression),
    then first meaningful child.
    """
    callee_node = None
    for field in ("function", "name", "method", "callee") + tuple(extra_call_fields):
        callee_node = node.child_by_field_name(field)
        if callee_node:
            break
    if callee_node is None:
        for child in node.children:
            if child.type not in ("(", ")", ",", "arguments", "argument_list"):
                callee_node = child
                break
    return _unwrap_callee(code, callee_node, member_access_nodes) if callee_node else ""


# ══════════════════════════════════════════════════════════════════════════════
# VARIABLE / ASSIGNMENT EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════

_LOOP_NODES = frozenset({
    "for_statement", "for_in_statement", "for_each_statement",
    "enhanced_for_statement", "for_expression", "for_range_loop",
})
_LHS_FIELDS_DEFAULT  = ("left", "name", "pattern", "declarator", "variable", "identifier", "binding")
_LEAF_TYPES_DEFAULT  = frozenset({"identifier", "simple_identifier", "variable_name", "property_identifier"})


def _collect_lhs_names(code, node, results,
                       member_access_nodes=frozenset(),
                       destructuring_nodes=frozenset(),
                       leaf_types=_LEAF_TYPES_DEFAULT):
    """Recursively collect bound identifier names from an assignment LHS node."""
    if node is None:
        return
    t = node.type

    if t in leaf_types:
        n = get_node_text(code, node).lstrip("$@")
        if is_valid_identifier(n):
            results.append(n)
        return

    if t in member_access_nodes:
        for field in ("attribute", "name", "field", "right"):
            child = node.child_by_field_name(field)
            if child:
                _collect_lhs_names(code, child, results, member_access_nodes, destructuring_nodes)
                return
        children = [c for c in node.children if c.type not in (".", "::", "->")]
        if children:
            _collect_lhs_names(code, children[-1], results, member_access_nodes, destructuring_nodes)
        return

    if t in destructuring_nodes:
        for child in node.children:
            if child.type not in (",", "(", ")", "[", "]", "{", "}", ":"):
                _collect_lhs_names(code, child, results)
        return

    if "declarator" in t:
        name_node = node.child_by_field_name("name") or node.child_by_field_name("declarator")
        if name_node:
            _collect_lhs_names(code, name_node, results)
        else:
            for child in node.children:
                if child.type in leaf_types:
                    _collect_lhs_names(code, child, results, leaf_types=leaf_types)
        return

    if "pattern" in t or "binding" in t:
        for child in node.children:
            if child.type not in ("mut", "ref", "&", "|", ",", "_"):
                _collect_lhs_names(code, child, results, leaf_types=leaf_types)
        return

    for child in node.children:
        if child.type in leaf_types:
            _collect_lhs_names(code, child, results, leaf_types=leaf_types)


def extract_local_vars(code, node, assign_nodes=frozenset(),
                       lhs_fields=_LHS_FIELDS_DEFAULT,
                       leaf_types=_LEAF_TYPES_DEFAULT):
    """Return variable names introduced by an assignment or loop node."""
    t = node.type
    if not (t in assign_nodes or t in _LOOP_NODES or "declarator" in t):
        return []

    results = []
    for field in lhs_fields:
        lhs = node.child_by_field_name(field)
        if lhs:
            _collect_lhs_names(code, lhs, results, assign_nodes, assign_nodes, leaf_types=leaf_types)

    if t in _LOOP_NODES and not results:
        for child in node.children:
            if child.type in leaf_types:
                _collect_lhs_names(code, child, results, assign_nodes, assign_nodes, leaf_types=leaf_types)
                break
    return results


# ══════════════════════════════════════════════════════════════════════════════
# IMPORT NAME EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════

def extract_imported_names(node_text, strip_keywords=(), skip_tokens=frozenset()):
    """
    Parse imported identifiers from raw import/use/include text.
    strip_keywords: import syntax words to remove from text before tokenizing
                    (from import_keywords in language_config).
    skip_tokens:    language-specific grammar keywords to exclude (from
                    import_skip_tokens in language_config).
    Universal structural keywords (class/struct/enum/interface/package/namespace/type)
    are always skipped.
    Returns a set of bare identifier strings.
    """
    text = node_text.strip()
    for kw in strip_keywords:
        text = re.sub(rf"\b{re.escape(kw)}\b", " ", text)
    text   = re.sub(r'[<>"\'`{};\\]', " ", text)
    tokens = re.split(r"[\s,/:]+", text)

    # Universal structural keywords — never a package name in any language.
    # Language-specific import tokens (as, self, super, crate, etc.) are in
    # language_config under import_skip_tokens and merged at call sites.
    _skip = frozenset({
        "type", "namespace", "class", "struct", "enum", "interface", "package",
    }) | frozenset(skip_tokens)
    names = set()
    for tok in tokens:
        tok = tok.strip().lstrip("$@*").split(".")[-1]
        if is_valid_identifier(tok) and tok not in _skip:
            names.add(tok)
    return names


# ══════════════════════════════════════════════════════════════════════════════
# MAIN GRAPH BUILDER
# ══════════════════════════════════════════════════════════════════════════════

def _is_base_or_super_call(code, call_node, member_access_nodes, base_keywords,
                            call_function_field="", member_object_fields=()):
    """
    Return True if the call is qualified with a parent-class keyword
    (e.g. base.Withdraw(), super.method()).
    These are cross-class calls and must not be skipped as self-recursion.
    All field names come from language_config — nothing hardcoded here:
      call_function_field  — from "call_function_field" in language_config
      member_object_fields — from "member_object_fields" in language_config
    """
    if not base_keywords or not call_function_field:
        return False
    fn_node = call_node.child_by_field_name(call_function_field)
    if fn_node is None:
        return False
    if fn_node.type in member_access_nodes:
        obj = None
        for field in member_object_fields:
            obj = fn_node.child_by_field_name(field)
            if obj:
                break
        if obj and get_node_text(code, obj).lower() in base_keywords:
            return True
    return False


def build_semantic_ast_graph(tree, code, language, global_known_names=None):
    """
    Two-pass AST walk:
      Pass 1 — collect function names + imports  →  builds known_names set
      Pass 2 — full extraction: params, return type, calls, vars, strings
    Returns (graph: DiGraph, metadata: dict).
    """
    graph    = nx.DiGraph()
    node_cfg = get_node_types(language)
    metadata = {"functions": [], "classes": [], "namespaces": [], "imports": [], "fields": [], "inheritance": []}

    FUNCTION_NODES      = node_cfg.get("functions", [])
    CLASS_NODES         = node_cfg.get("classes", [])
    IMPORT_NODES        = node_cfg.get("imports", [])
    CALL_NODES           = node_cfg.get("call_nodes", [])
    CALL_NAME_FIELDS     = tuple(node_cfg.get("call_name_fields", []))
    FIELD_DECL_NODE      = node_cfg.get("field_declarator_node", "")
    FIELD_NAME_FIELDS    = node_cfg.get("field_name_fields", [])
    FIELD_NAME_NODE_TYPES = node_cfg.get("field_name_node_types", [])
    BASE_CALL_NODES      = frozenset(node_cfg.get("base_call_nodes", []))
    BASE_KEYWORDS        = frozenset(node_cfg.get("base_keywords", []))
    EXPR_BODY_FIELD      = node_cfg.get("expression_body_field", "")
    SUPERCLASS_FIELD     = node_cfg.get("superclass_field", "")
    SUPERCLASS_NODE_TYPE = node_cfg.get("superclass_node_type", "")
    NULLABLE_SUFFIX      = node_cfg.get("nullable_type_suffix", "")
    CALL_FUNCTION_FIELD   = node_cfg.get("call_function_field", "")
    MEMBER_OBJECT_FIELDS  = tuple(node_cfg.get("member_object_fields", []))
    INLINE_CLOSURE_NODES  = frozenset(node_cfg.get("inline_closure_nodes", []))
    INITIALIZER_FIELD     = node_cfg.get("initializer_field", "")
    LHS_FIELDS           = _LHS_FIELDS_DEFAULT + tuple(node_cfg.get("lhs_fields", []))
    LEAF_TYPES           = _LEAF_TYPES_DEFAULT | frozenset(node_cfg.get("leaf_identifier_types", []))
    STRING_NODES        = node_cfg.get("string_literals", [])
    MEMBER_ACCESS_NODES = frozenset(node_cfg.get("member_access", []))
    ASSIGN_NODES        = frozenset(node_cfg.get("assignments", []))
    NAMESPACE_NODES     = frozenset(node_cfg.get("namespace_nodes", []))
    PTR_NODES           = node_cfg.get("pointer_wrapper_nodes", [])
    FIELD_NODES         = frozenset(node_cfg.get("field_nodes", []))
    # keyword_identifiers: language pseudo-variables (this/self) skipped in var extraction
    KEYWORD_IDS         = frozenset(node_cfg.get("keyword_identifiers", []))
    # namespace_name_node: child type holding namespace name when 'name' field absent
    # (e.g. PHP uses 'namespace_name' child node, not a direct 'name' field)
    NS_NAME_NODE        = node_cfg.get("namespace_name_node", "")

    class_stack       = []   # tracks CLASS scope only
    namespace_stack   = []   # tracks NAMESPACE scope only
    defined_functions = set()
    imported_names    = set()

    # ── Pass 1: collect definitions ───────────────────────────────────────────
    def collect_definitions(node):
        if node.type in CLASS_NODES:
            nn = node.child_by_field_name("name")
            cn = get_node_text(code, nn)
            if cn and is_valid_identifier(cn):
                if cn not in metadata["classes"]:
                    metadata["classes"].append(cn)
                if SUPERCLASS_FIELD or SUPERCLASS_NODE_TYPE:
                    _bn = (node.child_by_field_name(SUPERCLASS_FIELD)
                           if SUPERCLASS_FIELD else None)
                    if _bn is None and SUPERCLASS_NODE_TYPE:
                        _bn = next((c for c in node.children
                                    if c.type == SUPERCLASS_NODE_TYPE), None)
                    if _bn:
                        for _bc in _bn.children:
                            _bname = get_node_text(code, _bc).strip()
                            if _bname and is_valid_identifier(_bname):
                                metadata["inheritance"].append(
                                    {"class": cn, "base": _bname})

        if node.type in NAMESPACE_NODES:
            # Try direct 'name' field; fall back to NS_NAME_NODE child
            # (PHP: namespace_definition uses 'namespace_name' child, not 'name' field)
            nn = node.child_by_field_name("name")
            if nn is None and NS_NAME_NODE:
                nn = next((c for c in node.children if c.type == NS_NAME_NODE), None)
            cn = get_node_text(code, nn)
            if cn and is_valid_identifier(cn):
                if cn not in metadata["namespaces"]:
                    metadata["namespaces"].append(cn)

        if node.type in FUNCTION_NODES:
            fn = extract_function_name(code, node, node_cfg)
            if fn and is_valid_identifier(fn):
                defined_functions.add(fn)

        if node.type in IMPORT_NODES:
            imported_names.update(extract_imported_names(
                get_node_text(code, node),
                strip_keywords=node_cfg.get("import_keywords", []),
                skip_tokens=node_cfg.get("import_skip_tokens", [])))

        for child in node.children:
            collect_definitions(child)

    collect_definitions(tree.root_node)
    # Merge local symbols with cross-file project symbols.
    # global_known_names (from analyzer pre-pass) enables detection of:
    # - cross-file method calls: $product->getPrice(), getId()
    # - object creations: new Cart(), new Product()
    known_names = defined_functions | imported_names
    if global_known_names:
        known_names = known_names | global_known_names

    # ── Pass 2: full extraction ───────────────────────────────────────────────
    def _pop_class(node):
        if node.type in CLASS_NODES and class_stack:
            class_stack.pop()
        elif node.type in NAMESPACE_NODES and namespace_stack:
            namespace_stack.pop()

    def walk(node, parent_class=None, fn_depth=0):
        current_class = parent_class

        if node.type in IMPORT_NODES:
            _imp_text = get_node_text(code, node).strip()
            _imp_pfx = tuple(node_cfg.get("import_prefix_filter", []))
            if _imp_pfx and not _imp_text.startswith(_imp_pfx):
                pass
            elif "\n" in _imp_text and "(" in _imp_text:
                import re as _re
                for _pkg in _re.findall(r'[^"\n]*"([^"\n]+)"', _imp_text):
                    _pkg = _pkg.strip()
                    if _pkg and _pkg not in metadata["imports"]:
                        metadata["imports"].append(_pkg)
            else:
                imp = _imp_text.split("\n")[0].strip()
                if imp and imp not in metadata["imports"]:
                    metadata["imports"].append(imp)

        if node.type in CLASS_NODES:
            nn = node.child_by_field_name("name")
            cn = get_node_text(code, nn)
            if cn and is_valid_identifier(cn):
                current_class = cn
                if cn not in class_stack:
                    class_stack.append(cn)
        elif node.type in NAMESPACE_NODES:
            # Same fallback as Pass 1 — use NS_NAME_NODE child when needed
            nn = node.child_by_field_name("name")
            if nn is None and NS_NAME_NODE:
                nn = next((c for c in node.children if c.type == NS_NAME_NODE), None)
            cn = get_node_text(code, nn)
            if cn and is_valid_identifier(cn):
                if cn not in namespace_stack:
                    namespace_stack.append(cn)

        # Field / member variable extraction
        if node.type in FIELD_NODES and class_stack and fn_depth == 0:
            # Try direct "name" field first, then "declarator" field.
            # If still None, walk children for FIELD_DECL_NODE (e.g. C#
            # variable_declarator) and get its "name" field — config-driven.
            # Try config-driven field names first (e.g. "name" for Kotlin)
            name_node = None
            for _fname in (["name", "declarator"] + list(FIELD_NAME_FIELDS)):
                name_node = node.child_by_field_name(_fname)
                if name_node: break
            if name_node is None and FIELD_DECL_NODE:
                # Search direct children first, then grandchildren
                # (e.g. C# variable_declarator is inside variable_declaration)
                decl_child = next(
                    (c for c in node.children if c.type == FIELD_DECL_NODE), None)
                if decl_child is None:
                    for c in node.children:
                        decl_child = next(
                            (gc for gc in c.children if gc.type == FIELD_DECL_NODE), None)
                        if decl_child: break
                if decl_child:
                    name_node = decl_child.child_by_field_name("name") or decl_child
            # Fallback 1: scan named_children (and their children) for
            # config-specified node types (e.g. simple_identifier for Kotlin)
            if name_node is None and FIELD_NAME_NODE_TYPES:
                for _nc in node.named_children:
                    if _nc.type in FIELD_NAME_NODE_TYPES:
                        name_node = _nc
                        break
                    # one level deeper (handles nested wrappers)
                    _found = next(
                        (gc for gc in _nc.named_children
                         if gc.type in FIELD_NAME_NODE_TYPES), None)
                    if _found:
                        name_node = _found
                        break
            # Fallback 2: scan all children + named_children for any identifier type
            if name_node is None:
                _all_children = list(node.children) + list(node.named_children)
                name_node = next(
                    (c for c in _all_children if c.type in LEAF_TYPES), None)
            # Fallback 3: deep scan — try all named descendants up to depth 3
            if name_node is None:
                for _nc in node.named_children:
                    for _gc in _nc.named_children:
                        if _gc.type in LEAF_TYPES:
                            name_node = _gc
                            break
                    if name_node: break
            field_name = get_node_text(code, name_node) if name_node else ""
            type_node  = node.child_by_field_name("type")
            field_type = get_node_text(code, type_node) if type_node else ""
            # For C/C++ array fields like "char name[25]", name_node may include "[25]"
            # Strip array size from field_name and append to field_type
            arr_match = re.match(r'^(\w+)(\[\d*\])$', field_name)
            if arr_match:
                field_name = arr_match.group(1)
                if field_type:
                    field_type = field_type + arr_match.group(2)
            if field_name and is_valid_identifier(field_name.split("(")[0].strip()):
                entry = {"class": class_stack[-1], "name": field_name, "type": field_type}
                if entry not in metadata["fields"]:
                    metadata["fields"].append(entry)

        if node.type in FUNCTION_NODES:
            fname = extract_function_name(code, node, node_cfg)

            # Skip invalid / single-char names
            if not fname or not is_valid_identifier(fname) or len(fname) == 1:
                for child in node.children:
                    walk(child, current_class, fn_depth + 1)
                _pop_class(node)
                return

            params         = extract_params(code, node, node_cfg)
            internal_calls = []
            external_calls = []
            # call_rels removed — call_relationships derived from graph in analyzer.py
            local_vars     = []
            string_lits    = []

            # Return type: explicit annotation → fallback to inference
            ret_node  = node.child_by_field_name("return_type")
            type_node = node.child_by_field_name("type")
            if ret_node:
                raw = get_node_text(code, ret_node).strip()
                _raw_check = raw[:-len(NULLABLE_SUFFIX)].rstrip() if (NULLABLE_SUFFIX and raw.endswith(NULLABLE_SUFFIX)) else raw
                return_type = raw if is_valid_type(_raw_check) else infer_return_type(node, code, EXPR_BODY_FIELD)
            elif type_node:
                raw = get_node_text(code, type_node).strip()
                return_type = raw if is_valid_type(raw) else infer_return_type(node, code, EXPR_BODY_FIELD)
            else:
                return_type = infer_return_type(node, code, EXPR_BODY_FIELD)

            def extract_inside(n):
                # Skip named nested functions (handled by outer walk) but
                # walk INTO inline closures (lambdas, anonymous functions).
                if n.type in FUNCTION_NODES and n.type not in INLINE_CLOSURE_NODES:
                    return  # nested named function — handled by outer walk()

                # BASE_CALL_NODES (e.g. constructor_initializer) are not in CALL_NODES
                # but must be processed as calls — extend check to include them.
                if n.type in CALL_NODES or n.type in BASE_CALL_NODES:
                    if n.type in BASE_CALL_NODES:
                        # Resolve callee to the actual superclass name.
                        # Walk up to the nearest enclosing class node and read
                        # its superclass field (configured per language).
                        callee = ""
                        if (SUPERCLASS_FIELD or SUPERCLASS_NODE_TYPE) and class_stack:
                            _p = n.parent
                            while _p:
                                if _p.type in CLASS_NODES:
                                    _bases = ((_p.child_by_field_name(SUPERCLASS_FIELD)
                                               if SUPERCLASS_FIELD else None)
                                              or (next((c for c in _p.children
                                                        if c.type == SUPERCLASS_NODE_TYPE), None)
                                                  if SUPERCLASS_NODE_TYPE else None))
                                    if _bases:
                                        for _bc in _bases.children:
                                            _name = get_node_text(code, _bc).strip()
                                            if is_valid_identifier(_name):
                                                callee = _name
                                                break
                                    break
                                _p = _p.parent
                    else:
                        callee = extract_call_name(code, n, MEMBER_ACCESS_NODES,
                                                   CALL_NAME_FIELDS)
                    # Allow base.X / super.X even when callee == fname:
                    # these are cross-class calls, never true self-recursion.
                    _is_qualified = _is_base_or_super_call(
                        code, n, MEMBER_ACCESS_NODES, BASE_KEYWORDS,
                        CALL_FUNCTION_FIELD, MEMBER_OBJECT_FIELDS)
                    # callee == fname allowed — detects direct recursion via self-loop.
                    # graph.add_edge() is the ONLY place relationships are stored.
                    # call_relationships are derived from graph edges in analyzer.py
                    # — no string list needed here anymore.
                    if callee and (callee != fname or _is_qualified or callee == fname):
                        if callee in known_names:
                            if callee not in internal_calls:
                                internal_calls.append(callee)
                            graph.add_edge(fname, callee)   # single source of truth
                        elif callee not in external_calls:
                            external_calls.append(callee)

                for vname in extract_local_vars(code, n, ASSIGN_NODES, lhs_fields=LHS_FIELDS, leaf_types=LEAF_TYPES):
                    # Skip language keyword pseudo-identifiers (this, self, etc.)
                    if (vname not in local_vars and vname != fname
                            and vname not in KEYWORD_IDS):
                        local_vars.append(vname)

                if n.type in STRING_NODES:
                    lit = get_node_text(code, n)
                    if lit and lit not in string_lits:
                        string_lits.append(lit)

                for c in n.children:
                    extract_inside(c)

            body_node = node.child_by_field_name("body")
            # Some languages use an alternative field for expression-bodied
            # functions (configured via expression_body_field in language_config).
            if body_node is None and EXPR_BODY_FIELD:
                body_node = node.child_by_field_name(EXPR_BODY_FIELD)
            if body_node:
                extract_inside(body_node)
            # Some languages have a constructor initializer OUTSIDE the body
            # (e.g. C# ": base(...)", Java "super(...)") — walk it separately.
            if INITIALIZER_FIELD:
                _init_node = node.child_by_field_name(INITIALIZER_FIELD)
                if _init_node:
                    extract_inside(_init_node)

            graph.add_node(fname)
            fn_class     = class_stack[-1] if class_stack else current_class
            fn_namespace = namespace_stack[-1] if namespace_stack and not class_stack else None

            # Constructor: no return type + name matches class name
            if not return_type or return_type in ("void", "inferred"):
                if fn_class and fname == fn_class:
                    return_type = "constructor"

            # Pointer return type (C/C++)
            if PTR_NODES and return_type and return_type != "constructor":
                decl_node = node.child_by_field_name("declarator")
                if decl_node and decl_node.type in PTR_NODES:
                    if not return_type.endswith("*"):
                        return_type += "*"

            metadata["functions"].append({
                "name":               fname,
                "class":              fn_class,
                "namespace":          fn_namespace,
                "params":             list(dict.fromkeys(params)),
                "returns":            return_type,
                "calls":              internal_calls,
                "external_calls":     external_calls,
                # call_relationships removed — derived from graph edges in analyzer.py
                "local_variables":    local_vars,
                "string_literals":    string_lits,
            })

            for child in node.children:
                walk(child, fn_class, fn_depth + 1)
            _pop_class(node)
            return

        for child in node.children:
            walk(child, current_class, fn_depth)
        _pop_class(node)

    walk(tree.root_node)

    # ── Top-level code extraction ─────────────────────────────────────────
    # Captures calls/vars/strings in file scope (not inside any function).
    # Creates a synthetic _TOP_LEVEL_RECORD record so constructor calls,
    # top-level function calls, and entry-point code are not lost.
    top_calls, top_ext, top_vars = [], [], []
    # top_rels removed — call_relationships derived from graph in analyzer.py

    def _is_inside_function(node):
        """Return True if node has a function ancestor."""
        p = node.parent
        while p:
            if p.type in FUNCTION_NODES:
                return True
            p = p.parent
        return False

    def walk_toplevel(node):
        if node.type in FUNCTION_NODES:
            return  # skip — already handled by walk()
        if node.type in CALL_NODES and not _is_inside_function(node):
            callee = extract_call_name(code, node, MEMBER_ACCESS_NODES)
            if callee and callee != _TOP_LEVEL_RECORD:
                if callee in known_names:
                    if callee not in top_calls:
                        top_calls.append(callee)
                    graph.add_edge(_TOP_LEVEL_RECORD, callee)  # single source of truth
                elif callee not in top_ext:
                    top_ext.append(callee)
        for child in node.children:
            walk_toplevel(child)

    walk_toplevel(tree.root_node)

    if top_calls:
        graph.add_node(_TOP_LEVEL_RECORD)
        metadata["functions"].append({
            "name":               _TOP_LEVEL_RECORD,
            "class":              None,
            "namespace":          namespace_stack[-1] if namespace_stack else None,
            "params":             [],
            "returns":            "void",
            "calls":              top_calls,
            "external_calls":     top_ext,
            # call_relationships derived from graph in analyzer.py
            "local_variables":    top_vars,
            "string_literals":    [],
        })

    return graph, metadata


# ══════════════════════════════════════════════════════════════════════════════
# GRAPH ANALYSIS — queries that are impossible from the string list alone
# ══════════════════════════════════════════════════════════════════════════════

def get_entry_points(graph):
    """
    Functions with no callers but at least one outgoing call.
    These are the starting points of execution in the file.
    """
    return [n for n in graph.nodes
            if graph.in_degree(n) == 0
            and graph.out_degree(n) > 0
            and n != _TOP_LEVEL_RECORD]


def get_dead_functions(graph):
    """
    Functions that are never called and call nothing.
    These are isolated nodes — potential dead/unused code.
    """
    return [n for n in graph.nodes
            if graph.in_degree(n) == 0
            and graph.out_degree(n) == 0
            and n != _TOP_LEVEL_RECORD]


def get_most_critical(graph, top_n=5):
    """
    Functions called by the most other functions (highest in-degree).
    These are the most depended-upon functions in the codebase.
    """
    if not graph.nodes:
        return []
    scores = {n: graph.in_degree(n) for n in graph.nodes
              if n != _TOP_LEVEL_RECORD}
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_n]


def get_direct_recursion(graph):
    """
    Functions that call themselves directly.
    Detected via self-loop edges (fname -> fname) in the graph.
    e.g. factorial calls factorial
    """
    return [n for n in graph.nodes if graph.has_edge(n, n)]


def get_cycles(graph):
    """
    Detect mutual/chain circular call chains (e.g. A calls B calls A).
    Excludes self-loops — those are handled by get_direct_recursion().
    Returns list of cycles, each cycle is a list of function names.
    """
    try:
        return [c for c in nx.simple_cycles(graph) if len(c) > 1]
    except Exception:
        return []


def get_call_depth(graph):
    """
    Longest call chain from any entry point.
    Shows the maximum execution depth of the project.
    """
    entry_points = get_entry_points(graph)
    if not entry_points:
        return 0, []
    max_depth = 0
    longest_path = []
    for ep in entry_points:
        try:
            for target in graph.nodes:
                if target != ep and nx.has_path(graph, ep, target):
                    path = nx.shortest_path(graph, ep, target)
                    if len(path) > max_depth:
                        max_depth = len(path)
                        longest_path = path
        except Exception:
            continue
    return max_depth, longest_path


def get_execution_path(graph, source, target):
    """
    Shortest call path from source function to target function.
    e.g. how does main reach save_tasks?
    """
    try:
        if nx.has_path(graph, source, target):
            return nx.shortest_path(graph, source, target)
    except Exception:
        pass
    return []


def analyze_graph(graph):
    """
    Run all graph analyses and return a single dict.
    Called by analyzer.py — result stored in every file record.
    """
    return {
        "num_nodes":         graph.number_of_nodes(),
        "num_edges":         graph.number_of_edges(),
        "entry_points":      get_entry_points(graph),
        "dead_functions":    get_dead_functions(graph),
        "most_critical":     get_most_critical(graph),
        "direct_recursion":  get_direct_recursion(graph),  # self-calls e.g. factorial
        "cycles":            get_cycles(graph),             # mutual/chain cycles
        "max_depth":         get_call_depth(graph)[0],
        "longest_path":      get_call_depth(graph)[1],
    }