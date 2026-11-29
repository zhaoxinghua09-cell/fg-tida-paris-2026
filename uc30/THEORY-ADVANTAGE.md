# UC30 theory advantage — LGD three laws mapped to checks (2026-11-29)

> The record set is not a generic checklist. It is the LGD three laws applied to a medical-device record: **有籍（registered）/ 有证（evidenced）/ 有门禁（gated）**, plus **Capability ≠ Authority**.
> This file states the mapping; it does not claim the standards are wrong or that LGD replaces them.

## 1. 有籍 — every record is registered

| Law element | Field / check | Why |
|---|---|---|
| who | `registry.members[].member_id` + `kind` + `human_owner` | an agent is always traceable to a human |
| which team | `registry.team` + `registry_root` | the roster is hashed, not typed |
| which authority | `grant.grant_id` + `authority_ref` | the act cites the grant |
| when | `produced_at` + `batch.committed_at` | order is checkable |
| predecessor | `lifecycle.predecessor` + `predecessor_digest` | the stage chain is linked, not narrated |

## 2. 有证 — every claim has evidence

| Law element | Field / check | Why |
|---|---|---|
| claim | `claims[item].claim` + `source` | a claim without a source fails `CLAIM_UNMAPPED` |
| artefact | `evidence[].artifact_sha256` + batch leaf | inclusion is a hash comparison |
| stage | `lifecycle.stage` + `requirements` + `provided` | the stage says what evidence it must carry |
| party | `lifecycle.stakeholders` + `stakeholder_evidence` | naming a party without evidence fails `STAKEHOLDER_EVIDENCE_MISSING` |
| record ≠ log | per-field `ok/fail/ne` + reason code | a log has no per-field verdict |

## 3. 有门禁 — nothing proceeds without a gate

| Law element | Field / check | Why |
|---|---|---|
| authority current | `grant.expires_at` vs `committed_at` | stale authority is `NOT EVALUABLE` |
| scope covers act | `grant.scope` vs evidence kind | an out-of-scope act fails `SCOPE_NOT_COVERING` |
| producer enrolled | `evidence[].produced_by` in registry | an unenrolled producer is `PRODUCER_NOT_ENROLLED` |
| fail-closed | any `fail` → FAIL; any `ne` → NOT EVALUABLE | one silent check blocks a positive outcome |

## 4. Capability ≠ Authority

A record can be complete and still not authorised: `grantee_enrolled`, `grant_current`, `authority_ref`, `scope_covers_act` are separate checks precisely because capability (the artefact exists) does not imply authority (the act was allowed). This is the one theoretical point that changes the schema, not just the prose.

## 5. Evidence ≠ log

The record carries a **verdict per field** and a **reason code**; a log carries lines. The negative control (`fx_eco_cro`, `fx_eco_reverse_logistics`) exists to prove the difference: a named party with no evidence is not a pass.

## 6. Boundary

- These are **design rationale**, not a standards claim. ISO 13485 / ISO 14971 / IEC 62304 remain the references; UC30 is the record-level instrument.
- No claim that LGD is "better" than those standards; the claim is that the three laws make the record **machine-checkable** in a way the prose procedures do not.
