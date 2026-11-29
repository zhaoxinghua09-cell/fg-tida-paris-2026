# Run record — UC30 · copy this file and fill it before you run anything

Blank fields are **pending inputs, not assumed facts**. A field you cannot fill is a finding about the
case, not a box to type over. Write `none` only when you have checked that none exists.

Case: FG-TIDA use case 30 — agent-team delivery of regulated medical-device compliance work.
Instrument: `check_uc30.py` — fifteen checks (12 record + 3 lifecycle), three verdicts (PASS / FAIL / NOT EVALUABLE), seventeen reason codes.
Fixtures: `fixtures/*.json` — 52 records: 1 valid control, 22 record negatives, 12 stage records (10 pass + 1 deliberate FAIL + 1 deliberate NOT EVALUABLE). Expected answers are fixed in `fixtures/EXPECTED.json`.

## 1. Who, what, when

| Field | Yours |
|---|---|
| Run ID (date-time-placeholder) | |
| Date and time you started, and the timezone | |
| Your name and how you can be reached | |
| Your relationship to us — `none`, `reviewer`, `contractor`, `colleague`, `other: …` | |
| Machine (OS, python version) | |
| Whether you cloned the repository or copied a zip | |
| Commit hash you ran against | |

## 2. What you ran, exactly

| Field | Yours |
|---|---|
| Command as you typed it (one line, no editing) | |
| Did `--self-test` pass 52/52 before you ran anything else? | |
| Output of `--self-test` (paste, unedited) | |
| Output of `--metric` (paste, unedited) | |

## 3. What the instrument said, per record

Write only what you saw. The right-hand column was fixed before anybody ran it; a mismatch is a finding,
not something to reconcile quietly.

| Record | Verdict you got | Reason code you got | Fixed answer | Match? |
|---|---|---|---|---|
| fx_authorized | | | PASS / — | |
| fx_tampered_evidence | | | FAIL / INCLUSION_MISMATCH | |
| fx_unauthorized_same_shape | | | NOT EVALUABLE / AUTHORITY_NOT_CURRENT | |
| fx_unclaimed_item | | | FAIL / CLAIM_UNMAPPED | |
| fx_unversioned_item | | | FAIL / STATE_VERSION_MISSING | |
| fx_scope_not_covering | | | FAIL / SCOPE_NOT_COVERING | |
| fx_order_violation | | | FAIL / ORDER | |
| fx_duplicate_item | | | FAIL / DUPLICATE_ITEM | |
| fx_registry_drift | | | FAIL / REGISTRY_ROOT_MISMATCH | |
| fx_unenrolled_producer | | | NOT EVALUABLE / PRODUCER_NOT_ENROLLED | |

## 4. Where the case, not the instrument, falls short

| Question | Yours |
|---|---|
| Did any record look like a real medical-device deliverable to you? | |
| Which condition would you have wanted checked that these fifteen do not check? | |
| Did you find a way to get PASS without authority being current? (say how) | |
| Did you find a way to get FAIL on a legitimately unchanged record? (say how) | |
| A record can be "not evaluable" as a whole while every field looks fine to you — did that happen, and where? | |
| Anything in the wording that you had to guess at? | |

## 5. What you are willing to have recorded

- [ ] My verdict lines may be quoted with my name
- [ ] My verdict lines may be quoted anonymously
- [ ] Nothing may be quoted; this record is for you only

## 6. One line you write yourself

> I ran this on my own machine at …

Signature or handle: ______________________
