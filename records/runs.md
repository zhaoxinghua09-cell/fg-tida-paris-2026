# Runs cited — all produced by us on 2026-11-28

A run by the author is not independent verification. No unrelated third party has re-run any of these.

| Suite | Repository @ commit | Command | Expected |
|---|---|---|---|
| conformance | d4-evidence-authorization @ 03dd47e | `python d4conformance/conformance.py` | 11/11 |
| head commitment | same | `python d4conformance/chain_head.py` | 4/4 |
| named codes | same | `python d4conformance/error_codes.py` | 22 codes, unique, unmapped 0 |
| verification order | same | `python d4conformance/verify_order.py` | 14/14 |
| corpus + grader | same | `python d4conformance/corpus.py --selfcheck` | SELF 14/14 |
| wire format (Python) | same | `python d4conformance/wire.py` | 8/8 |
| wire format (JavaScript) | same | `node d4conformance/wire.mjs` | 8/8 |
| lifecycle | a22-trust-lifecycle @ 9a822384 | `python lifecycle_demo.py` | 10/10 |
| static audit | a18-skill-supply-chain @ 4279a57b | `python demo/audit_demo.py` | five findings, exit 0 |
| six-dimension score | c45-skill-metrics @ bea1738f | `python demo/score_demo.py` | three items, exit 0 |

Sealed receipts: `records/aitb_receipt_20261128T232303.json` (manifest_root `8fabd874…`) and `records/aitb_receipt_20261128T232327.json` (manifest_root `92f030c6…`), both strict 7/7. Receipt files are deliberately outside the covered byte set: a receipt cannot cover itself, and a set that grows a receipt on every seal could never close. The site files and the manifest are covered; receipts are the evidence about them.
Gate reading: `records/gate_reading.json` — G1/G5/G9/G10/G11 still 0/4, so the verdict remains REFUSE.
