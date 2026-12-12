"""The eval gate. Floor set below the measured accuracy to catch regressions; a
keyword classifier is not perfect (rspec-style wording is a known miss) and the
gate should not pretend otherwise."""

from __future__ import annotations

from dataclasses import dataclass

from cifix.evaluate import EvalReport

MIN_ACCURACY = 0.85


@dataclass(frozen=True)
class GateResult:
    passed: bool
    reason: str


def check_gate(report: EvalReport, *, min_accuracy: float = MIN_ACCURACY) -> GateResult:
    passed = report.accuracy >= min_accuracy
    wrong = ", ".join(f"{o.name}({o.gold}->{o.predicted})" for o in report.wrong)
    reason = f"accuracy {report.accuracy:.3f} ({report.n_correct}/{report.n})" + (f"; misses: {wrong}" if wrong else "")
    return GateResult(passed=passed, reason=reason)
