#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Keep the numbers in `uc30/COMPETITORS.md` owned by the scan, not by memory.

The 2026-11-29 table had a `Code mentions` column that no script could reproduce, and three of the
counted numbers turned out to be off (see the "correction" section of COMPETITORS.md). The fix is not
"be careful next time": the table body is rendered from the JSON, and `--check` refuses a page whose
numbers do not match the JSON it names.

    python3 uc30/neighbours/check_competitors.py --sync     # 从 JSON 重写表格（幂等）
    python3 uc30/neighbours/check_competitors.py --check    # 对不上就 exit 1
    python3 uc30/neighbours/check_competitors.py --self-test

Region in the markdown is delimited by `<!-- SCAN:BEGIN -->` / `<!-- SCAN:END -->`; everything outside
is prose and stays hand-written — this tool guarantees the digits, not the sentences.
"""
import argparse
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from uc30 import safepath  # noqa: E402
DOC = os.path.join(ROOT, 'uc30', 'COMPETITORS.md')
BEGIN = '<!-- SCAN:BEGIN -->'
END = '<!-- SCAN:END -->'
TRACKED = ['14', '25', '30', '42', '44', '49', '77']

HEADER = ['| # | 状态 | 需求行 | 表格 | 代码链接 | 评论 | 最后更新 |', '|---|---|---:|---:|---:|---:|---|']


def latest_json():
    files = sorted(glob.glob(os.path.join(HERE, 'neighbours_*.json')))
    if not files:
        raise SystemExit('no uc30/neighbours/neighbours_*.json')
    return files[-1]


def render(data):
    lines = list(HEADER)
    missing = []
    for n in TRACKED:
        it = data['issues'].get(n)
        if it is None:
            missing.append(n)
            continue
        lines.append('| %s | %s | %d | %d | %d | %d | %s |' % (
            n, it['state'], it['req_rows'], it['tables'],
            len(it['code_links']), it['comments'], it['updated_at'][:10]))
    if missing:
        raise SystemExit('tracked issue(s) missing from %s: %s' % (data.get('repo'), ', '.join(missing)))
    return '\n'.join(lines)


def splice(text, block):
    i, j = text.index(BEGIN), text.index(END)
    return text[:i + len(BEGIN)] + '\n' + block + '\n' + text[j:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--json')
    ap.add_argument('--sync', action='store_true')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--self-test', action='store_true')
    ap.add_argument('--allow-outside', action='store_true', help='允许 --json 指向仓外（默认只许仓内）')
    a = ap.parse_args()

    if a.self_test:
        d = json.load(open(latest_json(), encoding='utf-8'))
        checks = []
        block = render(d)
        checks.append(('one row per tracked issue', len(block.split('\n')) - 2 == len(TRACKED)))
        doc = open(DOC, encoding='utf-8').read()
        checks.append(('markers present', BEGIN in doc and END in doc))
        once = splice(doc, block)
        checks.append(('sync is idempotent', splice(once, block) == once))
        checks.append(('a changed digit is caught',
                       splice(doc, block.replace('| 30 | open |', '| 30 | closed |')) != once))
        checks.append(('the committed page matches the JSON',
                       doc[doc.index(BEGIN) + len(BEGIN):doc.index(END)].strip() == block))
        bad = dict(d)
        bad['issues'] = {k: v for k, v in d['issues'].items() if k != '77'}
        try:
            render(bad)
            checks.append(('a missing tracked issue is refused', False))
        except SystemExit:
            checks.append(('a missing tracked issue is refused', True))
        for name, passed in checks:
            print(('PASS ' if passed else 'FAIL ') + name)
        return 0 if all(p for _, p in checks) else 1

    path = a.json or latest_json()
    data = safepath.load_json(path) if not a.allow_outside else json.load(open(path, encoding='utf-8'))  # NOSONAR
    block = render(data)
    doc = open(DOC, encoding='utf-8').read()

    if a.sync:
        new = splice(doc, block)
        if new != doc:
            open(DOC, 'w', encoding='utf-8', newline='\n').write(new)
            print('updated %s from %s' % (os.path.relpath(DOC, ROOT), os.path.relpath(path, ROOT)))
        else:
            print('no change; %s already matches %s' % (os.path.basename(DOC), os.path.basename(path)))
        return 0

    current = doc[doc.index(BEGIN) + len(BEGIN):doc.index(END)].strip()
    if current != block:
        print('COMPETITORS.md is stale against %s' % os.path.basename(path))
        print('--- page has ---')
        print(current)
        print('--- scan says ---')
        print(block)
        print('run: python3 uc30/neighbours/check_competitors.py --sync')
        return 1
    print('competitor table matches %s (%d rows)' % (os.path.basename(path), len(TRACKED)))
    return 0


if __name__ == '__main__':
    sys.exit(main())