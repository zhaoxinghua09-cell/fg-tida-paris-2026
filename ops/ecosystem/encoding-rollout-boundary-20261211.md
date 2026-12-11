# 编码清债的推进边界（2026-12-11）

> 起点 292 处，六仓。落地 29 处（三仓合并），6 处在开放 PR，**257 处被非代码机制挡住**。
> 这份文件说明边界在哪、为什么，以及要动它们需要什么前置条件。

## 一、已清零（合并）

| 仓库 | 处数 | 合并 |
|---|---|---|
| AITB-Bench/aitb-bench | 2 | `2e4eeb7f` |
| LGD-Eval/lgd-gate | 5 | `b6c757d1` |
| zhaoxinghua09-cell/skillgate | 22 | `0c56d5be` |
| **小计** | **29** | 三仓扫描归零、各自门禁全绿 |

## 二、已改、等外部条件

| 仓库 | 处数 | 阻塞原因 |
|---|---|---|
| UIBC/uibc-bench（tools） | 6 | PR #33：CI 依赖的第三方端点返回 503，与本改动无关 |

## 三、未动（257 处），按阻塞类型分

### 3.1 `uibc-core` 的 230 处

其中 `tools/` 13 处，**我原本以为是"最后一个能靠提交解决的部分"，核完发现不是**：

| 文件 | 处数 | 为什么改不了 |
|---|---|---|
| `conformance_regen_report.py` | 3 | 摘要被 `docs/conformance-regen-report.json` 的 `ruler.sha256` 钉住 |
| `repro_axis.py` | 3 | 摘要被 `docs/repro-axis-snapshot.json` 的 `tool_sha256` 钉住 |
| `competitor_gate_parity.py` | 5 | `tests/test_audit_date.py` 取该文件的**最后提交日期**与快照 `audited_at` 比较；一改，日期变今天 |
| `axis_thin_audit.py` | 2 | 同上，被 `docs/axis-thin-audit.json` 的日期/摘要判据覆盖 |

四类都是"改了就把自己变成不一致"，而恢复一致需要 `--refresh` / `--twice` 这类**联网重测**，本机 HTTPS 不通。

剩 217 处在 `tests/`。这些**不受摘要判据约束**（测试不是标尺），改它们只需要改完重封 outsider 回执——那一步本机可以做。所以这 217 处是真正还能推进的部分，只是量很大、要分批。

### 3.2 `open-review-bench` 的 3 处

全在 `acceptance.py`，是 `ip/core_assets.json` 冻结的 8 个核心资产之一。改它 → `publish_parity` 报 "core asset changed since it was frozen" → 必须维护者 `--freeze`（需 token 与网络）。**贡献者无法完成。**

### 3.3 `uibc-bench` 余 24 处

`harness/` 20 + 根 4。这些是**打分路径**，不是工具。改它们要跑全量基准做前后对比，而全量基准现在被外部端点 503 干扰，拿不到干净的前后数据。等端点恢复。

## 四、结论

**"把编码债清完"这件事，代码层面只剩 217 处测试文件可做；剩下 40 处（13+3+24）全部卡在三种非代码机制上：**

| 机制 | 影响 | 解锁条件 |
|---|---|---|
| 摘要钉住的标尺 | 6 处 | 联网重测（`--refresh` / `--twice`） |
| 日期判据 | 7 处 | 同上 |
| 核心资产冻结 | 3 处 | 维护者 `--freeze` |
| 打分路径 | 24 处 | 外部端点恢复后跑前后对比 |

这张表比"还剩 257 处"有用得多：它指出的不是工作量，而是**四种不同的解锁人**。

## 五、下一步（按可执行性）

1. **217 处测试文件**：唯一还在"提交就能推进"范围内的部分。分批做，每批改完重封回执、跑一次全量。
2. **24 处打分路径**：等端点恢复，或先把端点依赖从必需检查里摘出来（这是设计问题，值得单独开 issue）。
3. **16 处标尺/日期**：需要一台能 HTTPS 的机器，或维护者执行。
4. **3 处核心资产**：维护者动作。

## 六、可复核

```bash
python tools/check-subprocess-encoding.py <repo> [--json out.json]
python tools/check-subprocess-encoding.py <uibc-core>/tools    # 13，且逐个在钉住文件里
grep -n '_date_of_last_commit_on' <uibc-core>/tests/test_audit_date.py
```

---

## 七、更正（20261211 晚）：`tests/` 也不能提交就完

上一版说"217 处测试文件是唯一还能靠提交推进的部分"。**实测推翻了这句话。**

把 `uibc-core/tests/` 200 处改完、重封回执、开 PR（#883）后，CI 红在：

```
tests/test_competitor_parity.py::test_clean_tree_passes
E   assert parity.check(...) == 0
PARITY FAIL (1 problem(s))
```

原因：`competitor_gate_parity.measured_paths()` 用的是 `_tracked(root)` —— **全部 tracked 文件**，不是某个子集。`docs/competitor-parity.json` 钉的就是这份全树勘测的摘要（`total_sha256: 9e643b02…`）。改 100 个测试文件即让快照失效，而恢复要 `--refresh`（联网）。

**旁证**：#880 改了 45 个文件并干净合并，它的 diff 里就有 `docs/competitor-parity.json +6/-6` —— 它把重测的快照一起提交了。这是本仓允许的形态：**改树 + 重测快照，同一个 PR**。

### 更正后的判定表

| 仓库 | 贡献者能否落地一次改树？ |
|---|---|
| aitb-bench | 能 —— 已落地 `2e4eeb7f` |
| lgd-gate | 能 —— 已落地 `b6c757d1` |
| skillgate | 能 —— 已落地 `0c56d5be` |
| open-review-bench | 不能 —— 核心资产冻结，需维护者 `--freeze` |
| uibc-bench | 暂不能 —— CI 依赖的端点 503 |
| **uibc-core** | **不能 —— 全树被测量，任何改动都要 `--refresh`** |

**六个仓里四个接受同一个改动，两个不接受，且是两种不同的结构性原因。**

我先前把"工具被摘要钉住"与"全树被摘要钉住"混为一谈，于是把 `tests/` 误判为可做。这是同一类错误的第五次：**只看了局部，没看度量范围**。
