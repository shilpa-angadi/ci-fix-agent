# Changelog

2026-12-12 | initial build | keyless CI-log classifier: ordered regex rules for missing_dependency, syntax_error, type_error, lint_error, test_failure, timeout, oom, network, with unknown as honest abstention and root-cause-before-symptom priority. 13 labelled logs: accuracy 0.923 (12/13); 1 documented miss (rspec wording), segfault correctly unknown. Gate floor 0.85. CI: lint / test (3.12+3.13) / eval / attribution / secrets.
