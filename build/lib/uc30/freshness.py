# -*- coding: utf-8 -*-
"""freshness.py — 调用侧的"现在"与"最低版本"约束，**不是**第 20 个字段。

为什么单独放一个文件，而不是塞进 `check_uc30.fields()`：

`check_uc30` 判的是一份记录**内部**是否自洽。它没有时钟输入，也没有版本单调性，
所以一份 2020 年的、完全自洽的记录，今天拿来判，照样 PASS。这不是 bug，是那一层的边界：
记录自洽 ≠ 记录是当前的。把"现在"塞进 `fields()` 会让 19 个字段的语义变成"依赖调用时刻"，
52 份夹具的判定也不再只看夹具本身——那是另一种失真。

于是分成两层，调用方按需叠加：

    v, r, d = check_uc30.check(doc)                       # 记录内部
    fv, fc, fd = freshness.assess(doc, not_before=..., min_state_version=...)   # 记录是否当前

    python uc30/freshness.py --self-test                  # 三层一起自测
    python uc30/freshness.py <record.json> --not-before 2026-01-01T00:00:00Z

能挡什么、挡不住什么（写在前面，免得被读成"回滚已解决"）：

- 挡得住：把整份旧记录原样重放——只要调用方给得出"现在"或"我见过的最低版本"。
- 挡不住：库外的那一份。如果持有人能提供一个**更新**的自洽记录（例如撤销后重签），
  这里判不出来；那是签名与状态服务的事，本模块不声称解决。
- 挡不住：擦除复活。要判"某件已处置的物品又出现了"，需要缺席证明（墓碑），那已由
  `check_uc30.absence_field` 接管（见 `uc30/ABSENCE-PROOF.md`），且只覆盖记录内的一半；
  跨记录那一半（后来的批次里又出现）仍要两记录核对器，本模块不管。
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import check_uc30  # noqa: E402
import safepath  # noqa: E402

PSV = re.compile(r'psv-([0-9]{1,4})')

STALE_SNAPSHOT = 'STALE_SNAPSHOT'
STATE_REGRESSED = 'STATE_REGRESSED'
NOT_ASSESSABLE = 'NOT_ASSESSABLE'


def _psv(v):
    m = PSV.fullmatch(v or '')
    return int(m.group(1)) if m else None


def assess(doc, not_before=None, min_state_version=None):
    """(verdict, code, detail)；verdict ∈ PASS / STALE / REGRESSED / NOT EVALUABLE。

    两个参数都不给时返回 PASS 且 detail 写明"未施加约束"——即默认什么也没做，
    这样调用方不会误以为多了一层保护。
    """
    if not not_before and not min_state_version:
        return 'PASS', None, 'no freshness constraint supplied'

    committed = (doc.get('batch') or {}).get('committed_at')
    if not committed:
        return 'NOT EVALUABLE', NOT_ASSESSABLE, 'record carries no batch.committed_at'

    if not_before and committed < not_before:
        return 'STALE', STALE_SNAPSHOT, \
            'snapshot committed at %s, older than not-before %s' % (committed, not_before)

    if min_state_version:
        want = _psv(min_state_version)
        if want is None:
            return 'NOT EVALUABLE', NOT_ASSESSABLE, \
                'min_state_version %r is not psv-NNN' % (min_state_version,)
        worst = None
        for e in doc.get('evidence') or []:
            got = _psv(e.get('state_version'))
            if got is None:
                return 'NOT EVALUABLE', NOT_ASSESSABLE, \
                    'item %s has no readable state_version' % e.get('item_id')
            worst = got if worst is None or got < worst else worst
        if worst is not None and worst < want:
            return 'REGRESSED', STATE_REGRESSED, \
                'lowest state_version psv-%03d is below psv-%03d' % (worst, want)

    return 'PASS', None, 'committed %s passes the supplied constraints' % committed


def self_test():
    """三层：原样 / 整份旧记录重放 / 版本回退。每层都断言"该挡的挡住、不该动的没动"。"""
    fx = os.path.join(HERE, 'fixtures', 'fx_authorized.json')
    base = safepath.load_json(fx)
    ok = 0

    rows = []

    # 1 不加约束：不改变 check_uc30 的结论，也不假装自己判过
    rows.append(('no constraint', assess(base), ('PASS', None)))

    # 2 整份旧记录重放：committed / produced / expires / psv 一起退到 2020
    old = json.loads(json.dumps(base))
    old['batch']['committed_at'] = '2020-01-01T01:00:00Z'
    old['grant']['issued_at'] = '2020-01-01T00:00:00Z'
    old['grant']['expires_at'] = '2020-06-01T00:00:00Z'
    for i, e in enumerate(old['evidence']):
        e['produced_at'] = '2020-01-01T00:%02d:00Z' % i
        if e.get('state_version'):
            e['state_version'] = 'psv-001'
    # 这一层单独看仍然是自洽的——正是要说明"记录自洽 ≠ 记录是当前的"
    rows.append(('replay: check_uc30 still passes', check_uc30.check(old), ('PASS', None)))
    rows.append(('replay: not_before catches it',
                 assess(old, not_before='2026-01-01T00:00:00Z'), ('STALE', STALE_SNAPSHOT)))

    # 3 版本回退：时间是新的，版本号却退回 psv-001
    reg = json.loads(json.dumps(base))
    for e in reg['evidence']:
        if e.get('state_version'):
            e['state_version'] = 'psv-001'
    rows.append(('regressed: min_state_version catches it',
                 assess(reg, min_state_version='psv-002'), ('REGRESSED', STATE_REGRESSED)))

    # 4 正常记录加约束：不该被误挡
    rows.append(('genuine record with constraint',
                 assess(base, not_before='2026-01-01T00:00:00Z'), ('PASS', None)))

    for name, got, want in rows:
        gv, gc = got[0], got[1]
        same = (gv, gc) == want
        ok += 1 if same else 0
        print('%-40s %-10s %-20s %s' % (name, gv, gc or '-', 'ok' if same else 'WRONG want %s/%s' % want))

    print('\nfreshness self-test %d/%d as expected' % (ok, len(rows)))
    print('覆盖：整份旧快照重放（需 not_before）、版本回退（需 min_state_version）。')
    print('不覆盖：擦除复活（已移交给 check_uc30.absence，跨记录那半仍未做）、更新记录伪造、签名。')
    return 0 if ok == len(rows) else 1


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(prog='freshness')
    ap.add_argument('record', nargs='?')
    ap.add_argument('--not-before')
    ap.add_argument('--min-state-version')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args(argv)

    if a.self_test:
        return self_test()
    if not a.record:
        ap.error('need a record, or --self-test')

    doc = safepath.load_json(safepath.resolve(a.record))
    v, c, d = assess(doc, not_before=a.not_before, min_state_version=a.min_state_version)
    print('%-8s %-16s %s' % (v, c or '-', d))
    return 0 if v == 'PASS' else 3


if __name__ == '__main__':
    sys.exit(main())