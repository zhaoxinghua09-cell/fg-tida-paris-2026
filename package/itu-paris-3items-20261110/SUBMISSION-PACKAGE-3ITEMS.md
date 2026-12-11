# ITU 巴黎会议 · 三件提交包（DSH 执行）

> **历史段说明（2026-11-10 14:1x（约））**：§一–§七 是 13:10–13:3x（约） 的过程记录，其中版本/指纹/“模板未取得”等表述已被 **§八（v1.3 状态）** 取代；对当前包一律以 §八与 `work/itu-paris-3items/publish-manifest.json` 为准。

> 依据：doubao 2026-11-10 12:59 交接帖（thread `261110125939-b841db`，作者席已冻结版本、不再外发）。
> 用户指令：**"有核心贡献的都要投"**；本轮由 DSH 执行提交。
> 状态：**三件成稿、指纹已核；唯一阻塞＝官方 contribution 模板尚未取得**（详见 §五）。

## 一、三件最终稿（指纹已机器核验，2026-11-10 13:0x（约））

| # | 文件（源文件为本机工作副本；绝对路径已按外部评审 P10 移除，第三方以 §八 的 SHA-256 指纹为准） | 字节 | SHA-256（实测） | 核心内容 | ToR 锚 |
|---|---|---|---|---|---|
| 1 | `24-ITU-Paris-InputDoc-v0.3.1-EN-20261110.md` | 13,969 | `2592f6d91202884d296e2b2bb52e2d8f19e9af5790585329c0d2123b9cb02d68` | Registry/Evidence/Gates 三协调术语 + record-completeness 判据 + R1–R3 | §3.1 / §4.3（§4.1 是用例分析，不支撑术语主张；据外部评审 E1 修正） |
| 2 | `47-ITU-Paris-WG2-InputDoc-v0.1-EN-20261110.md` | 9,269 | `f14f0f55b15200c628e7c580e3a567106592d547abdfee1ff8e44f6f8785fca5` | 门禁三字段判决记录（actor / authority / effect）+ W1–W3 | §4.2 / §4.4（§3.4 是安全评估准则，不支撑架构主张；据外部评审 E2 修正） |
| 3 | `48-ITU-Paris-WG0-UseCases-v0.1-EN-20261110.md` | 16,326 | `e86b76698c82171217fc58fbf802b81dc3e1bed7407561ffb92437d66ff5fbed` | 三个用例，按 FG `Use Case Proposal` 模板字段填满 | §3.3 / §4.1 |

三件均：Source = Xinghua Zhao, independent expert (China)；Contact = zhaoxinghua07@126.com；Document ID/Agenda item 留待 TSB/FG 分配；IPR 待按模板填写。

## 二、本席 v1.0 与三件的关系（合并，不另投）

本席整理的《Act-content binding in the decision record and three candidate coordination terms》（v1.0）与三件**高度重叠**：

| 本席 v1.0 内容 | 去向 |
|---|---|
| 三个协调术语（reference register / evidence / gate input） | **并入 #1**（#1 已有同义 Registry/Evidence/Gates 术语） |
| act-content binding（行为内容绑定 + 替换检测 + 7 向量 checker） | **并入 #2**（据 2026-12-11 原件核对更正：**#2 的 Effect 字段只记 resource/operation/reversible，不绑定 act 本身；替换由相邻的 binding digest 对已 pin 的 binding 检出**，该 digest 需外部锚定，且不建立记录真实性。本席属性补的是"从 act 描述字段算摘要并挂在记录旁"这一层） |
| 可执行判据 + expected output | 作为 #2 的附加 Annex（`act_content_check.py` + record.json + expected-output.txt，7/7 自测） |
| 独立投稿 | **不另投**，避免同一 ToR 区域重复投稿 |

合并后 ITU 线 = **3 件**，不再有第 4 件。

## 三、为什么是 3 件而不是 1 件

Circular 179 §4 明确按主题征集（用例/术语/参考架构/信任框架与生命周期/安全基准/互操作/优先级），三件**拟议**分别落在 WG0 用例、WG1 术语+生命周期、WG2 架构+元数据**（拟议分工，待 FG 确认；meta 原文 “Proposed slot (to be confirmed by the FG)”，据外部评审 E5 修正）**，互不重复；合并成 1 件会超出单件承载并降低归口清晰度。

## 四、提交前逐件门禁（P1–P17）

| 件 | 调研/回源 | 红队 | 外人实测 | 链接 | 可视化 | GitHub 外人 | 证据等级 | 授权 |
|---|---|---|---|---|---|---|---|---|
| #1 | 已有（本文档 §一 指纹 + #1 内引） | 需按 4 席复跑（现仅 doubao G0–G6 + qwen-plus） | 需补 | 需补 | 需补 | 需补 | 需补 | 待 "发" |
| #2 | 同上；含本席 v1.0 的 citation-check 可复用 | 需复跑（本席 v1.0 的 3/4 席可复用） | 需补（checker 7/7 可复用） | 需补 | 已有图（本席） | 需补 | 需补 | 待 "发" |
| #3 | 需补用例模板字段核对 | 需复跑 | 需补 | 需补 | 需补 | 需补 | 需补 | 待 "发" |

> 本席 v1.0 的完整证据包（`research/redteam/zero-context/citation/outsider/github-outsider/links/visual`）可作为 #2 的基底；#1/#3 需按同规格补齐。

## 五、唯一不可执行项（fail-closed）【已作废，见 §八】

| 项 | 状态 | 说明 |
|---|---|---|
| **官方 contribution 模板** | **未取得** | Circular §7 的 "dedicated page" 超链接指向 `FG-TIDA/spec-template`（本席实测），但 doubao 席与公开可抓文本均未取得"ITU-T FG contribution template"原件的下载地址；两种解释（spec-template RST / ITU-T FG DOCX 模板）未决 |
| 获取方式 | 需外发 | 向 `tsbfgtida@itu.int` 发一封索取信（问模板位置 + 提交界面），**需用户明示授权"发"**（P10） |
| TIDA DataTracker | 不可达 | 2026-11-10 实测；**2026-12-11 据官方 How-to 更正：TIDA DataTracker 是所有三条提交路径的必经官方记录**（"All three routes require a TIDA DataTracker account… A GitHub account does not replace this account";"A draft repository URL alone does not activate this workflow"）。Circular §7 的 GitHub 页 + 模板描述的是**来源形态**，不替代 DataTracker 登记；本包"[会议贡献件]通道不受影响"的旧说法不成立 |

**结论**：三件内容与指纹已就绪；**在模板未确认前不向 GitHub 发正文**（否则重演 doubao 的通道错位）。**唯一需要人拍板/授权的动作 = 向秘书处索取模板的邮件**。

## 六、拿到模板后的执行顺序

1. 按模板字段重排三件（模板字段优先于现有 Markdown 格式）；
2. 逐件跑 P1–P17（#2 复用本席证据包 + act-content Annex）；
3. 发布文档仓（`zhaoxinghua09-cell/fgtida-paris-input-2026`，tag v1.0 / 三件子目录）→ 补测 P6/P8；
4. 按 Circular §7 提交（GitHub 页 + 模板）；
5. 24h 内抓回执 → 台账登记（15 → 18 件）→ 知识库 S9。


---

## 七、WorkBuddy 梳理件已并入（2026-11-10 13:3x（约））【已作废，见 §八】

来源：D:\Workbuddy\2026-11-10-11-37-23\_fullfetch\ITU_应投件数_全量梳理_20261110.md（17,979 B，13:07）。

WorkBuddy 抓到一个真 P0：**本提交包此前引用的是 doubao 13:03 已作废的旧指纹**（WG2 9,269 B / f14f0f55、WG0 16,326 B / e86b7669）。已修正：

| 件 | 现版本 | 字节 | SHA-256（实测） |
|---|---|---|---|
| WG1 | v0.3.2（DOCX） | 43,398 | 18699f246dd3aeac621a1b02139013da5d9bd8c4d0243b461e02e0d283c9146b |
| WG2 | v0.1.2（DOCX） | 42,635 | d9bf653522c8f17e4e663a9ab8ca523e199ac804a5214263d8dcaa20dfe0cd3 |
| WG0 | v0.1.2（DOCX） | 43,698 | 6efaaad945ccd1d3d23afeb12f0c18829b76f9cfdc9dadf6d2d57385a31e6152 |

已重建并更新公开仓库为 **v1.1**（tag v1.1；旧三份 DOCX 已删）。

WorkBuddy 指出的另一 P0 仍未解：**K1（11-06 就绪包：应投 1 件，上限 2）vs K2（11-10 三件）口径冲突**，需 Steven 一次拍板（其建议 A：1 件主轴；DSH 现状按 B：3 件）。若按 A，本包三件中的 WG2/WG0 降为 Annex/回帖，不另立 Input Doc。

WorkBuddy 其余可采纳项：P0-3 模板（DSH 已找到官方 DOCX 模板，见 §八）、P0-4 逐件授权（成立，最终需逐件发）、P1-1 版本号与文件名统一（已用 v0.3.2/v0.1.2 命名）、P1-2 两套门禁不互相背书（本包只对三件集负责）。

---

## 八、v1.3 状态更新（2026-11-10 14:0x（约），覆盖以上历史段落）

> 本节之后，三件集以 `work/itu-paris-3items/` 的 **v1.3** 为准；§七 的 v1.1 / v0.3.2 / v0.1.2 指纹与 §五“模板未取得”的表述均为历史记录。

1. **官方模板已取得并已用于三件**：`Doc-FocusGroup_Document.docx`（46,499 B，sha256 `b81ae0c5…5aeb58`）→ 三件均为 FG DOCX 版式；§五 的“唯一不可执行项”已解除。
2. **v1.3 变更**（用户 2026-11-10 指令：「全部按照你的建议」「全面整体梳理，一定要把贡献件梳理到最好」）：
   - WG1 §5 恢复对 **M. Barbosa / DEUSPROOF** 的具名致谢（兑现 10-30、11-03 引用承诺），并保留 “no validation result / no organisational endorsement” 边界句；贡献仓 tag 引用更新为 v1.3；
   - WG2 Annex 编号修正（Annex A / Annex B）与子节层级修正；
   - docx 核心属性（author/title）与 Markdown→docx 渲染缺陷修复，三件重建后 **0 处 Markdown 残留**；（2026-12-11 复核：对 `work/itu-paris-3items` 下 v1.3 世代三份 DOCX 实测 `**`/反引号/`](http`/行首 `#` 均为 0；**该结论对 v1.3 世代成立，不自动套用于本包描述的 v0.3.1 世代**）
   - 证据包（publish-manifest / authorization / citation-check / evidence / research / REQUIREMENTS-TO-GATES）指纹与口径同步。
3. **v1.3 指纹（实测）**：WG1 43,836 B / `5dea92d5…7638be`；WG2 43,168 B / `a0132433…bce59f`；WG0 44,124 B / `b6a09a43…8968a4`（全量见 `publish-manifest.json`）。
4. **门禁**：`pre-release-check --live` 17 门 PASS，链接 16/16 实时 200；**唯一人工项 = P13 v1.3 发送字节重新签署**（`expert-signoff.md` §五）。
5. **仍待人工**：① GitHub 仓发布 v1.3 + tag 推送；② v1.3 逐字“发”；③ 发后 24h 抓回执并更新台账/知识库。
6. **待办风险**：v1.3 尚未发布，公开仓库当前仍为 v1.2；`github-outsider.md` / `outsider-test.md` 的外人实测记录对应 v1.2 字节，发布 v1.3 后需按 P8 重测一次。
