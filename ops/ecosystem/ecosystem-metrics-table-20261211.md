# 组合级指标实测表（2026-12-11）与三次修正记录

> 工具：`tools/ecosystem-metrics.py`（CAF 按 CHAOSS 定义；外部三层分列；TTFR 排除 bot）
> 要求：**必须完整历史**。浅克隆会让 CAF 变成 1，工具现在会自己标 `[SHALLOW]`。
> 本表取代 `flywheel-metrics-standard-20261211.md` 里的旧数字。

## 一、结果

| 仓库 | commits | 贡献者（去 bot、并邮箱） | **CAF** | 首位占比 | 外部 issue 作者 | TTFR 中位 |
|---|---|---|---|---|---|---|
| UIBC/uibc-core | 1088 | 4 | **1** | 90.7% | 0 | — |
| SynomosAI/open-review-bench | 2992 | 7 | **1** | 98.4% | 3 人 / 4 单 | 4.44h |
| zhaoxinghua09-cell/skillgate | 375 | 2 | **1** | 96.8% | 0 | — |
| LGD-Eval/lgd-gate | 147 | 2 | **1** | 99.3% | 0 | — |
| UIBC/uibc-bench | 42 | 3 | **1** | 85.7% | 0 | — |
| AITB-Bench/aitb-bench | 23 | 4 | **2** | 43.5% | 0 | — |

**六个仓里五个 CAF=1。** 唯一 CAF=2 的是 aitb-bench（23 个提交、4 位贡献者、首位占 43.5%）——它是组合里最分散的一个，但样本也最小。

按 CHAOSS 的定义（承担 50% 贡献所需的最小人数），**五个仓只要一个人离开就停摆**。

## 二、三次修正：同一组数字，我错了两次

这一节留着，因为它比结论有用。

### 第一版（手算，已发布）

用 `git shortlog -sne` 直接数，得到 uibc-core「484 提交 / 5 人 / 首位 97%」、ORB「9 人 / 76%」。

**错在两处**：把 `dependabot[bot]` 当成作者；把同一邮箱下的 `Xinghua Zhao` 与 `Steven Zhao` 当成两个人。

### 第二版（工具，已发布）

排除 bot、按邮箱合并后得到 uibc-core「479 / 3 / 98.1%」、ORB「7 / 98.4%」。方向对了，**但仍有一个未发现的前提错误**：uibc-core 当时是浅克隆，只有 275 个提交可见。

### 第三版（本表，完整历史）

`git fetch --unshallow` 后：uibc-core **1088 提交 / 4 人 / 90.7%**。

同一条结论（CAF=1）在三个版本里都没变，但**支撑它的数字每次都不同**。若只发布第一版，任何人复跑都会得到不同结果——这正是我在两份 ChatGPT 报告里批评的那件事。

### 工具为此加了一条

`local_metrics()` 现在读 `git rev-parse --is-shallow-repository`，浅克隆时输出带 `[SHALLOW: history incomplete, CAF not meaningful]`，并把 `history_shallow: true` 写进 JSON。**测量工具必须能说出自己什么时候不该被引用。**

## 三、指标里最该看的一格

不是 CAF，是「外部 issue 作者」那一列：六个仓里只有一个非零。

| 层 | 状态 |
|---|---|
| 外部**复跑** | 1 例可核验（ORB #32，zambodotdev，58/58，含自带负控与自述边界） |
| 外部**独立实现** | 0（`second-implementation` 为同作者，按 W3C 定义不合格） |
| 外部**代码贡献** | 3 人开过 issue，0 人贡献代码 |

CAF=1 是**内部**的风险；外部三列全空是**外部**的风险。前者能靠招聘/授权解决，后者只能靠时间与真实使用。

## 四、可复跑

```bash
git -C <repo> fetch --unshallow            # 必须，否则指标无意义
python tools/ecosystem-metrics.py --local <repo> --remote <owner/name> --json out.json
```

各仓 JSON 原始输出在本地 `.tmp-eco/metrics/*.json`，含每个仓的 `history_shallow` 字段。
