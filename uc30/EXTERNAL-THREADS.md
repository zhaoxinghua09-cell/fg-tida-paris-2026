# External threads — where UC30 has asked for a run or an interop check (2026-11-29)

> Status as of 2026-11-29 22:15 CST. **None of these is G5.** G5 needs a person with no relation to our accounts to run the repo and paste the output; a comment or an email is an ask, not a receipt.

| Thread | Link | Status |
|---|---|---|
| Public call (issue) | https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026/issues/26 | open, no receipt yet |
| in-toto eval-result profile | https://github.com/in-toto/attestation/pull/618#issuecomment-7256488947 | posted 2026-11-29 13:22 UTC; no reply |
| in-toto eval-result predicate | https://github.com/in-toto/attestation/pull/575#issuecomment-7256513710 | posted 2026-11-29 13:24 UTC; no reply |
| Agent Oversight Framework (Discussion #8) | https://github.com/ZhangRui987/agent-oversight-framework/discussions/8 | posted 2026-11-29 22:50 CST; no reply yet |
| ELISA Medical Devices WG | https://lists.elisa.tech/g/medical-devices | subscribed + confirmed 2026-11-29 22:28 CST; post sent 22:31 CST; new-user moderation pending |
| W3C public-agentprotocol list | https://lists.w3.org/Archives/Public/public-agentprotocol/2026Nov/ | posted 21:41 CST, **not archived**; resubscribed, **resent 22:03 CST**, list echo received (msg 1201); archive pending |
| GUAC ingest | — | blocked: `ghcr.io/guacsec/guac:v1.1.0` pull produced no image twice |
| ITU FG-TIDA list | — | not sent: `fg-tida@itu.int` unverified |

## What we are asking for

- **G5**: run `python uc30/check_uc30.py --self-test` (expected `self-test 50/50 as expected`) and paste OS / Python / node / exit code / last line. Full pack is optional.
- **in-toto**: whether `fx_eco_cro` is useful as a test vector, and whether `lifecycleStage` / `predecessor` belong in the predicate or outside.

## What we are not asking for

- No endorsement, adoption, certification or standard status.
- No signature; a terminal transcript is enough.

## Update rule

When a thread replies or the W3C archive indexes the post, update this file and `reports/pre-release-uc30-20261129.md` with the link and date. Do not upgrade "posted" to "validated".
