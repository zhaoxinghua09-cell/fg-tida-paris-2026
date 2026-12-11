# 索引：2026-12-11 的产出与状态

> 本目录（`ops/ecosystem/`）与各仓 PR 的导航。按主题分组，每条带状态与链接。
> 汇总口径：只有**已合并**才写"已落地"；红/卡住的单列，并写明阻塞原因。

## 一、发布前审查标准（21 门 / B1–B9）

| 文件 | 内容 |
|---|---|
| `UIBC-Core_ORB_失败根因审计_v1.3_20261211.docx` | 任务书 v1.3：四条 P0 的真因、W3C/CHAOSS 门槛、实测基线 |
| `eval-chatgpt-audit-20261211.md` | 对第一份 ChatGPT 审计的评估（其基线全对，但把公开日志标为"未知"） |
| `eval-flywheel-audit-20261211.md` | 对第二份（飞轮）审计的评估（§3.4 根因错、独立性高估） |
| `UC-04R-access-gaps-20261211.md` | 五条非 MET 判据按"谁能关"分类 |

相关 PR（fg-tida 仓，全部已合并）：`#174` `#175` `#176` `#179` `#180` `#183`。

## 二、生态审计与度量

| 文件 | 内容 |
|---|---|
| `ecosystem-flywheel-20261211.md` | 七件实跑：aitb / uibc-core / uibc-bench / vectors / ORB / skillgate / lgd-gate |
| `flywheel-metrics-standard-20261211.md` | 把门槛接到 W3C 独立实现定义、CHAOSS CAF/TTFR、OpenSSF、LFX |
| `ecosystem-metrics-table-20261211.md` | 六仓实测表（含三次修正记录） |
| `external-reproduction-inventory-20261211.md` | 外部复跑记录清点：3 条候选，2 条成立 |
| `adjudication-orb32-20261211.md` | 对 ORB #32 的独立裁决（跨平台复核） |
| `correction-release-stale-20261211.md` | 更正：修复早就在 main，发出去的 v0.5.8 比它早一天 |

工具：`tools/ecosystem-metrics.py`（CAF / 外部三层 / TTFR 排除 bot）、`tools/classify-repro-issues.py`（复跑记录筛子）。

已合并 PR：`#165` `#177` `#178` `#181` `#182` `#183`。

## 三、编码可移植性（cp936 / 非 UTF-8 控制台）

| 文件 | 内容 |
|---|---|
| `encoding-debt-inventory-20261211.md` | 六仓 292 处存量清单 |
| `encoding-rollout-boundary-20261211.md` | 边界与第七节更正（`tests/` 也被全树快照钉住） |
| `frozen-bytes.md` | 一个可移植性修复撞上三道门的记录 |

工具：`tools/check-subprocess-encoding.py`（AST 扫描，可作 CI 门禁）。

**已落地（三仓清零，共 29 处）**：

| 仓 | 处数 | 合并 |
|---|---|---|
| AITB-Bench/aitb-bench | 2 | `#12` → `2e4eeb7f` |
| LGD-Eval/lgd-gate | 5 | `#41` → `b6c757d1` |
| zhaoxinghua09-cell/skillgate | 22 | `#32` → `0c56d5be` |

**未落地**：

| 仓 | PR | 阻塞 |
|---|---|---|
| UIBC/uibc-bench | `#33` | CI 依赖的端点返回 503 |
| SynomosAI/open-review-bench | `#61` | `acceptance.py` 是冻结核心资产，需维护者 `--freeze` |
| UIBC/uibc-core | `#875` `#883` 均关闭 | 全树被 `competitor-parity.json` 测量，任何改动需 `--refresh`（联网） |

## 四、GitHub 队列与配置

| 文件 | 内容 |
|---|---|
| `#135` | issue/PR 卫生政策（追一次，永不自动关贡献者 PR） |
| `#136` | 组织仓队列覆盖（100 条三号账号 triage 漏掉的条目） |
| `#172` | 回归 → 工单工具（三条路径自测） |

## 五、并发与工作区

| 文件 | 内容 |
|---|---|
| `#141` | 21 门对齐 + P21 目录型证据修复 |
| `#143` | 顾问式锁（`tools/ws_lock.py`）与并发协议 |
| `#145` | 归属提案 + 锁持有者消歧（`lead` → `lead#4739a381`） |
| `#150` | 同步 B1–B9 标题；锁 TTL 120 → 30 分钟 |

## 六、本日结论（三句）

1. **测量闭环成立，外部闭环只部分成立**：外部复跑 2 例可核验（非 0），外部独立实现 0，外部代码贡献 0。
2. **CAF=1 是组合级事实**：六仓里五个，一个人离开即停摆；唯一 CAF=2 的 aitb-bench 历史最短。
3. **可移植性修复的障碍从不是那几行代码**：六个仓里四个接受，两个因"冻结核心资产"和"全树被测量"而拒绝，且都需要联网或维护者动作才能解锁。

## 七、复核入口

```bash
python tools/ecosystem-metrics.py --local <clone> --remote <owner/name>
python tools/classify-repro-issues.py --repo <owner/name> --include-closed
python tools/check-subprocess-encoding.py <clone> --fail-on-findings
```
