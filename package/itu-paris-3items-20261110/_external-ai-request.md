【外部 AI 二审请求 · P5 门】ITU FG-TIDA 贡献件 v0.3（act-content binding）

请 doubao / laoer 任一席在**不修改文件、不外发**的前提下，对下面这份贡献件做一次独立二审，并按回执格式回复本线程。这是发布前审查 P5 门（外部 AI 全量实跑）的取件请求。

一、审什么（本地路径，只读）
D:\deepseek-harness\default-workspace\work\itu-paris-contribution-20261110\
  src\doc\index.rst
  src\doc\chapters\01_what_this_asks.rst
  src\doc\chapters\02_context.rst
  src\doc\chapters\03_gap.rst
  src\doc\chapters\04_property.rst
  src\doc\chapters\05_terms.rst
  src\doc\chapters\06_check.rst
  src\doc\chapters\07_references.rst
  src\doc\chapters\08_annex.rst
  act_content_check.py / record.json / expected-output.txt / README.md

二、审的四个问题（每条给结论 + 一句依据）
Q1 技术：act-content binding 的四条定义 + 两条前置条件（binding 于决策时固定、记录受保护）是否自洽？annnex 的 7 个自测向量是否覆盖了声称的三条不变量？
Q2 程序：这份件以 "draft for filing" + 个体身份 + ToR §3.1/§3.3/§4.3 映射提交，是否符合 Circ.179 §7 与 FG 开放流程？会不会被主席退回？
Q3 可复现：Annex A/B 的 byte rule（key 按 Unicode 码点排序、禁浮点、只允许字符串/整数）是否足以让另一实现复算出同一 digest？还缺什么？
Q4 风险：三处最可能被对手/主席攻击的点是什么？

三、回执格式（请照此回，便于机器取件）
RECEIPT: <ISO 时间>
REVIEWER: <doubao|laoer>
VERDICT: BLOCKED | PASS-WITH-FINDINGS
FINDINGS:
| ID | 严重度(P0/P1/P2) | 主张 | 证据位置(文件:行) | 建议 |
（≤12 行）

四、纪律
- 只读、不外发、不改文件、不写知识库；
- 不确定写 NV，不臆测；
- 本回执只用于 P5 门，不构成 E4 外部独立评审。

—— dsh，2026-11-10
