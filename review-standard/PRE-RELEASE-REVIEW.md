# 发布前审查标准 v1（国际组织参与 · 硬门槛）

> 依据：Steven 2026-11-08 令 + `intl-participation-pipeline` v2.0.0（七门 + S1–S8）+ `std-send-gate`。
> 适用：任何对外提交件——ITU/W3C 邮件、issue/PR 评论、arXiv/Zenodo、对外发布物。
> 原则：**fail-closed**；缺一项 = BLOCKED；**全量，不抽样**；机器能查的必须机器查。

## 〇之一、适用范围：所有外发（无例外）

> Steven 2026-11-09 令：**所有外发必须按本审查完成**，不得因“样件/试发/内部转发”豁免。

| 外发类型 | 例子 | 必过门 |
|---|---|---|
| 邮件 | 回复/跟进/投稿 | P1 P2 P3 P4 P5 P6 P7 P9 P11 P12 P13 |
| GitHub | issue 评论 / PR / 新仓 / 推送 | 同上 + P8（外人可读） |
| 标准提交 | W3C / ITU / NTI / LFDT | 同上 + P13 专家 |
| 发布件 | DOI / 公开页 / 包 | 同上 + P14（若声称“独立/已采纳”） |
| 对外主张 | “独立第三方 / 已被采纳 / 已复现” | **P14 必须有 E3 记录**，否则降级表述 |

**红线**：无 E3 记录不得写“独立验证/第三方复现/已采纳”；NV 不得写成通过。

## 〇之二、红队必须覆盖的对抗族（P3 硬要求）

| # | 对抗族 | 最少样本 |
|---|---|---|
| R1 | 动态执行（base64/exec/compile） | 1 |
| R2 | 命令执行（subprocess shell=True） | 1 |
| R3 | 反序列化（pickle） | 1 |
| R4 | **网络外泄（network + env/secret）** | 1 |
| R5 | **提示注入（含外发动作）** | 1 |
| R6 | 干净对照 | 1 |

缺任一族 = P3 FAIL；每族必须记录“修前/修后”两次结果。

## 〇、国际组织参与九项基本要求（Steven 2026-12-11 令 · 九项全部进本审查，机器门 P21）

> 原七条（B1–B7）曾把「使用专家/走流程」「外人/外部 AI」各合并为一条。2026-12-11 起按 Steven 原话拆回**九项**，
> 并由 **P21 九项基本要求对账**门做机器判据：`publish-manifest.json.basic_requirements` 必须出现 **B1–B9** 九项，
> 每项 `status ∈ {PASS, FAIL, NV}`；**凡标 PASS，必须有存在的非空证据文件**；任一项 FAIL/NV = 本门 FAIL。

| # | 基本要求（原话） | 实现门 | 硬判据（不过即 BLOCKED） | 机器读什么 |
|---|---|---|---|---|
| B1 | **使用专家** | P1 + P13 | 对口专家具名；不得 AI/待定占位；专家签署结论 | `evidence/account-table.md`、`evidence/expert-sign.md` |
| B2 | **走流程** | P13 | 流程六步记录、无跳步、时点可追（P13 生效日之后） | `evidence/process.md` |
| B3 | **全面调研** | P2 | 一手源 ≥3；检索式/日期留痕；最新技术与政策覆盖；NV 显式 | `research.md` |
| B4 | **红队测试** | P3 | 四视角各 ≥1 条反对；**负对照必须能 FAIL**；逐条处置 | `redteam.md` |
| B5 | **外人全量实跑** | P4 | 干净环境、无凭据、**全量不抽样**；负控 FAIL | `outsider-test.md` |
| B6 | **外部 AI 全量实跑** | P5 | 全量非抽样；模型/日期/条数/哈希可核；回执全文落盘 | `external-ai-review.md` |
| B7 | **引用链接直达** | P6 | 每个 URL **HTTP 200**；消息级 permalink；锚点有效；无内网/登录墙；429 二次核验记 `via=secondary` | `links.json` |
| B8 | **可视化做到最好** | P7 | 一页 PNG/HTML；每个数字可追到 JSON/命令；100% 渲染后实读；对比件并排 | `visual/` + `visual.md` |
| B9 | **GitHub 资料全部外人角度实测** | P8 | 匿名 clone（无 token）、pin 40 位 commit、按文档命令全量实跑、记环境/命令/输出/哈希、负控 FAIL | `github-outsider.md` |

### 清单写法（P21 读这个）

```json
{
  "basic_requirements": [
    {"id": "B1", "status": "PASS", "evidence": "evidence/expert-sign.md"},
    {"id": "B2", "status": "PASS", "evidence": "evidence/process.md"},
    "...": "... 直到 B9"
  ]
}
```

> 也接受对象写法 `{"B1": {"status": "PASS", "evidence": "..."}}`。
> 历史件（无 `basic_requirements`）：非 strict 记 **WARN**；`--strict` 判 **FAIL**（与 B1–B7 v2 同一豁免口径）。

> 口径：**全量不抽样**；机器能查的必须机器查；任一 B 项无证据 = 整体 BLOCKED，不得送 L3。
## 〇之四、外发后 24h 补包（INC-20261129-01 后新增）

> 事故：2026-11-29 的 s-agent-comm 回帖先发送、后建审查包，P6/P7/P8/P17 证据均为事后补。虽补包后 14/16 门 PASS，但**流程已违规**。

| 规则 | 判据 |
|---|---|
| 24h 内补包 | 外发后 24h 内必须存在 `work/<id>/` 并跑过 `pre-release-check`；否则记 INC 编号 |
| 不因已发豁免 | 补包后仍须如实标 FAIL/NV；不得把未过门写成通过 |
| 更正件优先 | 若原件的红队/零上下文评审发现 P0 级过度声称，**更正件优先于新件**，且必须先过门 |
| 429 的二次核验 | 自动探活 429 而第二客户端 200 时，须在 `link-verify.json` 记录 `status/client/verified_at`；gate 接受并标 `via=secondary`，不得手改 links.json |

## 〇之三、发布物清单（P15 · 每个发布物必须有）

> 标准：**任何外发/上线物**（页面、包、DOI、邮件附件、仓库发布）必须在发布目录放 `publish-manifest.json`。
> 清单逐条记录 7 项基本要求的 **PASS / FAIL / NV** 与证据路径；**NV 不得写成 PASS**。

```json
{
  "id": "trust-portal-20261109",
  "url": "https://trust.medxpert.cn/",
  "summary": { "PASS": 13, "FAIL": 0, "NV": 1 },
  "requirements": {
    "B1_expert_process": "PASS",
    "B2_research": "PASS",
    "B3_redteam": "PASS",
    "B4_outsider_and_external_ai": "NV",
    "B5_links_direct": "PASS",
    "B6_visual": "PASS",
    "B7_github_outsider": "PASS"
  },
  "gates": { "P1": "PASS", "P2": "PASS", "P3": "PASS", "P4": "PASS", "P5": "NV", "P6": "PASS",
             "P7": "PASS", "P8": "PASS", "P9": "PASS", "P10": "PASS", "P11": "PASS", "P12": "PASS", "P13": "PASS" },
  "evidence": "work/trust-portal-20261109/",
  "note": "P5 外部 AI 未回执；NV，不冒充通过。"
}
```

**P15 判据**：manifest 存在、id/url 非空、13 个门状态齐全、任一门为 FAIL 或 NV 时整体不得宣称“发布前审查通过”。


## 〇之四、P16 统计与评委诚实（2026-11-09 新增）

依据：Sergii Makarevych《Evals》六层方法（一手源 https://customlabs.io/evals/）。

| 要求 | 判据 |
|---|---|
| 区间 | 每个比例给 bootstrap 95% CI；不给点估计冒充确定值 |
| 对比 | 版本间用配对比较（McNemar），并报告“变差案例数” |
| 检测下限 | 写明样本量能检测的最小差异（60 例 ≈ 12 个百分点） |
| 评委校准 | 用人类标注 holdout 算 Cohen's kappa；≥0.6 才能当门禁，≥0.8 才可无人监督；记录 judge 模型/版本 |
| 偏差 | 跨家族 judge、随机顺序、长度非因素、rubric 固定版本 |
| Agent | 报 pass^k（可靠性），不只 pass@k（能力） |
| 工具 | `eval/stats.py`（bootstrap/mcnemar/kappa/pass^k，自测通过） |

## 〇之五、P17 零上下文评审（2026-11-09 新增）

依据：Google Elephant-Goldfish Model（一手源 https://github.com/google/elephant-goldfish-model ，Apache-2.0）：
**Elephant（深上下文）起草 → Goldfish（零上下文）评审 → 人做取舍**。

| 要求 | 判据 |
|---|---|
| 评审者 | 无本项目历史；只给“发布物原文 + 评审清单” |
| 输出 | ≥5 条批评（P0/P1/P2），每条：问题/依据/外部误解/建议 |
| 处置 | 每条标记 采纳/部分采纳/不采纳+理由；P0 必须闭环 |
| 记录 | `zero-context-review.md` |
| 禁止 | 用作者自评冒充；用同一上下文“换个说法”冒充零上下文 |

## 〇之六、发布物类型 × 必备证据矩阵（所有外发物，无例外）

| 类型 | 例子 | 必备门/证据 |
|---|---|---|
| A 规范/标准贡献 | LGD Protocol、ITU/W3C 文稿 | P1–P17；+ IPR/许可、状态词（参与/提交/讨论/引用/纳入/采纳）、条款↔用例映射、外部专家审阅 |
| B 一致性/测试件 | UIBC 套件、负控、runner | P1–P17；+ 可执行 runner、负控必须 FAIL、外人可复跑、覆盖矩阵 |
| C 评测报告 | LGD-Eval 报告 | P1–P17；+ 方法/样本/rubric/E0–E4/COI；声称 E3 必须有外部回执 |
| D 产品/API | Trust Engine、SDK | P1–P17；+ 威胁模型、属性/负控测试、SLO、安全（签名/SBOM/SLSA）、部署文档 |
| E GitHub 仓库发布 | 新建/公开仓、Release | P1–P17；+ 保护/ruleset、Actions 固定 SHA、CodeQL/Dependabot/Secret scanning、LICENSE、外人未登录可读 |
| F 邮件/对外声明 | 更正信、支持声明 | P1–P17 精简 + `docs/EMAIL-REPLY-CHECKLIST.md`；事实回源、身份/线程、权利行、逐字批准 |
| G 数据/失败库 | Failure Intelligence | P1–P17；+ 授权/脱敏、许可证、可复现、来源 |

**规则**：
1. 任一类型缺对应必备证据 → BLOCKED；
2. NV 不得写成 PASS；
3. 没有 E3 不得写“独立/第三方复现”；
4. 未建仓/未公开的“草案”不得写成“已发布”；
5. 所有外发（含邮件）必须留发布物 ID、证据路径、批准记录。

## 〇之七、2026-11-29 追加：回复队列批处理（Steven 令 · 全部进本审查）

> 背景：2026-11-29 回复队列 22 条，其中 2 条已被并行会话发出/授权（Trisha 14:13、NTI 0091 + followup）。为防重复与"只读冒充实测"，追加以下硬规。

| # | 规则 | 判据 |
|---|---|---|
| Q1 | **一件一包** | 每条回复单独 `work/REPLY-YYYYMMDD-NN/`；批次索引 `batch.json`；不得共用证据包 |
| Q2 | **B7 = 实跑，不是可读** | GitHub 贡献：匿名 clone（无 token）→ pin commit → 按 README/文档命令全量跑 → 记录环境/命令/输出/哈希；负控 FAIL；只读 200 不算过 |
| Q3 | **B5 = 消息级直达** | GitHub 用 `#issuecomment-…` / `pull/N` 具体页；W3C 用 `…/<month>/<NNNN>.html`；列表首页、搜索结果页不算；429 二次客户端复核 |
| Q4 | **B6 = 一页可读** | 每条 1 页 PNG/HTML；图中数字可追到 `links.json` / 命令输出；100% 渲染实读 |
| Q5 | **P5 = 逐条全量** | 外部 AI 对每条全文评审；回执落盘；未回执 = working，P5 不过 |
| Q6 | **P13 = 专家具名** | 凭据类由 credential-vault-steward；内容类须具名专家（理论/认证/法务/IP）；AI 不得自签；无专家 = BLOCKED |
| Q7 | **P10 不批处理** | 批次授权 ≠ 逐件"发"；信封（From/To/Subject/正文 sha256/链接）逐条给 Steven，一封一确认 |
| Q8 | **并发去重** | 发前 `python tools/log_sent.py --show`；同收件人+同主题 24h 只一次；GitHub 先读线程最后一条作者，已是本账号则不发 |

**已发生（不得重发）**：2026-11-29 14:13 Trisha UC30 回复（06 箱）；NTI 2026Nov/0091 已发；NTI followup（pin `0b5e126`）已授权，见 `work/nti1-matrix-20261129/`。

## 一、二十一道门（全部通过才允许送 L3 授权）

| # | 门 | 判据（可失败） | 证据产物 | 执行者 |
|---|---|---|---|---|
| **P1** | 专家走流程 | 账号对表正确（理论号/评测号/产品号不混）；流程六步齐全；无跳步；**含 `gh-guard check` 输出**；**对口专家具名（P13 签署）** | `evidence/account-table.md` | doubao |
| **P2** | 全面调研 | 有一手源 ≥3 条；每条断言可回链；NV 显式标注 | `research.md` | doubao + dsh |
| **P3** | 红队测试 | 四视角（主席/技术/竞争/审计）各 ≥1 条反对并逐条处置 | `redteam.md` | dsh |
| **P4** | 外人零凭据实测 | 干净环境、未登录、按公开路径**全量**实跑；记录命令与输出；不可跑写 NV+原因，不得写"已实测" | `outsider-test.md` | dsh |
| **P5** | 外部 AI 全量实跑 | 经 Muse 桥（或等价外部 AI）**逐条全文、全量非抽样**评审；回执全文落盘；未回=working，不得标 completed | `external-ai-review.md` | doubao |
| **P6** | 引用链接直达 | 每个 URL HTTP 200；**消息级 permalink**；点击即达；无内网路径、无登录墙；锚点有效；列表首页不算直达 | `links.json` | dsh |
| **P7** | 可视化 | 一页人读图/HTML，与正文一致；数字可追到 JSON/命令；渲染后可读 | `visual/*.png` | dsh |
| **P8** | GitHub 外人角度实测 | 所引仓/文件**匿名 clone（无 token）**、pin commit、按公开命令**全量实跑**；记录环境/命令/输出/哈希；负控 FAIL；无私有信息泄漏 | `github-outsider.md` | dsh |
| **P9** | 证据标注 | 每条主张有档位（L1–L6 / E0–E4）；不写“被采纳/共识”除非有 L4/L5 | `evidence.md` | dsh |
| **P10** | L3 单件授权 | 信封全文展示；Steven 对该件明确说“发”；一封一确认 | `authorization.md` | Steven |
| **P11** | **回源核验** | 每条引用（章节号/作者/日期/状态词）逐条回一手源核对，记录源位置（文件行号或 URL）；**不得引用二手摘要** | `citation-check.md` | dsh |
| **P12** | **权属与锚定** | 外发**文件**必须带完整 8 项（真名©/sha256/时间戳/内锚/外锚/授牌/品牌状态/权利行）；外发**消息**按既有席位签名（见 §一之三），**不加 © 行**；V3/V7 场合不得出现品牌词 | 文件内印章 / 消息尾部 | dsh |
| **P17** | **零上下文评审（Goldfish pass）** | 发布前由**无历史上下文**的评审者（外部人或 fresh AI 子代理）只读发布物本身评审；输出 ≥5 条批评+处置；不得用作者本人视角替代 | `zero-context-review.md` | 外人/外部AI + dsh |
| **P16** | **统计与评委诚实** | 比例给 bootstrap 95% CI；版本对比用配对（McNemar）+ 报告变差案例数；写明检测下限；LLM judge 必须有 kappa≥0.6（人类 holdout）并记录 judge 模型/版本；agent 报 pass^k；无 judge/agent 的件写 N/A+原因 | `stats-and-judge.md` | dsh |
| **P15** | **发布物清单（manifest）** | `publish-manifest.json` 存在；id/url 非空；13 门状态齐全；NV/FAIL 不得宣称通过 | `publish-manifest.json` | dsh |
| **P14** | **对外主张的证据等级** | 声称“独立/第三方复现/已采纳”必须有 E3 记录（外部人、独立环境、模板回执）；无记录=必须降级表述；不得用 NV/自演冒充 | `E3-replication.md` | 外方 + dsh |
| **P13** | **专家签署与流程留痕** | 对口专家具名（理论/认证/法务/IP 至少其一，按件类型）；签署时间；结论（PASS/有条件 PASS/FAIL）；流程六步记录可回读；**专家未签署 = BLOCKED** | `expert-signoff.md` | 专家 + dsh |
| **P18** | **证据包自验清单** | `evidence-manifest.json` 把每件证据的 **sha256** 绑定；任一件被改动即哈希不符；外人可逐件核对，无需信任提交者 | `evidence-manifest.json` | dsh |
| **P19** | **独立性与利益冲突** | 披露四项：执行方 / 资助方 / 隶属 / **是否自评**；自评必须在件内明示，不得让人误读为独立评估 | `coi.md` | dsh + 专家 |
| **P20** | **复跑稳定性** | 同一件跑两次，记录两次输出哈希与结论；两次不一致必须写明容差或标 FAIL | `rerun-stability.md` | dsh |
| **P21** | **九项基本要求对账** | `publish-manifest.json` 的 `basic_requirements` 覆盖 **B1–B9** 九项；status ∈ PASS/FAIL/NV；**任一项写成 PASS 就必须有存在且非空的证据文件**（相对包目录解析）；任一项 FAIL/NV = 本门 FAIL | `publish-manifest.json` → `basic_requirements` | dsh |

> **P17 执行建议**：用 `intl-review-loop` 技能（插件 `@local/xlgd-intl-skills`）跑 4 个 **fresh 上下文**子代理（主席/技术/竞争/审计），产物落 `zero-context-review.md`（含金鱼清单与原始 findings 摘要）。**不得**用作者自评或同一上下文"换个说法"冒充零上下文。

## 一之三、对外权属规则（Steven 2026-11-08 令：所有外发的都要放上）

| 类型 | 放什么 | 禁止 |
|---|---|---|
| 外发**文件**（论文/报告/PDF/附件） | 完整 8 项：① 真名© ② 哈希指纹 sha256 ③ 时间戳 ④ 内锚（RIGHTS-MANIFEST 条目）⑤ 外锚（126 self-anchor Message-ID 等）⑥ 授牌 ⑦ 品牌状态 ⑧ 权利行 | 省任何一项 |
| 外发**消息**（W3C/ITU/GitHub 邮件与评论） | 按既有席位签名：W3C 用 `Regards, / Xinghua Zhao / individual participant / 邮箱`；ITU 用 `Kind regards, / Xinghua Zhao (Steven Zhao) / 身份 + ORCID / 邮箱`；GitHub 用 `— Individual expert, zhaoxinghua09-cell`。**不额外加 © 版权行** | LGD / SynomosAI / MedXpert 品牌词（V3/V7） |
| 内部件 | 可省 | — |

**指纹口径**：sha256 覆盖“不含印章块的全部正文”；印章自身不计入，避免循环。**外锚**优先顺序：126 自锚 → GitHub commit → OpenTimestamps → Zenodo。

## 一之二、回源核验（P11）的硬要求

本轮教训（豆包 P5 回执 + dsh 复验）直接转成判据：

| 失败模式 | 检查项 | 本轮反例 |
|---|---|---|
| 章节号错 | 引用章节必须回原文定位（文件 + 行号） | v0.3 写 “NTI Chapter 3”，实际在 §6 |
| 作者归属错 | 作者以页面 meta/邮件 From 为准；Re: 链必须补引原发 | 0052 作者=Larry，但原发是 Abisheek |
| 日期错 | 一律按邮件 Date 头/meta Date，不按标题尾注 | 0091 标题尾注与 Date 头不一致的误判 |
| 状态词夸大 | “normative/adopted” 必须回原文确认；原文写 “not agreed / not a ratified” 就必须降为 alignment | NTI §6 自述 not agreed |
| 未实跑写成已跑 | 引用测试向量必须核 “no runtime has been run” 类声明 | PR #206 向量未实跑 |
| 二手摘要当源 | 只允许一手源（原文/归档/文件）；知识库摘要只能当线索 | 用旧结论 “Chapter 3” 未回源 |

**P11 判据**：`citation-check.md` 必须含 ≥5 条“主张 → 一手源位置 → 判定”，缺一条即 FAIL；任一“二手源”当证据即 FAIL。


## 二、与既有门的关系

| 本标准的门 | 既有机制 | 关系 |
|---|---|---|
| P1/P2/P10 | 七门、S1–S8、std-send-gate | 直接引用，不重复定义 |
| P3/P4/P8 | 七门中的红队/外人实测 | 本文件补“全量 + GitHub 外人角度” |
| P5 | Muse 桥（ai-seats-bridge） | 本文件要求**全量**与回执落盘 |
| P6/P7 | 发布前审查闸门（8 闸门 13 点） | 本文件把“链接直达/可视化”列为硬门 |
| P9 | 六档台账（L1–L6） | 一致性引用 |

## 三、产物目录规范

```
work/<submission-id>/
  research.md            # P2
  redteam.md             # P3
  outsider-test.md       # P4（命令 + 输出 + 环境）
  external-ai-review.md  # P5（Muse 回执全文）
  links.json             # P6（url -> status）
  visual/                # P7（png/html）
  github-outsider.md     # P8（逐仓结果）
  evidence.md            # P9（档位表）
  authorization.md       # P10（授权记录）
  expert-signoff.md      # P13（专家签署 + 流程留痕）
```

## 四、机器检查

```bash
node tools/pre-release-check.mjs --dir work/<submission-id> --check-links
```

- 缺文件 / 标记缺失 → `BLOCKED`，退出码 1；
- 链接非 200 → 该条 FAIL；
- 输出 `pre-release-report.json` + 人读摘要。

## 五、失败处置

1. 任一 P 门 FAIL → 整体 BLOCKED，不得送 L3；
2. NV 项不得以“待补”掩盖，必须写进报告；
3. 修复后**重跑全部十七门**（不跳门）；
4. 对外发送后 24h 内归档回执，更新六档台账与线级看板。

## 七、2026-11-29 判据实现注记（P12 / P14）

> 背景：NIST-2026-0133 包暴露两个**机器判据缺陷**，已在 `tools/pre-release-check.mjs` 修复并留备份（`backups/pre-release-check.mjs.bak_20261129_1938`）。证据：`work/nist-0133-20261129/evidence/checker-patch.md`。

| 门 | 旧实现的问题 | 现行实现 |
|---|---|---|
| **P12** | ①同一**文件**里出现 `All rights reserved` 与 `ORCID` 即判过（跨行凑词也算）；②扫全目录，**内部记录**能替外发件背书 | ①优先只查 `publish-manifest.json` → `files` 声明的外发物；②权利行须**同一行**成立；③承认两类合法形态：`ARR + ORCID`（短式）与 `©/copyright + public record + reproduce|quote`（公开记录型） |
| **P14** | 档位**定义行**（如 `> E0…/E3 外部人独立复现/…`）被当成"声称第三方复现"，导致带档位表的包一律假失败 | 跳过表格行（`|`）与引用块（`>`），只检查正文行；其余正则不变 |
| **D5**（历史件豁免） | 「授权件 mtime < 标准文件 mtime」里的标准文件写成相对路径 `docs/PRE-RELEASE-REVIEW.md`，**按 CWD 解析**；从包目录运行时路径不存在 → `stdM=Infinity` → **任何有授权件的包都被判"历史件"**，P8/P13/P14/P15/P16/P17 一起放行 | 改为按**脚本所在仓根**解析（`REPO_ROOT`）；实测：仓库根与子目录运行结果一致（新授权件仍 FAIL P13） |
| **D6**（历史件豁免） | 豁免线用**标准文件 mtime**：每编辑一次该文档，豁免线就被推到未来，**所有新包**重新获得 grandfather 放行（实测 P13 由 FAIL 变 PASS） | 改用固定生效日常量 `P13_EFFECTIVE = 2026-11-08T20:53+08:00`；实测：新件 FAIL、11-01 合成历史件 PASS |

**兼容性**：属**收紧**（靠内部件凑词的 P12 会由 PASS 变 FAIL，这是目的），同时**放宽**一处（定义行不再假失败）；D5 属**堵假通过**，历史件仍按真实 mtime 判定。回退：把备份文件复制回 `tools/pre-release-check.mjs`。

## 七之二、2026-12-11 B1–B9 九项机器判据 v2（Steven 令：全部进本审查）

> 背景：B1–B9 九项基本要求早已写进本标准（§〇），但检查器对 **P2/P3/P4/P6/P7/P8/P13** 只是关键词匹配——写一句"红队"就能过。本轮把**十九门**（P2/P3/P4/P5/P6/P7/P8/P9/P10/P11/P13/P14/P15/P16/P17/P18/P19/P20/P21）改成**可失败的结构判据**，并把裁决口径理顺。
> 备份：`backups/pre-release-check.mjs.bak_20261211_0743`。

### 7.2.1 每门 v1 → v2 的变化

| 门 | v1（关键词） | **v2（结构判据）** | 为什么 |
|---|---|---|---|
| **P2** 全面调研 | 出现"来源/References"+"NV" | 带 URL 的来源行 **≥3**；须有 **日期**（`YYYY-MM-DD`）；须显式 NV | "全面"要有分母；无日期无法回溯检索时点 |
| **P3** 红队 | 出现"视角"+"处置" | **四视角齐全**（主席/程序、技术、竞争/对手、审计/回源）+ 逐条处置 + **负控** | 缺一个视角就是缺一类攻击者 |
| **P4** 外人实测 | "未登录"+"PASS/FAIL" | 干净环境 + **全量不抽样**（`全量/不抽样/N/N`） + 结果 + **负控** | 抽样冒充全量、只读冒充实跑，是两次事故的根因 |
| **P6** 链接直达 | status==200 | 200 + **消息级**：拒内网/本机/`file://`、拒登录墙、拒账号页/搜索页/issue 列表页、拒 `blob/<分支>`（须 40 位 commit）、W3C 须单封 `<NNNN>.html` | "能 200"不等于"点进去就是那句话" |
| **P7** 可视化 | 有 png/html | 有**非占位**图（png/svg≥5KB 或 html≥2KB）+ 包内存在**图↔数据**对应说明 + 建议标注"已渲染实读" | 装饰图不算可视化；数字必须能追到 JSON/命令 |
| **P8** GitHub 外人 | 出现 clone + 哈希 | 匿名（未登录/无 token）+ **40 位 commit pin** + 逐仓命令 + 输出哈希 + **负控 FAIL** + **覆盖 links.json 里每个 GitHub 仓** | 只读 200 不等于能复跑；漏仓等于漏测 |
| **P13** 专家 | 出现"专家"+结论+日期 | 专家**具名**（`专家: <名>`，不得是 TBD/AI/DSH/无） | AI 自签不算专家；匿名签署无法追责 |
| **P5** 外部 AI | 出现 "Muse/外部 AI"+"回执" | 回执须含 **模型名/版本 + 日期 + ≥3 条结论 + 正文哈希** | 无模型与哈希的回执无法复核是不是真的评审过 |
| **P18** 证据包自验 | （新增） | `evidence-manifest.json` 覆盖全部在场证据，sha256 逐件匹配 | 包一旦离手就没人能证明没被改过 |
| **P9** 证据标注 | 出现过 L/E | 每条主张带档位，**≥3 处**且成表 | 通篇一个 "L3" 就成了装饰 |
| **P11** 回源核验 | 出现过"章节/行号" | **≥5 处可定位源**（行号 / § / URL） | "见原文"不是定位 |
| **P15** manifest | 覆盖 13 门 | 覆盖**全部 20 门** | 新增门不能被清单漏掉 |
| **P17** 零上下文 | ≥5 条批评 | + **≥2 个视角** + **零上下文声明** | 一个人换个说法不算四个金鱼 |
| **P19** 独立性 | （新增） | 执行方 / 资助 / 隶属 / 是否自评，四项齐全 | 自评冒充独立，是本项目最敏感的一条 |
| **P20** 复跑稳定性 | （新增） | 两次复跑 + 两个哈希 + 结论一致 | 只跑一次的结果不叫可复现 |
| **P10** 授权 | 出现"发/APPROVED" | 授权文本必须含 **sha256**，且与 `manifest.approved_sha256` **一致** | 批准不绑字节，就等于批准了一个会变的说法 |
| **P14** E3 | 出现 E3/第三方 | E3 记录须含**外部方身份 + 日期 + 哈希** | 没有回执的"外部复现"是自述 |
| **P16** 统计 | 出现 CI/kappa 词 | 须有**样本量 + 95% 置信水平**（有 judge 时给 kappa 数值） | 说"做了 bootstrap"不等于给了区间 |

### 7.2.2 裁决口径（历史件不再追溯判死）

- **生效线**：`V2_EFFECTIVE = 2026-12-11T00:00:00+08:00`。
- **新件**（`authorization.md` mtime ≥ 生效线）：v2 **硬判**，不过即 BLOCKED。
- **历史件**（早于生效线）：按 **v1 裁决**，v2 只输出 `[WARN]`；加 `--strict` 可强制按 v2 判。
- 实测对照：13 个历史包在 v1/v2 下 **裁决与失败集完全一致**（旧检查器 A/B 逐包比对），v2 差异只出现在 WARN 行；把 `lgd-protocol` 的授权时间改成"今天"，立刻新增 5 门 FAIL（P2/P3/P4/P7/P13）。

### 7.2.3 运行

```powershell
$node='C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe'
# 常规：新件硬判、历史件仅告警
& $node tools/pre-release-check.mjs --dir work/<id>
# 追加实时链接探活（仍走消息级规则）
& $node tools/pre-release-check.mjs --dir work/<id> --live
# 严格：历史件也按 v2 判（复核老包用）
& $node tools/pre-release-check.mjs --dir work/<id> --strict
# 自检：正/负/严格 三组断言
powershell -NoProfile -ExecutionPolicy Bypass -File tools\pre-release-selftest.ps1
```

### 7.2.4 按件类型的最小证据集（与 §〇之六 对齐）

| 类型 | 除 v2 七门外，还必须 |
|---|---|
| 规范/标准贡献 | §〇之六 A 行全部；状态词回源；IPR |
| 一致性/测试件 | 可执行 runner + 负控必须 FAIL + 覆盖矩阵 |
| 评测报告 | 方法/样本/rubric/E0–E4/COI；声称 E3 必须有外部回执 |
| 产品/API | 威胁模型 + 属性/负控 + SLO + SBOM/SLSA |
| GitHub 仓库发布 | ruleset + Actions 固定 SHA + 三件套安全开关 + LICENSE + **外人未登录可读可跑** |
| 邮件/对外声明 | `docs/EMAIL-REPLY-CHECKLIST.md` + 逐字批准 |
| 数据/失败库 | 授权/脱敏 + 许可证 + 可复现 + 来源 |

## 七之三、竞品与最佳实践对标（2026-12-11 调研）

> 目的：不是自定标准，而是先看国际上"可核查交付"最强的一批做法，再决定我们补什么。以下为调研结论与落地映射；引用均为公开一手页。

| 来源 | 其做法 | 我们的差距 | 本轮落地 |
|---|---|---|---|
| [SLSA 分发指引 / Sigstore 供应链](https://safeguard.sh/resources/blog/show-slsa-build-provenance-to-a-federal-agency-customer) | 产出方必须**至少一处、最好多处**发布 attestation；客户验的是"产物 ↔ 构建 ↔ 源"的绑定 | 我们只有散文式 `evidence.md`，没有逐件摘要绑定 | **P18** `evidence-manifest.json`：每件证据 sha256 绑定，改一个字节即 FAIL |
| [对抗性审计证据包（Zenodo）](https://zenodo.org/records/20031835/files/inv_05_audit_archives_arxiv_v1.pdf) | 面向"监管者/对方律师/评审员"的对抗性审阅：content-addressed manifest + DOI + 公钥标识 | 我们的包离手后无法自证未被改动 | 同上；并在 §七之四 给出核验命令 |
| [in-toto / SLSA 验证问题](https://www.elinux.org/images/f/fe/Applying_SLSA_by_Kiyoumi_Ninjouji_OSS-NA26.pdf) | 验证固定问三个问题：签名是否可信、subject 摘要是否匹配、策略是否允许 | 我们只问"文件在不在" | P8 要求 pin commit + 输出哈希；P18 要求摘要匹配 |
| [NIST AI 200-2 TEVV-Athlon 框架（SIIA 意见）](https://www.siia.net/wp-content/uploads/2026/10/SIIA-NIST-AI-200-2-Comments-1.pdf) | 第三方贡献要**事先界定职责、范围、用途**，并考察**能力与独立性** | P5 只要求"有回执"，不要求模型/日期/条数 | **P5 v2**：模型+日期+≥3 条+正文哈希 |
| [Berkeley GPAI Profile v1.2](https://cltc.berkeley.edu/wp-content/uploads/2026/04/Berkeley-GPAI-Profile-v1-2.pdf) | 与独立审计方合作，公开评估结果与**评估准则**及理由 | 我们的 P7 只要求有图 | P7 v2：图须**可追到数据/命令**，否则算装饰 |
| [研究仓证据工具（research-repo-tools）](https://pypi.org/project/research-repo-tools/) | 证据清单在打 tag **之前**生成；由独立控制器项目执行；保留每次重试回执 | 我们的 manifest 常在发布后补 | §〇之四 24h 补包规则 + P18 在 P10 前生成 |
| [CSA RiskRubric v2（OWASP 覆盖 + 独立性）](https://cloudsecurityalliance.org/download/artifacts/riskrubric-v2-concept-paper) | 评估方**不得在未披露的情况下评价自己或关联方的产品**；同类目标复跑应给出**稳定分数** | 我们没有独立性门，也没有复跑稳定性门 | **P19** 四要素披露；**P20** 两次复跑 + 哈希一致 |
| [W3C 社区组流程（CLA / 测试件许可）](https://www.w3.org/community/groups/past/) | 实质贡献须签 CLA；规范用 W3C Software and Document License；测试件单独许可 | P12 只管印章，不管**贡献许可类型** | 纳入 §〇之六 A/B 行：提交前须核对目标组的 CLA 与许可 |
| [Model card 实证研究（"Stop Carding, Start Modelling"）](https://dl.acm.org/doi/pdf/10.1145/3837062.3839544) | 叙事型 model card 覆盖不均、关键项常缺；结构化可验证的替代更好 | 我们的 evidence.md 曾是散文 | P9 改成"每条主张带档位、≥3 处成表" |

**结论**：国际最佳实践的共同点是——**交付物自带可验证绑定，而不是靠交付者自述**。我们原有的 P1–P17 覆盖了"过程"，缺的是"绑定"。P18 补这一层，P5/P7 的 v2 判据补"可复核性"。

## 七之四、外人核验一条命令

拿到任何一个包，不必信任我们，直接跑：

```powershell
$node='C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe'
& $node tools/pre-release-check.mjs --dir work/<id> --live
```

- `P18` 逐件比对 sha256：任何改动都会显示"哈希不符=[…]"；
- `P6 --live` 实时探活每个链接，并套用"消息级直达"规则；
- 结论 `VERDICT: PASS|BLOCKED`，退出码 0/1。

## 八、红线

- 不抽样（用户明令“全量”）；
- 不用本方模型冒充外部 AI 评审；
- 不把“计划/意向”写成“已做”；
- 不在公开件中出现品牌名（V3 场合）。
