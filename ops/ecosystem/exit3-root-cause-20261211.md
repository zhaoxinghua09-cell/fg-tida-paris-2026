# 三条核心回归的共同根因：都是 `exit=3`

> 2026-12-11，main `3c9bce1`，`--only s03,s07`。记录 `20261211_193359`。
> 结论：三条回归不是三个问题，是**一个退出码分类问题**；且**两侧都可能错**，我没有单方面改。

## 一、读数

| 用例 | 现在的断言 | 实测 |
|---|---|---|
| `C3 Node 校验 Python 生成的包` | `returncode in (0, 1)` | `node exit=3`，判定 `INCONCLUSIVE`，失败检查 `[]` |
| `C4 空证据包 → INCONCLUSIVE(exit1)` | `res=="INCONCLUSIVE" and code==1` | `result=INCONCLUSIVE exit=3` |
| `G6 50MB 证据包校验` | `returncode in (0, 1)` | `verify exit=3` |

C4 的 note 自己写着「**三值判定语义正确**」——判定是 `INCONCLUSIVE`，正是这条用例要验的东西。**差的是进程状态码。**

## 二、为什么不能直接判 bench 过时

被测仓文档同时定义了两类：

- `README.md` §357：`result INCONCLUSIVE，exit 1`，**这是正确结果不是故障**；
- `README.md` §580：*A setup problem exits 3 and writes no receipt*；
- `ADOPTION-MEASUREMENT.md`：`unmeasured` 桶使判定成为 `INCOMPLETE`，**exit code 3**。

**`3` 是真实且已文档化的一类——但它是"环境/不完整"类，不是 `INCONCLUSIVE` 类。** 这三条用例给出的判定是 `INCONCLUSIVE`，却用了文档指派给另一种情形的退出码。

## 三、决定谁该改的那个问题

> 空证据包与 50MB 包，在被测仓当前的模型里，到底属不属于"setup problem"（无可核验内容 → 起不来）？

- **若 setup 类正确** → bench 的三条断言过时，应放宽到接受 `3`，但仍要求报告里出现 `INCONCLUSIVE`；
- **若 INCONCLUSIVE 类正确** → 被测仓在 README 写着 1 的地方退了 3，那是**影响所有按退出码分支的消费者**的被测物缺陷。

## 四、我为什么两边都没动

- 先放宽 bench → 会掩盖一个可能存在的被测物缺陷；
- 先改被测仓 → 是在猜它的意图。

**在两侧都可能错的时候，先确定语义归属，再动任一侧。** 这条判断已作为评论补进 `UIBC/uibc-bench#34`。

## 五、这件事的一般形态

三条红色看起来像三个 bug，实际是**一个词的定义不一致**：`3` 在文档里有两个用途（setup / incomplete），而 `INCONCLUSIVE` 的退出码被写在另一处（1）。

**同一份文档里同一个数字有两种含义，就是这类"三条回归"的常见成因。**

## 六、可复核

```bash
python run.py --only s03,s07 --subject <uibc-core>
# runs/<ts>/summary.json 里的 subject_commit
# runs/<ts>/s03_ecosystem_results.json 与 s07_package_boundaries_results.json 的 C3/C4/G6 三条 note
grep -n "exit 1" <uibc-core>/README.md | head
grep -n "exits 3" <uibc-core>/README.md
```
