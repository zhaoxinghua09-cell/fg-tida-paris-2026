# Issue / PR 卫生政策（2026-12-11）

> 目的：把"要不要关"从临场判断变成可复跑的策略，避免两个方向的错误——该关的不关（队列腐烂），不该关的乱关（撤回技术立场）。
> 实现：`tools/gh_hygiene.py`；输入是 `tools/gh-plan.mjs` 产出的 `plan.json`。

## 一、三条硬规则

| # | 规则 | 为什么 |
|---|---|---|
| H1 | **贡献者的 PR 永不自动关闭** | 实证研究显示，PR 被作者放弃的第二大原因是**维护者迟迟不评审**（22.6%）；把这种情况算成"作者失联"并关掉，是把自己的延迟记在别人账上 |
| H2 | **实质提案的"零回复"不是"死亡"** | 对外海投的"Cross-link"是外联，可以清；`[Proposal]`、`[Use Case]`、`Contribution:` 是技术立场，关掉等于撤稿 |
| H3 | **一次催促，然后关** | 静默关闭对作者不友好；但反复催促是骚扰。给一次，等宽限期，再关 |

## 二、阈值

| 对象 | 条件 | 动作 |
|---|---|---|
| **我方对外 PR**（提给别人的） | 静置 ≥30d 且 **CI 红 / 有冲突** | 直接关闭，说明"是超时不是拒稿，可重开" |
| 同上 | 静置 ≥30d 但干净 | **默认不动**；`--nudges` 才发一次催促 |
| 同上 | 静置 30–44d | 属宽限期，不关 |
| **我方海投 issue** | 0 回复 且 ≥30d 且标题命中外联模板 | 静默关闭（不发通知） |
| **实质 issue** | 0 回复 | **hold**，只登记，不关 |
| 我方最后发言的 issue | 静默 ≥21d | 默认不动；`--nudges` 才催一次 |

外联模板（只有这些算"外联"）：`cross-link suggestion`、`independent third-party evaluation`。

## 三、依据

| 来源 | 做法 | 我们采纳的部分 |
|---|---|---|
| [Apache Flink/Beam 的 stale PR 讨论](https://lists.apache.org/thread/6yoclzmvymxors8vlpt4nn9r7t3stcsz) | 阈值约"3 个月不活跃 + 1 个月刷新"；自动关闭被部分社区认为过激 | 取"先催后关"，不取自动关 |
| [SSW：清理陈旧 PR](https://www.ssw.com.au/rules/clean-up-stale-pull-requests) | **Chase once, then close**；明说"因不活跃关闭，不是拒绝"，可重开 | H3 + 关闭话术 |
| [ag2 TRIAGE_POLICY](https://github.com/ag2ai/ag2/blob/0accb779538a66dc9ec1018e3c13b05bab2f8afc/.github/review/TRIAGE_POLICY.md) | 每个关闭都带 `resolution:*` 理由标签；重复件链接原件 | 关闭必须带 reason 字段并入账本 |
| [Abandoned PR 实证研究（ACM）](https://dl.acm.org/doi/fullHtml/10.1145/3530785) | 22.6% 的放弃源于维护者未评审 | H1 |
| [gstack issue triage](https://github.com/garrytan/gstack/blob/18febd270ae57c0d2e1c9926873e47838d15e60a/docs/triage.md) | 关闭必须能指到原因（`already_fixed <commit>` / `won't fix` + 复核版本） | 关闭话术要可核对 |

## 四、运行

```bash
python tools/gh_hygiene.py --plan reports/github-triage-<stamp>/plan.json            # 干跑，只打印
python tools/gh_hygiene.py --plan reports/github-triage-<stamp>/plan.json --apply    # 执行
python tools/gh_hygiene.py --plan ... --apply --nudges                               # 额外发一次催促
```

- 默认**不发任何评论、不关实质件**；
- 每条动作写入 `hygiene-ledger.json`（repo/number/reason/note/ok/时间），可回滚；
- 关闭话术固定包含"因不活跃关闭、不是拒绝、可重开"。

## 五、当前结果（2026-12-11 16:20）

跑完处置后，机械层面已无可关项：

```
policy: outbound idle>=30d (hard close) | issues 0-reply age>=30d (close) | ours-last idle>=21d (nudge)
  hold  GenAI-Security-Project/agent-control-standard#288  substantive-no-response
  hold  fg-tida-wg0/use-cases#53                            substantive-no-response
  hold  abisheakp197/nti-spec#30                            substantive-no-response
```

剩下的都是要人判断或要对外发言的，见 `reports/github-handled-20261211.md`。
