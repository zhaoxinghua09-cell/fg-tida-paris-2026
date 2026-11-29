# SOURCES — 每条外部引用的观测记录

> 本文件是 G7（引用链接直达）的分母。页面本身刻意保持 **0 外链**（G8 要求自包含），引用集中在这里。
> 观测点：**家机（赵兴华的台式机），2026-11-29 12:10–12:15 +0800**。换机器重测必须改写观测点，不得沿用本表。

| 引用 | URL | 状态 | 内容命中 | 备注 |
|---|---|---|---|---|
| RFC 9943（SCITT 架构） | https://datatracker.ietf.org/doc/rfc9943/ | 200 | 是 | 正文首屏含 "Signed Statements" |
| draft-ietf-scitt-scrapi-11 | https://www.ietf.org/archive/id/draft-ietf-scitt-scrapi-11.html | 200 | 是 | 草案页 |
| draft-noa-scitt-ai-agent-receipt-01 | https://www.ietf.org/archive/id/draft-noa-scitt-ai-agent-receipt-01.txt | 200 | 是 | 纯文本 |
| draft-gruszka-signed-evaluation-receipts-04 | https://www.ietf.org/archive/id/draft-gruszka-signed-evaluation-receipts-04.txt | 200 | 是 | 纯文本 |
| W3C VC Data Model 2.0 | https://www.w3.org/TR/vc-data-model-2.0/ | 200 | 是 | — |
| W3C VC 2.0 测试套件 | https://w3c.github.io/vc-data-model-2.0-test-suite/ | 200 | 是 | — |
| DOI 10.5281/zenodo.24548619（UC30 v0.2 包） | https://doi.org/10.5281/zenodo.24548619 | **handle API 200（responseCode=1）** | **否（本机不可达落页）** | doi.org 解析成功，落页 zenodo.org 在本机 DNS 失败（Errno 11004） |
| DOI 10.5281/zenodo.24594539（23 向量记录） | https://doi.org/10.5281/zenodo.24594539 | **handle API 200（responseCode=1）** | **否（本机不可达落页）** | 同上 |
| d4 @ 03dd47e | https://github.com/zhaoxinghua09-cell/d4-evidence-authorization/commit/03dd47e | 200 | 是 | — |
| a22 @ 9a822384 | https://github.com/zhaoxinghua09-cell/a22-trust-lifecycle/commit/9a822384 | 200 | 是 | — |
| a18 @ 4279a57b | https://github.com/zhaoxinghua09-cell/a18-skill-supply-chain/commit/4279a57b | 200 | 是 | — |
| c45 @ bea1738f | https://github.com/zhaoxinghua09-cell/c45-skill-metrics/commit/bea1738f | 200 | 是 | — |
| 站点首页 | https://zhaoxinghua09-cell.github.io/fg-tida-paris-2026/ | 200 | 是 | 10,515 B |

## 两条必须写清的弱

1. **Zenodo 落页未在本机验证。** DOI 存在由 doi.org handle API 证明（200/responseCode=1），但落页 `zenodo.org` 在本机无法解析。按 §IA.7，本表记"未命中内容"，不得写成"可达"；需换一台能解析 zenodo 的机器复核落页后再升级。
2. **本表只覆盖文件级引用。** 页面正文里另有大量 commit/哈希式引用（如 `d4 @ 03dd47e`），已逐条列为 URL；但**段落级主张→具体链接**的映射尚未逐句建立，这是 G7 从 PARTIAL 到 PASS 还差的一步。

## 组职责来源（按组页面所引）

| 用途 | 链接 | 状态 | 观测 |
|---|---|---|---|
| WG0 职责（use cases / taxonomy / terminology） | 主席邮件 2026-11-25（Trisha Chakraborty） | 已收 | 正文可核 |
| WG1 章程（RA-AAI，v0.1 draft，七章） | https://github.com/fg-tida-wg1/wg1-cdra-ra-aai | 200（raw README，2026-11-29） | 七章枚举取自该 README |
| WG2 章程（IBEA，provisional） | https://github.com/fg-tida-wg2/wg2-ibea-charter | 200（raw README，2026-11-29） | 标注 provisional；每页均标 |
