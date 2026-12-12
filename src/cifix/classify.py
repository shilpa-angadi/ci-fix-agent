"""Classify a CI log by failure category, with a suggested fix.

Rules are tried in priority order so a root cause wins over a generic symptom —
e.g. a collection error that prints both "ModuleNotFoundError" and "FAILED" is a
missing dependency, not a test failure. The first matching rule decides.
"""

from __future__ import annotations

import re

from cifix.model import Diagnosis

# (category, pattern, suggestion), tried top to bottom.
_RULES: tuple[tuple[str, re.Pattern[str], str], ...] = (
    (
        "missing_dependency",
        re.compile(
            r"ModuleNotFoundError|No module named|Cannot find module|Unable to locate package|npm ERR!.*404", re.I
        ),
        "A package is not installed. Add it to the project's dependencies and reinstall before the step.",
    ),
    (
        "syntax_error",
        re.compile(r"SyntaxError|IndentationError|Unexpected token|Parsing error|unexpected EOF", re.I),
        "The code does not parse. Fix the syntax at the reported file and line.",
    ),
    (
        "type_error",
        re.compile(
            r"Incompatible types|has incompatible type|mypy"
            r"|error:.*\[(?:assignment|arg-type|return-value|attr-defined)\]",
            re.I,
        ),
        "A static type check failed. Correct the annotation or the value the type checker flagged.",
    ),
    (
        "lint_error",
        re.compile(r"\b(?:ruff|flake8|eslint)\b|would reformat|\b[EFWC]\d{3}\b", re.I),
        "A linter/formatter failed. Run the formatter and fix the reported lint rule.",
    ),
    (
        "oom",
        re.compile(r"MemoryError|Out of memory|Killed|signal 9|exit code 137", re.I),
        "The job ran out of memory. Reduce memory use or raise the runner's memory limit.",
    ),
    (
        "network",
        re.compile(
            r"Connection refused|Could not resolve host|ETIMEDOUT|503 Service"
            r"|Temporary failure in name resolution|Network is unreachable",
            re.I,
        ),
        "A network call failed. Retry, or pin/cache the dependency so the build does not hit the network.",
    ),
    (
        "timeout",
        re.compile(r"timed out|timeout exceeded|exceeded the maximum execution time|Cancelling nested steps", re.I),
        "The job exceeded its time budget. Speed up the slow step or raise the timeout.",
    ),
    (
        "test_failure",
        re.compile(r"AssertionError|^FAILED |\d+ failed|assert |Error: expect", re.I | re.M),
        "A test assertion failed. Inspect the failing test and fix the code or the expectation.",
    ),
)


def classify(log: str) -> Diagnosis:
    for category, pattern, suggestion in _RULES:
        m = pattern.search(log)
        if m:
            line = next((ln for ln in log.splitlines() if pattern.search(ln)), m.group(0))
            return Diagnosis(category=category, suggestion=suggestion, evidence=line.strip())
    return Diagnosis(
        category="unknown",
        suggestion="No known failure signature matched. Read the log tail manually.",
        evidence="",
    )
