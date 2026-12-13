# ci-fix-agent

[![CI](https://github.com/shilpa-angadi/ci-fix-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/shilpa-angadi/ci-fix-agent/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A **keyless** classifier that reads a failing CI log, names the **failure category**, and suggests a
fix. No model, no API — ordered regex rules over the log text — measured by **classification accuracy**
on labelled logs, with the misses written down.

## Demo

<img src="assets/demo.svg" alt="ci-fix-agent demo" width="720">

```console
$ uv run cifix diagnose --case pytest-assert
category:   test_failure
suggestion: A test assertion failed. Inspect the failing test and fix the code or the expectation.
evidence:   assert add(2, 2) == 5
```

A CI log classified to a root cause, with the evidence line that decided it.


## Categories

`missing_dependency` · `syntax_error` · `type_error` · `lint_error` · `test_failure` · `timeout` ·
`oom` · `network` · `unknown`

Rules are tried in priority order so a **root cause beats a generic symptom** — a pytest collection
error that prints both `ModuleNotFoundError` and `FAILED` is classified as a missing dependency, not a
test failure. When nothing matches, it returns **`unknown`** and says so, rather than guessing.

Each diagnosis carries a one-line **suggestion** and the **log line** that triggered the match.

## Results

Labelled logs drawn from real tool output (pytest, mypy, ruff, npm, jest, git, GitHub Actions),
measured with `uv run cifix eval`:

| metric | value |
|--------|-------|
| logs | 13 |
| **accuracy** | **0.923** (12/13) |

The single miss is honest and documented: an **rspec-style** log that says *"1 failure"* / *"expected
true to equal false"* — wording the keyword rules don't recognise, so it abstains to `unknown` instead
of claiming `test_failure`. A genuine out-of-taxonomy log (a **segfault**, `Error 139`) is correctly
classified `unknown` — abstaining there is the right answer, not a miss.

## Run it

```bash
uv sync
uv run cifix diagnose --case pytest-assert   # classify a built-in labelled log
uv run cifix diagnose --path build.log       # classify your own CI log
uv run cifix eval --check                     # the CI gate (accuracy floor)
```

## Scope and honesty

- **Keyword rules, not understanding.** It recognises the signatures of common tools; novel wording (the
  rspec case) is missed. A model would generalise, at the cost of keys and non-determinism — out of
  scope here.
- **Abstention is a feature.** `unknown` is returned rather than a confident wrong guess; the gate floor
  (accuracy ≥ 0.85) sits below the measured 0.923 to guard against regression without pretending the
  keyword approach is complete.
- **Synthetic logs**, shaped after real output. The accuracy reflects these logs, not every real CI run.
