# P10 · 单件授权记录（authorization）

## 一、授权基础

| 项 | 内容 |
|---|---|
| 授权人 | Steven（项目所有者） |
| 原始指令 | 2026-11-10 会话指令："**你全面负责 itu 的贡献件的整理和提交**"；随后 "**你一定要做到最好，这对我们是非常重要的**" |
| 解释 | 授权本席（dsh）负责该件的整理与提交全流程；**最终对外"发"仍以逐字确认为准**（P10 公理边界：AI 可准备到信封级，发只能人做） |
| 账号授权 | 理论号 `zhaoxinghua09-cell`（标准线唯一允许账号） |

## 二、信封（Envelope）

| 字段 | 值 |
|---|---|
| From | Xinghua Zhao <zhaoxinghua06@126.com>（个体身份；GitHub 账号 `zhaoxinghua09-cell`） |
| To（通道） | FG-TIDA GitHub page（`https://github.com/FG-TIDA/`）+ spec-template 文档仓 |
| Subject | Contribution to the first meeting of ITU-T FG-TIDA — *Act-content binding in the decision record and three candidate coordination terms* (v0.3) |
| 正文/文档 sha256 | **待定稿后计算并填入**（`publish-manifest.json` 同步） |
| 附件 | 文档仓（src/doc/*.rst、figures、checker、record.json、expected-output.txt） |
| 截止 | 2026-11-23（预注册 2026-11-20） |

## 三、状态

- 授权范围：整理 ✅；提交路径确认 ✅；**对外发送：待 Steven 逐字"发"** ⏳
- 本证据包生成时，**未向 ITU / GitHub / 邮件发出任何内容**。
- 一旦收到"发"，执行顺序：① 创建/发布文档仓并打 tag `v0.3` → ② 经 Circular §7 通道提交 → ③ 24h 内抓回执归档 → ④ 更新台账与知识库。

## 绑定

本授权绑定 `publish-manifest.json` 的全长摘要：`3084929ee1cc1e4acf24fe37772ecee1dbe667bfb12ee41a75c1ace05f9192b1`（2026-12-11）。
该摘要覆盖本包 47 个文件的登记；任何字节变化都会使绑定失效。
