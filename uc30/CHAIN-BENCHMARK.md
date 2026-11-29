# UC30 chain benchmark — every link against the best reference (2026-11-29)

> For each link in the medical-device chain: what the best current practice says, what UC30 adds on top, and the one measurable claim. "Best" means the named standard/regulation, not a vendor.

| Link | Best reference | What the best already does | What UC30 adds | Measurable claim |
|---|---|---|---|---|
| Concept / classification | MDR Annex VIII; IMDRF | class rules | stage declaration + evidence presence | `fx_lc_concept` |
| Design control | ISO 13485 §7.3; 21 CFR 820.30; IEC 62304 | design inputs/outputs, reviews, DHF | design record is field-checkable, not prose | `fx_lc_design` |
| Risk management | ISO 14971:2019 §4–7 | risk plan/analysis/control | risk evidence is a named slot, absent = not pass | `fx_lc_risk` |
| V&V | IEC 62304 §5–7; IEC 62366-1 §5 | verification, validation, usability | unit/integration/usability as separate evidence | `fx_lc_vv` |
| Clinical | MDR Annex XIV; ISO 14155; ICH E6 | clinical evaluation, PMCF | clinical evidence is a stage slot | `fx_lc_clinical` |
| Supplier | ISO 13485 §7.4; 820.50 | supplier audit, incoming QC | supplier evidence is named; producer must be enrolled | `fx_lc_supplier` |
| Contract manufacturer | ISO 13485 §4.1.5; 820.50 | delegation, release authority | separate release-authority record | `fx_eco_contract_manufacturer` |
| Production / batch release | ISO 13485 §7.5; 820.70/75 | process validation, batch record | batch release + order + authority as checks | `fx_lc_production`, `fx_md_batch_release` |
| Logistics / cold chain | EU GDP; UDI (MDR Art. 27) | temperature, serialisation, handover | logistics is a named stakeholder with evidence | `fx_eco_logistics` |
| Metrology / calibration | ISO/IEC 17025; ISO 10012 | calibration, traceability, uncertainty | calibration is evidence, not assurance | `fx_eco_metrology` |
| Hospital / clinical site | MDR Art. 5(5); 820.30 | acceptance, clinical use, incident | hospital acceptance + use are separate evidence | `fx_eco_hospital` |
| CRO / sponsor | ISO 14155; ICH E6(R2) | site agreement, monitoring | naming the CRO without evidence fails | `fx_eco_cro` |
| Notified body / regulator | MDR Annex IX; 21 CFR 807 | conformity assessment, certificate scope | certificate scope as a stage record | `fx_eco_regulator` |
| Patient / principal | GDPR; MDR Art. 62; Helsinki | consent, withdrawal | consent/withdrawal/delegation as evidence | `fx_eco_patient` |
| Reverse logistics / FSCA | MDR Art. 87–88; 21 CFR 806 | recall, field action | return/reconciliation; missing hospital evidence fails | `fx_eco_reverse_logistics` |
| Retirement | ISO 13485 §4.2.5; ISO/IEC 42001 §10 | retention, disposal | retirement with predecessor digest | `fx_lc_retirement` |

## What "surpass" means, safely

- **Mechanical**: every link has a named fixture, the evidence is a slot rather than a paragraph, a missing slot is `NOT EVALUABLE`/`FAIL`, and the predecessor carries a digest.
- **Not claimed**: that any of these methods is better than ISO 13485 / ISO 14971 / IEC 62304. The contribution is the **record-level checkability**, not a new device standard.
- **Peer comparison**: #44/#77 have more requirement rows; #42 has more code spread; none has a per-link record set with negative controls. That is the only sense in which UC30 is ahead.

## The one thing no peer has

Every link above is **one fixture**, **one stage**, **one stakeholder set**, and **one predecessor digest** — so a reader can ask "show me the link, the evidence, and the trace" and get a machine answer. That is the whole-chain claim; it is narrower than "best in the world", and it is checkable.
