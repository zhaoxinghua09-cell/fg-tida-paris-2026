# 编码风险存量清单（2026-12-11）

> 工具：`tools/check-subprocess-encoding.py`（AST 扫描，只判 `subprocess.*` 且 `text=True` 且无 `encoding=`）
> 六仓 292 处（发布时）。这份清单把"还差多少"从一个感觉变成一张表。
> 2026-12-11 更新：`aitb-bench`(2)、`lgd-gate`(5)、`skillgate`(22) 已清零合并；`uibc-bench` 的 tools 6 处已改（PR #33 等外部端点）。余 257 处。

## 一、存量

| 仓库 | 未固定编码的调用 | 主要分布 |
|---|---|---|
| UIBC/uibc-core | **230** | tests 200、tools 13、docs 6、audit 3、uibc_core 3 |
| UIBC/uibc-bench | **24** | tools 已清（PR #33 待外部端点恢复）；余 harness 20、根 4 |
| zhaoxinghua09-cell/skillgate | **0** | ✅ 已清并合并（PR #32，`0c56d5be`） |
| LGD-Eval/lgd-gate | **0** | ✅ 已清并合并（PR #41，`b6c757d1`） |
| SynomosAI/open-review-bench | **3** | 全在 `acceptance.py` |
| AITB-Bench/aitb-bench | **0** | ✅ 已清并合并（PR #12，`2e4eeb7f`） |
| **合计** | **257** | 发布时 292；aitb-bench(2)、lgd-gate(5)、uibc-bench tools(6)、skillgate(22) 已清 |

## 二、这张表解释了一件事

**ORB 只剩 3 处，全在同一个文件 `acceptance.py`。** 而 `acceptance.py` 是 `ip/core_assets.json` 冻结的 8 个核心资产之一。

所以我在 PR #61 里遇到的红不是意外：

- 不修这 3 处 → 任何 cp936 机器上 `acceptance.py` 里那条路径仍会崩；
- 修这 3 处 → 核心资产摘要变化 → `publish_parity` 报 "core asset changed since it was frozen" → 必须维护者 `--freeze`。

**这是一条设计上必然的阻塞**，不是谁的疏忽。清单把"为什么卡住"量化成了一行。

## 三、按目录看的规律

`uibc-core` 的 230 处里 **200 处在 `tests/`**。这与我此前的实测一致：该仓的测试在 cp936 上大面积失败，而把工具侧修好后，剩下的失败几乎都出在测试自己的子进程解码上。

也就是说：**产品侧基本修完了，测试侧还没修。** 谁在中文 Windows 上跑这个仓的测试，谁就会看见几十个假失败。

## 四、作为门禁使用

```bash
python tools/check-subprocess-encoding.py <repo> --fail-on-findings
# 退出码 1 表示仍有未固定编码的调用
```

建议接进 CI 的方式不是"全仓清零"（292 处一次清完风险太大），而是**只对新改动与指定目录生效**：

1. 先对 `tools/`、根目录脚本清零（产品路径，影响使用者）；
2. `tests/` 分批，每批带一次全量跑；
3. 之后加门禁：**变更行**里出现 `text=True` 而无 `encoding=` 即拒绝。

## 五、为什么不一次性全清

292 处里绝大多数在测试辅助代码，改动面大、收益集中在少数路径。本项目已有先例：一次性 96 处改动触发十多个快照失效，最终没能合并（PR #875）。

**按目录分批 + 只在变更行设门禁**，是唯一能把这件事做完而不引火烧身的路径。

## 六、可复核

```bash
python tools/check-subprocess-encoding.py <repo1> <repo2> ... [--json out.json] [--fail-on-findings]
```

输出按目录聚合，并列出每处 `file:line`。
