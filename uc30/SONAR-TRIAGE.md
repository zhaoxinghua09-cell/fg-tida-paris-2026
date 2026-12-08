# SonarCloud 未解决项的分诊表（2026-12-09）

`main` 上一直红着，前几轮我在文档里写"红是 main 原有状态"——那是把红当背景色。这份表把 79 条拆开，逐类定去留，
免得下次又用一句"历史遗留"盖过去。

| 条数 | 规则 | 位置 | 决定 |
|---|---|---|---|
| 38 | `css:S4649` | pages/ 与 index.html | CSS 里重复/无用的属性。机械可改，但要逐页看上下文，未动 |
| 21 | `pythonsecurity:S8707` | uc30/ demos/ uc_lint/ | CLI 参数直接进 open()。**多数不能一律收进仓内**：demos 的 --out 是给人写到桌面的，收窄就削掉真实用途 |
| 6 | `pythonsecurity:S2083` | uc30/ uc53/ | 路径来自文件内容。要按"这份文件从哪来"逐条判断 |
| 0 | `Web:LinksIdenticalTextsDifferentTargetsCheck` | index.html | 已修：32 个链接补 `aria-label`（可见文字不动）。原来一屏里 13 个链接都叫 "html"，读屏用户听到的是十三个一样的词 |
| 3 | `pythonsecurity:S8705` | demos/ | 命令参数注入。同上，demos 是本地工具 |
| 2 | `pythonsecurity:S8701` | demos/ | 命令注入（run_paris_pack）。 |
| 0 | `githubactions:S8541` | .github/workflows | 已修：`pip install --only-binary=:all: jcs==0.3.0` |
| 0 | `githubactions:S8544` | .github/workflows | 已修：同上，版本已锁；`requirements-d4.txt` 同步 |
| 0 | `python:S3516` | uc_lint/ | 已修：`main()` 恒返 0 的背后是真问题——`--dir` 打错也 exit 0，现改 exit 2 |
| 0 | `Web:S5256` | pages/remote-brief.html | 已修：加 `thead`/`th scope=col`，样式 `th.sr` 挪出可视区，**版式与打印不变** |

## 已经处理掉的

- `githubactions:S8541` / `S8544`：`.github/workflows/uc30-self-test.yml` 的 `pip install jcs` 改成 `--only-binary=:all: jcs==0.3.0`，`requirements-d4.txt` 同步锁 `jcs==0.3.0`（PyPI 有 `jcs-0.3.0-py3-none-any.whl`，纯 wheel，不需要编译）。
- `python:S3516`：`uc_lint/lint_uc_template.py` 的 `main()` 两个分支都 `return 0`。查下去不是风格问题——`--dir` 打错时它照样打印 `cases 0` 并 exit 0，是一个**在输入不存在时通过的检查**。现在 exit 2。顺带发现 `--self-test` 读 `uc_lint/bodies/*.json`，那个目录不在仓里，从公开仓克隆跑必然 FileNotFoundError；改成内联夹具，5 条断言，不依赖外部文件。

## 为什么不一把扫掉

38 条 CSS 是机械问题，21 条路径问题是**设计问题**：`demos/` 与 `uc30/cli.py` 的 `--out` 本来就是让人写到仓外的，
一律收进仓内会让工具失去用途，但收与不收必须逐条说清楚理由，不能靠"加个 nosonar"混过去。

## 下一轮的顺序（已定，不重排）

1. ~~`python:S3516` 与 `Web:S5256`~~：已做（#105、#107）。
2. ~~`Web:LinksIdenticalTextsDifferentTargetsCheck`~~：已做（#107）。
3. `pythonsecurity:S8707` 里 `uc30/` 的 13 条：这些是核验器，输入本来就该来自仓内。
4. `demos/` 的 14 条：逐条写明"这个参数为什么必须能指向仓外"，然后决定是留注释还是加 `--allow-outside` 显式开关。
5. 38 条 CSS：最后做，因为它不影响任何判定，只影响观感。

## 口径

条数取自 2026-12-09 的 `GET /api/issues/search?...&branch=main&resolved=false`：修前 **79**，#105 后 **76**，#107 后 **70**
（#105 掉 S8541/S8544/S3516；#107 掉 5 条链接文本 + 1 条表头）。剩下的 70 条分布见上表，
**main 仍然是红的**，这份表只是把红拆开，没有把红说成绿。
