#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify a full-lifecycle record chain: 23 stages, one each, each linked to its predecessor by digest.

    python uc30/verify_chain.py --chain uc30/chains/full
    python uc30/verify_chain.py --self-test      # includes a tamper negative control
"""
import argparse, copy, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
try:
    from .check_uc30 import STAGES
except ImportError:
    from check_uc30 import STAGES


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def h(o):
    return 'sha256:' + hashlib.sha256(canon(o).encode('utf-8')).hexdigest()


def load_chain(d):
    # 2026-12-09：d 由调用方给；命令行入口已在 uc30/cli.py 用 safepath.resolve() 收过边界。
    # 这里再解析一次真实路径，避免符号链接把"仓内夹具"变成别处的同名文件。
    d = os.path.realpath(d)
    recs = {}
    for s in STAGES:
        p = os.path.join(d, s + '.json')
        if not os.path.exists(p):
            return None, 'missing stage file: ' + p
        # d 的边界由调用方收口：uc30/cli.py 用 safepath.resolve()，MCP 用 uc30_mcp.inside()；
        # verify() 自己的自测要跑 tempdir，故不在函数内再限制。
        recs[s] = json.load(open(p, encoding='utf-8'))  # NOSONAR
    return recs, None


def verify(d):
    recs, err = load_chain(d)
    if err:
        return False, err, []
    rows, prev, prev_digest = [], None, None
    pp = os.path.join(d, 'passport.json')
    if not os.path.exists(pp):
        return False, 'missing passport.json', rows
    # 同 load_chain：pp 由 d 派生，d 的边界在入口收过。
    passport = json.load(open(pp, encoding='utf-8'))  # NOSONAR
    for s in STAGES:
        r = recs[s]
        lc = r.get('lifecycle') or {}
        if lc.get('stage') != s:
            return False, 'record %s declares stage %r' % (s, lc.get('stage')), rows
        if lc.get('subject_id') != (passport.get('identity') or {}).get('subject_id') or lc.get('passport_root') != passport.get('passport_root'):
            return False, 'record %s does not cite the chain passport' % s, rows
        if s == 'concept':
            if lc.get('predecessor'):
                return False, 'concept must not have a predecessor', rows
        else:
            if lc.get('predecessor_digest') != prev_digest:
                return False, '%s predecessor digest does not match %s' % (s, prev), rows
            if lc.get('predecessor') != 'chains/full/%s.json' % prev:
                return False, '%s predecessor path is %r' % (s, lc.get('predecessor')), rows
        rows.append((s, h(r), 'concept' if not prev else 'linked to ' + prev))
        prev, prev_digest = s, h(r)
    root = 'sha256:' + hashlib.sha256('|'.join(x[1] for x in rows).encode('utf-8')).hexdigest()
    cp = os.path.join(d, 'chain.json')
    if not os.path.exists(cp):
        return False, 'missing chain.json (root not pinned)', rows
    cj = json.load(open(cp, encoding='utf-8'))  # NOSONAR
    if cj.get('chain_root') != root:
        return False, 'chain.json root does not match recomputed root', rows
    if cj.get('records') != [x[1] for x in rows]:
        return False, 'chain.json records do not match recomputed records', rows
    return True, root, rows


def self_test():
    d = os.path.join(HERE, 'chains', 'full')
    ok, root, rows = verify(d)
    print('chain: %d stages, root %s' % (len(rows), root))
    for s, dg, note in rows:
        print('  %-12s %s  %s' % (s, dg[:18], note))
    if not ok:
        print('FAIL', root); return 1
    # tamper negative control: change one artefact hash in vv, check must fail
    recs, _ = load_chain(d)
    tampered = copy.deepcopy(recs['vv'])
    tampered['evidence'][0]['artifact_sha256'] = '0' * 64
    tmp = os.path.join(HERE, '.tmp-chain-tamper')
    os.makedirs(tmp, exist_ok=True)
    import shutil
    shutil.copy2(os.path.join(d, 'passport.json'), os.path.join(tmp, 'passport.json'))
    for s in STAGES:
        doc = tampered if s == 'vv' else recs[s]
        json.dump(doc, open(os.path.join(tmp, s + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    ok2, msg, _ = verify(tmp)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    if ok2:
        print('NEGATIVE CONTROL FAILED: tampered chain passed'); return 1
    print('negative control: tampered chain rejected (%s)' % msg)
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--chain', default=os.path.join(HERE, 'chains', 'full'))
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    ok, root, rows = verify(a.chain)
    print('chain: %d stages, root %s' % (len(rows), root))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
