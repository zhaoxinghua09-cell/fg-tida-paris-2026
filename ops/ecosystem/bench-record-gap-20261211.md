# 基准运行记录缺一格：被测提交号

> 发现于 2026-12-11，用 `tools/gh-file-regressions.py` 给 `UIBC/uibc-bench` 开第一张真实工单时。
> 结论：`summary.json` 只记路径，不记提交。于是**一次回归在一天之后无法复现**。

## 一、现象

`uibc-bench` 每次运行写 `runs/<timestamp>/summary.json`，字段为：

```
when, subject, timeout, groups, totals, baseline, baseline_note, platform
```

`subject` 是一个**本机路径**，例如 `D:\...\uibc-core`。没有 commit，没有 dirty 标记。

于是：

- 同一路径明天是另一棵树，`subject` 无法指向"当时测的是什么"；
- 由它派生的工单（如 `UIBC/uibc-bench#34`）也只能写路径；
- 谁想复核，得猜当时 HEAD 是哪个。

## 二、我差点犯的错

第一版工具顺手用**当时**的 `git rev-parse HEAD` 填上去，得到 `42df78b5…`——那是我自己分支的 HEAD，不是这次运行测的那个提交。**那是编造。**

改成如实写：

> **the run did not record a commit**, so this issue cannot say which tree it measured; a path alone does not identify a tree

并把这句"记录本身有缺口"写进工单正文，而不是留白。

## 三、为什么这条值得单列

这套生态里其它地方都很在意可复现：回执带 `tree=<hash>`、快照带 `tool_sha256`、外部复跑带 `manifest sha256`。**唯独最常用的那件——基准运行记录——没有记被测提交。**

而它是所有回归结论的源头。

## 四、修法（一行级）

在 `run.py` 写 `summary.json` 的字典里加两项：

```python
"subject_commit": subprocess.run(["git","-C",subject,"rev-parse","HEAD"],
                                 capture_output=True, text=True,
                                 encoding="utf-8", errors="replace").stdout.strip() or None,
"subject_dirty": bool(subprocess.run(["git","-C",subject,"status","--porcelain"],
                                     capture_output=True, text=True,
                                     encoding="utf-8", errors="replace").stdout.strip()),
```

要点：

1. 必须带 `encoding="utf-8"`——否则又落回同一类 cp936 缺陷；
2. 取不到就写 `None`，并在报告里显示 `unknown`，不要静默省略；
3. `dirty` 也要记：脏工作树上的运行，提交号本身不足以描述被测内容。

## 五、当前状态

- 工具已改为"有 commit 就写、没有就说没有"；
- `UIBC/uibc-bench#34` 已按此更正；
- `run.py` 的改动**尚未提交**：`uibc-bench` 的 CI 此刻被外部端点 503 干扰（PR #33 同一原因），改打分路径拿不到干净的前后对比。等端点恢复再一并做。

## 六、可复核

```bash
python -c "import json;d=json.load(open(r'<run>/summary.json',encoding='utf-8'));print(sorted(d))"
# 输出里没有 subject_commit / subject_dirty
```
