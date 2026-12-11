# 生态实跑与飞轮判定（2026-12-11）

> 全部为**本机实测**：新克隆到 `.tmp-eco/`，逐个跑自带入口，记录命令、退出码与关键输出。
> 环境：Windows / Python 3.13.15 / 无 venv（pip 装 venv 时 ensurepip 被沙箱挡，改用系统解释器）。
> 证据等级：数字均为实跑输出；未跑的一律标"未跑"，不写成通过。

## 一、跑了什么

| 组件 | 提交 | 命令 | 结果 |
|---|---|---|---|
| **aitb-bench** | `a37d327613` | `aitb selftest` | **PASS**（3 条负控按设计变红，`VERDICT: PASS`，exit 0） |
| | | `aitb demo` / `--strict` | **PASS 3/3**，exit 0 |
| **uibc-core** | `7b56489e61` | `pytest -q` | **4130 passed / 53 failed / 23 errors / 112 skipped**（795 s） |
| **uibc-bench** | `81dc433539` | `run.py --quick --subject uibc-core` | **PASS=166 FAIL=10 BLOCKED=5 REFERENCE=1 SKIP=1**，exit 1 |
| **vectors** | `84f37fad52` | `run_vectors.py` | **8/8 行一致**，`MATRIX GATE OK` |
| | | `run_adversarial.py` | **9/9 必拒用例全拒**；3 个已登记缺陷（D-002）仍复现，exit 0 |
| | | `check_frozen.py` | **45 件与 `FIXTURES.sha256` 一致** |
| **open-review-bench (ORB)** | `b51c710c54` | `schema_check.py` | 23 gap cards / 7 records / 9 seats / 9 upstream assets 全通过 |
| | | `preflight.py --check` | **71/71 station** 由 CI run `48169989875` 覆盖，0 问题 |
| | | `preflight.py --selftest` | **16/16** 自检通过 |
| **skillgate** | `7aed5e654` | `run-all-tests.py` | **5/5 组通过**（单元 / 性能 / scorecard / 自扫描 / 审计日志） |
| **lgd-gate** | `d3d88b49b` | `evaluate.py lgd-skill-review` | **L1 待补 / L2 达标 / L3 待补**，exit 0 |
| **spec** | `0f59859e9a` | — | 文档仓，无运行入口 |
| **lgd-skill-review** | `53f8f1513` | 作为 lgd-gate 的被测对象 | 见上 |

### uibc-bench 的关键输出

```
s01_platform_contract   PASS=13 FAIL=7
s03_ecosystem           PASS=23 FAIL=1 BLOCKED=1
s07_package_boundaries  PASS=11 FAIL=1
s09_interop_third_party PASS=3  BLOCKED=4
s11_bid_protocol        PASS=84 FAIL=1 SKIP=1
合计 PASS=166 FAIL=10 BLOCKED=5
相对基线：回归 2、消失 4、新增 90、变化 7
回归：C4 空证据包 → INCONCLUSIVE(exit1)；G6 50MB 证据包校验
```

这是**对一个 2026-12-11 的 core 提交**跑的，不是对旧包。它当场抓到 2 条相对基线的回归。

## 二、53 个失败是什么

先说明：未修 PATH 时是 **86 failed / 38 errors**。把真实 `git.exe`（`C:\Users\Administrator\.local\mingit-2.56.0.4\cmd`）放到 PATH 后降到 **53 / 23**——因为本机 `git` 只有 `.CMD` 壳，`subprocess(["git"])` 直接 `WinError 2`。**约 33 个失败纯属环境**，与产品质量无关。

剩余 53 个抽样定性，三类：

| 类别 | 例子 | 性质 |
|---|---|---|
| 真缺陷 | `tools/admit_package.py:326` `AttributeError: 'NoneType' has no attribute 'strip'` | 代码问题 |
| 真缺陷 | `tools/competitor_gate_parity.py:824` `'NoneType' has no attribute 'split'` | 代码问题 |
| 过期 | `docs/competitor-parity.json` 标注 2026-12-10，而评分器 2026-12-11 改过 → 测试要求 `--refresh` | 文档未随代码刷新 |
| 编码 | `UnicodeDecodeError: 'gbk' codec can't decode byte 0xa4` | 子进程按系统 locale 解码，非 UTF-8 环境必挂 |

## 三、生态闭环：它闭合在哪、断在哪

### 已闭合（可实测反驳）

**测量链是通的，而且每一层都能反驳下一层：**

| 环节 | 证据 |
|---|---|
| 规范 → 向量 | `vectors` 的 8 行矩阵、45 件冻结哈希 |
| 向量 → 实现 | `uibc-core` 4130 个用例在跑；对抗 9/9 必拒 |
| 实现 → 基准 | `uibc-bench` 对当天的 core 提交跑出 166 PASS / 10 FAIL，并抓到 **2 条回归** |
| 基准 → 缺陷登记 | D-002（S7 摘要不覆盖 `evidence_id`/`media_type`/`created_at`）**连续复现**，`--strict` 会因此变红 |
| 技能层 | `skillgate` 5/5；`lgd-gate` 给出 L1/L2/L3 三律判定 |
| 复跑层 | ORB 71/71 station 有 CI run 号；16/16 自检证明它会拒绝空报告、重号 station、总数不符 |

**这不是自我声明**：`aitb` 的负控、`vectors` 的 [DEFECT] 行、`uibc-bench` 的"相对基线回归"、ORB 的 selftest，都是"证明这台机器会说不"的设计，且今天都真的说了不。

### 没闭合（真缺口）

1. **三台之间不交叉喂数据**。`aitb list` 只有 `demo / selftest / w3c-aiam / w3c-aiam-review`——**没有 UIBC、没有 ORB 预设**。AITB 的"保证台"和 UIBC 的"一致性台"是两套并行设施，互不消费对方产出。
2. **发现→工单→修复→新基线 不自动**。`uibc-bench` 抓到的 2 条回归、D-002 的 3 条缺口，都停在"跑出来给人看"，没有自动开 issue / 自动回写向量。
3. **外部闭环最弱**。ORB 的 71/71 来自**自己的 CI**（run 48169989875），不是第三方复跑；其 README 明说另一仓的独立复跑报告仍未出现。技能层同理：`lgd-skill-review` 自身 L1（有籍）L3（有门禁）都是"待补"，而它正是审别人的那把尺。
4. **技能层与协议层没打通**。skill 的分数不要求携带 UIBC 收据；UIBC 的结论也不进入 skill 的注册档案。

### 一句话

**测量闭环成立，反馈闭环手工，外部闭环缺席。** 飞轮有轮子、有轴承，缺的是把轮子连起来的传动带——以及第一个外部推它的人。

## 四、竞品对照（两类，均为公开可查）

### A. 一致性/向量类（对标 UIBC + vectors）

| 系统 | 做法 | 我方差异 |
|---|---|---|
| **W3C VC Test Suite**（digitalbazaar/vc-test-suite） | 官方 JSON-LD 测试夹具，按实现出报告 | 我方多一层：**对抗用例必须被拒**，且缺陷登记后仍须复现（否则变红） |
| **JSON Schema Test Suite** | 每用例一个 expect，跨语言参考实现 | 我方与之同构；差异是把"已知缺陷"也纳入回归，缺口不能悄悄消失 |
| **Open Badges 3.0 conformance** | 认证式，官方背书 | 我方不宣称认证，只宣称可复跑 |
| **RFC 8785 (JCS) 参考实现** | 字节级规范 + 多语言实现 | 我方 vectors 已含 JCS 21 例（含 lone surrogate 五例），与此对齐 |

### B. 基准/评测类（对标 AITB、uibc-bench、ORB）

| 系统 | 做法 | 我方差异 |
|---|---|---|
| **HELM / lm-evaluation-harness** | 大模型静态题集，跑分排名 | 我方是**系统行为**基准（一致性、门禁、复跑），不是模型能力排名 |
| **SWE-bench** | 真实 issue → 补丁 → 测试判定 | 同构思想；我方判定含四值（ALLOW/REFUSE/NOT EVALUABLE/STALE），避免二元化 |
| **OpenSSF Scorecard** | 对仓库安全实践打分 | 我方 `skillgate`/`lgd-gate` 对技能包打分，多一个"有籍/有证/有门禁"三律维度 |
| **METR / AgentBench** | 能力评估 | 我方不评能力，评**可核验性** |
| **Zenodo 对抗性证据包** | 证据 + 哈希 + 复现说明 | 我方多"缺陷必须继续复现"的机制，避免证据包腐烂 |

## 五、要变成飞轮，最该做的四件事

1. **给 AITB 加 `uibc` 与 `orb` 预设**——让三台交叉喂数据，这是最短的一条传动带。
2. **把 `uibc-bench` 的回归自动变工单**：`run.py` 已有 `results.junit.xml` 与回归判定，接一个"回归 → 开 issue → 关 issue 需带新基线"的闭环即可。
3. **修那 53 个失败里真正的缺陷**（`admit_package.py:326`、`competitor_gate_parity.py:824`），刷新 `competitor-parity.json`，并把子进程解码统一成 UTF-8——否则任何非中文 Windows 机器上都会红。
4. **拿一份外部复跑回执**：ORB 的 `#12` 至今无独立报告；这是"外部闭环"唯一的入口。

## 六、未跑与保留

- `spec` 是文档仓，无运行入口，未跑。
- ORB 的 45 个散装脚本只跑了 `schema_check` / `preflight`，其余未跑。
- `uibc-bench` 只跑 `--quick`（跳过 s04/s05/s08 三组），全量未跑。
- 上述未跑项一律不计入"通过"。
