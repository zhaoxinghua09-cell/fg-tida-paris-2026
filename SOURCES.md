# SOURCES — the observation record for every external citation

> This file is the denominator for G7 (cited links resolve). The pages themselves deliberately keep **zero external links** (G8 asks for self-containment); citations are centralised here.
> Observation point: **home machine (Xinghua Zhao's desktop), 2026-11-29 12:10–12:15 +0800**. A re-test on another machine must record its own observation point; this table may not be carried over.

| Citation | URL | Status | Content matched | Note |
|---|---|---|---|---|
| RFC 9943 (SCITT architecture) | https://datatracker.ietf.org/doc/rfc9943/ | 200 | yes | first screen contains "Signed Statements" |
| draft-ietf-scitt-scrapi-11 | https://www.ietf.org/archive/id/draft-ietf-scitt-scrapi-11.html | 200 | yes | draft page |
| draft-noa-scitt-ai-agent-receipt-01 | https://www.ietf.org/archive/id/draft-noa-scitt-ai-agent-receipt-01.txt | 200 | yes | plain text |
| draft-gruszka-signed-evaluation-receipts-04 | https://www.ietf.org/archive/id/draft-gruszka-signed-evaluation-receipts-04.txt | 200 | yes | plain text |
| W3C VC Data Model 2.0 | https://www.w3.org/TR/vc-data-model-2.0/ | 200 | yes | — |
| W3C VC 2.0 test suite | https://w3c.github.io/vc-data-model-2.0-test-suite/ | 200 | yes | — |
| DOI 10.5281/zenodo.24548619 (UC30 v0.2 package) | https://doi.org/10.5281/zenodo.24548619 | **handle API 200 (responseCode=1)** | **no — landing page unreachable from this machine** | doi.org resolves; the zenodo.org landing page fails DNS here (Errno 11004) |
| DOI 10.5281/zenodo.24594539 (23-vector record) | https://doi.org/10.5281/zenodo.24594539 | **handle API 200 (responseCode=1)** | **no — landing page unreachable** | as above |
| d4 @ 03dd47e | https://github.com/zhaoxinghua09-cell/d4-evidence-authorization/commit/03dd47e | 200 | yes | — |
| a22 @ 9a822384 | https://github.com/zhaoxinghua09-cell/a22-trust-lifecycle/commit/9a822384 | 200 | yes | — |
| a18 @ 4279a57b | https://github.com/zhaoxinghua09-cell/a18-skill-supply-chain/commit/4279a57b | 200 | yes | — |
| c45 @ bea1738f | https://github.com/zhaoxinghua09-cell/c45-skill-metrics/commit/bea1738f | 200 | yes | — |
| Site home | https://zhaoxinghua09-cell.github.io/fg-tida-paris-2026/ | 200 | yes | 10,515 B |

## Two weaknesses that must be stated

1. **The Zenodo landing page has not been verified from any machine we control.** The DOI's existence is shown by the doi.org handle API (200 / responseCode=1). On the home machine `zenodo.org` does not resolve at all; re-checked on 2026-12-09 from a cloud host on a different network, all six record pages, both DOI redirects and `zenodo.org/api/records/…` answer **403 with a 763-byte challenge page**. The failure changed from DNS to a block, and the conclusion does not: no landing page has been read by us. Under §IA.7 this table records "content not matched" and must not be written as "reachable".
2. **This table covers file-level citations only.** The page bodies also carry many commit/hash citations (e.g. `d4 @ 03dd47e`), each listed as a URL; but a **sentence-level claim → specific link** map has not yet been built, and that is the step between G7 PARTIAL and PASS.

## Sources for the group duties (cited on the per-group pages)

| Purpose | Link | Status | Observation |
|---|---|---|---|
| WG0 duties (use cases / taxonomy / terminology) | chair's email, 2026-11-25 (Trisha Chakraborty) | received | body checkable |
| WG1 charter (RA-AAI, v0.1 draft, seven chapters) | https://github.com/fg-tida-wg1/wg1-cdra-ra-aai | 200 (raw README, 2026-11-29) | the seven-chapter enumeration is taken from that README |
| WG2 charter (IBEA, provisional) | https://github.com/fg-tida-wg2/wg2-ibea-charter | 200 (raw README, 2026-11-29) | marked provisional on every page |

## 句子级引用映射（G7 的段落级）

`CLAIMS-MAP.md`（由 `uc30/claims_map.py` 生成，数字每次重算，不手改）给出：公开页 29 个、可核主张 231 条、**映射到来源 144 条 = 62.3%**；未映射 87 条逐条列出，不猜。来源 id 见该文件开头（uc30_report / run_report / verify_texts / SOURCES.md / DOCUMENT_CONTROL / WG1 章程 / WG2 章程 / peers-matrix）。

### Landscape update, 2026-11-29

| Citation | URL | Status | Content matched |
|---|---|---|---|
| draft-chueayen-attestation-receipts-05 | https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-05.txt | 200 | yes |
| draft-noa-scitt-ai-agent-receipt-01 | https://www.ietf.org/archive/id/draft-noa-scitt-ai-agent-receipt-01.txt | 200 | yes |
| NIST ten principles (summary) | https://www.biometricupdate.com/202611/nist-sets-10-principles-for-ai-agent-identity-and-authorization | 200 | yes |
| NIST ten principles (second account) | https://www.secureworld.io/industry-news/nists-10-tenets-agentic-ai-identity | 200 | yes |
| KYA-OS position statement (W3C workshop) | https://w3c.github.io/ecommerce-for-humans-and-AI-Agents-workshop/position_statement/KYA-OS_Position_Statement.pdf | 200 | yes |
| Tracekit, arXiv 2609.35659 | https://arxiv.org/abs/2609.35659 | 200 | yes |
| Evidence Integrity … Medical Devices (Zenodo 23716937) | https://zenodo.org/records/23716937 | **unresolved (DNS)** | no — landing page not readable here |
| PoEP (Zenodo 19602435) | https://zenodo.org/records/19602435 | **unresolved (DNS)** | no — landing page not readable here |

Full narrative and what changed: `LANDSCAPE-2026-11.md`.

### Landscape second pass, 2026-11-29

| Citation | URL | Status | Content matched |
|---|---|---|---|
| OpenID AAuth WG announcement | https://www.openid.net/announcing-the-agent-auth-aauth-working-group/ | 200 | yes |
| draft-sharif-openid-agent-identity | https://datatracker.ietf.org/doc/draft-sharif-openid-agent-identity/ | 200 | yes |
| in-toto EvaluationResult v1 | https://councilof.ai/attestations/evaluation-result/v1/ | 200 | yes |
| DIF KYA-OS blog | https://blog.identity.foundation/kya-os/ | 200 | yes |
| ISO 42001 for agents (Arthur) | https://www.arthur.ai/column/iso-42001-ai-agents-auditor-evidence | 200 | yes |
| FDA PCCP summary | https://meddeviceguide.com/blog/fda-predetermined-change-control-plan-pccp-ai-ml-guide | 200 | yes |
| EU AI Act GPAI enforcement note | https://www.taylorwessing.com.cn/de/insights-and-events/insights/2026/08/gpai-obligations-under-the-eu-ai-act | **unresolved from this machine** | no — not read here |

### Landscape third pass, 2026-11-29

| Citation | URL | Status | Content matched |
|---|---|---|---|
| in-toto EvaluationResult v1 | https://councilof.ai/attestations/evaluation-result/v1/ | 200 | yes — predicateType, 40-hex rule, three verdicts, 33-vector corpus |
| APS draft-pidlisnyi-aps-04 | https://datatracker.ietf.org/doc/html/draft-pidlisnyi-aps-04 | 200 | yes — fulfilment code list |
| OAR draft-malhotra-scitt-oar | https://datatracker.ietf.org/doc/draft-malhotra-scitt-oar/ | 200 | yes |
| eio-agents 0.8.4 | https://pypi.org/project/eio-agents/0.8.4/ | 200 | yes |
| W3C memory-interop 2026Nov/0001 | https://lists.w3.org/Archives/Public/public-ai-agent-memory-interop/2026Nov/0001.html | 200 | yes — "absent evidence must not read as a pass" |
| agent-evidence-vectors v0.17.7 (Zenodo 23289601) | https://zenodo.org/records/23289601 | **unresolved (DNS)** | no |
| Epistemic Continuity (Zenodo 23897026) | https://zenodo.org/records/23897026 | **unresolved (DNS)** | no |

| Council of AI HOW-TO-VERIFY | https://councilof.ai/signed/HOW-TO-VERIFY.md | 200 | yes — three states, revocation limit, two canonicalisation rules, UA-403 rule |
| CSOAI measurement-capsule test vectors | https://github.com/CSOAI-ORG/councilof-ai/tree/master/docs/ietf/measurement-capsule-01/test-vectors | repo tree read via API (branch master) | yes — vectors.json + check_vectors.py present |
| ALAYA-999 rollback fix | https://github.com/cesaragliardi-creator/alaya-999-public/pull/21 | PR page (read via mail; not fetched) | partial — quoted from the list mail, not from the PR |
