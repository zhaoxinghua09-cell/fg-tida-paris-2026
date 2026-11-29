# RUNS — 自己跑 vs AI 跑，分开放、分开说

> 两类数据放在不同目录：`runs/self/` 与 `runs/ai/`。**不得混写、不得互相顶替。**
> 一句话：self-run 是"我们执行的"；ai-run 是一个外部模型**审读**的发现，它不是独立验证，也不是它替我们跑了套件。

## 一、self-run（我们执行）

| 文件 | 是什么 | 命令 | 结果 | 日期 |
|---|---|---|---|---|
| `self/pack_run_report.json` | 11 个套件的逐条结果 | `python demos/run_paris_pack.py --fetch ./_work` | **PASS 11 / FAIL 0 / SKIP 0**，exit 0 | 2026-11-29 |
| `self/uc30_report_23.json` | 23 例 × 12 字段的逐字段结果 | `python uc30/check_uc30.py --report` | 23 记录 / 276 字段槽 | 2026-11-29 |

**能证明**：这些命令在这台机器、这个 Python 上产生了这些输出。
**不能证明**：结论正确；也不能证明别人机器上一致（那要 `runs/` 里出现第二份回执）。

## 二、ai-run（外部模型审读，不是执行）

| 文件 | 是什么 | 模型 / 通道 | 日期 |
|---|---|---|---|
| `ai/S6_external_ai.json` | 四份 Word 贡献件的对抗性审读（逐条 OVERCLAIM 发现） | `deepseek-ai/DeepSeek-V3`（SiliconFlow，温度 0） | 2026-11-28 |
| `ai/S6_local_model_20261128.json` | 本地模型的同题审读（仅内部参考，**不计入外部**） | 本地模型 | 2026-11-28 |
| `ai/S6_ext_read_20261129.json` | 外部模型的第二轮读件记录 | 同 S6 | 2026-11-29 |
| `ai/external_ITU-WG0-004.json` 等四份 | 逐件的发现清单 | 同 S6 | 2026-11-28 |
| `ai/external_BLIND-PACK-20261129.json`、`ai/external_CROSSWALK-DOC-20261129.json` | 盲包与 crosswalk 的审读 | 同 S6 | 2026-11-29 |

**能证明**：一个不属于我方席位的模型读过这些材料，并给出了带原句的反对意见（例如"自称 12 门却不给标准与豁免清单"）。
**不能证明**：它"跑过"套件（它没有执行环境）；也不能替代独立人类评审（G1/G5 仍为 0）。

## 三、三种"跑"的区分（对外必须写清）

| 说法 | 含义 | 我们有没有 |
|---|---|---|
| 我自己跑 | 作者执行，结果落 `runs/self/` | **有** |
| 外部 AI 审读 | 外部模型读材料、提意见，不执行 | **有**（S6） |
| 无关系第三方复跑 | 陌生人亲手执行并签回执 | **没有**（G5 = 0） |

前两种都不能写成第三种。`RUNBOOK.md` 里的 11/11 属第一种。

## 四、怎么加一份新的

1. 跑 `python demos/run_paris_pack.py --fetch ./_work`；
2. 把 `demos/run_report.json` 放进 `runs/self/`，文件名加你的 handle 与日期（如 `pack_run_report_<handle>_20261201.json`）；
3. 在 `runs/SHA256SUMS.txt` 追加一行；
4. 开 issue 附上输出与你的环境（OS / Python / 是否装 node）。

这一份的价值高于我们自己的十份：它把"作者跑"变成"别人跑过"。
