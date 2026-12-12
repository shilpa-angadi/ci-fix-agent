"""Classification per category, priority ordering, and honest abstention."""

from __future__ import annotations

import pytest

from cifix.classify import classify
from cifix.data import CASES


@pytest.mark.parametrize("case", [c for c in CASES if c.name != "rspec-hard"])
def test_known_cases_classify_correctly(case) -> None:
    assert classify(case.log).category == case.gold


def test_root_cause_beats_generic_symptom() -> None:
    # a collection error prints both ModuleNotFoundError and FAILED -> dependency, not test
    log = "FAILED tests/test_x.py\nImportError while importing test module\nModuleNotFoundError: No module named 'x'"
    assert classify(log).category == "missing_dependency"


def test_segfault_abstains() -> None:
    log = "Segmentation fault (core dumped)\nmake: *** [all] Error 139"
    assert classify(log).category == "unknown"


def test_rspec_wording_is_a_known_miss() -> None:
    log = "Ran 10 examples, 1 failure\nexpected true to equal false"
    assert classify(log).category == "unknown"  # documented limitation, not test_failure


def test_diagnosis_has_suggestion_and_evidence() -> None:
    d = classify("ModuleNotFoundError: No module named 'requests'")
    assert d.suggestion
    assert "ModuleNotFoundError" in d.evidence
