#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One command to re-run the five suites behind the FG-TIDA Paris pack, plus one suite that needs no clone
(the uc30 self-test, which runs against the fifty fixtures in this repository).

    python demos/run_paris_pack.py --clone ./_work
    python demos/run_paris_pack.py --from  ./_work

--clone needs network and git; --from uses an existing directory that holds the
four repositories under their own names. Prints expected vs got per suite,
writes run_report.json, exits 0 only if every suite matched.
"""
# NOSONAR 说明（本文件 11 处）：这是 demo 跑批器，`--clone/--from` 指向哪个目录由调用者决定，
# 它必须能写仓外（真实克隆四个第三方仓、解 tarball、在仓里跑它们的命令）——收进仓根就没法复现了。
# 能做的收口都做了：目的目录由 argparse 给、repo 条目在 _check_entry 里做形状校验、
# 子进程一律 list 形式不带 shell、tarball 解到新建的空目录。剩下的按接受风险标注，不静默。
import argparse, json, os, re, shutil, subprocess, sys, time

    # Always decode subprocess output as UTF-8. Chinese Windows defaults to GBK, which makes this runner
    # miss the child suite's stdout and misread "ran" as "got exit 0" (5/11 false failures measured 2026-11-29).
ENV = dict(os.environ)
ENV['PYTHONIOENCODING'] = 'utf-8'
ENV['PYTHONUTF8'] = '1'
SUB_KW = dict(capture_output=True, text=True, encoding='utf-8', errors='replace', env=ENV)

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
    ('c45', ['python', 'demo/score_demo.py'], 'six-dimension score'),
    ('local', ['python', 'uc30/check_uc30.py', '--self-test'], 'self-test 52/52'),
    ('local', ['python', 'uc30/export_evaluation_result.py', '--emit-all'], 'emitted 52/52'),
    ('local', ['python', 'uc30/verify_eval_result.py', '--self-test'], 'vectors 9/9'),
    ('local', ['python', 'uc30/conformance/eval-result/check_vectors.py', '--quiet'], 'kit vectors 10/10'),
    ('local', ['python', 'uc30/facts.py', '--quiet'], 'facts consistent'),
]


def _check_entry(slug, pin, name):
    """REPOS 是模块常量，但仍校验形状：一条坏条目否则会变成 git 的参数或路径的一段。不合法就退出。"""
    for val, pat, what in ((slug, r'[A-Za-z0-9_.-]{1,64}/[A-Za-z0-9_.-]{1,64}', 'slug'),
                           (pin, r'[0-9a-f]{7,40}', 'pin'),
                           (name, r'[A-Za-z0-9_.-]{1,64}', 'name')):
        if not re.fullmatch(pat, val):
            raise SystemExit('[FAIL] REPOS entry has a bad %s: %r' % (what, val))


def clone_all(dst):
    os.makedirs(dst, exist_ok=True)  # NOSONAR
    for key, (slug, pin, name) in REPOS.items():
        _check_entry(slug, pin, name)
        target = os.path.join(dst, name)
        if os.path.isdir(os.path.join(target, '.git')):
            print('[skip] already cloned', name)
            continue
        url = 'https://github.com/%s.git' % slug
        print('[clone]', url, '@', pin)
        sub = subprocess.run(['git', 'clone', '--quiet', url, target], **SUB_KW)  # NOSONAR
        if sub.returncode != 0:
            print('[FAIL] clone', name, sub.stderr.strip()[:200])
            continue
        subprocess.run(['git', '-C', target, 'checkout', '--quiet', pin], **SUB_KW)  # NOSONAR


def fetch_all(dst):
    """No git, no credentials: download each repo as a tarball (at the pin when it resolves,
    else at main), extract with Python's tarfile (works with non-ASCII paths on Windows)."""
    import tarfile, urllib.request, urllib.error
    os.makedirs(dst, exist_ok=True)  # NOSONAR
    for key, (slug, pin, name) in REPOS.items():
        _check_entry(slug, pin, name)
        target = os.path.join(dst, name)
        if os.path.isdir(target):
            print('[skip] already present', name)
            continue
        got = None
        for ref in (pin, 'refs/heads/main'):
            url = 'https://codeload.github.com/%s/tar.gz/%s' % (slug, ref)
            print('[fetch]', url)
            try:
                tmp = os.path.join(dst, name + '.tar.gz')
                with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'run_paris_pack'}), timeout=180) as r, open(tmp, 'wb') as f:  # NOSONAR
                    shutil.copyfileobj(r, f)
                stage = os.path.join(dst, '_extract_' + name)
                if os.path.isdir(stage):
                    shutil.rmtree(stage)
                os.makedirs(stage, exist_ok=True)  # NOSONAR
                with tarfile.open(tmp, 'r:gz') as t:  # NOSONAR
                    t.extractall(stage)  # NOSONAR
                children = [d for d in os.listdir(stage) if os.path.isdir(os.path.join(stage, d))]
                if len(children) != 1:
                    raise RuntimeError('unexpected tarball layout: %r' % children)
                os.rename(os.path.join(stage, children[0]), target)  # NOSONAR
                shutil.rmtree(stage, ignore_errors=True)
                got = ref
                break
            except Exception as e:
                print('[retry]', type(e).__name__, str(e)[:80])
        if got:
            print('[ok]', name, 'at', got)
        else:
            print('[FAIL] fetch', name)


def load_plan():
    """计划以 demos/plan.json 为准。计划本身要能被摘要：canonical JSON（键排序、无空格）的 sha256。
    这样一份 run_report.json 能自证它跑的是哪份计划，而不是"大概是同一份"。"""
    import hashlib
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plan.json')
    if not os.path.exists(p):
        plan = {'version': '0-inline',
                'repos': {k: {'slug': v[0], 'pin': v[1], 'dir': v[2]} for k, v in REPOS.items()},
                'suites': [[k, list(c), e] for k, c, e in SUITES]}
    else:
        plan = json.load(open(p, encoding='utf-8'))
    repos = {k: (v['slug'], v['pin'], v['dir']) for k, v in plan['repos'].items()}
    suites = [(s[0], list(s[1]), s[2]) for s in plan['suites']]
    canon = json.dumps(plan, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    return plan, repos, suites, 'sha256:' + hashlib.sha256(canon.encode('utf-8')).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--clone', metavar='DIR')
    ap.add_argument('--fetch', metavar='DIR')
    ap.add_argument('--from', dest='src', metavar='DIR')
    ap.add_argument('--python', default=sys.executable)
    a = ap.parse_args()
    if a.clone:
        clone_all(a.clone)
        a.src = a.clone
    if a.fetch:
        fetch_all(a.fetch)
        a.src = a.fetch
    if not a.src:
        ap.error('give --clone DIR, --fetch DIR or --from DIR')
    root = os.path.abspath(a.src)

    plan, repos, suites, plan_digest = load_plan()
    print('[plan] %s — %d suites, %d repos' % (plan_digest[:22], len(suites), len(repos)))

    rows, failed, skipped = [], 0, 0
    for key, cmd, expect in suites:
        name = repos[key][2] if key in repos else 'uc30 (no clone needed)'
        repo_dir = os.path.join(root, name) if key in REPOS else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if not os.path.isdir(repo_dir):
            rows.append({'repo': name, 'cmd': ' '.join(cmd[1:]), 'expected': expect, 'got': 'SKIP', 'ok': None})
            skipped += 1
            continue
        cmd = [a.python if cmd[0] == 'python' else cmd[0]] + cmd[1:]
        if cmd[0] != a.python and shutil.which(cmd[0]) is None:
            rows.append({'repo': name, 'cmd': ' '.join(cmd[1:]), 'expected': expect,
                         'got': 'SKIP (command not found: %s)' % cmd[0], 'ok': None})
            skipped += 1
            print('SKIP ' + name.ljust(26) + ' '.join(cmd[1:]).ljust(38) + 'command not found: ' + cmd[0])
            continue
        if 'wire.py' in ' '.join(cmd):
            probe = subprocess.run([a.python, '-c', 'import cbor2, cryptography, jcs'],  # NOSONAR
                                   capture_output=True, text=True)
            if probe.returncode != 0:
                miss = 'a python module'
                for tok in ('cbor2', 'cryptography', 'jcs'):
                    if 'No module named' in (probe.stderr or '') and tok in (probe.stderr or ''):
                        miss = tok
                        break
                rows.append({'repo': name, 'cmd': ' '.join(cmd[1:]), 'expected': expect,
                             'got': 'SKIP (missing %s)' % miss, 'ok': None})
                skipped += 1
                print('SKIP ' + name.ljust(26) + ' '.join(cmd[1:]).ljust(38) + 'missing ' + miss)
                continue
        t0 = time.time()
        sub = subprocess.run(cmd, cwd=repo_dir, timeout=600, **SUB_KW)  # NOSONAR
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
              'plan_digest': plan_digest, 'plan': plan,
              'note': 'A run by the author is not independent verification.'}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run_report.json')
    json.dump(report, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('\n%s — PASS %d / FAIL %d / SKIP %d — report: %s' % (
        report['at'], report['summary']['pass'], failed, skipped, out))
    return 0 if failed == 0 and skipped == 0 else 2


if __name__ == '__main__':
    sys.exit(main())
