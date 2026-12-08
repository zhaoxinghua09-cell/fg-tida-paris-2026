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
| `ANCHOR-20261209.txt.tsr` | Sectigo 的回执，**Granted**，genTime 2026-12-08 17:18:51 UTC |
| `ANCHOR-20261209.txt.tsr2` | DigiCert 的回执，**Granted**，同一时刻 |

两家同时锚，是为了不把这条链吊在一家机构上。

## 怎么验（两个都不用信我们）

```
openssl ts -verify -data anchors/ANCHOR-20261209.txt \
    -in anchors/ANCHOR-20261209.txt.tsr -CApath /etc/ssl/certs
# → Verification: OK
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

## 下一份怎么加

```
python anchors/anchor.py anchors/<新文件>.txt      # 造 TSQ + 取两家回执 + 当场验
```

`--selftest` 只造 TSQ 不发网络请求，CI 可跑。
