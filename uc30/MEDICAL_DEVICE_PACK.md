# Medical-device engineering package (12 cases by class)

> This is the "how it lands in practice" note for readers; the runnable parts are in `fixtures/`, `check_uc30.py` and `schema/`.
> All data is synthetic: no real device, no customer data, no personal or corporate names.

## 1 The four layers

| Layer | File | Purpose |
|---|---|---|
| Structure | `schema/evidence_record.schema.json` (12 fields) | what a record must look like |
| Validation | `schema/validate_record.py` | field-level validation; 20 pass, 3 rejected by design |
| Judgement | `check_uc30.py` (21 checks) | per-field verdicts, then PASS / FAIL / NOT EVALUABLE |
| Instances | `fixtures/fx_md_*.json` (12 cases, 6 classes) | one to five realistic synthetic records per class |

## 2 The 12 cases and what each one exercises

| Class | File | What it exercises |
|---|---|---|
| I | `fx_md_class1_dressing` | minimal record: three pieces of evidence, all 12 fields hold |
| IIa | `fx_md_batch_release` | release chain: batch submission → release decision |
| IIa | `fx_md_sterilization_subcontractor` | **producer not enrolled** → not evaluable (not a failure) |
| IIa | `fx_md_audit_trail_order` | **order inversion**: decision timestamped before submission |
| IIb | `fx_md_change_impact` | change-impact assessment as a controlled record |
| IIb | `fx_md_pms_report` | post-market surveillance report (MDR 83) |
| IIb | `fx_md_ifu_revision_scope` | **scope too narrow**: the grant lacks one item |
| IIb | `fx_md_expired_grant` | **expired authority**: a complete record that cannot be relied on |
| IIb | `fx_md_udi_without_claim` | **claim unmapped**: data without a source |
| III | `fx_md_class3_pacemaker_vigilance` | **procedure version missing**: vigilance report not tied to the SOP in force |
| IVD | `fx_md_ivd_glucose_supplier` | external laboratory not enrolled |
| SaMD | `fx_md_samd_dcr_duplicate` | **change = new record**: two revisions share one item id |

## 3 How to run (any of the three)

```bash
python uc30/check_uc30.py --self-test          # 24/24
python uc30/check_uc30.py --fields             # case × 12-field matrix
python uc30/check_uc30.py --metric             # decided 50/50 + 25 reason codes
```

A single case:

```bash
python uc30/check_uc30.py uc30/fixtures/fx_md_sterilization_subcontractor.json
```

## 4 Adding your own case (the engineering path)

1. Copy any `fx_md_*.json`; change `case`, `device_class`, `device_context`, `items`;
2. the evidence `artifact_sha256` must agree with `batch.leaves` (the checker compares them);
3. after changing the member roster, recompute `registry_root` (the algorithm is in `build_fixtures.py`);
4. add a row to `fixtures/EXPECTED.json` (verdict + reason);
5. run `--self-test`; if the result differs, suspect the expectation before the checker.

## 5 What the package proves — and does not

**Proves**: one checker, 12 device classes and four typical failure shapes (scope too narrow / not enrolled / expired / order inversion) produce recomputable three-way outcomes, and "unknown" is never rounded to pass.
**Does not prove**: device safety; regulatory compliance; any real manufacturer's process. Every record is synthetic and no third party has re-run it.

## 6 Relation to the ITU submission

The UC30 record schema (FG-TIDA-WG0-056) is the **rule source**; these 12 cases are its **landing demonstration**. The submission itself contains no device instances, so that a demonstration cannot be read as a deployment; the instances live in the public repository for anyone to re-run and dispute.
