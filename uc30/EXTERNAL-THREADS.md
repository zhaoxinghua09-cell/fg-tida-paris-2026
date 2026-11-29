# External threads — where UC30 has asked for a run or an interop check (2026-11-29)

> **None of these is adoption.** G5 counts only a person with no relation to our accounts who runs the repo and pastes the output. Comments and emails are asks; receipts are evidence.

| Thread | Link | Status |
|---|---|---|
| Public call (issue) | https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026/issues/26 | open; two receipts recorded below |
| in-toto eval-result profile | https://github.com/in-toto/attestation/pull/618#issuecomment-7256488947 | posted 2026-11-29 13:22 UTC; no reply |
| in-toto eval-result predicate | https://github.com/in-toto/attestation/pull/575#issuecomment-7256513710 | posted 2026-11-29 13:24 UTC; no reply |
| W3C public-agentprotocol — receipt #1 | https://lists.w3.org/Archives/Public/public-agentprotocol/2026Nov/0096.html | A. P. ran a clean clone (Linux, Py 3.13.15): minimal 50/50; full pack 10/1 (missing cbor2), 11/11 with deps; G5 = 1 |
| ELISA Medical Devices WG | https://lists.elisa.tech/g/medical-devices | subscribed + confirmed 22:28 CST; post sent 22:30 CST; new-user moderation pending |
| Agent Oversight Framework | https://github.com/ZhangRui987/agent-oversight-framework/discussions/8 | posted 22:50 CST; no reply |
| Guigui Wang (verifier identity) | mail reply 23:28 CST (no public URL yet) | sent; asks whether `lifecycle.verifier` shape fits their matrix |
| GUAC ingest | — | blocked: image pull produced no image twice |
| ITU FG-TIDA | — | not sent: `fg-tida@itu.int` unverified |

## What we are asking for

- **G5**: run `python uc30/check_uc30.py --self-test` (expected `self-test 52/52 as expected`) and paste OS / Python / node / exit code / last line.
- **in-toto**: whether `fx_eco_cro` is useful as a test vector, and whether `lifecycleStage` / `predecessor` belong in the predicate.
- **Guigui**: whether `implementation` / `version` / `runtime` / `crypto_backend` is the right verifier shape.

## What we are not asking for

- No endorsement, adoption, certification or standard status.
- No signature; a terminal transcript is enough.

## Update rule

When a thread replies, update this file and `reports/pre-release-uc30-20261129.md` with the link and date. Do not upgrade "posted" to "validated".
