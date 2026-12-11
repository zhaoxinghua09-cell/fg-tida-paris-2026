# P11 · 回源核验（citation-check）

对象：贡献件 v0.3 ｜ 核验日期：2026-11-10 ｜ 每行：主张 → 一手源位置 → 原文/事实 → 判定

| # | 主张 | 一手源 | 原文 / 事实 | 判定 |
|---|---|---|---|---|
| 1 | 投稿经 FG GitHub 页 + ITU-T FG contribution template，截止 23 Nov | Circular 179 DOCX §7（2026-12-11 本机逐字核对） | "Contributions should be submitted through the focus group's GitHub page using the applicable **ITU-T** Focus Group contribution template provided on the dedicated page, no later than 23 November 2026."（原引用把 ITU-T 误写成 ITUT，已改） | 成立（**H2 关闭**） |
| 2 | "dedicated page" = `FG-TIDA/spec-template` | Circular 179 DOCX 超链接（`tools/docx-links.py` 解 rels） | 链接文字 "dedicated page" → `https://github.com/FG-TIDA/spec-template` | 成立 |
| 3 | "GitHub page" = `https://github.com/FG-TIDA/` | 同上 | 链接文字 "GitHub page" → `https://github.com/FG-TIDA/` | 成立 |
| 4 | 预注册 20 Nov，现场/远程均强制 | Circular 179 Key deadlines + §9 | "20 November 2026 — Pre-registration via online form"；§9 "mandatory for both in-person and remote participation" | 成立 |
| 5 | Circular 落款日期 | DOCX 表格单元格（docx XML 解析） | "Geneva, 8 October 2026" —— 2026-12-11 本机下载 DOCX（55,553 B，与官方页显示字节数一致）后从 `word/document.xml` 的连续 run 还原；网页 Posted 2026-10-19；页面 Date 2026-10-05 | 成立（**H2 关闭**，三层日期并列） |
| 6 | ToR §2 排除项 | ToR 公开页 §2 | "Agentic AI protocols / AI governance / Digital ID …" | 成立 |
| 7 | ToR §2 含 A.7 非重复条款 | ToR 公开页 §2 | "…particular attention will be paid to the A.7 clause « The subject is not already addressed by work underway in ITU-T study groups or other focus groups… »" | 成立 |
| 8 | ToR §3.1 术语 / §3.3 用例 / §4.3 信任框架与生命周期 | ToR 公开页 | 三节标题与正文逐字匹配 | 成立 |
| 9 | themes#60 标题 | GitHub issue #60（200） | "[Joint: WG2 + #59] Inputs the enforcement point reads at decision time, by object" | 成立 |
| 10 | themes#59 标题 | GitHub issue #59（200） | "[Theme] Agentic AI trust control plane (working group proposal, ToR A.2.7; seeded by #18, open to #5, #41, #42)" | 成立 |
| 11 | themes#42 标题 | GitHub issue #42（200） | "Evidence Grading for Verifier Decisions: Separating Evidence Quality from Authorization Validity" | 成立 |
| 12 | themes#43 标题 | GitHub issue #43（200） | "Contribution: Evidence-Graded Authorization Verdicts for Agentic AI (refined from themes#42)" | 成立 |
| 13 | PR #15 标题 | GitHub PR #15（200） | "Provenance of Authority for Agentic AI (originating issue #5)" | 成立 |
| 14 | themes#5 标题 | GitHub issue #5（200） | "[Theme] Provenance of Authority for Agentic AI" | 成立 |
| 15 | 撤回件状态 | wg1-cdra-charter #5（API 200） | "RETRACTED: Paris input contribution (posted in the wrong channel)"; state=closed; closed_at 2026-11-10T04:34:22Z | 成立 |
| 16 | A.7 现行版本 | ITU-T 页面（200） | "A.7 (08/24) … In force" | 成立 |
| 17 | DataTracker 可达性 | 2026-11-10 实测 | `fetch failed` | **不成立（NV）** |
| 18 | 本文档公开仓库可达性 | 未发布 | 404 预期 | **NV（发布后补）** |
| 19 | 校验脚本自测 | 本机实跑 | 7/7 PASS，exit 0 | 成立（本机实测） |

## 判定汇总

- 成立：16 条
- 不成立/NV：2 条（#17 DataTracker 不可达；#18 仓库未发布）
- 无"未标 NV 的推测"；无二手摘要当源。

### 2026-12-11 追加：Circular 179 §4 主题清单逐字核对（**H1 关闭**）

本机下载同一 DOCX 后，§4 原文为：

> "Contributions to the first meeting are sought to help define the Focus Group’s working structure, strategics, leadership and advance its initial programme of work. Further, participants are invited to submit proposals on **use cases and requirements, terminology, reference architectures for identity, delegation, trust and agent discovery, trust frameworks and lifecycle assurance, interoperability mechanisms for digital identity and credentials, security criteria and benchmarks, and standardization priorities**. Proposals for additional themes and deliverables are also welcome."

对照我们的表述“用例/术语/参考架构/信任框架与生命周期/安全基准/互操作/优先级”：**七类都在原文里**；原文顺序是“互操作”在前、“安全基准”在后，我们的转述顺序相反，已在此更正。
