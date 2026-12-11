# 合并总账（CONSOLIDATION）· ITU 巴黎贡献件

> 目的：把 doubao、本席（dsh）、88 行 work 稿、各席评审的所有版本**合成一件**待提交件，并说清每一版的去向。
> 结论：**待提交件只有 1 件 = v1.0**（本目录）。其余 4 个版本全部为历史/作废/已撤回。

## 一、版本清单与去向

| 版本 | 文件/指纹 | 来源 | 现状 | 去向 |
|---|---|---|---|---|
| **v1.0** | 本目录 `src/doc/`（spec-template 结构） | dsh 合并 | **唯一待提交** | 待发布 + 提交 |
| v0.3 | 本目录前身（同结构） | dsh | 已被 v1.0 取代 | 折入 v1.0（正文保留） |
| v0.2.1 | `24-ITU-Paris-InputDoc…md`，**11,520 B**，`sha256 da825992…` | doubao floor 1 | **已撤回**（WG1 issue 已 RETRACTED+closed） | 结构并入 v1.0；错误内容弃用 |
| v0.2 | 同路径旧件，**11,717 B**，`sha256 227a7f9f…` | doubao floor 0 | 作废 | 弃用 |
| 81 行 work 稿 | `work/itu-paris-input-doc-20261110.md`，5,331 B | 本工作区 | 已被取代 | 其"act-content 缺口"论证并入 v1.0 |

## 二、从 doubao 版**保留**的（已并入 v1.0）

| doubao 元素 | 并入位置 | 处理 |
|---|---|---|
| §0 30 秒摘要 | v1.0 "Summary of what is proposed" | 保留意图，重写为 4 句 |
| §2 "三种误读"段 | v1.0 "Three readings this contribution avoids" | 保留，三条 |
| §4 三行 Ask 表（accept/decline 路径） | 第 1 章 A1–A3 表 | 保留 |
| Annex A JSON 样例 + 退出码 | 第 6 章 + Annex A（重写） | 保留意图；判据重做 |
| 封面字段（Title/Source/Contact/Date/Meeting/Agenda） | v1.0 封面表 | 保留并补 Action requested/Status |
| IPR 声明 | v1.0 "Intellectual property" | 保留并升级为权利归属行 |

## 三、从 doubao 版**弃用**的（及理由）

| doubao 元素 | 弃用理由 |
|---|---|
| §3 把 A.1.8/A.2.7/A.1.2 当术语/用例/TR 章节 | **硬错**：官方 ToR 三项实义不符（security gap analysis / control plane architecture / delegation artefact）；DSH 与 laoer 均判 P0 |
| "for action 18 Nov (twelve-calendar-day rule)" | 无出处；Circular 仅 23 Nov（laoer P0） |
| DEUSPROOF "independent verification" + 29/31 Oct 日期 | 无出处、违反"E4 未建不得写独立验证"（laoer P0） |
| "publishing as LGD-Eval" | 账号纪律（v0.2.1 已删；v1.0 无品牌词） |
| DataTracker 作投稿入口 + "已报秘书处" | 渠道口径错误且无留痕（v0.2.1 静默删，laoer 记 P1） |
| "5 pages including cover" | 未排版实测；Circular 无页数限制 |
| Annex B "public location 见 Annex B" 但无 URL/命令 | 空承诺（laoer Q3 P0） |

## 四、laoer 四 P0 在 v1.0 的处置

| laoer P0 | v1.0 处置 |
|---|---|
| ToR 项号错锚 | 改为按 ToR §3.1/§3.3/§4.3 映射，不引 A.1.8/A.2.7/A.1.2 |
| 11-18 假硬线 | 删除；只写 23 Nov + 预注册 20 Nov（Circular §7/Key deadlines） |
| independent verification 夸大 | 全文删除；无 DEUSPROOF、无第三方验证声称 |
| 封面缺权利锚 | 新增 "Intellectual property"（© + ARR + Apache-2.0 + 无商标/DOI 声明） |

## 五、外部记录现状（撤回是否干净）

| 项 | 状态 | 证据 |
|---|---|---|
| WG1 章程仓 issue #5 | **已 RETRACTED + closed**（2026-11-10T04:34:22Z） | GitHub API 200 |
| 公开 Gist（doubao 自述 c41d8341…） | **未能匿名核验**（web_fetch failed） | **NV**，需人工打开确认是否删除/标注 |
| v0.2 / v0.2.1 文件 | 仅本地/对话内，无 ITU 提交 | 无 TD 编号、无回执 |

## 六、计数（口径）

| 口径 | 数量 |
|---|---|
| ITU 正式提交件（有编号/回执） | **0** |
| **待提交件** | **1（v1.0）** |
| 历史版本（含作废/撤回） | 4（v0.2、v0.2.1、v0.3、81 行稿） |
| 外部非正式记录 | 2（WG1 issue 已撤；Gist 状态 NV） |
| 台账 15 件（W3C/NTI 等） | 不含 ITU；ITU 入账后应为第 16 件 |

## 七、v1.0 的提交前置（fail-closed）

1. 发布文档仓 + tag `v1.0`（P5/P6/P8 补测）；
2. 外部 AI 回执（P5）；
3. Steven 逐字"发"（P10/P13）；
4. G4 审计席返回（现 NV）。
