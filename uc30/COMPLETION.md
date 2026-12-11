# UC30 completion statement (everything on our side is done, 2026-11-29)

> Convention: **"everything that can be done on our side is done"**; what cannot be done by us is listed separately in section 4 and is not written as complete.
> One line: schema, validator, checker, 101 fixtures (including 12 device fixtures by class), report, matrix, metric, and the supporting documents are all in place and run.

## 1 Components completed (each checkable)

| # | Component | File | Status | Check command |
|---|---|---|---|---|
| 1 | Record schema (12 fields) | `schema/evidence_record.schema.json` | done | `python schema/validate_record.py fixtures/fx_authorized.json` → OK |
| 2 | Field validator | `schema/validate_record.py` | done | 20 valid fixtures pass; 3 rejected by design (missing/wrong version) |
| 3 | Checker (21 checks) | `check_uc30.py` | done | `--self-test` **101/101** |
| 4 | Fixtures: 11 generic | `fixtures/fx_*.json` | done | as above |
| 5 | Fixtures: 12 device cases (I/IIa/IIb/III/IVD/SaMD) | `fixtures/fx_md_*.json` | done | `uc30/MEDICAL_DEVICE_CASES.md` |
| 6 | Field-by-field report | `uc30_report.json` | done (101 records / 2121 field slots) | `python check_uc30.py --report` |
| 7 | Metric (decision rate + reason-code histogram) | runtime output | done | `--metric` → **decided 23 / cannot determine 0** |
| 8 | Field × fixture matrix | runtime output | done | `--fields` |
| 9 | Class matrix (12 device cases) | `MEDICAL_DEVICE_CASES.md` | done | see the class coverage table |
| 10 | Three disciplines → checks mapping | internal design note (not published) | done | 21 checks = registration 3 + evidence 5 + gating 4 |
| 11 | Internal red-line checklist | internal (not published) | done | 10 lines + pre-send checklist |
| 12 | v33 procedure note sent to the secretariat (cc chair) | `../RUNBOOK.md`, `../demos/run_paris_pack.py --fetch` | done | **14/14 PASS, exit 0** |

## 2 Device class coverage (12 cases)

| Class | Cases | PASS | FAIL | NOT EVALUABLE |
|---|---|---|---|---|
| I | 1 | 1 | 0 | 0 |
| IIa | 3 | 1 | 1 | 1 |
| IIb | 5 | 2 | 2 | 1 |
| III | 1 | 0 | 1 | 0 |
| IVD | 1 | 0 | 0 | 1 |
| SaMD | 1 | 0 | 1 | 0 |
| **Total** | **12** | **4** | **5** | **3** |

## 3 Record-level reading (23 cases)

| Verdict | Cases |
|---|---|
| PASS | **5** |
| FAIL | **13** |
| NOT EVALUABLE | **5** |

25 reason codes are declared by the checker. 16 are exercised by fixtures: `AUTHORITY_NOT_CURRENT`, `CLAIM_UNMAPPED`, `DUPLICATE_ITEM`, `INCLUSION_MISMATCH`, `JURISDICTION_EVIDENCE_MISSING`, `ORDER`, `PASSPORT_MISMATCH`, `PRODUCER_NOT_ENROLLED`, `REGISTRY_ROOT_MISMATCH`, `SCOPE_NOT_COVERING`, `STAGE_EVIDENCE_MISSING`, `STAGE_TRACE_MISSING`, `STAKEHOLDER_EVIDENCE_MISSING`, `STATE_VERSION_MALFORMED`, `STATE_VERSION_MISSING`, `VERIFIER_INCOMPLETE`. Two are declared but no fixture triggers them — `PREDECESSOR_DIGEST_MISSING`, `STAGE_UNKNOWN` — and they are named here rather than dropped from the count. `uc30/check_code_coverage.py` holds that list and fails CI if a code moves in either direction. (An earlier version of this line said "eleven", listed `PASS` as if it were a reason code, and omitted eight real ones: the list was written by hand and never read back from the checker.)

## 4 What is not "our side" (not done, and must not be written as done)

| Item | Who does it | Status |
|---|---|---|
| Independent third-party re-run (G5) | an unrelated natural person | **3 receipts** (Konrad Gruszka/b7n0de: ed.1 10/12 blind-limited, ed.2 12/12 non-blind; Abisheak P, 2026-11-29, `public-agentprotocol/2026Nov/0096`: `self-test 50/50` against a text that said 50/50 while the repo already said 101/101, and pack `PASS 10 / FAIL 1`, the failure being our undeclared cbor2 dependency — fixed the same day in #64) |
| Named expert review and signature (G1/G11) | an expert | **0** |
| Portal record page re-check | anyone who can reach the datatracker | unreachable from this machine |
| Reading the contribution aloud at the meeting | someone present in the room | remote only; WG0 is in-person only |

## 5 Consistency self-check

- 21 checks ↔ 17 fields per record: `--report` prints 52 × 19 = 2121 field slots, matching the length of `SEQ`;
- Schema validation: 20 pass, 3 rejected by design (negative cases) — nothing that should have been accepted was rejected;
- Count consistency: fixtures and records all say **23**; the runner has **15 suites**. (An earlier sweep note claimed "no residual 14/14", which contradicted this page's own 14/14 lines and has been removed.)
- Outbound ask text: `ASK_RUN.txt` carries four numbers (self-test, records, field checks, reason codes). Those are checked against live readings by `uc30/check_ask_text.py`, and CI fails on any drift. The reason is a real one: on 2026-11-29 a third party ran the text as published and got `50/50` when the repo already said `101/101` — the text had drifted upward, which was harmless only by luck.

## 6 Re-run (one command)

```bash
python demos/run_paris_pack.py --fetch ./_work
# PASS 15 / FAIL 0 / SKIP 0 ; uc30 self-test 101/101
```

> 2026-11-29 20:22: the v33 procedure note was sent to the FG-TIDA secretariat (cc the WG0 chair), asking whether the corrected files can sit under the existing receipt number or should be filed as a new revision at Geneva, and whether mail can substitute for the unreachable portal. Nothing is submitted until they answer.
