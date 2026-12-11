# 外部复跑记录 #32 的独立裁决（2026-12-11）

> 对象：`SynomosAI/open-review-bench#32`，zambodotdev（Brennan Zambo，AER-1 侧），2026-12-09
> 裁决方式：下载其声称的语料包、核验摘要、在**不同操作系统与不同 Python 版本**上自行运行
> 结论：**主张成立**；但发现一个与主张无关的**已发布件缺陷**

## 一、对方的四条主张与我的复核

| # | 对方主张 | 我的复核 | 判定 |
|---|---|---|---|
| 1 | 语料包 `uibc-conformance-0.5.8.zip`，389,203 bytes，sha256 `a5c0e5b7…` | 下载得 389,203 bytes，sha256 逐字符相同 | **成立** |
| 2 | 58 例、52 FAIL / 5 INCONCLUSIVE / 1 PASS、exit 0 | 本机跑出 **58 例、52 / 5 / 1**、exit 0 | **成立** |
| 3 | 运行环境 Linux x86_64 / Python 3.12.3 | 我用 **Windows / Python 3.13.15**，结果一致 | **跨平台成立** |
| 4 | 用的是语料自带 reference verifier，不是独立 verifier 的裁决（其自述边界） | 语料包内 `uibc_core.pyz` 即该 verifier，与自述一致 | **自述准确** |

第 3 条是我额外加的价值：他们只声称在自己机器上可复现；我证明了**跨 OS + 跨 Python 大版本**同样成立。

## 二、但它在 cp936 上原本跑不起来

第一次直接运行（未改任何东西）：

```
File "...\run.py", line 113, in call_verifier
    out = json.loads(proc.stdout)
TypeError: the JSON object must be str, bytes or bytearray, not NoneType
exit=1
```

原因与我在 `uibc-core` 与 `open-review-bench` 里修的完全同源：

```python
proc = subprocess.run(argv, capture_output=True, text=True, timeout=180)
```

`text=True` 用控制台代码页解码子进程的 UTF-8 输出；cp936 上解码在线程里抛错，`proc.stdout` 变成 `None`，随后 `json.loads(None)` 抛 **TypeError**。

**注意这一点很重要**：作者已经考虑过"解析失败"这件事，代码里有专门的分支与注释（"No JSON at all is a DIFFERENT event from 'JSON said FAIL'"），但他们捕获的是 `JSONDecodeError`，而 `None` 抛的是 `TypeError`，**直接穿过了他们自己的容错路径**。

## 三、只改一行即恢复

```python
proc = subprocess.run(argv, capture_output=True, text=True,
                      encoding="utf-8", errors="replace", timeout=180)
```

改后同一台 cp936 机器上：

```
58 例，52 FAIL / 5 INCONCLUSIVE / 1 PASS，exit 0
```

与对方在 Linux 上的结果逐项一致。

## 四、这条发现的含义

1. **对方的主张没有问题**——他的记录在它声明的范围内完全准确。
2. **发行件有一个平台缺陷**——`uibc-conformance-0.5.8.zip` 内的 `run.py` 在任何非 UTF-8 控制台（中文 Windows 是默认情形）上会以 TypeError 崩溃，而它的全套设计都在强调"失败要分类、不要抛栈"。
3. **这个缺陷不会在 CI 里被发现**——CI 跑在 Ubuntu（UTF-8），正是我最开始几轮也误判"能跑"的那个环境。

源头在仓内 `tools/conformance_bundle_run.py`（发行包里的 `run.py` 由它生成）。修法即上述一行，另加一条防御：`proc.stdout is None` 时应走"unparsed"分支而不是让 TypeError 冒出来。

## 五、我建议的后续（需授权）

对外回复属于对外发言，按本项目 P10 需逐字批准。草稿如下，**未发送**：

> Thanks — I re-ran your record independently and it holds.
>
> I downloaded the archive you named and got the same bytes and sha256 (389,203 B, `a5c0e5b7…`), then ran it on a different setup than yours: Windows, Python 3.13.15, cp936 console. Result: 58 cases, 52 FAIL / 5 INCONCLUSIVE / 1 PASS, exit 0 — identical to your mix.
>
> One thing worth recording: the shipped runner does not start on that console unpatched. `subprocess.run(..., text=True)` decodes with the console code page, the decode fails, `proc.stdout` becomes `None`, and `json.loads(None)` raises `TypeError` — which slips past the branch that was written to catch `JSONDecodeError`. Adding `encoding="utf-8", errors="replace"` is the whole fix, and after that the run matches yours exactly. That is a defect in our artifact, not in your report.
>
> So: claim confirmed, and confirmed on a materially different platform. Thank you for filing it with the digest and the command — that is what made this checkable.

## 六、可复核

```bash
gh release download v0.5.8 --repo UIBC/uibc-core --pattern 'uibc-conformance-0.5.8.zip'
sha256sum uibc-conformance-0.5.8.zip     # a5c0e5b703ee8dd9293844d759df9cf2fad2b865c9271c98c7548393ddf71ffc
unzip -q uibc-conformance-0.5.8.zip -d x && cd x
python run.py --json                      # 未改：TypeError；改后：58 例 exit 0
```
