# P17 · 零上下文评审证据（zero-context-review）

- 对象：ITU-T FG-TIDA 贡献件 v0.3（act-content binding + 三术语）
- 目的：证明评审由**无历史上下文的评审者**完成
- 方式：4 个 fresh `subagent` / `teammate`（未使用 fork，未继承主会话历史）
- prompt 仅含：角色、评审维度、目标文件绝对路径、只读源、输出格式、禁止事项
- 时间：2026-11-10

## 评审者清单

| # | 角色 | 标识 | 结论 | findings | 是否带证据位置 |
|---|---|---|---|---|---|
| G1 | 主席/程序 | `itu-g1-chair`（fresh） | BLOCKED | 14（P0×1、P1×9、P2×4） | 是（文件:行 / URL） |
| G2 | 技术 | `itu-g2-tech`（fresh） | PASS-WITH-FINDINGS | 7（P1×3、P2×4） | 是（文件:行 + 实测） |
| G3 | 竞争/风险 | `itu-g3-risk`（fresh） | BLOCKED | 12（P0×1、P1×8、P2×3） | 是（文件:行 / URL） |
| G4 | 审计/回源 | `itu-g4-audit`（fresh，进行中） | 待回 | — | — |

## 关键 P0/P1/P2 批评与处置

- **P0**：G1-F1 "Filed 无提交证据" → 采纳，改 "Draft for filing"。
- **P1**：G2-F1 "只证记录自洽" → 采纳，加两条 precondition 与边界声明。
- **P1**：G2-F2 "类级占位记录通过" → 采纳，脚本拒绝占位（exit 2）。
- **P1**：G2-F3 "outcome 未纳入 digest 却未点名" → 采纳，排除表增行。
- **P2**：G2-F4 "exit 3 死代码" → 采纳，改为浮点不可规范化并加向量。
- **P0**：G3-1 "仓库/tag 未发布即引用" → 采纳，改为"提交前发布 + 封面 SHA-256 兜底"。
- **P1**：G3-6 "改名他人构念 + 重复句" → 采纳，改 alias 并删重复句。
- **P1**：G3-8 "falsify 与未验证冲突" → 采纳，改 "re-run and verify"。
- **P2**：G3-10 "Circular 日期口径" → 采纳，三层日期并列。

## 失败处理

- 4/4 均已启动；G4 尚未返回 → 按 fail-closed 记 **NV**，不以其缺席放行；其结论返回后追加。
- 未把任何评价写成"外部独立评审 / E4"；E4 未建。
