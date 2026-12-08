#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prove the self-tests can go red — by breaking the thing each one claims to check.

Why: a self-test that only ever passes is indistinguishable from a self-test that asserts nothing.
The 2026-12-09 lesson (observed in a neighbour's repo) was exactly this: a fixture that flipped
"body moved" from False to True stopped proving anything, because the data had since become True —
and the whole suite stayed green. The only way to know which of our own checks still have teeth is
to break something and watch.

Each case below: (name, file, exact old text, exact new text, command that must fail).
The mutation is applied, the command is run, and the file is restored from git in a `finally`.
If the command **passes** while the tree is deliberately broken, that case is reported as
`STAYED GREEN` — an honest gap, not a hidden one. Exit 1 if anything stayed green.

Safety: refuses to run unless `git status --porcelain` is empty, so a restore can never eat a
hand edit (this is how the 2026-11-29 `git checkout -- <dir>` accident happened once already).

    python3 uc30/prove_red.py            # 全部执行，断一条恢复一条
    python3 uc30/prove_red.py --list     # 只列出用例，不动树
"""
import argparse
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CASES = [
    (
        '记录判定：把一条夹具的期望结论改掉',
        'uc30/fixtures/EXPECTED.json',
        '"case": "fx_authorized",\n      "verdict": "PASS"',
        '"case": "fx_authorized",\n      "verdict": "FAIL"',
        [sys.executable, '-m', 'uc30.cli', 'self-test'],
    ),
    (
        '仓根边界：让 resolve() 永远认为在仓内',
        'uc30/safepath.py',
        'inside = os.path.commonpath([root, real]) == root',
        'inside = True',
        [sys.executable, 'uc30/safepath.py', '--self-test'],
    ),
    (
        '导出格式：把 VC 里的记录类型改个名',
        'uc30/export_record.py',
        "'type': ['VerifiableCredential', 'Uc30EvidenceRecord'],",
        "'type': ['VerifiableCredential', 'Uc30Record'],",
        [sys.executable, 'uc30/export_record.py', '--self-test'],
    ),
    (
        'UC53 判定：让每份草稿都过',
        'uc53/check_uc53.py',
        "    v, r = one(os.path.join(FX, row['case'] + '.json'))",
        "    v, r = 'PASS', None",
        [sys.executable, 'uc53/check_uc53.py', '--self-test'],
    ),
    (
        '模板体检：删掉一个必填字段',
        'uc_lint/lint_uc_template.py',
        "    ('title', 'Title', False),\n",
        "",
        [sys.executable, 'uc_lint/lint_uc_template.py', '--self-test'],
    ),
]


def git(*args):
    return subprocess.run(['git'] + list(args), cwd=ROOT, capture_output=True, text=True)


def run(cmd):
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return p.returncode, (p.stdout or '') + (p.stderr or '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', action='store_true')
    a = ap.parse_args()

    if a.list:
        for name, path, _old, _new, cmd in CASES:
            print('%-40s %-34s %s' % (name, path, ' '.join(cmd[1:])))
        return 0

    # 只看已跟踪文件的改动：未跟踪的新文件不会被 checkout 碰到，不该挡住运行。
    dirty = git('status', '--porcelain', '--untracked-files=no').stdout.strip()
    if dirty:
        print('工作树不干净，拒绝执行（每条用例都要 git checkout 恢复，脏树会被吃掉）：')
        print(dirty)
        return 2

    stayed, proofs = [], []
    for name, path, old, new, cmd in CASES:
        full = os.path.join(ROOT, path)
        try:
            src = open(full, encoding='utf-8').read()
        except OSError as e:
            stayed.append((name, 'file unreadable: %s' % e))
            continue
        if old not in src:
            # 断点找不到了：这本身就是要报的事，不能默默跳过。
            stayed.append((name, 'mutation anchor not found in %s' % path))
            continue
        try:
            open(full, 'w', encoding='utf-8', newline='\n').write(src.replace(old, new, 1))
            rc, out = run(cmd)
        finally:
            git('checkout', '--', path)
        if rc == 0:
            stayed.append((name, 'command still exited 0: %s' % ' '.join(cmd[1:])))
        else:
            proofs.append((name, path, rc, out.strip().splitlines()[-1] if out.strip() else ''))

    for name, path, rc, last in proofs:
        print('RED   %-34s %-32s exit %d' % (name, path, rc))
    for name, why in stayed:
        print('GREEN %-34s %s' % (name, why))

    print('\n%d/%d 条自测被证明会红' % (len(proofs), len(CASES)))
    if stayed:
        print('未被证明的：这些自测在对应缺陷下仍然是绿的，要么补断言，要么把这条从"判据"里拿掉。')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())