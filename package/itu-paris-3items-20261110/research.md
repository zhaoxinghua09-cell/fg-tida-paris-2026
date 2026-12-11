# P2 · 全面调研（research）

对象：ITU-T FG-TIDA 巴黎首会贡献件 v0.3（act-content binding + 三术语）
调研日期：2026-11-10 ｜ 口径：一手源回证；无法回证标 NV
来源（References）：ITU 官方页与 Circular DOCX、GitHub 未登录 API/页面、本机构建实测；逐条见下表。

## 一、官方渠道调研（本轮决定性发现）

Circular 179 的 DOCX 正文第 7 段带两个超链接，逐字解出：

> "Contributions should be submitted through the focus group's **GitHub page** [https://github.com/FG-TIDA/] using the applicable ITUT Focus Group contribution template provided on the **dedicated page** [https://github.com/FG-TIDA/spec-template], no later than 23 November 2026."

| # | 主张 | 一手源 | 判定 |
|---|---|---|---|
| R1 | 投稿模板＝`FG-TIDA/spec-template`（Circular 所谓 dedicated page） | Circular 179 DOCX 超链接映射（`tools/docx-links.py` 实测） | 成立 |
| R2 | 投递面＝`https://github.com/FG-TIDA/` | 同上 | 成立 |
| R3 | 截止 2026-11-23；预注册 2026-11-20（现场/远程均强制） | Circular 179 §7 + Key deadlines | 成立 |
| R4 | 正式记录面＝TIDA DataTracker；新工作项流程＝spec-template → DataTracker 表单 | https://fg-tida.github.io/.github/（HTTP 200 实测） | 成立 |
| R5 | DataTracker 当前可达性 | 2026-11-10 实测 `fetch failed`（两网此前亦不可达） | **不可达（NV）** |
| R6 | GitHub issue 不是正式会议投稿入口 | 历史 4 条 "Contribution:" issue（#30/#38/#39/#40）被标 `wontfix`/自关；#5 撤回件亦声明"wrong channel" | 成立（反证） |

## 二、技术调研（property 与既有工作）

| # | 主张 | 一手源 | 判定 |
|---|---|---|---|
| R7 | ToR §3.1/§3.3/§4.3 分别对应术语/用例/信任框架与生命周期 | ToR 公开页 | 成立 |
| R8 | ToR §2 排除 agentic AI protocols / AI governance / Digital ID，并含 A.7 非重复条款 | ToR 公开页 | 成立 |
| R9 | #60 是"enforcement point 在决策时读取的输入，按对象列" | #60 标题与正文（HTTP 200） | 成立 |
| R10 | #59 是 trust control plane 工作流提案（ToR A.2.7） | #59 标题（HTTP 200） | 成立 |
| R11 | #42 是证据分级与授权有效性分离；#43 是证据分级授权裁决 | #42/#43 标题（HTTP 200） | 成立 |
| R12 | PR #15 是 "Provenance of Authority for Agentic AI (originating issue #5)" | PR #15 页面（HTTP 200） | 成立 |
| R13 | 决策记录可被替换（substitution）是真实缺口 | 自建最小例 + 校验脚本实测 | 成立（方法级，非第三方） |

## 三、NV 清单

- NV1：TIDA DataTracker 的可达性与当前表单字段（实测不可达）。
- NV2：spec-template 提交后是否自动获得 TD 编号（未见公开说明）。
- NV3：远程代表是否有提件权（Circular 只写 "including remote participation"）。
- NV4：FG 是否已在会议议程中为 input documents 分配固定议程项。
- NV5：外部 AI 二审回执（进行中）。
- NV6：公开仓库 URL 的可达性（尚未发布，发布后补测）。

## 四、方法说明

- 调研顺序：先查知识库（WeKnora 10 库 6740 条已拉取）→ 再查官方一手源 → 最后才自研脚本。
- 未使用二手摘要当源；Circular 正文由 DOCX 直取，超链接由 rels 映射逐条解出。
- 所有 URL 于 2026-11-10 实测；失败项如实标 NV，未以推测补写。

## 四、一手源复核清单（2026-12-11 本机实测，逐条带日期）

| # | 一手源 | URL | 访问日期 | 实测状态 |
|---|---|---|---|---|
| S1 | Circular 179 落地页 | https://www.itu.int/md/T25-TSB-CIR-0179/en | 2026-12-11 | HTTP 200；English DOCX 55,553 B；Posted 2026-10-19；Document Date 2026-10-05；Access: Public |
| S2 | FG-TIDA 官方 ToR 页 | https://www.itu.int/en/ITU-T/focusgroups/tida/Pages/ToR.aspx | 2026-12-11 | HTTP 200；92,822 B |
| S3 | FG-TIDA/spec-template（投稿模板仓） | https://github.com/FG-TIDA/spec-template | 2026-12-11 | 匿名 clone 成功，HEAD `f739b7d2461ecf963248f004f058f73e4fded26d` |
| S4 | FG-TIDA/themes（主题提案仓） | https://github.com/FG-TIDA/themes | 2026-12-11 | 匿名 clone 成功，HEAD `95402c08a65e33e748bf7c332870ec96b04bcb1b` |

口径：以上仅证明“源可达且内容在某日期如此”，不证明其后的变化；任何引用须连同访问日期一起使用。
