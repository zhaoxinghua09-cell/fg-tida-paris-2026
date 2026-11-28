#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One command to re-run the five suites behind the FG-TIDA Paris pack, plus one suite that needs no clone
(the uc30 self-test, which runs against the ten fixtures in this repository).

    python demos/run_paris_pack.py --clone ./_work
    python demos/run_paris_pack.py --from  ./_work

--clone needs network and git; --from uses an existing directory that holds the
four repositories under their own names. Prints expected vs got per suite,
writes run_report.json, exits 0 only if every suite matched.
"""
import argparse, json, os, shutil, subprocess, sys, time

REPOS = {
    'd4': ('zhaoxinghua09-cell/d4-evidence-authorization', '03dd47e9d9e2487de81a8adfebaeddae58df8729', 'd4-evidence-authorization'),
    'a22': ('zhaoxinghua09-cell/a22-trust-lifecycle', '9a822384', 'a22-trust-lifecycle'),
    'a18': ('zhaoxinghua09-cell/a18-skill-supply-chain', '4279a57b', 'a18-skill-supply-chain'),
    'c45': ('zhaoxinghua09-cell/c45-skill-metrics', 'bea1738f', 'c45-skill-metrics'),
}

SUITES = [
    ('d4', ['python', 'd4conformance/conformance.py'], '11/11'),
    ('d4', ['python', 'd4conformance/chain_head.py'], '4/4'),
    ('d4', ['python', 'd4conformance/error_codes.py'], 'unmapped 0'),
    ('d4', ['python', 'd4conformance/verify_order.py'], '14/14'),
    ('d4', ['python', 'd4conformance/corpus.py', '--selfcheck'], 'SELF 14/14'),
    ('d4', ['python', 'd4conformance/wire.py'], '8/8'),
    ('d4', ['node', 'd4conformance/wire.mjs'], '8/8'),
    ('a22', ['python', 'lifecycle_demo.py'], '10/10'),
    ('a18', ['python', 'demo/audit_demo.py'], 'findings'),
    ('c45', ['python', 'demo/score_demo.py'], 'scored'),
    ('local', ['python', 'uc30/check_uc30.py', '--self-test'], 'self-test 10/10'),
]


def clone_all(dst):
    os.makedirs(dst, exist_ok=True)
    for key, (slug, pin, name) in REPOS.items():
        target = os.path.join(dst, name)
        if os.path.isdir(os.path.join(target, '.git')):
            print('[skip] already cloned', name)
            continue
        url = 'https://github.com/%s.git' % slug
        print('[clone]', url, '@', pin)
        sub = subprocess.run(['git', 'clone', '--quiet', url, target], capture_output=True, text=True)
        if sub.returncode != 0:
            print('[FAIL] clone', name, sub.stderr.strip()[:200])
            continue
        subprocess.run(['git', '-C', target, 'checkout', '--quiet', pin], capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--clone', metavar='DIR')
    ap.add_argument('--from', dest='src', metavar='DIR')
    ap.add_argument('--python', default=sys.executable)
    a = ap.parse_args()
    if a.clone:
        clone_all(a.clone)
        a.src = a.clone
    if not a.src:
        ap.error('give --clone DIR or --from DIR')
    root = os.path.abspath(a.src)

    rows, failed, skipped = [], 0, 0
    for key, cmd, expect in SUITES:
        name = REPOS[key][2] if key in REPOS else 'uc30 (no clone needed)'
        repo_dir = os.path.join(root, name) if key in REPOS else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if not os.path.isdir(repo_dir):
            rows.append({'repo': name, 'cmd': ' '.join(cmd), 'expected': expect, 'got': 'SKIP', 'ok': None})
            skipped += 1
            continue
        cmd = [a.python if cmd[0] == 'python' else cmd[0]] + cmd[1:]
        t0 = time.time()
        sub = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, timeout=600)
        out = (sub.stdout or '') + (sub.stderr or '')
        ok = (sub.returncode == 0) and (expect in out)
        got = 'exit %d' % sub.returncode
        for line in out.splitlines():
            if expect in line:
                got = line.strip()[:120]
                break
        rows.append({'repo': name, 'cmd': ' '.join(cmd[1:]), 'expected': expect, 'got': got, 'ok': ok,
                     'seconds': round(time.time() - t0, 2)})
        failed += 0 if ok else 1
        print(('PASS ' if ok else 'FAIL ') + name.ljust(26) + ' '.join(cmd[1:]).ljust(38) + 'expected ' + expect.ljust(12) + 'got ' + got)

    report = {'at': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'source': root, 'rows': rows,
              'summary': {'pass': len(rows) - failed - skipped, 'fail': failed, 'skip': skipped},
              'note': 'A run by the author is not independent verification.'}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run_report.json')
    json.dump(report, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('\n%s — PASS %d / FAIL %d / SKIP %d — report: %s' % (
        report['at'], report['summary']['pass'], failed, skipped, out))
    return 0 if failed == 0 and skipped == 0 else 2


if __name__ == '__main__':
    sys.exit(main())
