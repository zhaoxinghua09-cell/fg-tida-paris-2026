# 自测会不会红：变异实测

一个只会绿的自测，和一个什么都不断言的自测，从外面看是一样的。2026-12-09 在邻居仓看到过这件事的极端形态：
一条夹具把"页面动了"从 False 翻成 True 期待被拒，而那几天页面**真的**动了，标记本来就是 True，翻一次等于没翻——
那条自测悄悄不再证明任何事，整张表照样全绿。

我们的做法是把这件事变成可执行的一步：`uc30/prove_red.py`。断一条、跑一次、`expect 非 0`、`git checkout` 恢复。

| 用例 | 断在哪 | 跑什么 |
|---|---|---|
| 记录判定 | `fixtures/EXPECTED.json` 里一条期望结论 `PASS` → `FAIL` | `python3 -m uc30.cli self-test` |
| 仓根边界 | `safepath.resolve()` 的 `commonpath` 判断改成 `inside = True` | `python3 uc30/safepath.py --self-test` |
| 导出格式 | VC 的记录类型 `Uc30EvidenceRecord` → `Uc30Record` | `python3 uc30/export_record.py --self-test` |
| UC53 判定 | 每份草稿的判定直接写成 `PASS` | `python3 uc53/check_uc53.py --self-test` |
| 模板体检 | 从 `BASE` 里删掉 `('title', 'Title', False)` | `python3 uc_lint/lint_uc_template.py --self-test` |

现在 5/5 都会红。

## 它抓到的两条真问题

1. **`uc30/__pycache__/*.pyc` 四个文件被提交过。** 公开仓里躺着与本机 Python 版本绑定的字节码，而且随本地测试不断变脏。
2. **`uc_lint` 自测里那条"字段总数固定"是自指的**：`a1['n_fields'] == len(LABELS)`，两边都由 `BASE` 算出来。
   把 `title` 从 `BASE` 删掉，自测**照样 6/6**。已改成钉"某一行有/没有"，现在 7/7。

## 边界（写清楚，别当成保证）

- 它证明的是"这 5 条自测在对应缺陷下会红"，不是"所有断言都有牙"。仓库里还有几十条断言没被这么试过。
- 它只改 `CASES` 里列的 5 个文件，恢复范围也一样，所以脏树保护只挡这 5 个文件的本地改动——
  保护范围比恢复范围大，会把别处的活儿误伤（这条是 2026-11-29 那类事故的教训）。
- 它**不联网**，也不验证"夹具描述的外部世界还成立"。第 69 段那种"数据追上了夹具"的失效，只能靠
  `uc30/neighbours/scan.py --check` 这类对外读数去发现，两者不能互相替代。
