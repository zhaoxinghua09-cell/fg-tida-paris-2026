# Pre-release review standard (P1–P18)

A fail-closed gate for anything we publish — standards contributions, GitHub issues/PRs, evaluation reports, packages, emails.

**Core idea:** a release is not "reviewed" because the author says so; it passes only when a **machine can check the evidence** and an **outsider can re-run it**.

## What is in here

| Path | Purpose |
|---|---|
| `PRE-RELEASE-REVIEW.md` | The standard: 18 gates, B1–B7 requirements, per-artifact evidence matrix, competitive basis |
| `tools/pre-release-check.mjs` | The checker. `--dir work/<id>`, `--live` (link liveness), `--strict` (v2 rules on historical packages) |
| `tools/pre-release-selftest.ps1` | Three assertions proving the checker still behaves (legacy parity / new-package block / strict mode) |
| `tools/make-evidence-manifest.mjs` | Binds every evidence file to its sha256 (P18), so a package can prove it was not altered |
| `tools/render-pre-release-matrix.mjs` | Renders the gate matrix + package results to one HTML page |
| `matrix/pre-release-v2-matrix.html` | The rendered page (18 gates, 13 historical packages) |

## Run it

```bash
node tools/pre-release-check.mjs --dir work/<submission-id> --live
powershell -NoProfile -ExecutionPolicy Bypass -File tools/pre-release-selftest.ps1
```

Exit code is 0 only when every gate passes. `VERDICT: BLOCKED` lists the failing gates and why.

## The gates in one line each

- **P1** account table + process trail · **P2** research: ≥3 primary sources, dated, NV marked · **P3** red team: four perspectives, dispositions, negative control
- **P4** outsider: clean environment, full paths (no sampling), negative control · **P5** external AI: model + date + ≥3 findings + hash · **P6** links: HTTP 200 **and** message-level permalink
- **P7** visual: non-placeholder figure, numbers traceable to data · **P8** GitHub outsider: anonymous clone, commit pin, commands, output hash, negative control, full repo coverage
- **P9** evidence grades · **P10** single-item authorization · **P11** source re-check · **P12** rights & anchors · **P13** named expert sign-off
- **P14** E3 claims · **P15** publish manifest · **P16** statistics & judge honesty · **P17** zero-context review · **P18** evidence manifest (sha256 of every file)

## Version note

The stricter structural rules (v2) took effect on 2026-12-11. Packages authorized before that date keep their v1 verdict and receive v2 findings as `WARN`; `--strict` applies v2 to them as well.

## License

MIT for the tooling; the standard text is published for reuse with attribution.
