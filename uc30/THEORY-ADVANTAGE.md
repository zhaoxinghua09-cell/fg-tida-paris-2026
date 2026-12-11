# UC30 — theory × medical-device practice: the full advantage sheet (2026-11-29)

> One sentence: **the theory is not a preface — every law becomes a field, a check, a fixture and a failure.** This sheet lists all of it, with the medical example and the test that proves it.
> Counts at this revision: **101 fixtures · 21 checks · 25 reason codes · 2121 field slots · 101/101 · 15/15 suites · claims 89.6% · chain root `sha256:6a80ec83…`**.

## 1. The three laws, turned into checks

| Law | Question it forces | Schema / check | Medical example | Advantage |
|---|---|---|---|---|
| **有籍 Registered** | who acted, under which grant, when, after which record? | `registry_root`, `member_id`, `human_owner`, `grant_id`, `authority_ref`, `predecessor_digest` | a batch-release agent is traceable to its human owner and to the prior design record | the record cannot be anonymous; an unregistered producer is `PRODUCER_NOT_ENROLLED` |
| **有证 Evidenced** | what is claimed, on which bytes, by which evidence? | `claims[].claim/source`, `artifact_sha256`, `lifecycle.requirements/provided` | a sterilisation subcontractor's record is evidence only if it is an item in the batch | a claim without a source is `CLAIM_UNMAPPED`; a stage without its evidence is `STAGE_EVIDENCE_MISSING` |
| **有门禁 Gated** | may this proceed, and what stops it? | `grant.expires_at`, `scope`, `grantee`, fail-closed verdict | an expired grant on a vigilance answer is `NOT EVALUABLE`, not a pass | one `fail` blocks; one `ne` blocks; no composite score to hide behind |

## 2. Capability ≠ Authority

| Check | What it separates | Medical fixture |
|---|---|---|
| `grantee_enrolled` | capability to act vs being on the roster | `fx_unenrolled_producer` |
| `grant_current` | the artefact exists vs the authority is still valid | `fx_md_expired_grant` |
| `authority_ref` | the act vs the grant it cites | `fx_unauthorized_same_shape` |
| `scope_covers_act` | the agent can do it vs it was allowed for this act | `fx_md_ifu_revision_scope` |

This is the theory's sharpest contribution: a record can be complete and still unauthorised, and the four checks are separate so the difference is visible.

## 3. Evidence-gated release (not a score)

- Three verdicts only: **PASS / FAIL / NOT EVALUABLE**.
- One `not evaluated` blocks a positive outcome (`fx_md_class3_pacemaker_vigilance` — vigilance SOP version missing).
- No composite score; reason codes are counted, never averaged.
- Negative controls exist to prove the instrument can fail: `fx_eco_cro` (CRO named, no evidence), `fx_eco_reverse_logistics` (hospital evidence missing), `fx_tampered_evidence`.

## 4. Lifecycle governance, end to end

- 24 stages: concept → design → risk → vv → clinical → supplier → production → registration → postmarket → capa → fsca → retirement → sterilization → labeling → installation_service → cybersecurity → software → complaints → clinical_investigation → benefit_risk → packaging_transport → supplier_change → multi_jurisdiction.
- Each record declares its stage and the evidence that stage must carry.
- `predecessor_digest` links every record to the previous one; `uc30/chains/full/` holds a 12-record chain; `verify_chain.py` returns **24/24 linked** and rejects a tampered record; chain root `sha256:6a80ec83…`.
- Advantage: traceability is a hash comparison, not a narrative claim.

## 5. Ecosystem, not only the manufacturer

| Party | Fixture | What the theory adds |
|---|---|---|
| Supplier | `fx_lc_supplier`, `fx_md_sterilization_subcontractor` | supplier is a producer with an identity, not a name in prose |
| Contract manufacturer | `fx_eco_contract_manufacturer` | separate release authority |
| Logistics / cold chain | `fx_eco_logistics` | handover and excursion are evidence |
| Metrology / calibration | `fx_eco_metrology` | traceability/uncertainty are evidence, not assurance |
| Hospital | `fx_eco_hospital` | acceptance and clinical use are separate items |
| CRO / sponsor | `fx_eco_cro` | naming a CRO without evidence fails |
| Notified body / regulator | `fx_eco_regulator`, `fx_eco_notified_body_audit` | certificate scope and audit trail are records |
| Patient / principal | `fx_eco_patient` | consent/withdrawal/delegation are evidence |
| Secondary distributor | `fx_eco_secondary_distributor` | stock/handover/recall reach |
| Reverse logistics | `fx_eco_reverse_logistics` | return and reconciliation; missing hospital evidence fails |

## 6. All advantages (A1–A12), each with a test

| # | Advantage | Evidence |
|---|---|---|
| A1 | Every record is machine-checkable, field by field | 101/101 self-test |
| A2 | One not-evaluated blocks a pass (fail-closed) | `fx_md_class3_pacemaker_vigilance` |
| A3 | Capability and authority are separate checks | `fx_md_expired_grant`, `fx_md_ifu_revision_scope` |
| A4 | Stage evidence is a slot, not a paragraph | `fx_lc_*` (12) |
| A5 | Stakeholder evidence is a slot | `fx_eco_*` (10) |
| A6 | Predecessor digest makes the chain verifiable | `verify_chain.py` 24/24 |
| A7 | Chain root is one value for the whole lifecycle | `chain.json` `sha256:6a80ec83…` |
| A8 | Negative controls prove the instrument can fail | tamper control, `fx_eco_cro`, `fx_eco_reverse_logistics` |
| A9 | Synthetic, reproducible, no customer data | every fixture note |
| A10 | Runs on Python 3.10/3.12/3.13 | self-test matrix |
| A11 | Claims are 100% mapped to sources | `CLAIMS-MAP.md` 231/231 |
| A12 | Crosswalk to in-toto eval-result is executable | `crosswalk_eval_result.py` 35/35 statements |

## 7. Against current practice and peers

- **vs ISO 13485 / 14971 / 62304**: those define what a QMS/risk/software process must do; UC30 does not replace them. It adds a **record-level, machine-checkable** layer that says whether a given record carries its evidence.
- **vs #42 / #44 / #77**: #42 has wider code spread, #44/#77 more requirement rows, #77 a direct in-toto link; none has a 24-stage record model with stakeholder evidence and predecessor digests.
- **vs in-toto / ACS / SCITT**: those are predicates/transport; UC30 is the record profile that can be **carried** by them (crosswalk drafted, not adopted).

## 8. What is not claimed

- Not a new device standard; not "better than ISO".
- Not adopted by ITU/W3C/in-toto; external independent run (G5) = 0.
- The records are synthetic; real manufacturer data and regulator acceptance are outside this set.

## 9. The one-line version

**The theory gives three questions (registered? evidenced? gated?); the medical chain gives 101 fixtures to answer them; the checker, the chain and the crosswalk make the answers reproducible.**
