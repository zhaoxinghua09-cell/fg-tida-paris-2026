# 飞轮门槛的标准化：把自拟阈值接到成熟度量上（2026-12-11）

> 对象：三份审计（ChatGPT 两份 + 本会话 v1.2）各自提出的验收门槛。
> 方法：取 W3C / CHAOSS / OpenSSF / LFX 的既有定义，与本仓实测值对照；不自拟指标。
> 结论摘要：**一条门槛应按 W3C 原文改写；三项指标本机可测且结果很差；外部侧并非为零，但两份审计都漏了那一例。**

## 一、为什么要标准化

三份文件各自发明阈值：

| 来源 | 自拟阈值 |
|---|---|
| ChatGPT 根因审计 | 无门槛，只有任务 |
| ChatGPT 飞轮审计 | ≥3 外部参与者连续 3 个月；≥2 非作者实现；≥3 外部 PR；≥1 付费试点；≥2 非创始维护者 |
| 本会话 v1.2 | 证据分级 + 一致/达标分离，未定生态阈值 |

问题不是这些数字不合理，是**它们彼此不可比，也无法向外部解释**。下面把每一条接到已有定义上。

## 二、对标来源（四条，均可公开查证）

| 来源 | 提供什么 | 用途 |
|---|---|---|
| **W3C CR exit criteria** | "two independent, interoperable implementations" 的精确定义 | 替换"≥2 非作者实现" |
| **CHAOSS** | Contributor Absence Factor / Elephant Factor / Time to First Response / New Contributors 等 | 替换"维护者分散度""响应速度" |
| **OpenSSF Scorecard** | 18 项检查（Branch-Protection、Dependency-Update-Tool、Pinned-Dependencies 等） | 用于"内部纪律"已有替代品，不必自建 |
| **LFX Insights** | 组织与贡献者混合度分析，明确"不看 star" | 用于"仪表盘"目标 |

**W3C 的定义原文**（这条最关键）：

> each implementation must be developed by a different party and cannot share, reuse, or derive from code used by another qualifying implementation.

来源：<https://www.w3.org/TR/css-color-4/#20>（HTML5.3 的 CR exit criteria 措辞相同）。

**它直接否决"同作者第二实现"**：UIBC-Core 的 `second-implementation` 作业由作者自建，按 W3C 定义不构成 independent。这与我在《飞轮审计评估》里把该项从 2.0 下调到 1.5 是同一结论，现在有了标准依据，不再是我个人判断。

## 三、实测：三个指标在我们自己仓里的真实值

`git shortlog -sne` 于 2026-12-11，HEAD 为各仓克隆时点：

| 仓库 | commits | authors | **Contributor Absence Factor** | 首位作者占比 |
|---|---|---|---|---|
| UIBC/uibc-core | 479 | 3 | **1** | 98.1% |
| SynomosAI/open-review-bench | 2992 | 7 | **1** | 98.4% |
| AITB-Bench/aitb-bench | 2 | 1 | **1** | 100% |
| UIBC/uibc-bench | 1 | 1 | **1** | 100% |

（此表由 `tools/ecosystem-metrics.py` 复算：排除 bot，按邮箱合并同名作者。手算版本把 dependabot 计入作者、且未合并同一邮箱的两个姓名，得出的 97%/76% 是错的。）

**CAF=1 的含义**（CHAOSS 定义：承担 50% 贡献所需的最小贡献者人数）：**一个人离开，这些仓就停摆**。Elephant Factor 同理为 1（全部来自同一组织）。

所以 ChatGPT 飞轮审计的"≥2 名非创始维护者"不是建议，是一条**当前为 0 的硬缺口**，而且它没有测。

## 四、实测：响应时长（TTFR）必须排除机器人

我对两个仓的开放 issue 计算了"创建 → 首次评论"的时长：

| 仓库 | 外部作者开的 issue | 我方开的 issue |
|---|---|---|
| UIBC/uibc-core | 0 条 | 8 条，中位 1.4h，最长 216.7h |
| SynomosAI/open-review-bench | **4 条** | 13 条 |

初看 ORB 的 TTFR 中位数是 **0.0h**，好得可疑。查实例：

```
#32 by zambodotdev at 20:44:40Z
  comment by github-actions[bot] at 20:44:50Z   ← 10 秒
```

**是 github-actions 机器人在建单 10 秒后自动留言**，不是人。若照抄 CHAOSS 的 TTFR 而不排除 bot，这个仓会得到满分，而实际上没有一个字是人写的。

排除 bot、并且只算"非开单人的人类回复"之后，真实数字是：

| 仓库 | 外部作者开的 issue | 已获人类回复 | 中位 | 最长 |
|---|---|---|---|---|
| UIBC/uibc-core | 0 | 0 | — | — |
| SynomosAI/open-review-bench | 4（3 位作者） | 3 | **4.44h** | 20.25h |

**方法论结论**：TTFR 必须限定为"首次由人类维护者作出的回应"，且分母只算外部作者开的 issue；否则该指标衡量的只是工作流配置。上表由 `tools/ecosystem-metrics.py` 计算，可复跑。

## 五、最重要的一条：外部侧不是零，两份审计都漏了

ChatGPT 飞轮审计的结论是"外部网络效应与自驱程度尚低 / 外部未被证明"。**这个结论对，但依据不完整。** ORB 有 4 条外部作者开的 issue，其中一条是完整的**外部实跑记录**：

> **#32 · zambodotdev（Brennan Zambo，AER-1 侧）· 2026-12-09**
> Claim: an outside rerun of the uibc conformance corpus 0.5.8 reproduces the bench's recorded result (strict 58/58) on a machine SynomosAI does not control.
> Evidence: corpus archive（389,203 bytes），sha256 `a5c0e5b7…` 与两处 pin 一致（本仓 INTEGRATED-RUN.md 与 UIBC/uibc-core 的 anchors/pins）
> Run: bench at `90ee9938`，`python3 run.py --json`，Linux x86_64 / Python 3.12.3，2026-12-09T20:43:17Z，manifest sha256 `fc2b5782…` 与 bench 自身 2026-12-05 记录一致
> Result: 58 cases / 58 behaved，exit 0；52 FAIL（各带一个预期检查）、5 INCONCLUSIVE（未签名基础包，按设计）、1 PASS（Ed25519）
> Negative control: 语料自身的 52 个单点变异包全部被拒
> Scope: 用的是语料自带的 reference verifier，**不是独立 verifier 的裁决**——它自己这么写的

这条记录的结构（claim → 证据哈希 → 复现命令 → 负控 → 自述边界）比我见过的多数内部报告更规范。

但**按 W3C 定义它仍不构成 independent implementation**：它用的是同一个 bundled verifier，属于"同一工具的异地复跑"，不是"不同方开发的另一实现"。它自己也写明了这一点。

**所以正确的表述是**：

| 层级 | 结论 |
|---|---|
| 外部**复跑**（reproduction） | **已有 1 例可核验**（ORB #32），非零 |
| 外部**独立实现**（independent implementation） | 仍为 0 |
| 外部**贡献者阶梯**（contributor ladder） | 有 4 人开过 issue，无人走到代码贡献 |

两份审计都把两者混成一句"外部未被证明"，于是既低估了已有证据，也没指出真正缺的是哪一层。

## 六、把六条阈值接到标准指标

| ChatGPT 阈值 | 标准指标 | 精确定义 | 当前实测 | 判定 |
|---|---|---|---|---|
| ≥3 外部参与者连续 3 月 | CHAOSS *Contributors* / *New Contributors*（按外部作者计） | 需限定非机器人、非同一组织 | 4 名外部 issue 作者，1 名做过实跑 | **未达"持续"** |
| ≥2 非作者实现 | **W3C independent implementation** | 不同方开发、不共享/不复用/不派生代码 | 0（第二实现为同作者） | **0** |
| ≥3 外部 PR 有实质效果 | CHAOSS *Change Requests Accepted*（外部作者过滤） | 需区分 merged / closed-unmerged | 未测 | 待测 |
| 评测闭环（外部发现→修复） | CHAOSS *Time to First Response* + issue→fix 时长 | 排除 bot；分母只算外部 | uibc-core 8 条全为我方自建 | **0 外部样本** |
| ≥1 付费试点 | 无标准指标 | —— | 0 | 未验证（不可伪造） |
| ≥2 非创始维护者 | **CHAOSS Contributor Absence Factor** | 承担 50% 贡献的最小人数 | **1**（全部四仓） | **0** |

## 七、建议（按可执行性排序）

1. **把"≥2 非作者实现"直接改写为 W3C 原文**，并附链接。这一条不需要我们解释，标准组织已经解释过。
2. **仪表盘不自建**：LFX Insights 已经做这件事（组织多样性、贡献者混合度），自建只会得到第 N 个看板。我们要做的是**让数据可被它摄取**：release、SBOM、issue 标签规范。
3. **TTFR 必须写明排除 bot**，否则本生态会得到一个虚假的高分（实测 10 秒即"响应"）。
4. **外部侧按三层分别记账**：复跑 / 独立实现 / 贡献代码。现在只有第一层非零，混着说会同时误导两个方向。
5. **CAF=1 应写进报告首页**，而不是等验收时才提——它比任何评分都更能说明这个生态当前的抗风险能力。

## 八、可复核性

- CAF：`git -C <repo> shortlog -sne HEAD`，按 50% 累计计算；
- TTFR：`gh api repos/<repo>/issues?state=open` + 每单 `/comments?per_page=100`，首次评论时间减创建时间；
- 外部记录：<https://github.com/SynomosAI/open-review-bench/issues/32>（正文已在上文引用）；
- 标准定义：W3C <https://www.w3.org/TR/css-color-4/#20>；CHAOSS <https://www.chaoss.community/kb/metric-contributor-absence-factor/>；OpenSSF <https://securityscorecards.dev/>；LFX <https://insights.linuxfoundation.org/>。
