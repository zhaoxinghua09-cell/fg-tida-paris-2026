# UC30 full-lifecycle coverage — twelve stages (2026-11-29)

> Scope: one synthetic fixture per lifecycle stage. Each record declares its stage, the evidence names that stage requires, and the predecessor record. `check_uc30.py` now checks three lifecycle fields on top of the twelve record-integrity fields: `stage_declared`, `stage_evidence`, `stage_trace`.
> This makes the **record unit** lifecycle-addressable. It does not make a device or a QMS compliant, and it is not a regulatory finding.

## Stage table

| # | Stage | Anchor (documentary) | Fixture | Verdict | What it proves | Not covered by this fixture |
|---|---|---|---|---|---|---|
| 1 | concept | ISO 13485 7.2; MDR Annex II 1.1 | `fx_lc_concept` | PASS | need, intended use and class are declared before design | market/clinical need validation |
| 2 | design | ISO 13485 7.3; 21 CFR 820.30 | `fx_lc_design` | PASS | input, output and design review are all present | full DHF; V&V is stage 4 |
| 3 | risk | ISO 14971:2019 4–7 | `fx_lc_risk` | PASS | risk plan, analysis and control are present | residual-risk acceptability judgement |
| 4 | vv | IEC 62304 5–7; IEC 62366-1 5 | `fx_lc_vv` | PASS | unit, integration and usability evidence are present | tool qualification; coverage metrics |
| 5 | clinical | MDR Annex XIV; MDCG 2020-1 | `fx_lc_clinical` | PASS | clinical evaluation, PMCF plan and report are present | sufficiency of clinical evidence |
| 6 | supplier | ISO 13485 7.4; 21 CFR 820.50 | `fx_lc_supplier` | PASS | audit, incoming QC and approval are present | supplier scorecards; ASL breadth |
| 7 | production | ISO 13485 7.5; 820.70/820.75 | `fx_lc_production` | PASS | process validation, batch record and release are present | environmental monitoring data |
| 8 | registration | MDR Annex II/III; 21 CFR 807; UDI | `fx_lc_registration` | PASS | technical file, UDI assignment and submission are present | actual submission acceptance |
| 9 | postmarket | MDR Art. 83–86; 21 CFR 803/806 | `fx_lc_postmarket` | PASS | PMS, vigilance and trend records are present | signal detection quality |
| 10 | capa | 21 CFR 820.100; ISO 13485 8.5.2/8.5.3 | `fx_lc_capa` | PASS | root cause, corrective action and effectiveness check are present | CAPA system effectiveness |
| 11 | fsca | MDR Art. 87–88; 21 CFR 806 | `fx_lc_fsca` | **FAIL** `STAGE_EVIDENCE_MISSING` | a field safety corrective action whose customer notification is absent is caught | recall execution |
| 12 | retirement | ISO 13485 4.2.5; MDR Annex II 6 | `fx_lc_retirement` | **NOT EVALUABLE** `STAGE_TRACE_MISSING` | a retirement record that does not point to the predecessor is not decided | data destruction verification |

## What changed in the instrument

- `lifecycle` is an **optional** object in `schema/evidence_record.schema.json`; records without it remain valid (the original 23 fixtures are unchanged).
- Three fields appended to `SEQ`: `stage_declared`, `stage_evidence`, `stage_trace`. Total 15 fields.
- Four new reason codes: `STAGE_EVIDENCE_MISSING`, `STAGE_TRACE_MISSING`, `STAKEHOLDER_EVIDENCE_MISSING`, `PREDECESSOR_DIGEST_MISSING`.
- `build_lifecycle_fixtures.py` regenerates the twelve fixtures deterministically.

## Run

```bash
python uc30/build_lifecycle_fixtures.py
python uc30/check_uc30.py --self-test     # 52/52
python uc30/check_uc30.py --metric        # 52 artefacts, reason-code histogram
python uc30/check_uc30.py --fields        # 45 × 16 grid
python uc30/check_uc30.py --report        # 988 field slots
```

## Regulatory anchors (2026-11-29, documentary only)

| Stage | Additional anchor | Not claimed |
|---|---|---|
| concept | AI Act Art. 6 (classification); MDR Annex VIII | classification decision |
| design | AI Act Art. 9 (risk management), Art. 15 (accuracy/robustness) | conformity |
| risk | AI Act Art. 9; ISO 14971:2019 | acceptability |
| vv | AI Act Art. 15; ISO/IEC 42001:2023 §8 (operation) | independent V&V |
| clinical | MDR Annex XIV; AI Act Art. 72 (post-market monitoring) | clinical sufficiency |
| supplier | ISO 13485:2016 §7.4; 21 CFR 820.50 | supplier qualification |
| production | ISO 13485 §7.5; 21 CFR 820.70/820.75 | process validation |
| registration | MDR Annex II/III; AI Act Annex IV; UDI (MDR Art. 27) | submission acceptance |
| postmarket | AI Act Art. 72; MDR Art. 83–86; EN 18286 (AI in medical devices) | signal quality |
| capa | 21 CFR 820.100; ISO 13485 §8.5.2/8.5.3 | CAPA effectiveness |
| fsca | MDR Art. 87–88; 21 CFR 806 | recall execution |
| retirement | ISO/IEC 42001 §10 (improvement); MDR Annex II 6 | disposal verification |

Also noted: GB/Z 185-2026 (agent interconnection) as a record-profile reference, not a conformity claim. These are documentary anchors only; no legal advice and no regulatory finding.

## Honest boundary

- All twelve are **synthetic**; no real device, no production data.
- The stage declaration is **self-declared** by the record; the checker verifies presence and trace, not the truth of the declaration.
- The six class cases plus these twelve stage cases cover the lifecycle **at one decision point per stage**, not every activity inside a stage.
- Independent third-party re-run (G5) now has **2 receipts** (2026-11-29); named expert review (G1/G11) remains **0**; see `COMPLETION.md` §4.
