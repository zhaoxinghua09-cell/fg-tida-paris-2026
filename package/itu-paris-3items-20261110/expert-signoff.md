# 专家签署（expert-signoff）

> **状态：VOIDED（第三轮待确认）** —— 2026-12-11 按原件核对结果修正了 H3/H5 两处描述与版本注，签署字节再次变化；需签署人确认后作第三轮签署。


> **状态：VOIDED（2026-12-11 字节变更后失效，等待签署人重新确认）**
>
> 下文的签署记录保留原样作为历史；但签署条件写明“任一字节变化自动失效”，而 2026-12-11 之后有 7 个证据文件 + manifest 被更新，**条件已触发**。
> 本文件不再代表当前字节已获授权；重新签署前，本包不得以“已签”对外描述。

> 签署方式：**A（文件内声明 + 桥仓提交作为证据）**。由人类专家本人确认；席位只记录，不改结论。

## 生成物说明

本轮签署覆盖 50 个文件。其中 `pre-release-check.out` 与 `pre-release-report.json` 是检查器的**生成物**：
重跑检查器会更新它们，属正常；重跑后以 `evidence-manifest.json` ↔ `publish-manifest.json` 的闭环复算为准
（两者必须互相一致），**无需因生成物更新而重新签署**；若证据件本身（research/redteam/outsider/external-ai/links/
github-outsider/citation-check/authorization/coi/signoff 等）改动，则签署失效，需重新确认。

## 第三轮签署（2026-12-11 11:3x）

签署人于 2026-12-11 确认按原件核对结果修正后的字节，并授权第三轮签署（方式 A）。
相对第二轮，字节变化仅限三处：H3 的 DataTracker 表述、H5 的 Effect/binding digest 表述、版本注（v1.3 vs v0.3.1）。

## 签署（第二轮确认，2026-12-11 10:4x）

> 第一轮签署因字节变更失效（7 个证据文件 + manifest 更新）。签署人于 2026-12-11 明确确认
> **重新签署当前字节**；本轮由席位记录，结论由签署人给出，不由席位代写。

## 绑定方式（可复算闭环）

单个数无法同时嵌入自身。本包的绑定是三段闭环，任取一段都能复算：

1. 本文件列出被签署的 **文件清单（50 项）**；
2. `evidence-manifest.json` 记录 `publish-manifest.json` 的 sha256；
3. `publish-manifest.json` 记录本文件（及全包 50 个文件）的 sha256。

因此：改任一文件 → manifest 哈希变 → evidence-manifest 与 manifest 不一致；改 manifest → evidence-manifest 不一致。
签署时点的 manifest 文件清单为 **50 项**，其哈希见 `evidence-manifest.json`。

## 签署

专家：Xinghua Zhao (Steven Zhao)

身份：Individual expert, no organisation represented

ORCID：0009-0001-0512-1237

日期：2026-12-11

结论：PASS（有条件；第三轮，覆盖 H3/H5 更正与版本注）

条件：仅对本包当前字节有效；以 `publish-manifest.json` 的 47 个文件全长 sha256 为准。任一字节变化，本签署自动失效。

确认方式：字节与 manifest 哈希逐项确认（47 个文件，全量 64 位 sha256）。

## 签署（第二轮确认，2026-12-11 10:4x）

> 第一轮签署因字节变更失效（7 个证据文件 + manifest 更新）。签署人于 2026-12-11 明确确认
> **重新签署当前字节**；本轮由席位记录，结论由签署人给出，不由席位代写。

## 绑定方式（可复算闭环）

单个数无法同时嵌入自身。本包的绑定是三段闭环，任取一段都能复算：

1. 本文件列出被签署的 **文件清单（50 项）**；
2. `evidence-manifest.json` 记录 `publish-manifest.json` 的 sha256；
3. `publish-manifest.json` 记录本文件（及全包 50 个文件）的 sha256。

因此：改任一文件 → manifest 哈希变 → evidence-manifest 与 manifest 不一致；改 manifest → evidence-manifest 不一致。
签署时点的 manifest 文件清单为 **50 项**，其哈希见 `evidence-manifest.json`。

## 签署对象

| 项 | 值 |
|---|---|
| manifest 文件数 | 47 |
| manifest sha256（v2 门补齐后） | `84c59e47538872ced93a23fe713b39b8209a50e2b47e035dff08bdd6af3c9693` |
| 九项证据 | B1–B9 = 9/9 |
| 未过门 | P15（缺已发布位置 url） |

## 签署（第二轮确认，2026-12-11 10:4x）

> 第一轮签署因字节变更失效（7 个证据文件 + manifest 更新）。签署人于 2026-12-11 明确确认
> **重新签署当前字节**；本轮由席位记录，结论由签署人给出，不由席位代写。

## 绑定方式（可复算闭环）

单个数无法同时嵌入自身。本包的绑定是三段闭环，任取一段都能复算：

1. 本文件列出被签署的 **文件清单（50 项）**；
2. `evidence-manifest.json` 记录 `publish-manifest.json` 的 sha256；
3. `publish-manifest.json` 记录本文件（及全包 50 个文件）的 sha256。

因此：改任一文件 → manifest 哈希变 → evidence-manifest 与 manifest 不一致；改 manifest → evidence-manifest 不一致。
签署时点的 manifest 文件清单为 **50 项**，其哈希见 `evidence-manifest.json`。

## 签署后变更（如实记录）

签署之后只发生一处机械变更：在 `publish-manifest.json` 追加 `url`（发布位置）与 `publish_note`，
并据此重算 manifest 摘要（即上方“发布位置回填后”的值）。**47 个被签署文件的字节未变**。
该回填由本次会话的 owner 指令授权（“全部按照你的建议…收尾推送”），不属于内容变更。

## 签名证据（方式 A）

本文件随桥仓提交入库：**桥仓提交 `914b33dd356d`**（seats，2026-12-11）即签名证据；作者与时间可在桥仓提交历史核对。

## 边界

- 不表示内容经第三方验证（外部 AI 评审与红队发现单列于 `redteam.md`）；
- 不表示 FG 已采纳任何主张；
- 未处置事项不因本签署消失。
