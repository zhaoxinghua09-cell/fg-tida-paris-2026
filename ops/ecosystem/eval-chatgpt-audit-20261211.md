# 对 ChatGPT《UIBC-Core 与 Open Review Bench 失败根因审计与整改验收计划》的评估

评估人：DSH 会话 `4739a381`｜日期：2026-12-11｜依据：本机 clone + GitHub API 实读 + Actions 日志原文

## 一、总评

**作为审计纪律文件：优秀。作为整改任务书：四条 P0 里有三条的方向需要推翻。**

它最值得肯定的一点是**边界写得比多数人类审计都干净**：「失败根因只描述为『失败步骤所指向的现象』；没有取得完整日志内容并验证之前，不将推断写成已确认根因」。这句话它自己也守住了——全文没有一处把候选写成已确认。

但它有一个自限：**把公开可读的东西标成"未知"**。UC-01 写「未确认具体异常」、UC-02 写「具体错误未知」、UC-03 写「失败步骤定位…」。这些 job 的日志是公开的，`gh run view <run> --log-failed` 就能拿到。它选了不取，于是把三条 P0 建立在猜测上。

## 二、基线核对：五项全对

我逐条验了它引用的 run，**没有一处夸大或错引**：

| 它的陈述 | 我的复核 |
|---|---|
| UIBC-Core Run 48747094337 / SHA a7e071f8e0，branch `v35-access` | 属实 |
| 其中 sdist、Python 3.10、extras 失败；3.11/3.12/3.13 取消；其余通过 | **完全属实**（15 个 job：3 失败、3 取消、9 成功，含 `reseal-gate` 成功） |
| Open Review Bench main Run 48731163713 / d8a75493 失败在 bytes 步骤 | 属实，我另测出具体计数 |
| Open Review Bench PR Run 48749592599 / fc21d531 同样失败 | 属实（那是我的 PR #61） |
| UIBC-Bench Run 48678203933 / 81dc433539 成功 | 属实 |

**基线这一层它做对了**，找不到可攻击的点。

## 三、UC-01/02/03：真因与它的候选不符

我把 `48747094337` 的失败日志拉下来，**整轮只有 4 个唯一失败测试**：

```
tests/test_access.py::test_the_gate_reports_and_then_checks_clean
  AssertionError: ACCESS STALE: governance/access-report.json does not match the tree;
                  docs/ACCESSIBILITY.md does not match the tree
tests/test_access.py::test_every_declared_page_exists
  AssertionError: assert ['P1 declared...TRIBUTING.md'] == []
tests/test_access.py::test_all_eight_roles_have_both_languages
tests/test_outsider_rerun.py::test_a_delivery_difference_is_named_and_not_called_a_blood_edit
  AssertionError: DRIFT docs/ACCESSIBILITY.md: receipt 94f3ba685bf9 now ad43846e79be
```

分布：`sdist-self-check` 3 条、`test (3.10)` 2 条。

### 逐条比对

| 它的编号 | 它的候选 | 日志显示的真因 | 判断 |
|---|---|---|---|
| UC-01 sdist | ①清单漏文件 ②路径依赖 ③发现机制 ④元数据 | 其中 2 条是"衍生件过期"（与 Python 版本无关）；**1 条只在 sdist 失败**：`test_every_declared_page_exists` | **候选①方向对**，其余三条与现象不符 |
| UC-02 Python 3.10 | "语法/API/依赖最低版本与 platform assumptions" | 3.10 上的两条失败与 3.11–3.13 上会失败的完全相同（衍生件过期 + 回执漂移），**与版本无关** | **方向错**。它把"3.13/3.12 被取消"读成了"版本差异"，实际是取消导致没有对照 |
| UC-03 extras | "extras 的依赖约束、插件注册、依赖形状的 skip" | 同一批 `test_access` / `test_outsider_rerun` | **方向错**，同 UC-02 |

### 它漏掉的一整类：

**自钉衍生件（self-pinned derived artifacts）。** 这个仓里有一批文件既由工具生成、又被测试要求"必须与树一致"：`governance/access-report.json`、`docs/ACCESSIBILITY.md`、以及 `docs/outsider-rerun-receipt.json`（对整棵树取内容哈希）。改任何一个源文件，它们就全部过期，而**过期信息不会出现在 diff 里**——只有跑测试才知道。

这类失败有三个特征，正好解释它看到的现象：
1. **跨所有 Python 版本**（UC-02/03 看似"版本相关"，实则同因）；
2. **跨 checkout 与 sdist**（UC-01 看似"打包问题"，实则同因）；
3. **修复动作不是改代码，而是重生成**（`--refresh` / `--render` / re-seal）。

它自己的 ORB-01 候选里有"清单记录的是不同文件表示"这一条，思路是对的，但没把同一思路用到 UIBC-Core 上。

## 四、ORB-01：真因已被一条命令确定

它列了五条候选（CRLF/autocrlf、commit 不一致、打包改字节、digest 算法不一致、范围不一致），并说"根因仍未验证"。

我在 `d8a75493` 开干净 worktree（`git status` 为空）跑该仓自带校验：

```
publish parity against SynomosAI/open-review-bench@cbd6b47 (742 published files)
  unpublished: 36
  missing: 0 - published but absent here
  changed: 3
PARITY FAILED
```

**main 本身就红。** 36 个文件在树里、不在已发布记录里（`aikr-trust-kr-check/*`、`fg-tida-20261211/*` 等），另有 3 个已不一致。我的 PR 只是把 `changed` 从 3 变成 30。

所以 ORB-01 的根因是**记录自 36 个文件落地后就没再冻结过**，与它五条候选中的行尾、打包、算法都无关。而取得这个结论只需要**一条命令**，不需要它设计的六步诊断流程。

它之所以没得到，是因为流程里缺了一步：**在干净 main 上跑一遍，先确认红灯归属**。「PR 红」和「仓红」是两件事——写报告的人和读报告的人都会默认前者。

## 五、命令模板里的一个硬错误

第五节的模板并列了：

```bash
git hash-object -- path/to/file
sha256sum path/to/file
```

这两者**不可比**。`git hash-object` 给的是 SHA-1 over `blob <len>\0<content>`，不是内容本身的 SHA-256，也不是 `git ls-files -s` 里那个 OID 的另一种写法。第三节又写"比较 Git blob OID、工作树原始 bytes SHA-256、inventory 中的 digest"——三种标识并列而不说清语义，执行者极容易得出"对不上"的假结论，然后去查一个不存在的问题。

另外缺一个关键命令：`git worktree add <tmp> origin/main` —— 我判"仓红还是 PR 红"就靠它。

## 六、完成定义（DoD）的两处过严与两处遗漏

**过严**："无 canceled、skipped 或未解释的 failure"。本生态存在**已登记的平台不产出**（如 `uibc-bench/baseline/windows.json` 明确登记了本平台不产出的用例）。应区分"有登记理由的 skip"与"未解释的 skip"，否则执行者只能靠假绿过关——正好是它自己反对的事。

**遗漏两道真实存在的门**（任何整改都会先撞上，它全文未提）：

1. **`reseal-gate`**：改树必须同 PR 带重封的 `docs/outsider-rerun-receipt.json`。我在自己那个 PR 上就是先被它拦下的；`v35-access` 上它是成功的，说明那份 PR 处理过。
2. **核心资产冻结**：`open-review-bench` 的 `acceptance.py` 等 8 个资产被 `ip/core_assets.json` 钉住，改动就要 `publish_parity.py --freeze`，而那是**维护者步骤**（需 token 与网络）。作者改不动。

## 七、结论与建议

| 项 | 评价 |
|---|---|
| 边界声明、只读纪律、证据分级 | **可作范本**，建议保留全文 |
| 基线数据（表 1） | **全对**，可直接引用 |
| UC-01 | 一半对（sdist 缺页那条成立）；需补"衍生件过期" |
| UC-02 / UC-03 | **应推翻重写**：不是版本/依赖问题，是同一批衍生件过期 |
| UC-04（取消≠通过） | **完全正确**，且是这份文件最有价值的一条 |
| ORB-01 | 候选全错向；真因 = 记录未冻结（`unpublished: 36`），一条命令可验 |
| 命令模板 | 有 `hash-object` vs `sha256sum` 的硬错误；缺 `git worktree` 对照 |
| DoD | 过严一处（skip 一律不许）、遗漏两道门（reseal / core-asset freeze） |

**一句话**：这份文件可以直接当"审计纪律"采用，但当"整改任务书"用之前，UC-02、UC-03 必须重写，ORB-01 必须重跑，否则三条 P0 会带着人往错的方向修——而这三条恰好占了它 P0 清单的四分之三。

## 八、我的证据可复核性

以上每一条都来自本机实跑或 GitHub API 实读，命令与输出都在会话记录里：

- `gh api repos/UIBC/uibc-core/actions/runs/48747094337/jobs` → 15 个 job 的 status/conclusion
- `gh run view 48747094337 --repo UIBC/uibc-core --log-failed` → 4 个唯一失败测试与断言原文
- `git worktree add <tmp> origin/main` + `python publish_parity.py --check` → `unpublished: 36 / changed: 3`
- 我自己的 PR #61（就是它表里的 `fc21d531`）→ 完整实测：`converge.py --run` 19 步、16 个写手、exit 0

我把 #61 的边界也写进 PR 了：那条 checks 红的是仓库未冻结，不是补丁。
