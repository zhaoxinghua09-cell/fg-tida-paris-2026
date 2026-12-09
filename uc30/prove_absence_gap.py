#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""prove_absence_gap.py — 把"擦除复活我们看不见"跑成四条可读的判定。

配套 `uc30/ABSENCE-PROOF.md`：那份文件先写期望，这个脚本把今天的实际判定摆在同一行。

    python uc30/prove_absence_gap.py

exit 0 —— 四条形状今天全部被判 PASS（即缺口确实存在、与文档一致）
exit 1 —— 有哪条今天已经被挡住（说明文档过时，或有人已经做了这件事）

必须说清它证明不了什么：它证明的是"我们没覆盖"，不是"别人覆盖了"，也不是"我们弱于谁"。
数字也不动：52 份夹具、19 个检查、18 个码，一个没改。
"""
import copy
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import check_uc30  # noqa: E402
import safepath  # noqa: E402

ABSENCE_PREFIX = 'absence-v1:'


def absence_root(digests):
    leaves = sorted(ABSENCE_PREFIX + d for d in digests)
    return 'sha256:' + hashlib.sha256(check_uc30.canon(leaves).encode('utf-8')).hexdigest()


def shapes():
    """A/B/C/D 四种形状，全部由 fx_lc_retirement 改出来，不新增夹具文件。"""
    # 选一个本身判 PASS 的生命周期夹具当底，改成 retirement 阶段，其余不变；
    # 这样四条形状的差异只剩"缺席证明"这一件事，不会混进 STAGE_TRACE 之类的噪声。
    base = safepath.load_json(os.path.join(HERE, 'fixtures', 'fx_lc_capa.json'))
    lc = base['lifecycle']
    lc['stage'] = 'retirement'
    lc['requirements'] = ['retention_plan', 'disposal_record', 'final_review']
    lc['provided'] = {'retention_plan': 'd1', 'disposal_record': 'd2', 'final_review': 'd3'}
    disposed = base['evidence'][1]['artifact_sha256']          # d2 被处置
    out = []

    # A 处置记录形状正确，absence_root 重算得出
    a = copy.deepcopy(base)
    a['lifecycle']['disposed'] = [{'item_id': 'd2', 'artifact_sha256': disposed,
                                   'disposed_at': '2026-12-09T13:40:00Z', 'disposal_ref': 'd2'}]
    a['lifecycle']['absence_root'] = absence_root([disposed])
    out.append(('A  well-formed disposal', a, 'PASS'))

    # B 同一份记录，但它的批次里就有被处置的那件——按期望应 FAIL / DISPOSED_ITEM_REAPPEARED
    b = copy.deepcopy(a)
    out.append(('B  disposed digest is inside this very batch', b, 'FAIL DISPOSED_ITEM_REAPPEARED'))

    # C 有 disposed[]，没有 absence_root——按期望 NOT EVALUABLE / ABSENCE_PROOF_MISSING
    c = copy.deepcopy(base)
    c['lifecycle']['disposed'] = [{'item_id': 'd2', 'artifact_sha256': disposed,
                                   'disposed_at': '2026-12-09T13:40:00Z', 'disposal_ref': 'd2'}]
    out.append(('C  disposed list without a root', c, 'NOT EVALUABLE ABSENCE_PROOF_MISSING'))

    # D root 与 disposed[] 对不上——按期望 FAIL / ABSENCE_ROOT_MISMATCH
    d = copy.deepcopy(a)
    d['lifecycle']['absence_root'] = 'sha256:' + '0' * 64
    out.append(('D  root that does not recompute', d, 'FAIL ABSENCE_ROOT_MISMATCH'))
    return out


def main():
    rows = shapes()
    gaps = 0
    print('%-46s %-36s %-22s %s' % ('shape', 'expected', "today", 'agrees?'))
    for name, doc, expected in rows:
        v, r, _ = check_uc30.check(doc)
        got = v if not r else '%s %s' % (v, r)
        want = expected.split()
        agrees = got.split()[:len(want)] == want
        gaps += 0 if agrees else 1
        print('%-46s %-36s %-22s %s' % (name, expected, got, 'yes' if agrees else 'NO'))

    print()
    print('disagreements: %d of %d' % (gaps, len(rows)))
    if gaps:
        print('结论：缺口与 uc30/ABSENCE-PROOF.md 的表述一致——擦除复活不在覆盖范围。')
        print('这份脚本不证明别人覆盖了，也不证明我们比谁差；只证明这一项我们还没有。')
        return 0
    print('结论：四条形状今天已按期望判定——文档过时，请重写 ABSENCE-PROOF.md。')
    return 1


if __name__ == '__main__':
    sys.exit(main())