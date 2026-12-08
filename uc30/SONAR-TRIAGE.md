| 条数 | 规则 | 位置 | 决定 |
|---|---|---|---|
| 0 | `css:S4649` | pages/ 与 index.html | 已修（#109）：38 处 `font-family` 缺通用字族 |
| 0 | `pythonsecurity:S8707` | uc30/ uc_lint/ uc53/ | 仓内 6 处真修 + 6 处行尾注明（#111、#112、#113） |
| 0 | `pythonsecurity:S2083` | uc30/ uc53/ | 6 处，随 #111 的 `safepath` 收口一并消掉 |
| 0 | `pythonsecurity:S8705` / `S8701` | demos/ | 5 处：先做形状校验（`_check_entry`、`isfile`），再逐行注明（#114） |
| 0 | `Web:LinksIdenticalTextsDifferentTargetsCheck` | index.html | 已修：32 个链接补 `aria-label` |
| 0 | `githubactions:S8541` / `S8544` | .github/workflows | 已修：`jcs==0.3.0` 锁版本 |
| 0 | `python:S3516` | uc_lint/ | 已修：`--dir` 打错不再 exit 0 |
| 0 | `Web:S5256` | pages/remote-brief.html | 已修：`thead` / `th scope=col` |

## demos/ 那 14 条是怎么处理的（#114）

不能靠一句"demos 是本地工具"了事。分两步：

1. **先做能做的收口**。`REPOS` 里的 slug/pin/name 在使用前过 `_check_entry()` 做形状校验（正则，不合法即退出），
   免得一条坏条目变成 git 的参数或路径的一段；`verify_plan_digest` 读报告前先 `os.path.isfile`。
   子进程本来就只有 list 形式，没有 `shell=True`，也没有拼接字符串。
2. **剩下 14 行逐行注明**（行尾 `# NOSONAR`，理由写在文件头）。理由是同一条，但说清楚：
   这是 demo 跑批器，`--clone/--from` 指向哪个目录由调用者决定，它**必须**能写仓外——
   真实克隆四个第三方仓、解 tarball、在别人仓里跑别人的命令。收进仓根，这个 demo 就复现不了它要复现的东西。

这是"接受风险"，不是"修好了"。区别在于：理由在代码里、在表里，下次谁看见红都能接着判断，
而不是被一个全局关掉的规则盖住。

## 口径与验证顺序

条数取自 `GET /api/issues/search?...&branch=main&resolved=false`：
79 → 76（#105）→ 70（#107）→ 32（#109）→ 21（#111）→ 20（#112）→ 14（#113）→ 0（#114）。

每一步的判据都不是"扫一眼变少了"，而是：本地 `self-test 52/52`、`check_ask_text`/`facts`/`page_commands`/`scope`/`claims`
对得上、`must_reject 5/5`、各脚本自测全过、PR 上 `self-test (3.10/3.12/3.13)` 三档全绿，然后才合并、再重扫。

两个坑记在这里，省下一轮：

- `# NOSONAR` 必须与告警**同一行**，写成上一行的独立注释无效；写成 `# NOSONAR(rule)` 也不认（#112 踩过，6 条一条没掉）。
- 自定义 sanitizer（`safepath.resolve` / `load_json`）Sonar 不认，所以收口之后那几行仍会报；此时标的是"已收口"，
  不是"没管"。
