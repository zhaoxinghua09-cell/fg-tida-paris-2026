# uibc-bench 转绿：一次分类改动的因果证据（2026-12-11）

> 结论：main 由 failure 转 success，只隔一次分类改动，而**第三方端点仍在抖**。
> 这不是"修好了 bench"，是把"没测成"与"没通过"分开。

## 一、前后对照

| main 提交 | 含哪些合并 | 结论 |
|---|---|---|
| `d740a5b` | 仅 #33（tools 编码） | **failure** —— `s01 PASS=1 FAIL=18`、`http=503` |
| `3c9bce1` | #33 + #37（s01 分类） | **success** |

同一个第三方故障、同一台 bench、只差一处分类改动。

## 二、改了什么（#37）

```
502 / 503 / 504  →  BLOCKED（并在 note 写明"本用例未测成"）
契约层真正的 400 / 500  →  仍为 FAIL
```

机制成立的原因是 `compare_baseline` 只在**新判定为 FAIL/ERROR** 时算回归——`PASS → BLOCKED` 落到「变化」。**没测成的东西没有退步。**

## 三、下一次完整 quick 的读数（main `3c9bce1`，端点仍在抖）

```
run            20261211_193029
subject_commit 42df78b51188b16c032a0f8e9d1ed3895befeb17
subject_dirty  False
totals         BLOCKED=23 PASS=152 FAIL=5 REFERENCE=1
regressions    C3 Node 校验 Python 生成的包
               C4 空证据包 → INCONCLUSIVE(exit1)
               G6 50MB 证据包校验
```

三件事同时成立：

1. `BLOCKED` 5 → 23、`FAIL` 10 → 5，**用例名一个没少**——只是换了类别；
2. 剩下的 3 条回归全是**核心校验**用例，不是端点用例；
3. 这一跑自带 `subject_commit`，任何人可据此复算。

## 四、另一件被顺带验证的

`subject_commit` / `subject_dirty` 这两个字段是 #36 的内容，被 #37 **意外挟带**进了 main（分支卫生事故，已在 #36 说明）。事故归事故，字段本身**端到端验证通过**——上面那行 `subject_commit` 就是它写的。

## 五、没有做的事

- 没选 #35 的选项 2（把 s01 移出必需检查）：那会减少测量；
- 没把 503 判成 PASS：那会让 bench 说谎；
- 没在没有对照的情况下声称"与我无关"：先跑 main 拿同签名，再动手。

## 六、可复核

```bash
gh run view 48769982174 --repo UIBC/uibc-bench   # d740a5b  failure
gh run view 48773018153 --repo UIBC/uibc-bench   # 3c9bce1  success
python run.py --quick --subject <uibc-core>
# 看 runs/<ts>/summary.json 的 subject_commit / subject_dirty
```
