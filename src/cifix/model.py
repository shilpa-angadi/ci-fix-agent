"""Failure categories and a diagnosis."""

from __future__ import annotations

from dataclasses import dataclass

# The categories the classifier knows. "unknown" is an honest abstention.
CATEGORIES = (
    "missing_dependency",
    "syntax_error",
    "type_error",
    "lint_error",
    "test_failure",
    "timeout",
    "oom",
    "network",
    "unknown",
)


@dataclass(frozen=True)
class Diagnosis:
    category: str
    suggestion: str
    evidence: str  # the log line that triggered the match ("" when unknown)
