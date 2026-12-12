# Results — CI-log classification

**Classifier:** `cifix.classify.classify` (ordered regex rules, keyless). **Data:** 13 labelled logs
(`cifix.data.CASES`) shaped after pytest/mypy/ruff/npm/jest/git/Actions output. Deterministic.

| metric | value |
|--------|-------|
| logs | 13 |
| accuracy | 0.923 (12/13) |

## The one miss, and the correct abstention

- **miss:** `rspec-hard` — "Ran 10 examples, 1 failure / expected true to equal false". The rules key on
  pytest/jest wording, not rspec, so it returns `unknown` instead of `test_failure`. Documented limit.
- **correct abstention:** `segfault-unknown` — a segfault (`Error 139`) is genuinely out of taxonomy;
  returning `unknown` is the right answer and counts as correct.

Priority ordering is tested: a collection error printing both `ModuleNotFoundError` and `FAILED` is
classified `missing_dependency` (root cause), not `test_failure` (symptom).

## Gate

`cifix eval --check` requires accuracy >= 0.85 (below the measured 0.923, to catch regressions).
Current: PASS.
