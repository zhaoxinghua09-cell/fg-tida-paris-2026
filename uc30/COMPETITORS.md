# UC30 — competitor and state-of-the-art scan (2026-11-29)

> Question this file answers: on a full medical-device lifecycle, what do the nearest objects already cover, what is the current regulatory/technical state, and where can UC30 honestly claim to lead?
> Rule: only claims with a source and a date; no blanket "superior".

## 1. Method

> **关于本页里的 "verifiable"**：本页多处 "verifiable" 出现在对手与标准的原文术语里（例如 ISO/IEC 42001 的 "verifiable requirements"、W3C 的 "Verifiable Credentials"），是引用，不是我们的主张。我们的主张边界：不证明记录为真、不证明有人真的按它做过事、不证明第三方认同我们的判定；只证明同一份输入在我们这套检查器下给出同一个结论。

- **FG-TIDA neighbours**: issue bodies read through the GitHub API on 2026-11-29; metrics from `uc30/neighbours/neighbours_20261129.json` (length, requirement rows, code mentions, decision question, placeholders).
- **External objects**: in-toto attestation `#565` (37 comments, updated 2026-11-29), ACS `#297` (9 comments, updated 2026-11-29), NTI-1, AAF.
- **Latest regulatory/technical**: EU AI Act + MDR single-evidence discussion, FDA 2026 docket FDA-2026-N-7874, ISO/IEC 42001 + EN 18286, GB/Z 185-2026.

## 2. FG-TIDA neighbours (the same register)

| # | State | Req rows | Code mentions | What it covers | Relative to UC30 |
|---|---|---:|---:|---|---|
| **30 (ours)** | open | 6 | 5 | record-level gated release; 12-stage lifecycle; 52 fixtures; 19 checks | baseline |
| 14 | closed | 9 | 2 | agent-team compliance work (earlier version of ours) | superseded by #30 |
| 25 | closed | 0 | 1 | cross-jurisdiction evidence signals | narrower; no runnable set |
| 42 | open | 6 | 5 | post-execution evidence gap in metered agent settlement; anchor code in four repos | **ahead on code spread**, narrower lifecycle |
| 44 | closed | 13 | 0 | IEC 61499 OT control across critical infrastructure | **ahead on requirement rows**, no runnable evidence |
| 49 | open | 0 | 0 | patient-delegated caregiver agent, regulated healthcare transactions | narrower; no machine-checkable set |
| 77 | open | 14 | 9 | cross-org reuse of scoped assurance findings; links the in-toto predicate | **ahead on reuse/standard link**, not lifecycle |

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
| Lifecycle stages covered | **12/12** (concept → retirement) | #42/#44/#49/#77: 1–3 stages each | **lead** |
| Runnable fixtures | **35** (23 record + 12 stage) | #42: anchor code in 4 repos; #77: one predicate link | **lead on breadth** |
| Negative controls | 1 tamper control + 12 deliberate defects | not stated in neighbours | **lead** |
| Check count | 15 (12 record + 3 stage) | ACS: one predicate; in-toto: one predicate | **lead on stage checks** |
| Requirement rows | 6 | #44: 13; #77: 14 | **lag** |
| Standard linkage | 12 anchors, no formal crosswalk | #77 links in-toto predicate | **partial lag** |
| External/independent run | **0** | #42/#77 also no unrelated run | **tie at zero** |
| Adoption | 0 | 0 | tie |

## 6. What "超越" means here — and what it does not

- **Means**: UC30 is the only object in this register that covers all 12 lifecycle stages with a runnable, negative-controlled record set (50/50, 19 checks, 3 Python versions).
- **Does not mean**: better requirements (44/77 have more rows), better standard integration (77), or adoption (nobody has it). Do not write "state of the art" without the qualifier.

## 7. Changes this scan drives

1. Pages: "52 fixtures · 6 classes · **12 stages**"; checker "19 checks".
2. `RUN_RECORD.md`: 52 fixtures, 19 checks, 18 reason codes.
3. `OUTSIDER.md`: clean-room 11/11, 50/50, negative control.
4. Open a follow-up: add AI Act Art. 9/12/72 and ISO/IEC 42001/EN 18286 anchors to `LIFECYCLE.md` (documentary only).
5. Open a follow-up: a formal crosswalk to in-toto eval-result (one row in `claims_map.json`), not a claim of replacement.


## 8. Wider FG-TIDA register (77 use cases scanned, 2026-11-29)

Scan: all 77 issues in `fg-tida-wg0/use-cases` (state=all), keyword score over title+body (evidence / lifecycle / authority / medical / record / audit / verification / trust / conformance). Top relevant beyond the seven already compared:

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
| 53 | open | Evidence-gated release and lifecycle control for a hospital-deployed medical AI | closest medical one; lifecycle named, no 12-stage set |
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

- **Transparency logs (RFC 9162 / SCITT)**: a UC30 record can be *sealed* by a SCITT receipt; this adds external anchoring without changing the 19 checks.
- **Verifiable Credentials 2.0**: the grant and the evaluator identity can be carried as VCs; the record stays the relying party's artifact.
- **C2PA**: relevant only if a device record includes media; not a substitute for the stage record.
- **AI Act + MDR single evidence matrix**: the strongest external driver for the 12-stage set; Art. 9 / 12 / 72 and Annex IV anchors are now in `LIFECYCLE.md`.
- **FDA 2026 docket**: lifecycle monitoring + provenance; same direction, no format.

## 11. Updated verdict

- **Lead**: only object in this register with 12/12 lifecycle stages, 50 runnable fixtures, 19 checks, a negative control that fails, and three Python versions green.
- **Lag**: #44/#77 have more requirement rows (13/14 vs 6); #77 has a direct in-toto link; nobody (including UC30) has an unrelated external run or adoption.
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
