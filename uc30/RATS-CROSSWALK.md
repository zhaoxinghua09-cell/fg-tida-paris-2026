# UC30 ↔ RATS AI model admission — field crosswalk (draft, 2026-11-30)

> Reference: `draft-elekula-rats-ai-model-admission-00` (Kayode Oluwole Elekula, 2026-11-29).
> Status: **crosswalk only.** UC30 is not a RATS profile, does not send CBOR/COSE, and does not implement challenge/epoch/status services. This maps what exists and what is missing.

| RATS object (draft) | UC30 field | Status | Note |
|---|---|---|---|
| Source artifact / model package | `batch.leaves[].artifact_sha256` + `evidence[].artifact_sha256` | partial | we hash artefacts; no deterministic package manifest |
| Admitted representation digest | `batch.leaves[]` + `batch_root` | partial | per-item digest, not a manifest/path tree |
| Transformation chain | `lifecycle.predecessor_digest` | partial | links records, not model transformations |
| Runtime / measured components | none | **gap** | UC30 has no runtime measurement |
| Evidence (EAT/CWT) | `evidence[]` + `claims` | shape only | JSON fields, not signed EAT |
| Admission Authorization Statement (AAS) | `grant` (`grant_id`, `scope`, `expires_at`, `granted_by`) | shape only | grant is a record field, not a signed CBOR token |
| Attestation Result (Verifier) | `check_uc30.py` verdict + `uc30_report.json` | shape only | local checker output, not a signed Verifier result |
| Verifier identity/policy | `lifecycle.verifier` (`implementation`, `version`, `runtime`, `crypto_backend`) | **added 2026-11-29** | optional; no policy identifier yet |
| Status / epoch / revocation | `grant.expires_at`; no epoch | **gap** | no monotonic epoch, no status service, no revocation object |
| Challenge / nonce / replay | none | **gap in the record**; caller-side constraint added 2026-12-09 | no protocol exchange. `uc30/freshness.py` rejects a whole replayed old snapshot when the caller supplies `not_before` / `min_state_version` — that is a constraint on the caller, not a field, and it is **not** counted in the 19 |
| Relying-party admission decision | `result` (PASS/FAIL/NE) | partial | record-level verdict, not an RP admission |
| Negative tests | 65 fixtures incl. tamper/expiry | partial | JSON fixtures, not RATS test vectors |

## What this means

- **Carry, not conform**: UC30 can be *carried* as a record inside a RATS deployment, but it is not a RATS profile and must not be described as one.
- **Two useful contributions to RATS**:
  1. `lifecycle.verifier` — a concrete shape for verifier identity at the record level.
  2. `fx_verifier_declared` / `fx_verifier_incomplete` — a positive/negative pair for "verifier identity missing".
- **Three gaps RATS exposes in UC30**: no runtime measurement, no epoch/status object, no signed COSE/EAT envelope.

## Boundary

- Not an implementation of the draft; no CBOR, COSE, EAT, AAS, status statement, or RP protocol.
- No claim that the draft should adopt this mapping.
- Review comments sent to the author on 2026-11-30; this file is the technical backup for that note.
## Why the three gaps are out of scope, not forgotten

- **Runtime measurement**: requires a RATS Attester and a measured environment (TEE/TPM). UC30 is a record profile; it can carry a runtime reference, not produce a measurement.
- **Epoch / status / revocation service**: requires a live status service with monotonic sequences. UC30 is a snapshot record with `grant.expires_at`; a future crosswalk could map our grant to an AAS and use the RATS status object, but that is a protocol deployment, not a record field.
- **COSE / EAT envelope**: that is transport/signing. The in-toto and SCITT crosswalks carry the record; UC30 does not need to re-implement CBOR.

Naming them as gaps means a reader can see the boundary; it does not mean the next commit should add them.

## Replay and erasure, stated plainly (2026-12-09)

Working draft 2's UC-9 review (list message `0022`, 2026-12-08) scores T9 (snapshot rollback) and T10 (erasure resurrection) as **accepted** at 8/10 when commitments stay inside the store, and **rejected** at 10/10 once an off-store, erasure-aware commitment is added.

Against our 19 fields: **none of them corresponds to T9 or T10.** `order` compares two timestamps inside one record; `state_version` checks only the `psv-NNN` shape; `predecessor_digest` links lifecycle stages, not time; `inclusion` only requires an item to match the committed batch, which a 2020 record does just as well. Reproduce with `probe_rollback.py` in the project notes, or with:

```
python uc30/check_uc30.py uc30/fixtures/fx_authorized.json          # PASS
# rewind produced_at / committed_at / expires_at / state_version to 2020 → still PASS
python uc30/freshness.py <that record> --not-before 2026-01-01T00:00:00Z   # STALE / STALE_SNAPSHOT
```

So: rollback is now **detectable by the caller, not by the record**. Erasure resurrection is not addressed at all — there is no tombstone or absence proof anywhere in this repository (`tombstone`: 0 hits, `resurrect`: 0 hits). That is a gap we are behind on, not a difference in wording.
