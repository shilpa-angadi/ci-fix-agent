"""Score classification accuracy over the labelled logs."""

from __future__ import annotations

from dataclasses import dataclass

from cifix.classify import classify
from cifix.data import CASES


@dataclass(frozen=True)
class Outcome:
    name: str
    gold: str
    predicted: str

    @property
    def correct(self) -> bool:
        return self.gold == self.predicted


@dataclass(frozen=True)
class EvalReport:
    outcomes: tuple[Outcome, ...]

    @property
    def n(self) -> int:
        return len(self.outcomes)

    @property
    def n_correct(self) -> int:
        return sum(o.correct for o in self.outcomes)

    @property
    def accuracy(self) -> float:
        return self.n_correct / self.n if self.n else 0.0

    @property
    def wrong(self) -> tuple[Outcome, ...]:
        return tuple(o for o in self.outcomes if not o.correct)


def run_eval() -> EvalReport:
    outcomes = tuple(Outcome(c.name, c.gold, classify(c.log).category) for c in CASES)
    return EvalReport(outcomes=outcomes)
