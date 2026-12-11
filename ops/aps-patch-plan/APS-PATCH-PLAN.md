# aps-conformance-suite #257 / #258 · 补丁方案（2026-12-11）

> 状态：**未执行**。本机没有 git 出网（`curl` 对 api.github.com / raw.githubusercontent.com 均返回 `000`），无法克隆或运行对方测试；盲改 13 个文件再推，只会重复"承诺了没做到"的老问题。
> 本文件给出可直接执行的改动清单，给有克隆环境的人一小时完成。

## 一、对方到底要求什么（原文要点）

**#258（aeoess, 2026-11-28）**
1. `docs/ID-COVERAGE.md` 里的 `REQ-4.2-1/2/3` 属于 draft **-03** 的外部动作引用；在 **-04** 里它已移到 **§5.2**。本候选里的 narrowing 用例实际对应 -04 的 **§4.1 / §4.2**。要求：**删掉这三个 REQ 编号，按家族写清各自实际测的 -04 章节**。
2. parity runner 目前在 `out/` 下用内置 Python 用例生成输入再喂给 Node，**没有读交付的 `vectors/` 原文**——两边可能都对，但和发布的向量不一致。要求：两个实现都读交付的向量文件，对期望值比较，**不改输入**。

**#257（aeoess, 2026-11-28）**
1. 同上：`REQ-4.1-*` / `REQ-4.2-*` 是 -03 编号，-04 对应 **§5.1 / §5.2**。
2. `action_ref_dual.py` 与 `jcs_check.py` 在**不带 `--json`** 直接运行时，会重写 `--vectors` 传入的文件。要求：把导出做成**显式**，保证文档写的用法不修改交付向量。

## 二、编号映射（依据对方原话）

| -03 编号 | -04 位置 | 我们的候选里对应什么 |
|---|---|---|
| `REQ-4.1-*` | **§5.1** | action reference v2 成员、JCS/代理对、重复成员、nonce 重放 |
| `REQ-4.2-*`（外部动作引用） | **§5.2** | timestamp 形态 |
| narrowing / 衰减 | **§4.1**（attenuation） | #258 的固定宽度、级联撤销相关家族 |
| component orders | **§4.2** | 同上 |
| chain verification | **§4.3** | 链验证家族 |
| revocation | **§4.5** | 撤销家族 |

> 对方同时在 #263 里加了两套编号对照表——**我们的文档可以直接引用 #263 的对照**，不必自己维护映射。

## 三、要改的文件（实测命中数）

### #258（`candidates/zhaoxinghua09-cell-52-negative-controls/`）

| 文件 | `REQ-4.*` 命中 |
|---|---|
| `CANDIDATE.md` | 3 处 |

改动量很小：把三处 `REQ-4.2-*` 换成"按 -04 §4.1 / §4.2，分别对应 X / Y 家族"，并在段落里说明依据是 #263 的双编号表。

### #257（`candidates/zhaoxinghua09-cell-53-byte-level/`）

| 文件 | 命中 |
|---|---|
| `CANDIDATE.md` | 23 |
| `summary.json` | 10 |
| `runners/actionref_v2_members.py` | 2 |
| `runners/recompute41.py` / `.mjs` | 2 / 2 |
| `runners/dupmember_check.py` / `.mjs` | 1 / 1 |
| `runners/nonce_replay.py` / `.mjs` | 1 / 1 |
| `vectors/action-ref.json`、`actionref-v2-members.json`、`jcs.json` | 1 / 2 / 1 |

**注意**：`summary.json` 与 `vectors/*.json` 里的编号可能被下游脚本读取，改之前先 grep 谁在消费这些字段；只改说明文字、不改键名，风险最低。

## 四、runner 的输入保真改法（两处）

1. **`action_ref_dual.py` / `jcs_check.py`**：把"运行即重写 `--vectors`"改成"只有显式 `--export` 才写"；默认只读、只比较。
2. **parity runner**：删掉 `out/` 生成路径，改为直接读交付的 `vectors/`，对每条记录比对期望 `code`；差异如实输出，不"修复"输入。

## 五、验收标准（执行者用）

- [ ] `grep -rn "REQ-4\.[12]-" candidates/` 只应出现在"历史编号 ↔ -04 章节"的对照说明里；
- [ ] 两个实现跑交付向量，输出一致，且**输入文件哈希前后不变**（`sha256sum` 比对）；
- [ ] `--json` 与不带 `--json` 两种用法都不修改 `vectors/`；
- [ ] 在 PR 里回一条：改了哪些文件、跑的命令、输出哈希、以及"输入未变"的证据。

## 六、为什么这轮没直接改

| 约束 | 事实 |
|---|---|
| git 出网 | `curl` 对 `api.github.com`、`raw.githubusercontent.com` 均 `000`，**无法 clone** |
| 测试 | 没有克隆就跑不了 `npm run suite` / `python -m unittest`，改完无法自证 |
| 改动面 | #257 涉及 13 个文件（含 `summary.json`、3 个 vectors JSON），盲改风险高 |

按本工作区纪律：**没跑过的不写成跑过**。所以这里交方案，不交改动的假象。
