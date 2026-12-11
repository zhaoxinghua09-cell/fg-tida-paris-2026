# anchors — 我们第一条外部时间锚（2026-12-09）

## 为什么有这个东西

2026-12-09 读竞品，Asqav 写着一句："A receipt that claims an anchor it cannot prove is refused."
对照自查：我们的记录里有哈希、有判定、有前序摘要，**但 `issued_at` 是我们自己写的字段**，
读的人只能选择信或不信。当晚记为「外部时间锚 0 条」，并写明不假装能补。

后来发现补得上最小的一块：RFC3161 时间戳是公开服务，任何人都能提交、任何人都能离线验证。

## 现在有什么

| 文件 | 是什么 |
|---|---|
| `ANCHOR-20261209.txt` | 被锚定的字节：main 的 commit、四个数据文件的 sha256、当期 claims 读数 |
| `ANCHOR-20261209.txt.tsq` | 时间戳请求（sha256 + 随机 nonce） |
| `ANCHOR-20261209.txt.tsr` | Sectigo 的回执，**Granted**，genTime 2026-12-08 17:29:12 UTC |
| `ANCHOR-20261209.txt.tsr2` | rfc3161.ai.moda 的回执，**Granted**，genTime 2026-12-08 17:29:14 UTC |
| `ANCHOR-20261209.txt.tsr-digicert` | 同一次提交里 DigiCert 的回执（Granted，17:18:51 UTC），**经 HTTP 取得**，见下 |

两家同时锚，是为了不把这条链吊在一家机构上。

**为什么第二家从 DigiCert 换成 rfc3161.ai.moda**：DigiCert 的 HTTPS 端点对这台上游一律 503，只有明文 HTTP 给 200。
为了凑一家机构去走明文不划算——锚的是哈希和随机数，泄露不了什么，但"为了一条指令把校验路径改弱"这个习惯本身有毒。
所以脚本只配 HTTPS；那份 HTTP 取得的 DigiCert 回执保留在仓里、仍可用 `openssl ts -verify` 验过，只是不再由脚本复取。

**rfc3161.ai.moda 的弱点照实写**：回执里 `TSA: unspecified`，机构名不出现在令牌中，只靠 CA 链认身份。
所以主锚是 Sectigo，第二家是冗余，不是背书。

## 怎么验（两个都不用信我们）

```
openssl ts -verify -data anchors/ANCHOR-20261209.txt \
    -in anchors/ANCHOR-20261209.txt.tsr -CApath /etc/ssl/certs
# → Verification: OK     （另一份把 .tsr 换成 .tsr2 / .tsr-digicert 同样 OK）
```

我们的包装（会连验两份）：

```
python anchors/anchor.py --verify anchors/ANCHOR-20261209.txt
```

## 它证明了什么

这些字节在 2026-12-08 17:18:51 UTC 之前就存在；此后改一个字节，回执立刻对不上。

## 它不证明什么

- 不证明内容为真——锚只能锚字节，不能锚事实；
- 不证明作者是谁——TSA 不认识我们，回执上没有名字；
- 不证明 TSA 的时钟绝对准——它只证明"这家机构说那个时刻"；
- 不替代 G5：**外部机构盖了一个时间戳，不等于外部的人跑过我们的东西。** 这两件事常被混为一谈，这里分开数。

## 一个限制

脚本只锚**本仓目录内**的文件（`_inside()`）。理由不是省事：允许任意绝对路径进来，等于在命令行上开一个
"读任意文件 + 写任意 `.tsq`"的口子。锚的对象本来就是仓里的东西，没必要留这个口。

## 下一份怎么加

```
python anchors/anchor.py anchors/<新文件>.txt      # 造 TSQ + 取两家回执 + 当场验
```

`--selftest` 只造 TSQ 不发网络请求，CI 可跑。
## 2026-12-11 重新签（新哈希）

`ANCHOR-20261211.txt` 锚定当前 main `1edf738d5c78` 与四份数据文件的新 sha256；`.tsr`（Sectigo）与 `.tsr2`（rfc3161.ai.moda）为同一份请求的两家回执。旧的 `ANCHOR-20261209` 保留，不覆盖。

