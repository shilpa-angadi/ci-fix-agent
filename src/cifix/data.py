"""Labelled CI-log snippets and their true failure category.

Synthetic but drawn from real tool output shapes (pytest, mypy, ruff, npm, jest,
git, GitHub Actions). Includes one genuinely out-of-taxonomy log (a segfault →
gold "unknown", the classifier should abstain) and one deliberately hard case
(rspec-style "1 failure" wording) the keyword rules are expected to miss.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LogCase:
    name: str
    log: str
    gold: str


CASES: tuple[LogCase, ...] = (
    LogCase(
        "py-import",
        'Traceback (most recent call last):\n  File "app.py", line 2, in <module>\n'
        "    import requests\nModuleNotFoundError: No module named 'requests'",
        "missing_dependency",
    ),
    LogCase(
        "npm-404",
        "npm ERR! code E404\nnpm ERR! 404 Not Found - GET https://registry.npmjs.org/leftpadx - Not found",
        "missing_dependency",
    ),
    LogCase(
        "syntax",
        "  File \"calc.py\", line 10\n    def add(a, b)\n               ^\nSyntaxError: expected ':'",
        "syntax_error",
    ),
    LogCase(
        "mypy-argtype",
        'src/app.py:42: error: Argument 1 to "save" has incompatible type "int"; expected "str"  [arg-type]\n'
        "Found 1 error in 1 file (checked 3 source files)",
        "type_error",
    ),
    LogCase(
        "mypy-return",
        'src/x.py:9: error: Incompatible return value type (got "None", expected "int")  [return-value]',
        "type_error",
    ),
    LogCase(
        "ruff-f401",
        "src/app.py:1:1: F401 [*] `os` imported but unused\nFound 1 error.",
        "lint_error",
    ),
    LogCase(
        "pytest-assert",
        "=================== FAILURES ===================\n_______ test_add _______\n"
        "    assert add(2, 2) == 5\nE   AssertionError: assert 4 == 5\n1 failed, 3 passed in 0.12s",
        "test_failure",
    ),
    LogCase(
        "jest-expect",
        "FAIL src/app.test.js\n  add returns sum\n    Error: expect(received).toBe(expected)\n"
        "    Expected: 5\n    Received: 4\nTests: 1 failed, 2 passed",
        "test_failure",
    ),
    LogCase(
        "oom-137",
        "Running tests...\nThe job was Killed.\nProcess completed with exit code 137.",
        "oom",
    ),
    LogCase(
        "net-dns",
        "fatal: unable to access 'https://github.com/org/repo': Could not resolve host: github.com",
        "network",
    ),
    LogCase(
        "timeout",
        "Test suite running...\nError: The operation was canceled.\n"
        "The job running on runner has exceeded the maximum execution time of 360 minutes.",
        "timeout",
    ),
    LogCase(
        "segfault-unknown",
        "Build step finished.\nSegmentation fault (core dumped)\nmake: *** [all] Error 139",
        "unknown",  # genuinely out of taxonomy — abstaining is correct
    ),
    LogCase(
        "rspec-hard",
        "Ran 10 examples, 1 failure\n\n  1) Calculator adds\n     expected true to equal false",
        "test_failure",  # rspec wording the keyword rules do not recognise (documented miss)
    ),
)
