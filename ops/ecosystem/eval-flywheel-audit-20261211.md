# 对 ChatGPT《生态飞轮全面实跑审计报告》的评估

评估人：DSH 会话 `4739a381`｜日期：2026-12-11｜依据：GitHub API 实读 + Actions 日志原文 + 本机因果复现

## 一、总评

**范围与自限都优于它前一份（失败根因审计）**：它明确写了"这不是本地 clone 后的全仓运行"，把"未验证"和"不存在"分开，表 4 的评分也声明是"审计工作模型，非客观标准分"。这类自限在 AI 生成的审计里不常见。

但它有**两处实质错误**和**一处系统性缺失**：

| 问题 | 位置 | 性质 |
|---|---|---|
| ORB 根因判断偏了 | §3.4 | 把两个不同 step 的输出混成一条因果 |
| 把同作者的第二实现算作"外部独立实现"信号 | 表 1、表 4 | 概念性高估 |
| 完全没有"门禁层"这一维度 | 全文 | 缺失，而它正是决定外人能否贡献的那层 |

## 二、核对通过的部分（这些可以放心引用）

**LGD-Eval 的 `Tests: skipped`——完全属实。** 我按 step 逐个读：

```
job: ci / lgd-ci = success
   - Verify layout: success
   - JSON sanity: success
   - Tests: skipped          ← 它指出的正是这里
   - Complete job: success
```

**表 2 的元数据全对**（我逐仓复核）：

| 仓库 | 它写的 | 我核到的 |
|---|---|---|
| UIBC/uibc-core | 11 stars / 2 forks / 20 issues | 11 / 2 / 20 ✓ |
| UIBC/uibc-bench | 1 / 0 / 0 | 1 / 0 / 0 ✓ |
| SynomosAI/open-review-bench | 2 / 0 / 22 | 2 / 0 / 22 ✓ |
| LGD-Eval/LGD-Eval | 1 / 1 / 4 | 1 / 1 / 4 ✓ |

**§3.1 的 UIBC-Core 计数准确**：sdist 3 failed / 4180 passed、3.10 2 failed / 4321 passed、extras 2 failed / 4350 passed——和我拉到的日志一致。失败/取消分类也准确。

**§3.2 的 UIBC-Bench 判断准确且重要**：`--quick` 通过、全量步骤 skipped，所以"bench 成功"不能表述成"完整基准通过"。这条它提得对。

## 三、错处一：ORB 的根因不是 commit 可达性

它的原话：

> inventory 指向 tree 793eac179e，但该checkout无法看到/比较所需 commit cbd6b47；记录称"无法确认"…建议主根因类别：inventory/tree引用的commit可达性或workflow checkout上下文不足

**这混淆了三个不同的 step。** 同一个 job 里：

| step | 度量什么 | 实际结果 |
|---|---|---|
| `publish_parity.py --check` | 记录 vs 树 | **PARITY FAILED**：`unpublished: 36 / missing: 0 / changed: 3` |
| "the commit the inventory names must be here…" | 该 commit 是否在本 checkout 历史里 | 未比较——因为 workflow 用 `--depth 1`，cbd6b47 不在浅历史里 |
| `tarball_check.py` | 打包件字节 | 通过，0 differ |

它看到了 `tarball_check rc=0` 与 `PARITY FAILED` 并存，也诚实写了"需厘清"，但没有厘清。**厘清后的结论是**：失败来自第一条（36 个文件在树里、不在记录里），第二条是浅克隆造成的"无法比较"（不是"不一致"），第三条与前两条无关。

我在干净 `git worktree`（`git status` 为空）上复现了同一个失败，证明**main 本身就红**，与任何 PR 无关。它建议的"为 inventory 记录的 commit 提供可验证的 checkout"是一剂错药。

## 四、错处二：把同作者的第二实现算作独立信号

表 1 写"互操作/独立实现：有技术性验证信号"，依据是 `second-implementation` 作业成功；表 4 给"外部独立实现"打了 2.0/5。

问题在于：**那个第二实现是同一作者写的**。UIBC-Core 自己的文档对"由写代码的同一台机器产出的证据"的评价是"the weakest possible witness"。用它给"外部独立实现"加分，等于把"内部纪律"记成"外部验证"。

我的修正：**2.0 → 1.5**，理由写清"双实现是作者自建，不是团队外实现"。这与它自己在 §7 里"未验证：外部开发者身份与活跃"的边界是一致的，但表 4 没有贯彻那条边界。

## 五、缺失维度：门禁层

它把 `reseal-gate`、`core-asset`、快照钉住这些当成 job 名单里的一行，没有解释它们是什么。实际上这一层决定了**外人能不能贡献**：

| 门 | 规则 | 后果 |
|---|---|---|
| `reseal-gate`（uibc-core） | 改树必须同 PR 带重封的 outsider 回执 | 不带则整个 PR 红 |
| 核心资产冻结（open-review-bench） | `ip/core_assets.json` 钉住 8 个资产，改则需维护者 `--freeze` | 作者自己改不动 |
| 自钉衍生件 | 生成物必须与树一致，改任一源文件即过期 | 失败不出现在 diff 里 |

它建议的 P0"先修 sdist archive content drift"，**真正动作不是修打包，而是重生成衍生件**。

## 六、我补一条因果验证（它没有做，也不自称做）

它把 UIBC-Core 的失败归因于"内容漂移"，方向对但停在候选。我做了因果验证：

```
在 a7e071f8e0 建 worktree
  pytest tests/test_access.py tests/test_outsider_rerun.py
  -> 3 failed, 42 passed      （ACCESS STALE + receipt DRIFT）

重生成：python tools/access_gate.py            -> ACCESS PARTIAL: 7 MET / 3 PARTIAL / 2 NOT_MET
重封：  python tools/outsider_rerun.py --run --stamp -> OUTSIDER OK tree=fa149cf2c365

再跑同一命令
  -> 45 passed, 0 failed
```

**换一个动作（重生成），三条失败全部消失。** 这是 CONFIRMED，不是候选。

## 七、对表 4 评分的具体意见

| 维度 | 它的分 | 我的意见 |
|---|---|---|
| 理论与协议基础 3.5 | 合理 | 保留 |
| 可重复评测/Bench 3.0 | **偏低** | 我全量实跑：168 PASS / 22 FAIL / 5 BLOCKED，且能抓到相对基线的回归——台子是会红的，3.5 更准 |
| 外部独立实现 2.0 | **偏高** | 同作者第二实现不算外部，改 1.5 |
| 客户/收入 0.5 | 合理 | 无证据即低分，对 |
| 飞轮自驱 1.5 | 合理 | 与我的判断一致 |

## 八、表 5 的验收门槛：好，但缺一条

六条门槛写得可执行，尤其"不可把咨询/赞誉当收入"这一句。缺的是：**外部复跑必须来自不同机器、不同人，并附环境指纹**。同一台机器换个目录跑，不算独立复现——这一点在本项目里已经被踩过（`outsider_rerun` 的设计动机就是它）。

## 九、结论

| 部分 | 评价 |
|---|---|
| 范围自限、未验证清单（§7） | **可作范本** |
| 表 2 元数据、§3.1–3.3 观测 | **全对** |
| §3.4 ORB 根因 | **应重写**：真因是 36 个未发布文件，非 commit 可达性 |
| 表 4「外部独立实现」 | **应下调**：2.0 → 1.5 |
| 门禁层 | **应补一节**：reseal / core-asset freeze / 自钉衍生件 |
| 整改顺序（§5） | 方向大体对；P0 第一条的具体动作需改为"重生成衍生件" |

**可用性判断**：这份比前一份更适合作为**战略讨论底稿**——它看的是生态而非单个 PR，评分框架也自洽。但引用 §3.4 之前必须换掉根因，否则会让人去修一个不存在的问题。

## 十、可复核性

- `gh api repos/LGD-Eval/LGD-Eval/actions/runs/48677422289/jobs` → 逐 step 结论
- `gh api repos/{UIBC/uibc-core,UIBC/uibc-bench,SynomosAI/open-review-bench,LGD-Eval/LGD-Eval}` → 星级/fork/issue
- `git worktree add <tmp> a7e071f8e0` + `pytest tests/test_access.py tests/test_outsider_rerun.py` → 3 failed → 重生成 → 45 passed
- `git worktree add <tmp> origin/main`（ORB）+ `publish_parity.py --check` → `unpublished: 36 / changed: 3`
