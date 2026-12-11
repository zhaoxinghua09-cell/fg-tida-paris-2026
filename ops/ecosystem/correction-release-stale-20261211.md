# 裁决更正：不是"要改代码"，是"发行件早于修复一天"

> 针对 `reports/adjudication-orb32-20261211.md` 第四节。
> 我在那里写"修法即上述一行"，隐含"仓里还没修"。**这是错的**——仓里早就修了，落进发行包的是更早的提交。

## 一、时间线

| 时间 | 事件 | 证据 |
|---|---|---|
| 2026-11-27 | `v0.5.8` tag 指向 `7b0faa53`（"release: 0.5.8 conformance archive… #578"） | `git log -1 v0.5.8` |
| 2026-11-28 | **#579** `7da396b` "conformance: add --strict-verdict scoring, turn the Tests job back on, fix the stale counts" | `git log -- tools/conformance_bundle_run.py` |
| 修复位置 | `tools/conformance_bundle_run.py` 的 `subprocess.run(argv, …)` 加了 `encoding="utf-8", errors="replace"` | `git show origin/main:…` |
| 2026-11-29 | `v0.5.8` 被**发布**（资产 9 个） | releases API |

**发布日在修复之后，tag 却在修复之前。** 所以下载 `v0.5.8` 的人拿到的是 11-27 的 runner：`text=True` 无编码，cp936 上崩溃。

## 二、所以真正该做的不是提 PR

- 仓的 `main` 已是修好的版本；
- 没有比 `v0.5.8` 更新的 release（最新三个：`v0.5.8` 2026-11-29、`v0.5.5`、`uibc-conformance-0.5.4`）；
- 于是唯一有效动作是**重发一个 release**（从当前 main 打 tag），或重传该资产。这是发布动作，不是代码改动。

我原本准备提一个单文件 PR；查过之后**没有提**——因为那个改动已经在主线里，再提一次只会制造一个空提交。

## 三、这条更值得记

我上一条说"修法即一行"，从**机制**上是对的（改一行确实能跑通），从**工程状态**上错了（改的是历史，不是现在）。

这正是这几轮反复出现的同一类错误：

| 我错过的 | 正确做法 |
|---|---|
| 只看 `curl` 就断言无出网 | 分别测 HTTP 与 git |
| 只搜一个 checkout 就说"不在我们这儿" | 跨分支 `git grep` |
| 只看 PR 红就说"我的改动导致" | 干净 main worktree 对照 |
| **只说"改一行就好"** | **先查那一行现在是什么** |

## 四、建议的处置

1. **重发**：从 main 打 `v0.5.9`，重新生成并上传 `uibc-conformance-0.5.9.zip`，并在 release note 里写明"修复 cp936/非 UTF-8 控制台下的 runner 崩溃"。
2. **发布流程补一条**：tag 必须指向发布当时 main 的 HEAD；发布前跑一次"从 tag 解包后的 runner 能否在本机跑通"。后者正是本项目 `outsider_rerun` 的思路，只是它测的是仓，不是**发行包**。
3. **测试补一条**（可选）：断言 `tools/conformance_bundle_run.py` 里所有 `subprocess.run(..., text=True)` 都带 `encoding=`。这是可以机器判的，比复查记忆可靠。

## 五、可复核

```bash
git -C <uibc-core> rev-parse v0.5.8            # 7b0faa53…
git -C <uibc-core> log -1 --format='%cd %s' v0.5.8
git -C <uibc-core> show v0.5.8:tools/conformance_bundle_run.py | grep -n 'subprocess.run(argv'
git -C <uibc-core> show origin/main:tools/conformance_bundle_run.py | grep -n 'subprocess.run(argv'
gh api repos/UIBC/uibc-core/releases?per_page=5   # v0.5.8 仍是最新
```
