"""Command line: classify a log file or a built-in case, or run the eval."""

from __future__ import annotations

import sys
from pathlib import Path

import typer

from cifix.classify import classify
from cifix.data import CASES
from cifix.evaluate import run_eval
from cifix.gate import check_gate

app = typer.Typer(add_completion=False, help="Classify a failing CI log and suggest a fix.")


@app.callback()
def main() -> None:
    """Keyless CI-log failure classifier."""


@app.command()
def diagnose(path: str = "", case: str = "pytest-assert") -> None:
    """Classify a log file (--path) or a built-in case (--case <name>)."""
    log = Path(path).read_text(encoding="utf-8") if path else next(c.log for c in CASES if c.name == case)
    d = classify(log)
    typer.echo(f"category:   {d.category}")
    typer.echo(f"suggestion: {d.suggestion}")
    if d.evidence:
        typer.echo(f"evidence:   {d.evidence}")


@app.command()
def eval(check: bool = False) -> None:
    """Score classification accuracy over the labelled logs."""
    report = run_eval()
    gate = check_gate(report)
    typer.echo(gate.reason)
    if check:
        typer.echo(f"GATE: {'PASS' if gate.passed else 'FAIL'}")
        if not gate.passed:
            sys.exit(1)


if __name__ == "__main__":
    app()
