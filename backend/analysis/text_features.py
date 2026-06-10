"""
text_features.py — Lightweight text-based metrics for a source file.
"""

import os


def extract_text_features(file_path):
    """
    Return text-based metrics and meaningful complexity signals.
    Raw counts are kept for dashboard metrics.
    Derived signals (complexity, comment_ratio) are sent to the LLM
    via _fact_block() to adjust documentation detail level.
    Returns {} on any error.
    """
    if not os.path.isfile(file_path): return {}
    try:
        code = open(file_path, "r", encoding="utf-8", errors="ignore").read()
    except Exception:
        return {}
    lines     = code.splitlines()
    total     = len(lines)
    comments  = [l for l in lines if l.strip().startswith(
                 ("#", "//", "/*", "*"))]

    # ── Raw counts — for metrics dashboard ────────────────────────────────
    raw = {
        "num_lines":          total,
        "num_chars":          len(code),
        "num_imports_text":   code.count("import "),
        "num_classes_text":   code.count("class "),
        "num_functions_text": code.count("def ") + code.count("void "),
    }

    # ── Derived signals — sent to LLM via _fact_block() ───────────────────
    # complexity: tells LLM how detailed to be in its description
    if total > 300:
        complexity = "large"
    elif total > 100:
        complexity = "medium"
    else:
        complexity = "small"

    # comment_ratio: tells LLM documentation style of the file
    ratio = len(comments) / max(total, 1)
    if ratio > 0.2:
        comment_ratio = "well-documented"
    elif ratio > 0.05:
        comment_ratio = "partially-documented"
    else:
        comment_ratio = "poorly-documented"

    return {**raw, "complexity": complexity, "comment_ratio": comment_ratio}