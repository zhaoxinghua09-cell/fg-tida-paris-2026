# UC30 methodology inventory (2026-11-30)

> Results are in `ADVANTAGES.md`; this file lists the **methods** that produced them, where each is embodied, and its boundary. A method is listed only if a reader can run or inspect it.

| # | Method | Where it lives | Evidence it works | Boundary |
|---|---|---|---|---|
| M1 | **LGD three laws** — registered / evidenced / gated | schema fields + `check_uc30.py` | 56/101 fixtures; `PRODUCER_NOT_ENROLLED`, `CLAIM_UNMAPPED`, `AUTHORITY_NOT_CURRENT` | a record profile, not a legal theory of the device |
| M2 | **Capability ≠ Authority** | `grant_current`, `grantee_enrolled`, `authority_ref`, `scope_covers_act` | `fx_md_expired_grant`, `fx_md_ifu_revision_scope`, `fx_unauthorized_same_shape` | checks authority at the record, not real delegation law |
| M3 | **Fail-closed / evidence-gated release** | three verdicts; one `ne` blocks | `fx_md_class3_pacemaker_vigilance` | no composite score by design |
| M4 | **Lifecycle stage governance** | 24 stages + `requirements/provided` | `fx_lc_*` | stages are a model, not a regulatory pathway |
| M5 | **Ecosystem stakeholder mapping** | `stakeholders` + `stakeholder_evidence` | `fx_eco_*` (12 roles) | synthetic parties; no PII |
| M6 | **Record chain + passport** | `predecessor_digest`, `passport_root`, `verify_chain.py` | 24/24 chain; tamper rejected | links records, not real-world custody |
| M7 | **Claims → source mapping** | `claims_map.py`, `CLAIMS-MAP.md` | 236/277 mapped (41 listed unmapped) | maps sentences to files, not truth |
| M8 | **Pre-release review P1–P17** | `docs/PRE-RELEASE-REVIEW.md` | B1–B7; 404-block link ledger | process, not a certification |
| M9 | **Red team / zero-context review** | fresh subagents; `reports/pre-release-*` | caught the broken chain and the 23-vs-50 overwrite | same-vendor review is not external AI |
| M10 | **Evidence grading** | E0–E4; L1–L6 | no claim upgraded without receipt | grades evidence, not the device |
| M11 | **Benchmark matrix with lead/lag** | `BENCHMARKS.md` | per-cell comparison, no aggregate | "lead" only where the cell says |
| M12 | **Link ledger** | `check_links.py` / `links.json` | 54 URLs: 52 ok, 2 warn (403), 0 fail | 403/network is a warning, not proof |
| M13 | **Negative-control-first instrument design** | tamper, missing evidence, expired grant | a passing checker must also be able to fail | checks the instrument, not the world |
| M14 | **External receipt protocol (G5)** | `RERUN-INVITATION.md`, `runs/self/` | 2 unrelated receipts, one with a finding | one receipt is not adoption |
| M15 | **Regulatory anchor mapping** | `LIFECYCLE.md`, `COMPETITORS.md` | MDR/FDA/ISO/AI Act/EN 18286 anchored | documentary anchors, no conformity claim |
| M16 | **Reproducibility discipline** | stdlib only, pinned commits, 3 Python versions | 101/101 on 3.10/3.12/3.13 | Windows-only for the full pack |

## What this changes

- The repository now has a **method layer** next to the result layer; `ADVANTAGES.md` says what holds, this file says how it was produced.
- The weakest methodological point is explicit: **M9 is same-vendor**, and **M14 has only two receipts** (Linux-heavy).
- None of these methods is a standard; they are the way the record set was built and checked.

## Where to challenge us

- M1: does a record field actually change behaviour, or only document it?
- M3: does fail-closed create false blocks in real workflows?
- M10: is E0–E4 operationalised, or only named?
- M11: is the comparison fair to objects we did not run?
