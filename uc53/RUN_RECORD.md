# UC53 run record — 2026-11-29

Eight fixtures, ten field checks, eight reason codes. Expected answers were written into
`fixtures/EXPECTED.json` by `build_fixtures_uc53.py` before `check_uc53.py` first ran on them; the
file is dated by the fixture build, and the self-test only compares against it.

| # | fixture | what is broken | verdict | reason code |
|---|---|---|---|---|
| 1 | `fx_good_lifecycle` | nothing — four stages, all gates hold | PASS | — |
| 2 | `fx_skipped_verification` | `released` entered with no `verified` before it | FAIL | STAGE_SKIPPED |
| 3 | `fx_release_without_evidence` | release decision carries a monitoring log instead | FAIL | GATE_EVIDENCE_MISSING |
| 4 | `fx_evidence_not_in_batch` | verification digest edited after the batch was committed | FAIL | INCLUSION_MISMATCH |
| 5 | `fx_expired_grant_at_release` | grant expired one day before the release transition | NOT EVALUABLE | AUTHORITY_NOT_CURRENT |
| 6 | `fx_scope_not_covering_monitor` | scope covers verify+release only | FAIL | SCOPE_NOT_COVERING |
| 7 | `fx_state_version_reused` | release reuses version 2 instead of advancing | FAIL | STATE_VERSION_NOT_ADVANCED |
| 8 | `fx_withdrawn_then_monitored` | monitoring follows a withdrawal | FAIL | WITHDRAWAL_NOT_TERMINAL |

Self-test: **8/8 as expected**. Metric: `artefacts 8 | decided 8 | cannot determine 0`.

Two notes on honesty of the run:

- Fixture 5 is the only one that lands on NOT EVALUABLE. That is deliberate: an expired grant is not
  evidence of a bad release, it is evidence that a reader cannot decide — and the metric counts it
  as undecided, not as a pass.
- A first build crashed on fixture 8 (`KeyError: 'withdrawn'` in the scope check, because the stop
  stage had no scope token). The mapping was fixed; the expected answers were not touched. The
  crash is recorded here rather than dropped from the history.

Everything else about this case — posting it to #53, asking a group to take it — is still with
Steven. This run is our own dry run, not an outside reading.
