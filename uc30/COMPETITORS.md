# UC30 — competitor and state-of-the-art scan（读数 2026-12-09；第 2 节的表由脚本产出）

> Question this file answers: on a full medical-device lifecycle, what do the nearest objects already cover, what is the current regulatory/technical state, and where can UC30 honestly claim to lead?
> Rule: only claims with a source and a date; no blanket "superior".

## 1. Method

> **关于本页里的 "verifiable"**：本页多处 "verifiable" 出现在对手与标准的原文术语里（例如 ISO/IEC 42001 的 "verifiable requirements"、W3C 的 "Verifiable Credentials"），是引用，不是我们的主张。我们的主张边界：不证明记录为真、不证明有人真的按它做过事、不证明第三方认同我们的判定；只证明同一份输入在我们这套检查器下给出同一个结论。

- **FG-TIDA neighbours（2026-12-09 重扫）**: `uc30/neighbours/scan.py` 走 GitHub API 取 `FG-TIDA/use-cases` 全部 issue（state=all，去 PR），字段定义写在脚本文件头。产物 `uc30/neighbours/neighbours_20261209.json`。
  第 2 节的表**由 `uc30/neighbours/check_competitors.py` 从这份 JSON 渲染**，`--check` 对不上就红。散文仍是人写的，这一条只保证数字不漂。
  复核：`python3 uc30/neighbours/scan.py --check uc30/neighbours/neighbours_20261209.json`（要网），`python3 uc30/neighbours/check_competitors.py --check`（不用网）。
- **External objects**: in-toto attestation `#565` (37 comments, updated 2026-11-29), ACS `#297` (9 comments, updated 2026-11-29), NTI-1, AAF.
- **Latest regulatory/technical**: EU AI Act + MDR single-evidence discussion, FDA 2026 docket FDA-2026-N-7874, ISO/IEC 42001 + EN 18286, GB/Z 185-2026.

## 2. FG-TIDA neighbours (the same register)

这 7 个是**跟踪中的**邻居（同一登记册里与我们问题最接近的几个）。表只放脚本能复算的列；"它覆盖什么、相对我们如何"是判断，写在上一段的散文里，不混进数字表。

<!-- SCAN:BEGIN -->
| # | 状态 | 需求行 | 表格 | 代码链接 | 评论 | 最后更新 |
|---|---|---:|---:|---:|---:|---|
| 14 | closed | 8 | 3 | 2 | 5 | 2026-11-17 |
| 25 | closed | 0 | 2 | 1 | 2 | 2026-11-17 |
| 30 | open | 5 | 3 | 1 | 6 | 2026-11-29 |
| 42 | open | 5 | 3 | 4 | 1 | 2026-11-19 |
| 44 | closed | 12 | 4 | 0 | 2 | 2026-11-10 |
| 49 | open | 0 | 0 | 0 | 1 | 2026-11-17 |
| 77 | open | 5 | 4 | 4 | 4 | 2026-12-01 |
<!-- SCAN:END -->

上一版（2026-11-29）这张表有一列 `Code mentions`，是手工数的，没有脚本能复现——本轮去掉，换成 `code_links`（正文里 `github.com/...` 的去重计数）。判断结论因此改了三条，见 2.1。

### 2.1 更正：2026-11-29 那版有五个数字是错的

| # | 旧值 | 实测（2026-12-09） | 差异原因 |
|---|---:|---:|---|
| 14 | 9 | 8 | 把表头行当成了需求行 |
| 30 | 6 | 5 | 同上 |
| 42 | 6 | 5 | 同上 |
| 44 | 13 | 12 | 同上 |
| 77 | **14** | **5** | 不是表头问题：正文 `## 5. Requirements` 只有 R1–R5 五行。旧的 14 没有出处，改按 5 计 |

因为 #77 从 14 掉到 5，"#77 在需求行上领先我们"这句**不再成立**。现在还领先我们需求行的只有 **#44（12 行）**，以及我们自己 11 月底那版 **#14（8 行）**——后者是我们自己的旧版本，说明这一版把需求行写少了。

另外整体登记册的规模：旧文写"77 use cases scanned"，实测是 **59 个 issue**（state=all，去 PR；53 open / 6 closed）。77 这个数复现不出来，按 59 计。

## 3. External objects

| Object | What it standardises | Lifecycle coverage | Runnable evidence | Relation to UC30 |
|---|---|---|---|---|
| **in-toto attestation `#565`** (eval-result predicate) | a predicate for AI/ML evaluation results | none; single predicate | validator + vectors in the PR branch | UC30 can carry it as one record type, not replace it |
| **ACS `#297`** (verdict-evidence-v1) | a verdict-evidence predicate in the agent-control standard | adjudication point only | schema + draft | complementary; UC30 adds stage + trace |
| **NTI-1** | runtime enforcement sidecar; witness/receipt | runtime, not lifecycle | `validate.py` + conformance corpus | external reference we test against, not a lifecycle model |
| **AAF** | accountable-agent framework | policy-level | not a record format | framing, not a competitor |

## 4. Current regulatory / technical state (2026)

- **EU AI Act + MDR**: the practical direction is a **single evidence matrix** covering both regimes — logging/record-keeping (AI Act Art. 12), risk management (Art. 9), post-market monitoring (Art. 72), with retention meeting MDR's 10-year minimum. UC30's 12 stages map onto this, but the pack must name the articles, not just the stage names. ([single evidence matrix](https://meddeviceguide.com/blog/eu-ai-act-mdr-single-evidence-matrix-ai-medical-device-guide))
- **FDA 2026 docket (FDA-2026-N-7874)**: generative/agentic AI in medical devices; recommendations stress **verification/provenance** and **lifecycle monitoring** after deployment. UC30's record-level checks are in this lane. ([docket attachment](https://downloads.regulations.gov/FDA-2026-N-7874-0054/attachment_1.pdf))
- **ISO/IEC 42001 + EN 18286**: AI system realization, verifiable requirements, **separate V&V under reproducible conditions**, and **retirement** — all four are explicit stages in the UC30 lifecycle set. ([Asphalion flyer](https://www.asphalion.com/wp-content/uploads/2026/10/Flyer-AI-in-Medical-Devices-MedTech-Week-1.pdf))
- **GB/Z 185-2026**: agent interconnection; UC30's evidence schema can be cited as a record profile for that interconnection layer. ([Zenodo record](https://zenodo.org/search?q=parent.id%3A22456647&f=allversions%3Atrue&l=list&p=1&s=10&sort=version#1))

## 5. Where UC30 leads / lags (honest)

| Dimension | UC30 | Best neighbour / external | Verdict |
|---|---|---|---|
| Lifecycle stages covered | **24/24** (concept → retirement) | #42/#44/#49/#77: 1–3 stages each | **lead** |
| Runnable fixtures | **52** records / 15 suites | #42: anchor code in 4 repos; #77: one predicate link | **lead on breadth** |
| Negative controls | 1 tamper control + 12 deliberate defects | not stated in neighbours | **lead** |
| Check count | **21** checks / 25 reason codes | ACS: one predicate; in-toto: one predicate | **lead on stage checks** |
| Requirement rows | 5 | #44: 12；#14（我们自己的旧版）: 8 | **lag** |
| Standard linkage | 12 anchors, no formal crosswalk | #77 links in-toto predicate | **partial lag** |
| External/independent run | **0 full-pack** | #42/#77 also no full-pack run found; some peers report one | **behind** |
| Adoption | 0 | 0 | tie |

## 6. What "超越" means here — and what it does not

- **Means**: UC30 is the only object in this register that covers all 24 lifecycle stages with a runnable, negative-controlled record set (101 fixtures, 21 checks, 3 Python versions).
- **Does not mean**: better requirements (44/77 have more rows), better standard integration (77), or adoption (nobody has it). Do not write "state of the art" without the qualifier.

## 7. Changes this scan drives

1. Pages: "101 fixtures · 6 classes · **24 stages**"; checker "21 checks".
2. `RUN_RECORD.md`: 101 fixtures, 21 checks, 25 reason codes.
3. `OUTSIDER.md`: clean-room 11/11 and a negative control; its 50/50 row is a 2026-11 count, not the current 93.
4. Open a follow-up: add AI Act Art. 9/12/72 and ISO/IEC 42001/EN 18286 anchors to `LIFECYCLE.md` (documentary only).
5. Open a follow-up: a formal crosswalk to in-toto eval-result (one row in `claims_map.json`), not a claim of replacement.


## 8. Wider FG-TIDA register（59 issues scanned, 2026-12-09）

Scan: all 59 issues in `FG-TIDA/use-cases` (state=all, PRs excluded; 53 open / 6 closed), keyword score over title+body (evidence / lifecycle / authority / medical / record / audit / verification / trust / conformance). Top relevant beyond the seven already compared:

| # | State | Title (short) | Why relevant |
|---|---|---|---|
| 58 | open | Verification of Agent Identity, Authority, and Status Across Organizational Trust | authority + status verification; no lifecycle record |
| 60 | open | Anchoring agent identity in digital identifiers (enterprise delegation) | delegation; identity layer |
| 52 | open | Cross-Border AI Agent Identity Verification and Binding to Legal Entities | legal-entity binding; no device record |
| 21 | open | When the controls work but the system fails — six failure scenarios | failure modes; no runnable record set |
| 27 | open | Layered governance architecture for digital identifiers/registrars | governance layers; not a record schema |
| 63 | open | Cross-Border Verifier/RP Network Registrar | registrar; no lifecycle stages |
| 12 | open | Same action, different lineage — representation-to-action descent | lineage; complementary to stage trace |
| 56 | open | Relying on another organization's declaration before admitting an agent | reliance; policy, not record |
| 70 | open | Agent Identity Verification and Continuous Trustworthiness Assessment | continuous assessment; no stage model |
| 53 | open | Evidence-gated release and lifecycle control for a hospital-deployed medical AI | closest medical one; lifecycle named, no 24-stage model |
| 7 | open | Maintaining agent identity and action-time state across executions | action-time state; narrow |
| 50 | open | Trusted Agent Ecosystem for International Major Events | ecosystem; no record format |

None of the 12 carries a runnable, negative-controlled, stage-complete record set; #53 is the nearest and is a scenario, not an instrument.

## 9. External standards — current status (2026-11-29)

| Object | Status | What it covers | Relation |
|---|---|---|---|
| **SCITT architecture** | **RFC 9943, published 2026-06-30** | signed statements, transparency service, receipts | UC30 can carry a SCITT receipt; SCITT does not model device lifecycle |
| **SCITT SCRAPI** | draft-ietf-scitt-scrapi (active, #215) | API for transparency service | transport, not record profile |
| **C2PA** | spec 2.4 published, 2.5 in repo | content provenance manifests | content, not regulated device records |
| **W3C VC Data Model 2.0** | W3C Recommendation (May 2025) | credential layer | UC30 record can be wrapped; VC does not check evidence |
| **W3C VC 2.1** | planned April 2027 | next VC revision | future alignment |
| **in-toto eval-result** | #565 (37 comments), #575 PR, #618 profile | evaluation result predicate + counts | crosswalk drafted; not adopted |
| **ACS verdict-evidence** | #297 (9 comments), active | verdict predicate | complementary adjudication layer |
| **NTI-1** | pinned `0b5e126`; conformance corpus | runtime enforcement sidecar | external reference; not lifecycle |
| **AAF** | framework | accountability framing | not a record format |

## 10. What the latest technology changes for UC30

- **Transparency logs (RFC 9162 / SCITT)**: a UC30 record can be *sealed* by a SCITT receipt; this adds external anchoring without changing the 21 checks.
- **Verifiable Credentials 2.0**: the grant and the evaluator identity can be carried as VCs; the record stays the relying party's artifact.
- **C2PA**: relevant only if a device record includes media; not a substitute for the stage record.
- **AI Act + MDR single evidence matrix**: the strongest external driver for the 24-stage model; Art. 9 / 12 / 72 and Annex IV anchors are now in `LIFECYCLE.md`.
- **FDA 2026 docket**: lifecycle monitoring + provenance; same direction, no format.

## 11. Updated verdict

- **Lead**: only object in this register with 24/24 lifecycle stages, 101 records across 15 suites, 21 checks, a negative control that fails, and three Python versions green.
- **Lag**: #44 has more requirement rows (12 vs 5)，我们自己 11 月底那版也有 8 行；#77 有直连 in-toto 的 predicate；外部独立复跑与采用，包括我们在内全是 0。
- **Do not write**: "state of the art", "adopted", "independently verified". Write: "stage-complete record profile, clean-room reproducible, external run still 0".

## 11. 独立复算：三家竞品的包指纹（2026-12-09）

不引二手转述，直接问 registry。三条命令的形状一样，任何人可以重跑：

```
curl -sS https://registry.npmjs.org/<package> | python3 -c "import json,sys;d=json.load(sys.stdin);v=d['dist-tags']['latest'];print(v,d['versions'][v]['dist']['integrity'],d['time'][v])"
```

| 包 | latest | integrity（前 40 位） | 发布 |
|---|---|---|---|
| `@allowly/verifier` | 5.1.0 | `sha512-g1ySvrq/tsCLxnLgLEtIgntzSvqr044uem22…` | 2026-11-03 |
| `concord-verify` | 0.1.0 | `sha512-eukttMDG0Kj5AGB2GfMJob96VcI79hca/TDK1Wk+…` | 2026-09-01 |
| `@ninelives/agent-governance-sdk` | 5.0.1 | `sha512-unUUw1mP0NFXm9cBp9iVQ5ECQdouZrqwsLVeFUSfJY5…` | 2026-08-19 |

三点结论，都是"能复算"的那一类：

1. **三家都真有一个能装的包**，不是 PPT。这一条把"开放层没有竞品"的说法彻底否掉——那是我们自己 11 月底写错过的一句，已在本页改掉。
2. 别人转述的 `concord-verify` shasum `5ce4a1d2…330ec` 与我这次拿到的一致，**转述可核**；但 `@allowly/verifier` 的转述只给了 integrity 前后缀，中间省略，无法逐字比对，只能确认首尾——**部分可核也算不能全信**。
3. `@ninelives/agent-governance-sdk` 的 latest 是 **5.0.1（2026-08-19）**，不是"预览版"；说人"公开预览"会让读者低估其成熟度，同样是一种失真。

**我们不因此改变任何判定**：拿到包 ≠ 读过实现，这只是一条"东西存在"的读数。谁跑过他们的验证器、得出什么结论，我们手上是 0 条。

### 11.2 三家的自限句：逐字抄，附可解析的地址

上一段里的"Allowly §7.1 说回执不证明签署时间/动作发生/用户知情"是**转述**——那个编号我没有直读到。
今天改成直读原文，地址用 registry 的 JSON 端点（200，机器可取；`www.npmjs.com` 对非浏览器返回 403，不能当引用）：

**Allowly**（`https://registry.npmjs.org/@allowly%2Fsdk`，readme，直读 2026-12-09）：

> The signature authenticates the recorded client report, not a named human's identity or approval.
> [receipt evidence] is not independent proof of execution or business completion.
> `decodeReceipt` only reads claims for display; it does not prove their signature or grant permission.

**Ratify Protocol**（`https://docs.identities.ai/v2/concepts/receipts/`，200）：

> A receipt is evidence of the Protocol evaluation. On its own it does not prove that a decision was released or that a receiver performed an action.

**Asqav**（`https://www.asqav.com/docs/multi-witness-anchoring`，200）：

> What it proves: when the receipt existed, established by timestamp witnesses with different trust properties.
> A receipt that claims an anchor it cannot prove is refused, the same way a receipt that claims a policy decision it never made is refused.

### 11.3 抄完之后发现我们差在哪：时间锚

三家里面有两家把"什么时候"当成**必须外部锚定**的东西：Asqav 用 OpenTimestamps 落到比特币区块 + 自签 RFC3161 令牌，并写明"声称有锚却拿不出证明的回执要拒收"；Ratify 用独立故障域的 checkpoint 顺序确认。

我们这边：回执有哈希、有判定、有前序摘要，**但没有一个外部时间锚**。`issued_at` 是我们自己写的字段，读的人只能选择信或不信。这不是实现细节，是"回执能证明什么"的边界上少了一大块。

当晚记为 **外部时间锚 0 条**，并写下"不假装能补：最小形态要一个我们控制不了的第三方接收方——和 G5 是同一堵墙"。

**第二天发现这句里有一半是错的**：第三方接收方不一定非要是"人"。RFC3161 时间戳机构是公开服务，任何人可提交、任何人可离线验。已在 `anchors/` 落下第一条：

- `anchors/ANCHOR-20261209.txt`（payload，含 main 的 commit 与四个数据文件 sha256）
- `.tsr`（Sectigo，Granted）、`.tsr2`（DigiCert，Granted），genTime 均为 2026-12-08 17:18:51 UTC
- 验证：`openssl ts -verify -data … -in … -CApath /etc/ssl/certs` → **Verification: OK**

于是读数改为 **外部时间锚 1 条（两家 TSA 同时锚）**。**这不改善 G5/G11**：盖章的机构并不跑我们的东西，"有人验过时间"和"有人跑过"是两件事，这里分开数。

## 12. 这一节怎么复核

- 邻居表：`python3 uc30/neighbours/scan.py --check uc30/neighbours/neighbours_20261209.json`（要网与 token；不一致会列出 drift / 新增 / 消失）
- 页面数字：`python3 uc30/neighbours/check_competitors.py --check`（离线，CI 每次跑）
- 包与自限句：第 11 节的 curl 命令逐条可重跑；引文只用 200 的机器端点，不用对非浏览器返回 403 的页面
- 仍然没有的：竞品包里到底怎么实现的、有没有人跑过它们的验证器、有没有人用它们的回执。**一条都没有**，所以这一页只写"存在与自述"，不写"效果"

## 13. 2026-12 新增邻居（直读 2026-12-11，未跑其实现）

| 对象 | 它占的位 | 它不覆盖 |
|---|---|---|
| [draft-chueayen-attestation-receipts-06](https://www.ietf.org/ietf-ftp/internet-drafts/draft-chueayen-attestation-receipts-06.html) | 两个紧凑 JSON 记录，Ed25519 离线可验；inference 回执绑 request hash；human approval 绑精确 action 值、单次、可过期；78 个 receipt/action 向量；可作 COSE_Sign1/SCITT 载体 | 器械生命周期的阶段、grant/scope、链；也没有我们的负控与缺席证明 |
| [draft-dobson-ai-decision-receipt-01](https://www.ietf.org/ietf-ftp/internet-drafts/draft-dobson-ai-decision-receipt-01.html) | HTTP 响应头携带 decision receipt：决定了什么、记录在哪、请求指纹、无需信任 issuer 即可验；profile 到 SCITT | 不是生命周期记录，不定义 grant/权威/前序链 |
| [RFC 10103](https://auth48-transition.rfc-editor.org/authors/rfc10103-rfcdiff.html)（2026-12） | SCITT Reference APIs：签发回执、构造 Transparent Statement | 不定义器械记录语义 |

读数：**这一格已经很挤**，但挤的是 per-action / per-inference receipt；我们的格子仍是"器械生命周期的记录剖面"。不要把 UC30 说成"比它们好"，也不要把它们说成"没覆盖我们"——它们不覆盖阶段、grant/scope、24 阶段模型链和负控；我们也不覆盖它们的 wire/HTTP 头/签名套件。

## 14. “最好的竞品”按轴分开（2026-12-11）

> 来源：PCCP-Bench `LANDSCAPE_20261126.md`（已核到原文链接）与各项目公开页；**未独立复跑其实现**，所以只写“它强在哪、弱在哪”，不写“它不如我们”。

| 对象 | 最强的一轴 | 它不覆盖 / 更弱的一轴 | 来源 |
|---|---|---|---|
| **AEGIS**（npj Digital Medicine 9:789, 2026） | **真实临床数据**：PhysioNet 20,336 患者、11 轮迭代；四类决策 + 独立告警 | 无字节可验的生命周期记录链；无公开可复跑判定台 | [nature.com](https://www.nature.com/articles/s41746-026-03290-1) |
| **RSNA / Radiology: AI**（Dayma 等，2026） | **真实器械样本**：170 台带 PCCP 的器械；两名独立标注者 ICC 0.93 | 不做可执行判定；不覆盖生产/供应链/ CAPA 链 | [pubs.rsna.org](https://pubs.rsna.org/doi/10.1148/ryai.260385) |
| **PCCP-Bench**（`LGD-Eval/pccp-bench`） | **可复跑 + 字节可验**：42 题、公开/掩码落差、GitHub CI 验归档 | 单人标注、无人类 κ、无真实临床数据、2/42 已知分歧 | [repo](https://github.com/LGD-Eval/pccp-bench) / DOI `10.5281/zenodo.24551199` |
| **eQMS 厂商**（Greenlight Guru、MasterControl、Veeva Vault、Qualio） | **企业流程**：文档控制、培训、CAPA、审计、Part 11 | 不做“记录级可检查链”；其证据仍是文档与工作流 | 各厂商官网（未逐条核） |
| **UC30** | **生命周期记录级可检查性 + 每阶段负控**：24 阶段、24 链、93 夹具 | 无真实数据、无 PCCP 裁决、无企业级、外部验证少 | 本仓 |

## 15. 由此得到的“最好”口径

- **真实数据轴**：AEGIS / RSNA 比我们强，**不是我们最好**。
- **可复跑 PCCP 判定轴**：PCCP-Bench 是我们手里最强，但**没有人类 κ**。
- **生命周期记录链轴**：UC30 是唯一 24 阶段 + 24 链 + 每阶段负控的公开物；这是我们唯一能守的“最好”。
- **企业流程轴**：eQMS 厂商远强于我们；我们不是 eQMS。

**不能写**：全维度最好、全面碾压、企业级。  
**能写**：在“生命周期记录级可检查性 + 负控”这一轴，目前没有同层对手。
