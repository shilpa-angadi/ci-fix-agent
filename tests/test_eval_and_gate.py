"""Eval accuracy is stable and the gate enforces a floor."""

from __future__ import annotations

from cifix.evaluate import EvalReport, Outcome, run_eval
from cifix.gate import check_gate


def test_accuracy_as_measured() -> None:
    r = run_eval()
    assert r.n == 13
    assert r.n_correct == 12
    assert abs(r.accuracy - 0.923) < 0.01
    assert [o.name for o in r.wrong] == ["rspec-hard"]


def test_gate_passes_on_measured() -> None:
    assert check_gate(run_eval()).passed


def test_gate_fails_below_floor() -> None:
    weak = EvalReport(tuple(Outcome(f"c{i}", "test_failure", "unknown") for i in range(10)))
    assert not check_gate(weak).passed
