# 工作区资源归属与分工（2026-12-11 提案）

> 背景：同一天内两个会话在同一工作区重复对齐了同一批文件（`docs/PRE-RELEASE-REVIEW.md`、`tools/render-pre-release-matrix.mjs`），并在锁里以**同一个 holder 名 `lead`** 互相看不见。
> 本文件把"谁改什么"写成可核对的分区；**未获对方确认前算提案**，不具约束力。

## 一、分区依据

不是按目录切，而是按**产物的消费者**切：谁的报告/门禁在用这些文件，谁负责。

| 资源族 | 本会话（lead / `4739a381`） | 另一会话（lead / 另一 session-id） | 依据 |
|---|---|---|---|
| `docs/PRE-RELEASE-REVIEW.md` + `tools/pre-release-check.mjs` + `tools/render-pre-release-matrix.mjs` + `reports/pre-release-v2-matrix.html` | **共有**（P1–P21 门禁本体） | 共有 | 双方都在改，08:20 重复对齐 |
| `review-standard/`（公开仓镜像） | **我** | — | 我发布的三个 PR 都在改它 |
| `ops/*`（卫生、组织队列、审查包、并发、aps 方案） | **我** | — | 全部由我建立 |
| `docs/ISSUE-PR-HYGIENE.md` + `tools/gh_hygiene.py` | **我** | — | 同上 |
| `tools/gh_*.py`、`tools/gh_*.mjs`（GitHub 队列链路） | **我** | — | 同上 |
| `tools/release_gate*.py`、`tools/build_release_package.py`、`tools/b9-checklist.mjs`、`tools/status_gate.py` | — | **对方** | 其 `STATE-OF-WORK` 自述 |
| `reports/RELEASE-GATE-*`、`RELEASE-GATE-*`、`EXPERT-REVIEW-REQUEST-*`、`ZERO-CONTEXT-*` | — | **对方** | 同上 |
| 内容线报告（ITU/W3C/NTI/UIBC、`INTEL-SWEEP`、`uc30-lifecycle-audit`） | — | **对方** | 同上 |
| `AGENTS.md` | **共有** | 共有 | 双方都在追加条目，冲突风险最高 |

## 二、共用文件的三条规矩

对"共有"的三类（门禁本体、`AGENTS.md`、`review-standard/` 镜像）：

1. **不改结构，只加内容**：新增条目追加在末尾，不改别人的段落；
2. **改前 `check`、改后 `release`**：`python tools/ws_lock.py check --key docs/PRE-RELEASE-REVIEW.md`；
3. **发布前重读远端 head**（`push_incremental.py` 已内建 `base_tree`）。

## 三、holder 必须可区分（已修）

两个会话都叫 `lead`，此前锁里无法区分（实测：08:20:17 的两把锁 holder 都是 `lead`）。

已修：`--holder` 会被自动加上会话标识，`lead` → `lead#4739a381`。**不要用 `--holder` 覆盖成裸名**，否则又回到分不清的状态。

## 四、冲突发生时

1. 不覆盖、不静默放弃——写进当天报告；
2. 若内容实质冲突（两套门数/两套口径），**以 `tools/pre-release-check.mjs` 的实际行为为准**（代码是唯一真源），文档跟着改；
3. 双方对同一资源各有改动时，后手负责把两份合并并跑一次 `pre-release-selftest.ps1`。

## 五、当前未决

| 事项 | 状态 |
|---|---|
| 本文件是否被对方接受 | **未确认**（本文件是提案） |
| `review-standard/` 镜像落后本地一个小修订 | 对方持锁中，等 `release` 后同步 |
| 谁负责 `AGENTS.md` | 未定；目前双方都追加，暂未冲突 |
