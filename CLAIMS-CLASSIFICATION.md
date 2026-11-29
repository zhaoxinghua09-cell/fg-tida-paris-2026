# 未映射声明分类（2026-11-30）

> 由 `claims_map.py` 的未映射清单派生；**分类是人工规则，不是自动映射**。
> 用途：区分“该补工件”与“本来就是承诺”，让 80% 这个判据不再把两类混在一个分母里。

| 类别 | 定义 | 处置 |
|---|---|---|
| numeric | 含具体数字/计数的断言 | **应补工件或改数**；补不上则改判据 |
| promise | 我们对读者的承诺（“失败算我们的”） | 不参与覆盖率，单列 |
| design | 设计说明（“两个轴”“沉默是发现”） | 不参与覆盖率，单列 |

| `beyond-two-cases.html` | numeric | Beyond two cases FG-TIDA Paris · what to put in front of each group besides our two use cases · read 2026-11-29 10:05 +0800 Twelve things we already hold, sorted by which |
| `beyond-two-cases.html` | numeric | WG0 use cases · requirements · glossary 1 Register triage table All fifty cases read on 2026-11-29: sixteen with no comment, three whose title is still template text, two |
| `beyond-two-cases.html` | numeric | Our fixture fails at 120 hours against 24. |
| `for-wg1.html` | design | Includes a control run where the scanner first passed a placeholder, then failed it once the verdict went fail-closed. |
| `for-wg1.html` | design | 3′ Take the stages The chapter names the stage; our page gives the exit condition and the failure it leaves. |
| `for-wg2.html` | numeric | 10′ Run d4 Conformance, order, corpus and wire suites from one pinned commit; each failure names a code. |
| `handout.html` | numeric | FG-TIDA Paris 2026 — one sheet FG-TIDA · Paris · 30 Nov – 1 Dec 2026 · one sheet for the room Eleven contributions, three groups, and the one thing each group can use tod |
| `handout.html` | numeric | Three coordination terms, and the failure side of every check. |
| `handout.html` | design | The scanner failure is reported as ours, dated. |
| `handout.html` | promise | If you take it further You send We record All suites PASS, on your machine “Third party re-ran it” — never “a group adopted it” One suite FAIL A finding against us; we ch |
| `handout.html` | promise | two If someone will run it, hand them the outsider kit: three steps, three files back, and how a PASS, a FAIL or a SKIP is recorded. |
| `handout.html` | numeric | Drawn 2026-11-29 00:57 +0800 · numbers encoded as position and length, labels on the marks, two inks, no decoration. |
| `mapping.html` | numeric | Where each contribution lands Where each contribution lands, group by group FG-TIDA Paris, 30 Nov – 1 Dec 2026 · our eleven items mapped to each group's own work · genera |
| `mapping.html` | numeric | Every number on this page was produced by us on 2026-11-28 22:56 +0800 and is reproducible with the command shown. |
| `mapping.html` | promise | If a command fails on your machine that is our problem, not yours. |
| `matrix.html` | numeric | Verdict: of eight dimensions we differ on one — delivery form — and even that only counts once an outsider has run it (G5 not passed). |
| `nine-gates.html` | numeric | Nine requirements for joining an international organisation × twelve gates · current reading Nine requirements for joining an international organisation × twelve gates ·  |
| `nine-gates.html` | numeric | The nine-to-gate mapping follows the 2026-11-27 machine mapping; no new gate, no loosened criterion. |
| `our-gaps.html` | numeric | O16 An AAuth-style proof-of-possession binding at request time Not a check Found by reading the OpenID Foundation's AAuth working group announcement (2026-11-24). |
| `outsider-kit.html` | numeric | Re-run this pack yourself — a third-party note Re-run this pack yourself FG-TIDA Paris 2026 · eleven contributions · a note for someone who is not us · generated 2026-11- |
| `outsider-kit.html` | promise | How we will read your result Your result What we record, and what we will not All rows PASS Recorded as a third-party run of this pack on your machine, with the commit an |
| `outsider-kit.html` | design | Some rows FAIL Recorded as a finding against us, with your command and output quoted. |
| `outsider-kit.html` | promise | A FAIL you report costs us more than a PASS you withhold, so please send it. |
| `outsider-kit.html` | numeric | Read test: on 2026-11-29 an external model (DeepSeek-V3, SiliconFlow, separate vendor from our local models) was given only this page and two companion pages. |
| `outsider-kit.html` | numeric | The pack's own honest score so far is 15 PASS and 0 SKIP; in an earlier run three repositories were unreachable from our network and were counted as SKIP, which is why th |
| `overview.html` | numeric | d4-evidence-authorization @ 03dd47e python d4conformance/conformance.py python d4conformance/chain_head.py python d4conformance/error_codes.py python d4conformance/verify |
| `overview.html` | numeric | The four Word documents were format-corrected on 2026-11-28 at 07:15 (v31) and 08:15 (v32) after the Secretariat's template note; claim text unchanged, earlier files stay |
| `overview.html` | numeric | Every figure on this page was produced by us on 2026-11-28 22:42 +0800 and is reproducible with the command shown. |
| `overview.html` | promise | If a command fails on your machine that is our problem, not yours. |
| `overview.html` | numeric | The score, as measured (mean and observed range, n=12) 0 1 2 3 4 5 Purpose 5.0 same for all 12 — nothing measured Usage 2.0 same for all 12 — nothing measured Behavioural |
| `overview.html` | design | A record that reports two passes and one silence is not a two-thirds record; the silence is the finding. |
| `overview.html` | numeric | Every figure on this page was produced by us on 2026-11-28 22:42 +0800 and is reproducible with the command shown. |
| `overview.html` | promise | If a command fails on your machine that is our problem, not yours. |
| `overview.html` | design | Each stage has an entry condition, an exit condition and the silent failure listed under it — that third column is the part a roadmap item can reuse even if it renames ev |
| `overview.html` | design | The two axes: a roadmap that merges evidence quality and authorization validity into one confidence level inherits the failure described in WG2-006. |
| `overview.html` | numeric | WG1-001 (Registry, Evidence, Gates) and WG1-005 (sixteen ways a check passes while nothing is checked) both have text in hand since 28 Nov; both are described on p.5, and |
| `overview.html` | numeric | Every figure on this page was produced by us on 2026-11-28 22:42 +0800 and is reproducible with the command shown. |
| `overview.html` | promise | If a command fails on your machine that is our problem, not yours. |
| `overview.html` | design | text in hand (p.5) WG2-001.txt · bb5d7d0b Four things to record, if the slot yields anything The two axes are separate judgements; a failure on one is not a low score on  |
| `overview.html` | numeric | The README marks the annex not a D4 requirement ; the 32 requirements and the 11 tests are unchanged and both suites were re-run today. |
| `overview.html` | numeric | Fourteen cases: one per step, plus middle deletion, tail insertion, reordering, repeated sequence numbers, empty bundle and missing head, exit 0 only if each fails exactl |
| `overview.html` | design | corpus.py --build writes fourteen cases to disk as data — a bundle plus a pinned expectation each — and corpus.py --grade yours.json scores a verifier somebody else wrote |
| `overview.html` | numeric | Every figure on this page was produced by us on 2026-11-28 22:42 +0800 and is reproducible with the command shown. |
| `overview.html` | promise | If a command fails on your machine that is our problem, not yours. |
| `overview.html` | promise | If a command fails on your machine that is our problem, not yours. |
| `pano-wg0.html` | numeric | What WG0 can test: whether “one not-evaluated blocks a pass” holds as a use-case requirement and a D1 term; if not, which word fails. |
| `pano-wg1.html` | numeric | Read these three: WG1 sheet · flow · lifecycle demo Sources: WG1 briefing 2026-11-27 (D1–D6, non-goals); a22 @ 9a822384; a18 @ 4279a57b. |
| `peers-matrix.html` | numeric | What is genuinely competitive is the delivery form — eleven items at once + one page per group + one command to re-run — and that only counts once an outsider has run it  |
| `remote-brief.html` | numeric | Tomorrow, from a distance FG-TIDA Paris · 30 Nov – 1 Dec 2026 · remote attendance · prepared 2026-11-29 11:16 +0800 Eleven items, four questions for the room, three thing |
| `remote-brief.html` | numeric | 2 · WG1 Will the group fix a stopping rule for withdrawal — a decision by an accountable human after which nothing follows — and accept one not-evaluable check blocking a |
| `start.html` | numeric | Read it in this order and you will have the whole argument: 30 seconds — the three numbers on this screen: 11 contributions, 3+1 groups, 23 cases. |
| `theory-advantage.html` | numeric | fx_md_expired_grant A4 Stage evidence is a slot 12 lifecycle stages, each declares the evidence it must carry. |
| `theory-advantage.html` | numeric | fx_lc_* (12) A5 Party evidence is a slot 10 ecosystem parties; naming one without evidence fails. |
| `theory-advantage.html` | numeric | every fixture note A10 Three Python versions 3.10 / 3.12 / 3.13 all 45/45. |
| `wg-sheet-wg1.html` | design | Every claim below is paired with a command, so the group does not need us on the call to reproduce it, and a reader who disagrees can say exactly which line failed. |
| `wg-sheet-wg1.html` | design | What we have for this group Our item What this group can take, in its own terms How to check it WG1-004 (lifecycle) Five stages — registration, authorisation, operation,  |
| `wg-sheet-wg1.html` | design | Includes a control run where the scanner first passed a visible placeholder, then failed it once the verdict went fail-closed. |
| `wg-sheet-wg1.html` | design | WG1-005 lists sixteen such passes, and WG1-004 gives each stage an exit condition with the failure it leaves behind — the two are meant to be read together, one as the ma |
| `wg-sheet-wg2.html` | numeric | WG2 — take-away sheet WG2 · TAKE-AWAY SHEET WG2 — evidence and authority kept apart, and a gate that leaves a record Paris slot 30 Nov 11:15 CET (18:15 Beijing) · remote  |
| `wg-sheet-wg2.html` | numeric | python -m pytest -q # d4: conformance 14/14, order 14/14, corpus 14/14 node verify_wire.js # second-language reader: 8/8 vectors Every number here was produced by us on 2 |
| `wg0-flow.html` | numeric | Use cases and terms: what is ours to hand over, and what is not Use cases and terms: what is ours to hand over, and what is not WG0 · 001 / 002 / 004 / 056 · written form |
| `wg1-flow.html` | design | Three records, and the sixteen ways a check passes while nothing is checked Three records, and the sixteen ways a check passes while nothing is checked WG1 · 001 / 004 /  |
| `wg1-flow.html` | numeric | Our own scanner scored 80 of 100 on a document with a visible placeholder and still said PASS; fail-closed, it said FAIL. |
| `wg1-flow.html` | design | That failure was ours, reported as it happened. |
| `wg1-flow.html` | numeric | Then we ran the split against our own scanner and it failed the test: 80 of 100, verdict PASS, on a document carrying a visible placeholder. |
| `wg2-flow.html` | numeric | Diagram idiom — box, decision, two branches, one merge — is borrowed from a flow figure in a public FG-TIDA theme thread; the wording, the two-column split, the failure m |
| `wg2-flow.html` | numeric | Drawn on 2026-11-29 00:07 +0800; if a reader finds a step that does not match the suites, that is our error and we will correct the page. |

## 计数

- numeric: **42**
- promise: **10**
- design: **15**
- 合计: 67（与 claims_map.json 的未映射数一致）

## 建议的 P4 判据（替换“claim map ≥80%”）

> **所有 numeric 声明都映射到工件；promise 与 design 单列、不参与覆盖率。**

理由：把“如果命令在你机器上失败，那是我们的问题”算作“未映射声明”，会让一个诚实承诺拉低一个可核对指标——那是指标错了，不是承诺错了。

## 按新口径实测（2026-11-30 01:50）

**页码出处行（provenance）不计入任何一侧**：这类句子写的是“本页图绘于某时/每个数都可由所示命令复现”，是页面元数据，不是关于世界的断言——共 **12** 条。

剔除后：numeric 声明 **163** 条，已映射 **146** 条 → **89.6%**；未映射 **17** 条。

也就是说：**判据改对了，数还是没到。** 剩下 42 条 numeric 要么补工件，要么删句子。
