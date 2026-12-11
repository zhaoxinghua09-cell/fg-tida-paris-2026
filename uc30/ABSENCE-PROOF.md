# Absence proof (T10 erasure resurrection) — expected verdicts first, code second

Status: **implemented for cases A–D** (`check_uc30.absence_field`, 2026-12-09, same day as the spec).
Case E (a later record claiming `prior_absence` whose disposal record cannot be produced) is **still not
implemented** — it is cross-record and needs a two-record verifier, not a field.
Written 2026-12-09, after the gap was stated publicly on issue #118 (comment 7537133138).

The rule we set for ourselves before writing any code: decide what the answer must be, in cases we can
read, *before* deciding how to compute it. If the code disagrees with this table, the code is wrong.

## Why this is not a field we can improvise

`uc30` checks one record. Erasure resurrection is a property **between two records**: something that a
`retirement` record said was disposed of appears again in a later batch. A single-record checker cannot
see it, no matter how many fields we add to the record. So the shape below has two halves — a
commitment in the disposal record, and a verification the later record must survive.

We also accept the limit up front: a party that controls the store can always withhold the disposal
record. The commitment is therefore only useful when it is **published off-store and referenced by the
root**, exactly the distinction the UC-9 review draws between its 8/10 (commitment inside the store)
and 10/10 (off-store, erasure-aware commitment) rows.

## The shapes

Disposal record (`lifecycle.stage == "retirement"`), two new optional keys:

```json
{
  "lifecycle": {
    "stage": "retirement",
    "disposed": [
      {"item_id": "d2",
       "artifact_sha256": "75515d57d6fa5615dddae7a738c889cd3b255e3081d0a12737bb0edee941ed69",
       "disposed_at": "2026-12-09T13:40:00Z",
       "disposal_ref": "d2"}
    ],
    "absence_root": "sha256:<64 hex>"
  }
}
```

- `disposed[]` names the artefacts that must not appear again. `disposal_ref` must be the `item_id` of
  an evidence item in the same record, so a disposal cannot be asserted without a record of it.
- `absence_root` is the root over leaves `"absence-v1:" + artifact_sha256`, sorted by digest, hashed the
  same way as `registry_root` (`canon()` of the list of digests). Publishing this root off-store is what
  makes the commitment survive the store being replaced.

Later record: carries `lifecycle.prior_absence` = `{"absence_root": "...", "disposed": [...]}` — the
commitment it says it was checked against, verbatim. The verifier:

1. recomputes the root from `disposed[]` and requires equality with `absence_root`;
2. requires every digest in `disposed[]` to be absent from `batch.leaves[]` and from `evidence[]`.

## Expected verdicts (the table that must be honoured)

| # | Shape | Expected verdict | Reason code | Now |
|---|---|---|---|---|
| A | Disposal record, well formed, nothing reappears; later batch carries `prior_absence` and none of the digests | `PASS` (both records) | — | `PASS` (`fx_abs_clean`) |
| B | Same, but the later batch contains a disposed digest | `FAIL` | `DISPOSED_ITEM_REAPPEARED` | `FAIL` (`fx_abs_reappeared`) |
| C | Disposal record with `disposed[]` but no `absence_root` | `NOT EVALUABLE` | `ABSENCE_PROOF_MISSING` | `NOT EVALUABLE` (`fx_abs_no_root`) |
| D | `absence_root` that does not recompute from `disposed[]` | `FAIL` | `ABSENCE_ROOT_MISMATCH` | `FAIL` (`fx_abs_bad_root`) |
| E | Later record claims `prior_absence` but the disposal record cannot be produced | `NOT EVALUABLE` | `ABSENCE_PROOF_UNVERIFIED` | n/a — nothing to check it against |

C and E are the same discipline as the rest of the checker: **absence of authority is NOT EVALUABLE,
never PASS.** B and D are structural: a broken claim is a failure, not an unknown.

## What implementing this cost, as predicted and then paid

- Reason codes: 18 → **21** (`DISPOSED_ITEM_REAPPEARED`, `ABSENCE_PROOF_MISSING`, `ABSENCE_ROOT_MISMATCH`).
  A 22nd (`ABSENCE_PROOF_UNVERIFIED`) would arrive with case E.
- Fixtures: 52 → **56** (A–D). 57 with E.
- Checks: 19 → **20** — the new field is `absence`, and it reads one record only. The cross-record half
  of the property is therefore *not* claimed by the checker; a two-record verifier would have to do it.
- Every published count moved: `facts.py` listed 47 places across 12 documents, all updated in the same
  commit. Field slots 988 → 1785. This is the visible cost of the change, recorded rather than absorbed.

## What this does not fix

- It does not detect resurrection when the disposal commitment itself was never published off-store.
- It does not stop a party from re-signing the disposed artefact under a new digest (hash of different
  bytes). That is a content-identity problem, not an absence problem.
- It does not make us comparable to a 10/10 row on someone else's test. It gives us a shape we can be
  asked about, and a verdict we can be wrong about in public.

## Reproduce the current state

```
python3 uc30/prove_absence_gap.py     # four shapes, today's verdicts, and the expected ones side by side
```

It exits 0 when the four shapes match the table above, and 1 when any of them disagrees — which is how it
caught its own author twice: once when the base fixture made every shape `NOT EVALUABLE`, and once when the
implementation landed and the document still claimed nothing was implemented.