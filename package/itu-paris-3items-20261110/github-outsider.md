# GitHub 外人角度实测（匿名，无 token）

> 2026-12-11 家机重做。**公开方式（未登录、无 token）**；`GIT_TERMINAL_PROMPT=0`。
> 覆盖 `links.json` 涉及的两个仓：`FG-TIDA/spec-template`、`FG-TIDA/themes`。

## 1 匿名 clone 实测（真跑，不是读页面）

```bash
GIT_TERMINAL_PROMPT=0 git clone https://github.com/FG-TIDA/spec-template.git spec-template
GIT_TERMINAL_PROMPT=0 git clone https://github.com/FG-TIDA/themes.git themes
```

| 仓库 | clone 退出码 | HEAD（40 位 pin） | 文件数 | 仓库自带可执行命令 |
|---|---|---|---|---|
| `FG-TIDA/spec-template` | 0 | `f739b7d2461ecf963248f004f058f73e4fded26d` | 30 | 有 1 条（见下） |
| `FG-TIDA/themes` | 0 | `95402c08a65e33e748bf7c332870ec96b04bcb1b` | 5 | 无（README 未给可执行命令） |

同一 commit 的 tarball 与 SHA-256（用于第三方复算）：

| 仓库 | tarball 字节 | tarball sha256 |
|---|---|---|
| `FG-TIDA/spec-template` | 156,900 | `3ee24b4c…`（全量见 `github-outsider.md` 旁证 json） |
| `FG-TIDA/themes` | 5,512 | `3f5bec4e…` |

## 2 仓库自带的命令与输出

- `FG-TIDA/spec-template` 的 README/CONTRIBUTING 里出现的唯一命令是 **`git clone`** 本身；仓内无构建脚本、无测试脚本。
- `FG-TIDA/themes` 无任何可执行命令。
- 因此“按文档命令全量实跑”对这两仓**只覆盖到 clone 层**；**不声称**跑通任何仓库功能。

## 3 负控（必须 FAIL）

| 负控 | 做法 | 结果 |
|---|---|---|
| **P6 缺链接清单** | 复制本包为 `.tmp-negctl`，删除 `links.json`，跑 `pre-release-check` | `[FAIL] P6 引用链接直达 — 缺 links.json` |
| **截断 pin 取仓** | `https://codeload.github.com/FG-TIDA/spec-template/tar.gz/f739b7d`（7 位） | **意外成功**（codeload 接受短 sha）→ 记为本机实测发现，**不作为门禁通过依据**；本包的 pin 规则仍要求 40 位 |

负控的意义：门禁会红，不是永远绿的装饰；同时记录“CDN 行为比门禁宽松”这一事实。

## 4 边界

- 只验证：匿名可达、pin 到 40 位、字节与 SHA-256、负控会 FAIL；
- **不声称**：两仓功能可用、内容正确、FG 已采纳本包任何主张；
- 未使用 token、未使用登录态；未把 `.git` 目录带进本包。
