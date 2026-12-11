# P11 · 回源核验（citation-check）

对象：贡献件 v0.3 ｜ 核验日期：2026-11-10 ｜ 每行：主张 → 一手源位置 → 原文/事实 → 判定

| # | 主张 | 一手源 | 原文 / 事实 | 判定 |
|---|---|---|---|---|
| 1 | 投稿经 FG GitHub 页 + ITU-T FG contribution template，截止 23 Nov | Circular 179 DOCX §7 | "Contributions should be submitted through the focus group's GitHub page using the applicable ITUT Focus Group contribution template provided on the dedicated page, no later than 23 November 2026." | 成立 |
| 2 | "dedicated page" = `FG-TIDA/spec-template` | Circular 179 DOCX 超链接（`tools/docx-links.py` 解 rels） | 链接文字 "dedicated page" → `https://github.com/FG-TIDA/spec-template` | 成立 |
| 3 | "GitHub page" = `https://github.com/FG-TIDA/` | 同上 | 链接文字 "GitHub page" → `https://github.com/FG-TIDA/` | 成立 |
| 4 | 预注册 20 Nov，现场/远程均强制 | Circular 179 Key deadlines + §9 | "20 November 2026 — Pre-registration via online form"；§9 "mandatory for both in-person and remote participation" | 成立 |
| 5 | Circular 落款日期 | DOCX 信头 | "Geneva, 8 October 2026" | 成立（文档日期；网页 Posted 2026-10-19；**页面 Date 2026-10-05**，2026-12-11 本机实测 https://www.itu.int/md/T25-TSB-CIR-0179/en 三层并列） |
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
