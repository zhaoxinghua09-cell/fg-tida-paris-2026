# P20 · 复跑稳定性（rerun-stability）

| 项 | 值 |
|---|---|
| 命令 | `python act_content_check.py --selftest`（同一包、同一机、连续两次） |
| 第一次 | exit=0，stdout sha256 `87c60d9dec4ff1b67fbecf402d12f354b7a4b259e5a42cf309ef41bbd8062039` |
| 第二次 | exit=0，stdout sha256 `87c60d9dec4ff1b67fbecf402d12f354b7a4b259e5a42cf309ef41bbd8062039` |
| 一致 | **YES** |
| 日期 | 2026-12-11 |

两次输出逐字节一致；不一致则本文件必须写 NO，不能写成一致。
