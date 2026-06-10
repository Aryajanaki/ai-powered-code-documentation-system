"""
tree_sitter_adapter.py — Resolve language, read file, parse with tree-sitter.
"""

from tree_sitter import Parser
from tree_sitter_languages import get_language
from analysis.language_config import resolve_language


def _parse_code(code, language):
    parser = Parser()
    parser.set_language(get_language(language))
    return parser.parse(bytes(code, "utf8"))


def extract_tree_sitter_features(file_path):
    """
    Parse a source file and return:
      language  — resolved from extension
      tree      — tree-sitter parse tree
      code      — bytes (for node byte slicing)
      code_str  — str (for string-based operations)
    """
    language = resolve_language(file_path)
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        code_str = f.read()
    code_bytes = bytes(code_str, "utf8")
    return {
        "language": language,
        "tree":     _parse_code(code_str, language),
        "code":     code_bytes,
        "code_str": code_str,
    }
