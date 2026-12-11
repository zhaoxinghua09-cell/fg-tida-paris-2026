# UC30 ↔ PCCP-Bench crosswalk (2026-12-11)

Two different objects, kept apart on purpose.

| Object | What it is | What it is not |
|---|---|---|
| **PCCP-Bench** (`LGD-Eval/pccp-bench`, v0.1.3, DOI `10.5281/zenodo.24551199`) | 42 adjudication questions (32 public / 10 hidden) asking `go / hold / reject` for one model change under a PCCP; reproducible archive, GitHub CI verifies bytes, root and reference score | not a regulatory decision, not FDA endorsement, not enterprise software |
| **UC30** (`uc30`, 0.7.0) | a record profile: 24 stages, 93 fixtures, 21 checks, a 24-record chain; the new `pccp` stage requires `modification_description`, `impact_assessment`, `verification_plan` | not a PCCP adjudicator, not a benchmark |

## How they compose

- PCCP-Bench answers **“which decision should be taken”** for a described modification.
- UC30 answers **“is the record behind that decision complete and checkable”** — it can carry the description, impact assessment and verification plan that a PCCP decision cites.
- A future bridge could record a PCCP-Bench `go/hold/reject` output as an evaluation receipt referencing a UC30 `pccp` record. **Not implemented**; do not claim it.

## Honest boundaries

- UC30's `pccp` stage is a **record shape**, not a PCCP engine; it does not recompute the decision.
- PCCP-Bench has **no second human annotator / no human κ** (its v1.2 κ is “our side vs engine”, n=37, four-class 0.3695; binary 37/37 by construction).
- PCCP-Bench has **no real clinical data**; AEGIS (20,336 patients) and RSNA (170 devices, ICC 0.93) are stronger there.
- Neither is enterprise-grade: no multi-tenancy, RBAC, SSO, Part 11/eIDAS signatures, eQMS/PLM integration, SLA, or validation pack.

## Correct claim

- PCCP-Bench: strongest in the narrow “reproducible, byte-verifiable PCCP adjudication benchmark” slot; not best overall.
- UC30: strongest in “lifecycle record-level checkability + per-stage negative controls”; it now **has a pccp stage**, but it is not a PCCP implementation.
Byte-verifiable means the archive bytes match their manifest; it **does not prove** the adjudication is correct, and it **does not establish** clinical validity or regulatory acceptance.
