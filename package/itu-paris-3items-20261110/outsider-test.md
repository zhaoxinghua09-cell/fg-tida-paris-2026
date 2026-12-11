# P4 · 外人零凭据实测（outsider-test）

环境：未登录浏览器/匿名 HTTP（web_fetch，无 cookie、无账号）；干净环境；2026-11-10。

## 一、引用链接（匿名可达）

见 `links.json`：14 条全部实测 **HTTP 200**。逐条结果：

| # | URL | 结果 |
|---|---|---|
| 1 | https://www.itu.int/md/T25-TSB-CIR-0179/en | PASS 200 |
| 2 | https://www.itu.int/en/ITU-T/focusgroups/tida/Pages/ToR.aspx | PASS 200 |
| 3 | https://www.itu.int/en/ITU-T/focusgroups/tida/Pages/default.aspx | PASS 200 |
| 4 | https://www.itu.int/rec/T-REC-A.7 | PASS 200 |
| 5 | https://github.com/FG-TIDA | PASS 200 |
| 6 | https://github.com/FG-TIDA/spec-template | PASS 200 |
| 7 | https://fg-tida.github.io/.github/ | PASS 200 |
| 8 | https://www.rfc-editor.org/info/rfc8785/ | PASS 200 |
| 9–13 | themes #5 / #42 / #43 / #59 / #60 | PASS 200 |
| 14 | themes PR #15 | PASS 200 |

## 二、可执行件（干净环境复跑）

| 项 | 命令 | 结果 |
|---|---|---|
| 自测 7 向量 | `python act_content_check.py --selftest` | **PASS**（7/7，exit 0） |
| 样例记录 | `python act_content_check.py record.json` | **PASS**（exit 0） |
| 依赖 | 仅 `hashlib/json/sys`，离线 | PASS（无网络、无第三方包） |

## 三、不可达/未完成（如实标 NV，不写成通过）

| 项 | 结果 | 说明 |
|---|---|---|
| TIDA DataTracker | **FAIL**（`fetch failed`） | 官方投稿表单不可达；不影响文件质量，但阻断"表单提交"动作 |
| 本文档公开仓库 | NV | 尚未发布；发布后补测 200 |
| 构建产物（HTML/PDF） | NV | 本地无 Sphinx；由模板的 GitHub Actions 构建后补测 |
| 巴黎会议临时议程（TD） | NV | 未公开 |

## 四、结论

- 14/14 引用链接匿名可达，无死链。
- 校验脚本在干净环境可复跑，输出与 Annex A 逐字一致。
- 两项外部依赖（DataTracker、公开仓库/构建产物）尚未闭环，已列入 `publish-manifest.json` 的 NV。

## 四、负控（negative control，必须 FAIL）

| 项 | 做法 | 结果 |
|---|---|---|
| 篡改记录 | 复制 `meta-itu-wg0-usecases.json`，把首个记录换成 `{"tampered": true}`，存 `.tmp-negctl.json`，跑 `python act_content_check.py .tmp-negctl.json` | **exit=1**，输出 `no act_binding object: record does not identify the act content` |

结论：检查器会红。干净环境、无凭据、全量路径（自测 7 向量 + 样例记录 + 负控各跑一遍）。
