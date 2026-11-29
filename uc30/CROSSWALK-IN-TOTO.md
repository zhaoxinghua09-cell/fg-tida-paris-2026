# UC30 → in-toto eval-result v0.1 — draft crosswalk (2026-11-29)

> Status: **draft, not agreed, not adopted.** Sources: in-toto `#565` (predicate proposal), `#575` (predicate PR), `#618` (counts/denominator profile). UC30 is the record; this file says how that record can be *carried* in an in-toto statement, not that in-toto has accepted it.

## 1. Why a crosswalk, not a replacement

- **in-toto eval-result** answers: what was evaluated, what the counts were, what the result was, under which policy, by which evaluator.
- **UC30** answers: which lifecycle stage, which evidence is required, whether it is present, whether the predecessor is traceable.
- The second is a **record profile**; the first is a **predicate**. A UC30 record can be embedded in an `eval-result` predicate; it cannot replace the predicate's counting semantics.

## 2. Field mapping

| UC30 field | in-toto eval-result v0.1 | Notes |
|---|---|---|
| `batch.leaves[].artifact_sha256` | `subject[].digest.sha256` | one subject per leaf; `subject[].name` = `item_id` |
| `evidence[].item_id` | `predicate.checks[].id` (or `results[].id`) | keep the same ids for traceability |
| `evidence[].kind` | `predicate.checks[].kind` | `draft-deliverable` / `verification-note` / `release-block-decision` stay as-is |
| `evidence[].produced_by` | `predicate.evaluator` | the agent that produced the result |
| `evidence[].produced_at` | `predicate.evaluatedAt` | RFC 3339 |
| `evidence[].authority_ref` + `grant.grant_id` | `predicate.policy.id` | the grant is the policy reference |
| `grant.scope` | `predicate.policy.scope` | array of scopes |
| `claims[].claim` / `source` | `predicate.claims[]` (if carried) | **not** part of v0.1's required set; mark as extension |
| `state_version` (`psv-NNN`) | `predicate.comparedState` | extension; v0.1 has no stage field |
| `lifecycle.stage` | `predicate.lifecycleStage` | **extension**; not in v0.1 |
| `lifecycle.predecessor` | `predicate.predecessor` | **extension**; required for UC30 stage trace |
| verdict PASS/FAIL/NE | `predicate.result` | map NE to `cannotDetermine`, not `failed` |
| counts (35 / evaluated / excluded) | `predicate.counts` | v0.1 separates `total \| evaluated \| excluded \| scored \| cannotDetermine`; UC30's 525 slots are not these counts |

## 3. What does not map

- UC30's **18 checks** are not the predicate's counts; do not collapse them into `total`.
- The predicate's `exclusionPolicy` has no UC30 equivalent; a UC30 record with a missing stage evidence is **not** an exclusion, it is `STAGE_EVIDENCE_MISSING`.
- `subject` in in-toto is one statement per subject; UC30's batch can carry many leaves. The carrier must emit one statement per leaf or one subject list — that choice is **not made here**.

## 4. What would make this real

1. A mapping test: take one UC30 fixture, emit an eval-result statement, validate it against the predicate schema at `#618`'s head.
2. Acknowledgment from the in-toto maintainers that `lifecycleStage` / `predecessor` are accepted as optional extensions (or dropped).
3. Then, and only then, cite it as "carried in eval-result" — never as "adopted".

Until 1–2 happen, this file is a **proposal for discussion**, not evidence.


## 5. Runnable mapping (draft)

```bash
python uc30/crosswalk_eval_result.py --self-test          # 35/35 statements
python uc30/crosswalk_eval_result.py --case uc30/fixtures/fx_lc_design.json --out /tmp/s.json
```

The emitter follows the field mapping above and marks `lifecycleStage` / `predecessor` as extensions. `--self-test` checks required statement fields and verdict mapping over all 35 fixtures; it does **not** validate against the in-toto predicate schema (none is shipped here).
