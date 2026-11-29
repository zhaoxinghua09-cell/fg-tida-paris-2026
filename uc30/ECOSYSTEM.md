# UC30 ecosystem map — stakeholders and where the record set touches them (2026-11-29)

> Question: does UC30 cover the whole medical-device chain — not only the manufacturer's lifecycle, but every party whose record a relying party must read?
> Answer: **not before 2026-11-29.** The lifecycle set covered stages, not parties. Ten stakeholder fixtures now cover the named parties; no party gap remains in the set.

## Stakeholder matrix

| Party | Role in the chain | Evidence the record must carry | Fixture(s) | Status |
|---|---|---|---|---|
| Manufacturer | design, production, registration | design/risk/V&V, batch release, technical file | `fx_lc_design`, `fx_lc_risk`, `fx_lc_vv`, `fx_lc_production`, `fx_lc_registration` | covered |
| Supplier | components, sterilisation, external lab | supplier audit, incoming QC, approval, sterilisation record | `fx_lc_supplier`, `fx_md_sterilization_subcontractor`, `fx_md_ivd_glucose_supplier` | covered |
| **Contract manufacturer** | own release authority for a batch | release authority, batch record, delegation | **`fx_eco_contract_manufacturer`** | **added** |
| **Logistics / distributor** | cold chain, serialisation, chain of custody | temperature excursion, serial/UDI, handover | **`fx_eco_logistics`** | **added** |
| **Metrology / calibration lab** | measurement traceability | calibration certificate, uncertainty budget, traceability chain | **`fx_eco_metrology`** | **added** |
| **Hospital / clinical site** | acceptance, clinical use, incident | acceptance test, use record, incident report | **`fx_eco_hospital`** | **added** |
| **CRO / sponsor** | clinical investigation, monitoring | site agreement, monitoring report, delegation record | **`fx_eco_cro`** (deliberate FAIL) | **added** |
| **Notified body / regulator** | conformity assessment, certificate scope, vigilance | certificate scope, assessment record, registration | **`fx_eco_regulator`** (NE: no predecessor) + `fx_md_class3_pacemaker_vigilance` | **added / partial** |
| **Patient / principal** | consent, withdrawal, delegation | consent, withdrawal, delegated authority | **`fx_eco_patient`** | **added** |
| **Reverse logistics / field action** | recall execution, return, reconciliation | return record, reconciliation, regulator notice | **`fx_eco_reverse_logistics`** (deliberate FAIL) | **added** |
| **Secondary distributor** | wholesaler → pharmacy | stock record, handover, recall reach | **`fx_eco_secondary_distributor`** | **added** |
| **Notified-body audit trail** | audit beyond certificate scope | audit record, findings, closure | **`fx_eco_notified_body_audit`** | **added** |
| Waste / retirement | disposal, data retention | retention plan, disposal record, final review | `fx_lc_retirement` | covered |

## What each new fixture proves

- `fx_eco_logistics`: a cold-chain/handover record can be the relying party's artefact; the manufacturer and the logistics provider are both named, and both have an evidence item.
- `fx_eco_metrology`: calibration traceability is treated as evidence, not as an operator assurance.
- `fx_eco_hospital`: hospital acceptance and clinical use are separate evidence, not a post-market report.
- `fx_eco_cro`: **negative control** — naming the CRO without an evidence item fails (`STAKEHOLDER_EVIDENCE_MISSING`), which is the whole point of naming parties.
- `fx_eco_regulator`: certificate scope without a predecessor is `NOT EVALUABLE`, not a pass.

## Full-chain artifact

`uc30/CHAIN.md` links all 12 stage records by predecessor digest and names the parties in each; `python uc30/verify_chain.py --self-test` returns 12/12 and rejects a tampered chain.

## Remaining (not a party gap)

1. **External independent run (G5)**: **2 receipts** (2026-11-29, Linux, minimal 52/52; one full-pack 10/1 fixed in v6); not adoption.
2. Real deployment, real manufacturer data and a regulator's acceptance are outside a synthetic set by design.

The named party gaps are closed; the external-run gap is not.
