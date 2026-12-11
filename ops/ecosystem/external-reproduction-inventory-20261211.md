# 外部复跑记录清点（2026-12-11）

> 背景：三份审计都说"外部未被证明"。我用 `tools/classify-repro-issues.py` 扫了 ORB 全部 28 条 issue（含已关闭），
> 命中 5 条"像复跑记录"，其中 **3 条作者是外部**。逐条读了，2 条成立。
> 这修正了我上一版报告里的"1 例"，也修正了两份 ChatGPT 审计的"外部为零"。

## 一、工具怎么判

判据是四条同时成立：**commit 引用** + **产物摘要** + **命令** + **结果**。缺一即不判。
它是筛子不是判决——输出里明写「a match means 'worth reading as layer-1 evidence', not 'sufficient evidence'」。

```bash
python tools/classify-repro-issues.py --repo SynomosAI/open-review-bench --include-closed
```

实测：`issues=28  reproduction-like=5 (external=3, ours=2)  other=23`

## 二、三条外部记录逐条核

### #32 · zambodotdev · 2026-12-09 · **成立**

- 语料包 389,203 B，sha256 `a5c0e5b7…` 与**两处独立 pin** 一致（本仓 INTEGRATED-RUN.md 与 UIBC/uibc-core 的 anchors/pins）
- bench 提交 `90ee9938`；命令 `python3 run.py --json`；Linux x86_64 / Python 3.12.3
- manifest sha256 与 bench 自身 2026-12-05 记录一致
- 58/58，exit 0；52 FAIL / 5 INCONCLUSIVE / 1 PASS
- 负控：52 个单点变异包全部被拒
- **自述边界**：用的是语料自带 reference verifier，不是独立 verifier 的裁决

### #25 · b7n0de · 2026-12-04 · **成立，且更规范**

- 对象：`rats-verifier-outcome-fixtures` @ `8140022a`（v7.6.3）
- **五个 Python 版本**（3.10.12 / 3.11.15 / 3.12.15 / 3.13.16 / 3.14.8），各自独立 venv，**每版跑两次**
- 每次跑后"no tracked files had changed"——工作树未被污染
- 打包件 92 entries，五版一致，附摘要；与我们在 Windows 3.13.18 的哈希首尾匹配
- `make_sums.py --check` 91 文件 SHA256SUMS OK
- 对照旧版 v7.6.1（102 entries），说明变化
- **明确列出未测**：Windows/macOS（对方侧）、Python 3.9、其他 cbor2 版本、以及"决策是否与所依据的草案一致"
- **自我定性**："a run report by b7n0de, not a signed witness record"；声明无利益冲突
- 邀请对方对账："If yours differs, please tell us here, with the command and its output"

**这条比我们自己的部分内部报告更规范**：它分了"测过"与"没测"，并主动声明自己不是签名见证。

### #47 · solutionsbyjewel · 2026-12-10 · **部分成立**

- 跑了 `four_value.py`（指定 commit `afcdb581`）的已发布自测 → 30/30
- 另做行为边界抽查：`revoked=None` → NOT EVALUABLE；`revoked=False, fresh=True` → ALLOW；`revoked=False, fresh=False` → STALE
- 但主体是**提交一份输入件**（SBJ Decision Record V2.0），并请我方提供六字段夹具与观测输出
- 判为：自测复跑 + 行为抽查成立；**对 bench 结果的完整复现不成立**

## 三、修正后的三层账

| 层 | 上一版记录 | 本版实测 |
|---|---|---|
| 外部**复跑** | 1 例 | **2 例成立**（#32 完整复现；#25 五版本复跑）+ 1 例部分（#47） |
| 外部**独立实现** | 0 | **0**（#25/#32 用的是各自的既有 verifier，按 W3C 定义不构成"不同方开发的实现"） |
| 外部**代码贡献** | 0 | **0**（3 位外部作者均未提交代码） |

## 四、这件事改变了什么

**它改变了"外部侧为零"这句话的准确性，但没有改变飞轮的结论。**

- 复跑层已经有 2 条可核验记录，且质量高于我方部分内部报告；
- 独立实现层仍然为 0——而这才是"飞轮转起来"真正的门槛：**别人用你们的方法做出了自己的实现**；
- 代码贡献层为 0。

也就是说：**生态已有"外部使用者"，没有"外部建设者"。** 这两件事的差别，比"外部有/无"精确得多。

## 五、工具的边界（写清，免得被当成结论）

- 它是关键词筛子，会漏（记录里没写 digest 的真复跑会被漏掉），也会多（#47 主体不是复跑）；
- 因此报告中只能写"筛出 N 条候选，人工核验 M 条成立"，不能写"外部有 N 条复跑记录"；
- 每条的成立与否必须带判定理由，本条记录采用的理由是：产物摘要可对、命令可跑、结果含计数或退出码、且自述边界。

## 六、可复核

```bash
python tools/classify-repro-issues.py --repo SynomosAI/open-review-bench --include-closed --json repro.json
gh api repos/SynomosAI/open-review-bench/issues/32
gh api repos/SynomosAI/open-review-bench/issues/25
gh api repos/SynomosAI/open-review-bench/issues/47
```
