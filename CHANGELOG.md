# CHANGELOG

All dates are Asia/Shanghai unless marked UTC. Hashes are SHA-256, first 16 hex.

## 0.8.1 — 2026-12-13

- `uc30 check` / `export` / `chain` now accept `--root <dir>`; the default root is the **current working directory**, not the installed package. A pip-installed user can finally check their own record:
  `uc30 check my-record.json --root .`
- `one()` carries the root through to `safepath.load_json`; the package-fixture path still works unchanged, and `self-test` remains **101/101**.
- Boundary is unchanged: a path outside `--root` is still rejected (`OutsideRoot`).

## 0.8.0 — 2026-12-11

- **28 stages**: adds `design_transfer`, `udi`, `pmcf`, `usability`; each has 3 canonical requirements and a positive + `_missing` fixture.
- **101 fixtures / 28-record chain**; checks stay 21, reason codes 25.
- `build_chain.py` now derives the manifest from the records on disk and checks the recomputed root against `chain.json`; it no longer hard-codes 12 stages or regenerates records.
- The new chain root is `sha256:08d6229949b64…` (full value pinned in `uc30/chains/full/chain.json`).

## 0.7.1 — 2026-12-11

- **Stage evidence now validates against the canonical `STAGES[stage]` requirements**, not the record's self-declared `lifecycle.requirements`; a record can no longer pass a stage with a reduced requirement list (red-team P0).
- **Chain verification now reads `chain.json` and requires the recomputed root and record list to match it**, so tampering the tail or replacing the final record is rejected (red-team P0).
- `--metric` no longer counts `NOT EVALUABLE` as decided: `decided` = PASS+FAIL only.
- MCP self-test covers all four tools, derives the stage count from `STAGES`, and the advertised chain is no longer hard-coded as 12.

## 0.2.2 — 2026-11-29

- Added `uc30/COMPLETION.md` and `uc30/completion_card.html`: what is built on our side, and the four things that are not ours to do.
- Added `uc30/annex_registration_evidence_gating.md`: one page naming the three coordination terms already used across the eleven contributions.
- Added `uc30/LGD_MAPPING.md` (internal design rationale) and `uc30/ITU_REDLINES.md` (ten red lines + pre-send checklist).
- Added `uc30/ITU_REDLINES.md` §5: brand residue found in WG0-002 ("LGD terminology registry", "Gate (LGD-III)"); no retro-edit, neutral terms going forward.
- Added `RUNBOOK.md`, `BENCHMARK.md`, `runs/` (self-run and AI-run data), `CITATION.cff`, `CONTRIBUTING.md`, `DOCUMENT_CONTROL.md`, `RERUN-INVITATION.md`.
- Fixed three defects in `demos/run_paris_pack.py`: UTF-8 subprocess decoding (five false FAILs on Chinese Windows), missing `node` crashed the runner (now SKIP), stale expectations (c45 "scored", uc30 "10/10").
- Added `--fetch` to the runner: no git, no credentials, downloads each repository at its pin.
- Fixtures: 11 → 23 (twelve medical-device fixtures across classes I, IIa, IIb, III, IVD and SaMD).

## 0.2.1 — 2026-11-28

- Added the submitted copies: contribution v0.2, 7.5-minute deck, one-pager, timed speaker notes (`submitted/`).
- Added `LICENSE` (content CC BY 4.0) and `LICENSE-CODE` (MIT).

## 0.2 — 2026-11-28

- Format-corrected the four Word contributions after the Secretariat's template note; resent as v31 (07:15) and v32 (08:15).
- Contribution text unchanged; earlier files stay on record.

## 0.1 — 2026-11-26

- Filed `FG-TIDA-WG0-056` v0.2 ("A proposed record schema with a declared, per-check outcome").
- Received portal receipt 2026-11-26 00:31 UTC, status `Submitted`.
