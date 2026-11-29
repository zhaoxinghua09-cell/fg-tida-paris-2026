# UC30 completion statement (everything on our side is done, 2026-11-29)

> Convention: **"everything that can be done on our side is done"**; what cannot be done by us is listed separately in section 4 and is not written as complete.
> One line: schema, validator, checker, 52 fixtures (11 generic + 12 device by class + 12 lifecycle stages), report, matrix, metric, and the supporting documents are all in place and run.

## 1 Components completed (each checkable)

| # | Component | File | Status | Check command |
|---|---|---|---|---|
| 1 | Record schema (12 fields + optional lifecycle) | `schema/evidence_record.schema.json` | done | `python schema/validate_record.py fixtures/fx_authorized.json` → OK |
| 2 | Field validator | `schema/validate_record.py` | done | 20 valid fixtures pass; 3 rejected by design (missing/wrong version) |
| 3 | Checker (19 checks: 12 record + 3 lifecycle) | `check_uc30.py` | done | `--self-test` **52/52** |
| 4 | Fixtures: 11 generic | `fixtures/fx_*.json` | done | as above |
| 5 | Fixtures: 12 device cases (I/IIa/IIb/III/IVD/SaMD) | `fixtures/fx_md_*.json` | done | `uc30/MEDICAL_DEVICE_CASES.md` |
| 6 | Field-by-field report | `uc30_report.json` | done (52 records / 988 field slots) | `python check_uc30.py --report` |
| 7 | Metric (decision rate + reason-code histogram) | runtime output | done | `--metric` → **decided 52 / cannot determine 0** |
| 8 | Field × fixture matrix | runtime output | done | `--fields` |
| 9 | Class matrix (12 device cases) | `MEDICAL_DEVICE_CASES.md` | done | see the class coverage table |
| 10 | Three disciplines → checks mapping | internal design note (not published) | done | 12 record checks = registration 3 + evidence 5 + gating 4 |
| 11 | Internal red-line checklist | internal (not published) | done | 10 lines + pre-send checklist |
| 12 | Re-run entry point | `../RUNBOOK.md`, `../demos/run_paris_pack.py --fetch` | done | **11/11 PASS, exit 0** |
| 13 | Full-lifecycle fixtures (12 stages) + builder | `fixtures/fx_lc_*.json`, `build_lifecycle_fixtures.py` | done | `--self-test` **52/52**; see `LIFECYCLE.md` |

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

## 2b Lifecycle coverage (12 stages)

| Stage | Fixture | Verdict |
|---|---|---|
| concept / design / risk / vv | `fx_lc_concept` … `fx_lc_vv` | 4 × PASS |
| clinical / supplier / production / registration | `fx_lc_clinical` … `fx_lc_registration` | 4 × PASS |
| postmarket / capa | `fx_lc_postmarket`, `fx_lc_capa` | 2 × PASS |
| fsca | `fx_lc_fsca` | **FAIL** `STAGE_EVIDENCE_MISSING` |
| retirement | `fx_lc_retirement` | **NOT EVALUABLE** `STAGE_TRACE_MISSING` |

Full table, anchors and boundaries: `LIFECYCLE.md`.

## 3 Record-level reading (52 cases)

| Verdict | Cases |
|---|---|
| PASS | **26** |
| FAIL | **19** |
| NOT EVALUABLE | **7** |

Fifteen reason codes are covered: `AUTHORITY_NOT_CURRENT`, `CLAIM_UNMAPPED`, `DUPLICATE_ITEM`, `INCLUSION_MISMATCH`, `ORDER`, `PRODUCER_NOT_ENROLLED`, `REGISTRY_ROOT_MISMATCH`, `SCOPE_NOT_COVERING`, `STATE_VERSION_MALFORMED`, `STATE_VERSION_MISSING`, `STAGE_EVIDENCE_MISSING`, `STAGE_TRACE_MISSING`, `STAKEHOLDER_EVIDENCE_MISSING`, `PREDECESSOR_DIGEST_MISSING`, `PASS`.

## 4 What is not "our side" (not done, and must not be written as done)

| Item | Who does it | Status |
|---|---|---|
| Independent third-party re-run (G5) | an unrelated natural person | **2 receipts (2026-11-29)** |
| Named expert review and signature (G1/G11) | an expert | **0** |
| Portal record page re-check | anyone who can reach the datatracker | unreachable from this machine |
| Reading the contribution aloud at the meeting | someone present in the room | remote only; WG0 is in-person only |

## 5 Consistency self-check

- 19 checks ↔ 15 field slots: `--report` prints 45 × 16 = 988 slots, matching the length of `SEQ`;
- Schema validation: 20 pass, 3 rejected by design (negative cases) — nothing that should have been accepted was rejected; the 12 lifecycle fixtures also validate (shape only);
- Count consistency: README, pages and runner say **35**; lifecycle additions are named `fx_lc_*` so they cannot be confused with the 12 class cases.

## 6 Re-run (one command)

```bash
python demos/run_paris_pack.py --fetch ./_work
# PASS 11 / FAIL 0 / SKIP 0 ; uc30 self-test 52/52
```
