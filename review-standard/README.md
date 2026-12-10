# Pre-release review standard (P1–P20)

A fail-closed gate for anything we publish — standards contributions, GitHub issues/PRs, evaluation reports, packages, emails.

**Core idea:** a release is not "reviewed" because the author says so; it passes only when a **machine can check the evidence** and an **outsider can re-run it**.

## What is in here

| Path | Purpose |
|---|---|
| `PRE-RELEASE-REVIEW.md` | The standard: 20 gates, B1–B7 requirements, per-artifact evidence matrix, competitive basis |
| `tools/pre-release-check.mjs` | The checker. `--dir work/<id>`, `--live` (link liveness), `--strict` (v2 rules on historical packages) |
| `tools/pre-release-selftest.ps1` | Three assertions proving the checker still behaves |
| `tools/make-evidence-manifest.mjs` | Binds every evidence file to its sha256 (P18) |
| `tools/render-pre-release-matrix.mjs` | Renders the gate matrix + package results to one HTML page |
| `matrix/pre-release-v2-matrix.html` | The rendered page |

## Run it

```bash
node tools/pre-release-check.mjs --dir work/<submission-id> --live
powershell -NoProfile -ExecutionPolicy Bypass -File tools/pre-release-selftest.ps1
```

Exit code is 0 only when every gate passes.

## Structural gates (v2, effective 2026-12-11)

P2 research · P3 red team · P4 outsider · P5 external AI · P6 links · P7 visual · P8 GitHub outsider · P9 evidence grades · P11 source re-check · P13 named expert · P15 manifest · P17 zero-context · P18 evidence manifest · P19 independence/COI · P20 re-run stability.

Earlier packages keep their v1 verdict and receive v2 findings as `WARN`; `--strict` applies v2 to them as well.

## Basis

SLSA/Sigstore attestation guidance, adversarial-audit evidence bundles, NIST AI 200-2 TEVV comments, Berkeley GPAI profile, CSA RiskRubric independence and reproducibility rules, W3C CG contribution licensing.

## License

MIT for the tooling; the standard text is published for reuse with attribution.