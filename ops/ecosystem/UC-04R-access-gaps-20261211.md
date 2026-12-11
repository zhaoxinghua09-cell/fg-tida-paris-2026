# UC-04R 处置清单 —— access 报告的 3 PARTIAL + 2 NOT_MET（2026-12-11）

> 附件，对应《失败根因审计与整改验收计划 v1.2》第三节。
> 对象：`governance/access-report.json`（order 24，12 条判据，重生成于 `a7e071f8e043262bf35651143df538d6e060323c`）
> 结论摘要：`{"criteria":12,"met":7,"partial":3,"not_met":2,"state":"PARTIAL"}`

## 为什么这五条不能一视同仁

按「谁能关掉它」分四类。混在一起谈，就会出现"把 PARTIAL 改判据改掉"这种动作。

| 类型 | 含义 | 条目 |
|---|---|---|
| A 作者可补 | 工作量问题 | `TRANSLATION_DRIFT_VISIBLE` |
| B 证据源错位 | 事实已成立，判据看错了地方 | `DOCKER_TESTED` |
| C 判据定义不清 | 不知道"达标"长什么样 | `RESOURCE_FLOOR` |
| D 结构性外部 | 作者无论多努力都关不掉 | `CONTRIBUTOR_LADDER`、`EXTERNAL_PARTICIPANTS` |

---

## 1. `TRANSLATION_DRIFT_VISIBLE` — PARTIAL（A 作者可补）

**当前值**：`every page declares language and nature; 1 ambiguity report(s) on file`
**gap**：`no page is a full translation, so drift is declared rather than measured`

**处置**：判据要的不是"翻译完"，是"漂移可见"。现状是**声明**（每页标了语言与性质），不是**度量**（同一内容两种语言之间的偏差）。补法：

1. 对已存在的双语页面做段落级配对，输出"已配对 / 未配对 / 结构不一致"三类计数；
2. 把该计数写进报告，替换 `declared` 一词；
3. 判据文案从 "drift is declared" 改为 "drift is measured on N pages, declared on the rest"，并要求两个数都出现。

**验收**：报告中该条出现具体数字，且不再使用 "declared" 描述已度量的部分。
**禁止**：把它改成 MET 而不产出任何数字——那是把判据当装饰。

---

## 2. `DOCKER_TESTED` — NOT_MET（B 证据源错位）

**当前值**：`the image was not built on this host`
**gap**：`the image was never built on a machine with a docker daemon`

**这一条的事实前提是错的。** 仓库有 `docker-verify.yml`，其注释原文：

> `container-check - build that image and run the four outsider steps inside it, then export the image as a tar and attest the tar's bytes.`

该 workflow 在 main 与本次审计的提交上都成功：

| run | 分支 | commit | 结论 |
|---|---|---|---|
| 48737546708 | main | `da30b25a` | success |
| 48747094313 | v35-access | `a7e071f8` | success |

也就是说：镜像**确实**在有 docker 的机器上构建过、并在其中跑完四个外部步骤。本地 `access_gate.py` 的 `probe_docker(root)` 只看本机，于是把"这台机器没有 docker"记成了"项目从未构建过镜像"。

**处置**（二选一，须写明）：

- 方案一：判据接受 CI 证据——报告里增加一个 `ci_evidence` 字段，指向 `docker-verify` 的 run 链接与 commit；本机无 docker 时记 `MET_BY_CI`，不记 `NOT_MET`。
- 方案二：判据改名 `DOCKER_TESTED_ON_THIS_HOST`，并在报告正文说明"镜像在 CI 已构建（附 run），本机未构建"。

**禁止**：在报告里继续写 "it was never built" —— 这句话与仓库自己的 workflow 记录直接矛盾。

---

## 3. `RESOURCE_FLOOR` — PARTIAL（C 判据定义不清）

**当前值**：`peak under 64 MB of Python allocations for the demo (True); dataset 6029 bytes`
**gap**：`no low-resource *mode* exists — only a small footprint, which is not the same thing`

**处置**：这条不是工作量问题，是**没定义**。要么给出"低资源模式"的可执行定义（例如：峰值内存上限 + 启动时间上限 + 在该上限下完成一次完整验证的命令），要么承认判据写的是"footprint"而非"mode"，改判据文字。

**验收**：判据文本里出现可测量的阈值与命令；或改名为 `RESOURCE_FOOTPRINT` 并说明为何不需要 mode。
**禁止**：保留 "low-resource mode" 一词却永不定义——它会一直显示 PARTIAL，而没人知道要做什么。

---

## 4. `CONTRIBUTOR_LADDER` — PARTIAL（D 结构性外部）

**当前值**：`eight rungs documented; 0 recorded outside contribution(s)`
**gap**：`no outside contributor has climbed any rung`

**处置**：**不可由作者关闭，也不应为了绿而放宽。** 这是生态事实，不是代码缺陷。建议：

1. 保留 PARTIAL，并在报告中把它标为 "structural, not actionable by the author"；
2. 单独记一条"外部参与者为 0"的台账项，附观察日期；
3. 若本季不把它作为验收项，须在报告里写明"本季不验收"，而不是从判据里删掉。

---

## 5. `EXTERNAL_PARTICIPANTS` — NOT_MET（D 结构性外部）

**当前值**：`0 participant(s) completed deployment, test and report with no maintainer operating the keyboard`
**gap**：`this is the order's own acceptance test and it has not been run`

**处置**：这是全部 12 条里最诚实的一条——它自己承认"没跑过"。**作者无法自证**，任何"我们其实有外部用户"的表述都比这个 NOT_MET 更不诚实。

建议：保留 NOT_MET；在报告顶部把这条与 `CONTRIBUTOR_LADDER` 并列写成"两项外部依赖未满足"，使读者第一眼就看到飞轮的外部侧是空的。

---

## 汇总

| 条目 | 类型 | 谁能关 | 本轮建议动作 |
|---|---|---|---|
| TRANSLATION_DRIFT_VISIBLE | A | 作者 | 把声明升级为度量，产出配对计数 |
| DOCKER_TESTED | B | 作者（改证据源） | 接受 CI run 作证据，或改名限定为"本机" |
| RESOURCE_FLOOR | C | 作者（改定义） | 给出可测阈值与命令，或改名 |
| CONTRIBUTOR_LADDER | D | 外部参与者 | 保留，标 structural |
| EXTERNAL_PARTICIPANTS | D | 外部参与者 | 保留，提到报告顶部 |

**一句话**：五条里只有一条（DOCKER_TESTED）是**判据看错了地方**，一条（RESOURCE_FLOOR）是**判据没定义**，一条（TRANSLATION）是真工作，两条（CONTRIBUTOR / EXTERNAL）是真缺口——而真缺口恰恰不该被"整改"掉。

## 可复核性

- `governance/access-report.json` 来自 `tools/access_gate.py` 在 `a7e071f8e0` 的 worktree 中的一次运行；
- docker 证据：`gh api repos/UIBC/uibc-core/actions/workflows/docker-verify.yml/runs`，run 48737546708（main `da30b25a`）与 48747094313（`a7e071f8`）均 success；
- workflow 语义见 `.github/workflows/docker-verify.yml` 文件头注释。
