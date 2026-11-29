# Medical-device test cases (organised by device class, 12 cases)

> Classification: EU MDR risk classes (I / IIa / IIb / III), plus IVD and SaMD. US side: Class I/II/III and the applicable 21 CFR 820 provisions.
> All data synthetic: no real device, no customer data, no personal or corporate names. Total **50 cases** (11 generic + 12 device by class + 12 lifecycle stages; the lifecycle set is in `LIFECYCLE.md`).

## Class I — low risk

| Fixture | Scenario | Verdict | What it shows |
|---|---|---|---|
| `fx_md_class1_dressing` | non-sterile wound dressing; the three-part batch-release record is complete | **PASS** | low-risk devices go through the same record; the three-way outcome is not only for errors |

## Class IIa — low-to-medium risk

| Fixture | Scenario | Verdict | What it shows |
|---|---|---|---|
| `fx_md_batch_release` | sterile syringe L-2026-014 batch release | **PASS** | sterilisation/release chain closes inside the record |
| `fx_md_sterilization_subcontractor` | sterilisation record produced by a subcontractor not on the roster | **NOT EVALUABLE** / `PRODUCER_NOT_ENROLLED` | producer not enrolled ⇒ unknown, not non-conforming |
| `fx_md_audit_trail_order` | release decision timestamped after the batch submission | **FAIL** / `ORDER` | order inversion is a hard error, not "add a sentence" |

## Class IIb — medium-to-high risk

| Fixture | Scenario | Verdict | What it shows |
|---|---|---|---|
| `fx_md_change_impact` | infusion pump IP-400, software v4.2 → v4.3 change-impact assessment | **PASS** | a change-impact assessment can itself be a controlled record |
| `fx_md_pms_report` | infusion pump IP-400, 2026-H1 post-market surveillance (MDR Art. 83) | **PASS** | a PMS report also lands on the record |
| `fx_md_ifu_revision_scope` | IFU v4.3, verification performed by an agent beyond its grant | **FAIL** / `SCOPE_NOT_COVERING` | scope overrun is the most common real-world boundary breach |
| `fx_md_expired_grant` | an audit question answered after the grant expired | **NOT EVALUABLE** / `AUTHORITY_NOT_CURRENT` | record complete but authority stale ⇒ unknown |
| `fx_md_udi_without_claim` | a UDI-DI entry with no written claim or source | **FAIL** / `CLAIM_UNMAPPED` | data without a claim is no basis at all |

## Class III — high risk

| Fixture | Scenario | Verdict | What it shows |
|---|---|---|---|
| `fx_md_class3_pacemaker_vigilance` | implantable pacemaker serious-incident report, without the vigilance SOP version in force | **FAIL** / `STATE_VERSION_MISSING` | in high-risk settings, "which procedure version was in force" is mandatory |

## IVD — in-vitro diagnostics

| Fixture | Scenario | Verdict | What it shows |
|---|---|---|---|
| `fx_md_ivd_glucose_supplier` | supplier performance review for a glucose-strip batch issued by an external laboratory (not enrolled) | **NOT EVALUABLE** / `PRODUCER_NOT_ENROLLED` | supplier and external laboratory are the same "producer not enrolled" problem |

## SaMD — software as a medical device

| Fixture | Scenario | Verdict | What it shows |
|---|---|---|---|
| `fx_md_samd_dcr_duplicate` | design-change record for a diagnostic AI; two revisions share one item id | **FAIL** / `DUPLICATE_ITEM` | a change is a **new record**, not an edit in place (820.30(i)) |

## Class coverage

| Class | Cases | PASS | FAIL | NOT EVALUABLE |
|---|---|---|---|---|
| I | 1 | 1 | 0 | 0 |
| IIa | 3 | 1 | 1 | 1 |
| IIb | 5 | 2 | 2 | 1 |
| III | 1 | 0 | 1 | 0 |
| IVD | 1 | 0 | 0 | 1 |
| SaMD | 1 | 0 | 1 | 0 |
| **Total** | **12** | **4** | **5** | **3** |

## How to run

```bash
python uc30/check_uc30.py --self-test     # 50/50
python uc30/check_uc30.py --fields        # case × 12-field matrix
python uc30/check_uc30.py --metric        # decision rate and reason-code histogram
```

## Basis (public sources, used as scenario reference only — not a regulatory finding)

- CAPA root-cause distinction (system design vs user training): FDA warning letter, Beta Bionics (2026-01-28)
- Reprocessing/rework not recorded: FDA warning letter, Peter Schiff Enterprises (2026-08-26)
- CAPA root-cause misjudgement (design transfer): FDA warning letter, Olympus (2026-10-07)
- Change control: 21 CFR 820.30(i); CAPA: 820.100; supplier control: 820.50
- Vigilance timelines: MDR Art. 87 (2 / 10 / 15 days)

## Boundaries

- Does not verify signatures, does not connect to any network, does not read production data.
- It judges "can this record support reliance", not "is the device safe".
- All 12 cases are synthetic; **two independent parties have run the minimal check** (G5 = 2 receipts, 2026-11-29), but no adoption.
