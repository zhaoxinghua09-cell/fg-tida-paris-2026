# UC53 run record — 2026-11-29

Twelve records, eleven field checks, ten reason codes. Nine records were designed from the case; three
were built by a red team against our own instrument.

## The eleven

| # | record | what is broken | verdict | reason code |
|---|---|---|---|---|
| 1 | `fx_good_lifecycle` | nothing — four stages, every gate holds | PASS | — |
| 2 | `fx_skipped_verification` | `released` entered with no `verified` before it | FAIL | STAGE_SKIPPED |
| 3 | `fx_release_without_evidence` | release decision carries a monitoring log instead | FAIL | GATE_EVIDENCE_MISSING |
| 4 | `fx_evidence_not_in_batch` | verification digest edited after the batch was committed | FAIL | INCLUSION_MISMATCH |
| 5 | `fx_expired_grant_at_release` | grant expired a day before the release transition | NOT EVALUABLE | AUTHORITY_NOT_CURRENT |
| 6 | `fx_scope_not_covering_monitor` | scope covers verify and release only | FAIL | SCOPE_NOT_COVERING |
| 7 | `fx_state_version_reused` | release reuses version 2 instead of advancing | FAIL | STATE_VERSION_NOT_ADVANCED |
| 8 | `fx_withdrawn_then_monitored` | monitoring follows a withdrawal | FAIL | WITHDRAWAL_NOT_TERMINAL |
| 9 | `fx_stale_authority_check` | release relies on a check 120 hours old; policy allows 24 | FAIL | STALE_AUTHORITY_CHECK |
| 10 | `rt_evidence_from_unenrolled` | evidence producer not in the roster, while every stage entrant is | NOT EVALUABLE | PRODUCER_NOT_ENROLLED |
| 11 | `rt_version_as_boolean` | `true` standing in for `state_version` 1 | FAIL | STATE_VERSION_NOT_ADVANCED |
| 12 | `rt_offset_expiry` | grant expires 18:00+08:00 (10:00Z), release entered 12:00Z | NOT EVALUABLE | AUTHORITY_NOT_CURRENT |

Self-test: **12/12 as expected**. Metric: `artefacts 12 | decided 9 | cannot determine 3`.

## What the red team actually broke

Two probes were built by `redteam_uc53.py` and run against the instrument **before any expectation was
written**. Both came back PASS. That is how the two holes were found, and it is the only reason we know
they existed:

- **R1 — evidence producer unchecked.** The instrument checked who *entered* a stage, not who *produced*
  its evidence. A verification report signed by an unenrolled party passed. Fixed: the roster check now
  covers evidence producers as well, and an evidence id that does not resolve in the record fails too.
- **R3 — string order for times.** A grant expiry written as 18:00+08:00 was compared as text against
  `12:00Z` entries, which sorts the other way. The verdict (not evaluable) was right, but the stage named
  was `monitored` instead of `released` — a reader would have checked the wrong transition. Fixed: every
  time comparison parses to UTC first; the failure now names `released`.
- **R2 — boolean as version.** `state_version: true` satisfied `isinstance(v, int)` because `True == 1`
  in Python, and `[true, 2, 3, 4]` looked like a strictly advancing sequence. Fixed: `type(v) is int`.

Expectations for the two probes were written after that PASS read and before the fix run; the file
records that order. The seven failures that existed before still fail, on the same codes — the fix
tightened two checks and moved no other verdict.

## What was borrowed from a neighbour, and why

In the same register, #71 (Milenkovic) argues that the freshness bound belongs to the payment, not the
credential, and its thread has an implementer describing five named verification outcomes. We did not
have any notion of "how old may the check be", only "is the grant still live". `check_age` and a
24-hour window in the grant were added the same day, with `fx_stale_authority_check` failing at 120
hours. The idea is theirs; the check, the fixture and the failure are ours. Two other neighbours were
read and **not** copied — see `UC53_vs_neighbours.pdf`.

## What is still not evidenced

- No outside reader has run any of this. Eleven synthetic records show the checks decide; they say
  nothing about a hospital.
- The 24-hour window is a number we chose for the fixture, not a requirement taken from a regulation.
- `authority_checked_at` is asserted by the record under test; nothing here proves a check happened.
