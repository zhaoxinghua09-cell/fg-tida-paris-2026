# UC30 stage extension — specification for 28 stages (2026-12-12)

> Status: **spec only, not implemented.** Adding stages changes the chain root, fixture count, CI counts and release; this page fixes the requirements before any code is touched.

## Why these four

The current 24 stages cover the main lifecycle and 12 cross-cutting areas. Four gaps remain that a QMS auditor would name:

| New stage | Gap | Why it is not covered today |
|---|---|---|
| `design_transfer` | design → production transfer | implied in `production`, no transfer acceptance evidence |
| `udi` | unique device identification | `labeling` has no UDI-DI/UDI-PI check |
| `pmcf` | post-market clinical follow-up | `postmarket` covers surveillance, not PMCF plan/data/report |
| `usability` | human factors / usability engineering | `vv` has `usability_validation`, but no use specification or hazard-related scenarios |

## Requirement sets (3 each, canonical)

| Stage | Requirement 1 | Requirement 2 | Requirement 3 | Standards |
|---|---|---|---|---|
| `design_transfer` | `transfer_plan` | `transfer_acceptance` | `production_equivalence` | ISO 13485 §7.3.8; 21 CFR 820.30(h) |
| `udi` | `udi_di_assignment` | `udi_pi_rules` | `udi_label_verification` | 21 CFR 830; MDR Art. 27; ISO/IEC 15459 |
| `pmcf` | `pmcf_plan` | `pmcf_data` | `pmcf_report` | MDR Annex XIV Part B; MEDDEV 2.12/2 |
| `usability` | `use_specification` | `hazard_related_use_scenarios` | `summative_evaluation` | IEC 62366-1:2015; IEC 62366-2 |

## Positive fixture

Each new `fx_lc_<stage>.json`:

- `lifecycle.stage` = new stage
- `lifecycle.requirements` = the three canonical names
- `lifecycle.provided` = `{req1: d1, req2: d2, req3: d3}`
- `evidence` = three items `d1/d2/d3` with matching `artifact_sha256`
- `batch.leaves` = same three hashes
- `predecessor` = `uc30://record/fx_lc_pccp` (append after PCCP; the chain is a sequence, not a phase diagram)
- expected verdict **PASS**

## Negative fixture

`fx_lc_<stage>_missing.json`:

- same as positive, but one required key removed from `provided` and its evidence item removed
- expected verdict **FAIL**, reason `STAGE_EVIDENCE_MISSING`
- this is the control that proves the stage check can fail

## Checklist (acceptance criteria)

- [ ] `STAGES` has 28 entries; each new stage has exactly 3 canonical requirements.
- [ ] `check_uc30.py --self-test` = **101/101**.
- [ ] `verify_chain.py` = **28/28**, new root pinned in `chain.json`.
- [ ] `EXPECTED.json` has 101 rows; no old rows changed.
- [ ] CI counts updated: fixtures 101, chain 28; checks stay **21**, reason codes **25**.
- [ ] `ASK_RUN`, `facts.py`, `demos/plan.json`, README and MCP self-test updated from one source.
- [ ] New stage claims are synthetic; no clinical data claim.

## What this does **not** fix

- Depth: still 3 evidence items per stage, not a deep QMS process model.
- Real data: still synthetic.
- Human κ, external full run, enterprise: unchanged.

**Adding 4 stages makes coverage more honest; it does not make UC30 “全维度最好”.**
This specification **does not prove** that 28 stages make UC30 complete; it defines the four additions and their negative controls, nothing more.
