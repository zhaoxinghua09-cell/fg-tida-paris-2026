# 逐字口播稿 · 7.5 分钟五段式（定稿）

> 依据：Muse 通道回件 `_133`（2026-11-25 23:14）所载 WG0 主席结构；2026-11-26 按 Muse 三条审改更新 P4/P5。**7.5 分钟为硬上限**。
> 实测（脚本统计英文词数）：**正片 1,040 词**（P1–P5），P6 另有 90 词。正片按 150 wpm 约 **6:56**，按 140 wpm 约 **7:26**。P6 只在 6:50 前讲完时补；否则整段省略——两种都落在 7.5 分钟硬限内。
> 事实边界：全部出自 `FG-TIDA/use-cases#30`；不新增主张、不引无一手来源的数字。

## 配比（实测词数）

| 段 | 页 | 词 | 秒（@150wpm） | 累计 |
|---|---|---|---|---|
| 开场 | P1 | 91 | 36 | 0:36 |
| 一 · 一句话 + 失败模式 | P2 | 150 | 60 | 1:36 |
| 二 · 场景 | P3 | 299 | 120 | 3:36 |
| 三 · 为什么重要 | P4 | 267 | 107 | 5:23 |
| 四 · 三处落点 + 一个术语 | P5 | 233 | 93 | 6:56 |
| 五 · 问答备份（仅在 6:50 前讲完时补） | P6 | 90 | 36 | 7:32 → 省略则 6:56 |

## P1 · 开场（0:37）

Good morning. I am Steven Zhao, an independent expert. This is use case 30, filed in the WG0 use-cases register. It is a Health-sector case, cross-border between the EU and the US: an agent team carries out regulated medical-device compliance work, and the question I want to put to this group is what an auditor can rely on afterwards.

Put more sharply: the question is not who the agent is. It is whether a relying party can establish that this agent may perform this specific action, under these conditions, at this time.

## P2 · 一｜一句话 + 失败模式（1:37）

In one sentence: the agent team produces compliance artefacts — a change-impact assessment, a post-market surveillance report, evidence collected for a submission — and a regulator later has to verify that each artefact was produced under valid, traceable authority. Today that chain cannot be reconstructed.

The failure mode is not a wrong answer. It is a missing answer. When the record cannot show whether an artefact was produced under a valid mandate, the result is neither a pass nor a fail; it is inconclusive. And inconclusive gets rounded into a pass, because human review sees a plausible document and approves it. Nothing in the artefact says which checks were run, and nothing says which could not be.

Identity is not authority, and authority is not evidence. The record has to carry all three, or the relying party is guessing.

That rounding is the thing I would like this group to make expensive.

## P3 · 二｜场景（3:37）

Four actors. The manufacturer is principal and deployer. The agent team is a lead agent plus task agents, one role per workflow step. The regulatory auditor is the relying party. And an attestation service records the authority grants and the evidence-generation events.

Three mandates hold this together, each under its own regime. The manufacturer's compliance owner grants the lead agent the right to run the change-impact assessment for a designated device — EU MDR and FDA's quality-system regulation. The lead agent grants task agents the right to produce specified evidence artefacts inside the workflow scope, and that scope is set by the manufacturer's own quality-system procedures. The third grant is on the receiving side: the manufacturer lets the auditor inspect authority records and evidence events, under MDR Annex IX and ISO 13485 audit requirements.

Where it breaks: three delegation hops, each able to change the scope that later matters. One hop changes the workflow scope; another changes the evidence set, because a task agent may be authorized for a different device family than its lead; the last changes the audience, because the auditor sees only a subset of what the manufacturer holds. Each change is legitimate; what is missing is the link between hops, as it stood at the time. The action is consequential and irreversible, because the artefact becomes legal evidence — a verdict given once is not a draft. And it crosses jurisdictions, so the same record has to be consumable by two regimes.

What exists today is four facts in four places: identity in an IAM system, the mandate in a signed document, the process state in document control, the evidence events in logs. What does not exist is one record that binds the four, and that a relying party can verify without access to the producer's private state.

## P4 · 三｜为什么重要（5:05）

Today's mitigation is human review of every artefact, system logs without cross-agent authority semantics, and manual reconstruction after the fact. That is slow, partial, and not reproducible by a second party — and reproducibility by a second party is exactly the test for reliance.

The consequence is not one bad document: every later question about that artefact — a notified-body question, an inspector sample, a corrective action — restarts the reconstruction, in two regimes that ask for it in different shapes. That cost recurs: people re-reading documents to rebuild a chain that was never recorded.

I want to be exact about the evidence grade. This use case is a scenario drawn from regulated practice. It is not a documented incident, and it is a pilot, not a deployment at a manufacturer. Two documented regulator cases exist in adjacent practice — a drug cGMP warning letter in April 2026, where AI-produced records were the finding, and GxP responses about AI-generated content in June — and neither is a device agent-team incident. I cite them for the pattern, not as this case. I am not claiming an incident I cannot show, and I am not claiming that a system already works. What I do claim is narrower and checkable: that the four facts exist in the manufacturer's systems today, and that the binding between them does not.

The stake is the one I said at the start. In a safety context, the failure we cannot see is an inconclusive that reads as a pass. Human review cannot fix that, because the reviewer is looking at the document, not at the record of what was checked.

## P5 · 四｜三处落点，一个术语（6:44）

This case asks the group to place four facts where the group already works. It is not an adoption request.

The mandate belongs with WG2: stable identity, version, and per-hop attenuation, so a later change of scope cannot be read back into an earlier artefact. The state question belongs with WG1: what a relying party can verify, and how fresh that verification is — which is why the record names the state it was compared against, not only the state at production. The outside view belongs with WG1 as well, because a second party can only exist if the producer's private state is not required. And the words "not evaluated" belong in D1/D2 as a term: an outcome, not a silence.

That last one is worth naming precisely. If naming the unevaluated checks is optional, an implementation under schedule pressure omits exactly the field that makes the record honest, and the omission leaves no trace. A term makes the gap countable across dossiers; a footnote does not.

If the group takes one sentence from this session, take this: silence must never become a pass. A verifier that cannot see a gap will read it as success, and in a regulated workflow that is the failure mode with a safety cost.

The full text — five requirements, seven checks and the metric — is in use-cases 30, sections 5 and 6, and the contribution filed today carries the revision.

## P6 · 五｜问答备份（0:36 配重，快则补、慢则省）

Three answers I keep short. "Is this just logging?" — logs record what a system did; this record answers what a relying party may rely on, and it has a slot for "not evaluated". "Is it deployed anywhere?" — no; it is a pilot, and I claim no independent validation. "Whose regime does it follow?" — neither one alone; EU MDR documentation and FDA evidence both have to be able to consume it.

Thank you. I am happy to take questions, and the filed case is open for comment in the use-cases repository.

## 讲前必过（三条硬约束）

- [ ] P4 的"scenario, not a documented incident"与"pilot, not a deployment"必须照读，被追问也不改口（`_133` 指令 3）
- [ ] 全篇不出现任何未在一手来源的百分比、时长、样本量
- [ ] 掐表：正片 @150 应到 6:56，@140 应到 7:26；主席举牌即跳到 P5 末句收尾，删 P6





