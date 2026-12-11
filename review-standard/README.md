# Pre-release review standard (P1–P21)

A fail-closed gate for anything we publish — standards contributions, GitHub issues/PRs, evaluation reports, packages, emails.

**Core idea:** a release is not "reviewed" because the author says so; it passes only when a **machine can check the evidence** and an **outsider can re-run it**.

## The nine basic requirements (B1–B9)

Every package is reconciled item by item in `publish-manifest.json` → `basic_requirements` (P21):

| | requirement | gate |
|---|---|---|
| B1 | expert engaged | P1 + P13 |
| B2 | process followed | P13 |
| B3 | research done | P2 |
| B4 | red team | P3 |
| B5 | outsider full run | P4 |
| B6 | external AI full run | P5 |
| B7 | links resolve to the message | P6 |
| B8 | visualisation done properly | P7 |
| B9 | GitHub material tested from outside | P8 |

**Rule:** an item written as PASS must name an evidence file that exists and is non-empty (a directory counts if it holds a non-empty file). Any FAIL or NV fails the gate.

## Files

| Path | Purpose |
|---|---|
| `PRE-RELEASE-REVIEW.md` | The standard: 21 gates, B1–B9, per-artifact matrix, competitive basis |
| `tools/pre-release-check.mjs` | The checker: `--dir`, `--live` (link liveness), `--strict` |
| `tools/pre-release-selftest.ps1` | Three assertions proving the checker still behaves |
| `tools/make-evidence-manifest.mjs` | Binds every evidence file to its sha256 (P18) |
| `tools/render-pre-release-matrix.mjs` | Renders the gate matrix and package results |
| `matrix/pre-release-v2-matrix.html` | The rendered page |

## Run

    node tools/pre-release-check.mjs --dir work/<submission-id> --live
    powershell -NoProfile -ExecutionPolicy Bypass -File tools/pre-release-selftest.ps1

## Structural gates (19 of 21)

P2 research · P3 red team · P4 outsider · P5 external AI · P6 links · P7 visual · P8 GitHub outsider · P9 evidence grades · P10 authorization bound to sha256 · P11 source re-check · P13 named expert · P14 E3 traceability · P15 manifest (21 keys) · P16 statistics with numbers · P17 zero-context · P18 evidence manifest · P19 independence · P20 re-run stability · P21 B1–B9 reconciliation.

Effective 2026-12-11. Packages authorised earlier keep their v1 verdict and receive v2 findings as WARN; `--strict` applies v2 (and fails P21) on them too.

## License

MIT for the tooling; the standard text is published for reuse with attribution.
