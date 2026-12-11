# 工作区并发协议（2026-12-11）

> 背景：同一天内，本工作区被**至少两个会话**同时写入，出现了三类冲突迹象（见 §一）。本文件把"先声明再改"从口头约定变成一条命令。
> 工具：`tools/ws_lock.py`（通用）；`tools/site_lock.py`（站点专用，保留）。

## 一、为什么要立这条

今天实测到的三件事：

| 现象 | 证据 |
|---|---|
| 同一文件被两会话先后写入 | `tools/pre-release-check.mjs` 在 07:53:27 被改，加了 `P21 九项基本要求对账`；我 07:53:10 的编辑只差 17 秒 |
| 远端 main 在我读与写之间被推进 | 我上一轮合并的提交是 `24a9d234`，下一轮推送前读到 head 已是 `5cdb0609` |
| PR 号出现空档 | 我开 #137 后，下一轮直接是 #141，中间的 #138/#139/#140 属于另一个会话 |

结果不是数据丢失（`push_incremental.py` 用 `base_tree`，没覆盖别人），而是**认知冲突**：两边都以为自己的版本生效，实际只有一份在跑。

## 二、资源键怎么起

按键 **文件或文件族** 起，不按目录：

| 场景 | key |
|---|---|
| 改检查器 | `tools/pre-release-check.mjs` |
| 改标准文档 | `docs/PRE-RELEASE-REVIEW.md` |
| 改一组发布前审查产物 | `review-standard/*` |
| 改卫生政策 | `docs/ISSUE-PR-HYGIENE.md` |
| 批量改报告 | `reports/<family>-*` |

## 三、命令

```powershell
$PY='C:\Python313\python.exe'

# 改之前：看有没有人在改（exit 0 = 空闲或我持有；exit 3 = 别人持有）
& $PY tools\ws_lock.py check  --key tools/pre-release-check.mjs

# 拿到锁（拒绝别人持有；过期锁会自动接管并提示）
& $PY tools\ws_lock.py acquire --key tools/pre-release-check.mjs --why "P21 修复"

# 改完释放
& $PY tools\ws_lock.py release --key tools/pre-release-check.mjs

# 看全部锁
& $PY tools\ws_lock.py status
```

- **holder** 取 `DSH_SESSION_ID` 前 8 位 + 主机名（纯 ASCII，避免中文主机名乱码）；
- **TTL** 默认 120 分钟：超时的锁视为 `STALE`，别人可自动接管并打印提示——崩溃的会话不会永久堵住工作区；
- `--steal "<理由>"` 只能在确认对方会话已消失时用。

## 四、硬规矩

1. **改共享文件前先 `check`**；exit 3 就等，或者换成不冲突的文件先做；
2. 拿到锁的会话负责**释放**；`--ttl` 兜底，但不能当常态；
3. **推送前再读一次远端 head**（`push_incremental.py` 已内建，且 `base_tree` 不覆盖他人提交）；
4. 报告类文件按 `reports/<family>-<date>.md` 命名，避免同名互相覆盖；
5. 冲突发生时**写进当天报告**，不要静默覆盖或静默放弃。

## 五、这不是强制锁

锁文件是 `.state/locks/<key>-<hash>.json`，**劝告式**：它不阻止写入，只让第二个写手在动手前看见。

真正的保护来自三件事：`base_tree` 推送（不覆盖）、`--ttl` 接管（不堵死）、以及这份文档（不忘记）。

## 六、实测记录（2026-12-11 08:19）

| 用例 | 期望 | 实测 |
|---|---|---|
| 空目录 `status` | `no locks` | ✅ |
| 自己 `acquire` 后 `check` | exit 0，`mine` | ✅ |
| 另一 holder `check` | exit 3，`HELD` | ✅ |
| 另一 holder `acquire` | exit 2，拒绝并提示 | ✅ |
| `release` 后 `status` | `no locks` | ✅ |
| 中文主机名 | holder 转纯 ASCII | ✅（修过一次） |
| `--ttl 0` 过期接管 | 自动接管 + 提示 STALE | ✅ |
