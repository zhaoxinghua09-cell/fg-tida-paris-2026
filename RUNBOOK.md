# RUNBOOK — 5 分钟复跑（给 FG-TIDA 的同事）

> 目标：拿到本仓，**一条命令**跑完 11 个套件，不需要凭据、不需要 git。
> 实测环境：Windows 11 / Python 3.13（3.10+ 应可），2026-11-29。

## 1 一条命令

```bash
python demos/run_paris_pack.py --fetch .\_work
```

它会：

1. 从 `codeload.github.com` 下载四个仓（钉在各自 commit），用 Python 自带 `tarfile` 解压；
2. 依次跑 11 个套件；
3. 写 `demos/run_report.json`；
4. **只有 11 条全部匹配才 exit 0**。

预期输出末行：

```
PASS 11 / FAIL 0 / SKIP 0
```

## 2 你需要什么

| 项 | 要求 | 说明 |
|---|---|---|
| Python | 3.10+ | 只用标准库；不需要 `pip install` |
| 网络 | 能访问 `codeload.github.com` | 只下载，不上传 |
| node | 可选 | 没有 node 时 JS wire 套件记 **SKIP**，不算通过也不算失败 |
| 凭据 | **不需要** | 全程匿名 |
| git | **不需要** | `--fetch` 用 tarball；想用 git 才用 `--clone` |

## 3 三种跑法

```bash
python demos/run_paris_pack.py --fetch .\_work   # 推荐：无 git、无凭据
python demos/run_paris_pack.py --clone .\_work   # 有 git 时
python demos/run_paris_pack.py --from  .\_work   # 已经有一份时
```

## 4 常见卡点（我们踩过的）

1. **Windows 上用 `tar.exe` 解压会失败**（含中文路径的仓，报 "Invalid empty pathname"）。`--fetch` 内部用 Python `tarfile`，不受影响；手动解压请用 7-Zip 或 Python。
2. **`node` 不在 PATH**：JS 那条记 SKIP。想拿满 8/8，把 node 加进 PATH 再跑一次。
3. **`SKIP` 不是 PASS**：报告里 SKIP 单列，退出码仍是 0 只代表"没失败"，不代表"全跑过"。

## 5 这条命令不证明什么

- 不证明独立验证：跑的人还是你和我，`run_report.json` 里的 `note` 写明 "A run by the author is not independent verification"。
- 不证明结论正确：它只证明"这些测试在这些输入上给出了这些结果"。
- 不替代读文档：主张与边界在 `FINAL_PACK.md` 与 `pages/*`。

## 6 只要看一页

- 总览：`pages/pack-map.html`（一屏）
- 三组：`pages/wg-sheet-wg0/1/2.html`
- 缺口：`pages/our-gaps.html`
- 引用：`SOURCES.md`
