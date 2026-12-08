#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""interop/nti_s5_root.py — 按 NTI 给的说明重算 receipt 的 merkle_root，不猜、不补。

来源：Abisheak P，2026-12-08 23:33（+0800），线程 "Re: Conformance cases for mid-task
halts"，收件人 Larry、Steven Zhao、public-agentprotocol。原话要点：

    The root is computed over exactly four inputs in this order:
      1. action object
      2. decision string
      3. observed_status object
      4. {receipt_id, issued_at}
    Each input is canonicalized (RFC 8785), prefixed with nti-s5-leaf-v1:,
    and combined using nti-s5-node-v1: for tree nodes.

他的说法到 "tree nodes" 就断了。下面这几处**他没有写**，本文件按最常见的做法取定，
每一处都标出来。取定不等于一致——要一致，得他给出一个参考值，我们对一遍。

未写的四处（ASSUMPTIONS）：
  A1 哈希函数：sha256（他未指明；S5 在别处提到 sha256，但这里没写）
  A2 前缀的位置与形式：前缀的 UTF-8 字节直接拼在规范化 JSON 的字节前面；
     节点同理，拼在两个 32 字节子摘要前面
  A3 叶子摘要的输入是"规范化后的字节"，不是十六进制字符串
  A4 四个叶子的堆叠方式：(0,1)、(2,3) 各自成节点，再合成根；
     若叶子数为奇数，最后一个直接上提（本文件只有四叶，用不到）

用法：
    python3 interop/nti_s5_root.py                 # 用内置样例算一个根
    python3 interop/nti_s5_root.py --vector        # 打印可发给对方的测试向量
    python3 interop/nti_s5_root.py --file r.json   # 从文件读 receipt
    python3 interop/nti_s5_root.py --selftest      # 确定性 + 改一个字节根必变

输出一律是小写十六进制，不带 0x。
"""
import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

try:
    import jcs  # RFC 8785 canonical JSON
except ImportError:  # pragma: no cover
    sys.exit('需要 jcs（RFC 8785）。pip install jcs')

LEAF_PREFIX = b'nti-s5-leaf-v1:'
NODE_PREFIX = b'nti-s5-node-v1:'

SAMPLE = {
    'action': {
        'tool': 'files.write',
        'target': 'reports/q4.md',
        'actor': 'agent:planner-7',
    },
    'decision': 'allow',
    'observed_status': {
        'outcome': 'partial',
        'halted_mid_task': True,
        'reason': 'missing_field: observed_status.evidence_ref',
    },
    'receipt_id': 'nti-demo-0001',
    'issued_at': '2026-12-08T15:10:00Z',
}


def canonical(obj):
    """RFC 8785 规范化后的字节。"""
    out = jcs.canonicalize(obj)
    return out if isinstance(out, bytes) else out.encode('utf-8')


def leaf(obj):
    return hashlib.sha256(LEAF_PREFIX + canonical(obj)).digest()


def node(left, right):
    return hashlib.sha256(NODE_PREFIX + left + right).digest()


def root_of(receipt):
    """四个输入，固定顺序；见 docstring 的 A1–A4。"""
    for k in ('action', 'decision', 'observed_status', 'receipt_id', 'issued_at'):
        if k not in receipt:
            raise KeyError('receipt 缺字段 %s' % k)
    leaves = [
        leaf(receipt['action']),
        leaf(receipt['decision']),
        leaf(receipt['observed_status']),
        leaf({'receipt_id': receipt['receipt_id'], 'issued_at': receipt['issued_at']}),
    ]
    return node(node(leaves[0], leaves[1]), node(leaves[2], leaves[3])).hex()


def vector():
    r = SAMPLE
    leaves = [
        ('action', leaf(r['action']).hex()),
        ('decision', leaf(r['decision']).hex()),
        ('observed_status', leaf(r['observed_status']).hex()),
        ('{receipt_id, issued_at}', leaf({'receipt_id': r['receipt_id'],
                                          'issued_at': r['issued_at']}).hex()),
    ]
    out = {
        '_what': 'NTI nti.receipt.pq/4 merkle_root, recomputed from the four-input description '
                 'given on the public-agentprotocol list, 2026-12-08 23:33 +0800',
        '_not_ours': 'This is our reading of a description, not an agreed spec. '
                     'If your root differs, the difference is in one of A1-A4.',
        '_assumptions': [
            'A1 hash = sha256',
            'A2 prefix bytes prepended to the canonical bytes (leaf) / to the two 32-byte children (node)',
            'A3 leaf input is canonicalised bytes, not a hex string',
            'A4 four leaves paired (0,1) and (2,3), then the two nodes hashed into the root',
        ],
        'receipt': r,
        'canonical_bytes_len': {k: len(canonical(v)) for k, v in
                                [('action', r['action']), ('decision', r['decision']),
                                 ('observed_status', r['observed_status'])]},
        'leaves': [{'input': n, 'sha256': h} for n, h in leaves],
        'merkle_root': root_of(r),
    }
    return out


def selftest():
    r1 = root_of(SAMPLE)
    r2 = root_of(SAMPLE)
    assert r1 == r2, '同输入两次结果不同'
    assert len(r1) == 64 and r1 == r1.lower(), '根应为 64 位小写十六进制'

    changed = json.loads(json.dumps(SAMPLE))
    changed['decision'] = 'deny'
    r3 = root_of(changed)
    assert r3 != r1, 'decision 改了根却没变'
    assert root_of(changed) == r3, '改后两次仍不稳定'

    # 只改 issued_at 也要变：它是最容易被忽略的那个输入
    changed2 = json.loads(json.dumps(SAMPLE))
    changed2['issued_at'] = '2026-12-08T15:10:01Z'
    assert root_of(changed2) != r1, 'issued_at 改了根却没变'

    # 键序不影响结果：规范化必须吃掉顺序
    reordered = json.loads(json.dumps(SAMPLE))
    reordered['action'] = {k: reordered['action'][k] for k in reversed(list(reordered['action']))}
    assert root_of(reordered) == r1, '键序影响了结果，规范化没生效'

    print('selftest 5/5：确定性、decision 变、issued_at 变、键序无关、格式')
    print('sample merkle_root =', r1)
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file')
    ap.add_argument('--vector', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.vector:
        print(json.dumps(vector(), ensure_ascii=False, indent=1))
        return 0
    rec = SAMPLE
    if a.file:
        path = os.path.realpath(a.file)
        if not path.startswith(os.path.realpath(HERE) + os.sep):
            print('refused: --file 必须落在本仓目录内（%s）' % a.file, file=sys.stderr)
            return 2
        with open(path, encoding='utf-8') as fh:
            rec = json.load(fh)
    print(root_of(rec))
    return 0


if __name__ == '__main__':
    sys.exit(main())