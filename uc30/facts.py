#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One source of truth for the counts we publish.

The checker is the artefact; every document that states a count is a claim about it.
This script derives the numbers from `check_uc30.py` and the fixtures, then reads the
documents that state them and reports disagreements.

    python facts.py          # per-claim lines, then "facts consistent" or the mismatches
    python facts.py --quiet  # one line
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHECKER = os.path.join(HERE, 'check_uc30.py')
FIXTURES = os.path.join(HERE, 'fixtures')
DOCS = [
    'README.md', 'ADVANTAGES.md', 'COMPETITORS.md', 'COMPLETION.md',
    'MEDICAL_DEVICE_PACK.md', 'OPEN-ACCESS.md', 'STATUS_UC30.md', 'LIFECYCLE.md',
    '../README.md',
    # 2026-12-08：这几份一直在讲现值，但没进审计名单，于是 52/52 上线后它们还写着 50/50、
    # 17 checks、15 reason codes、850 slots。审计半径不覆盖 = 数字可以随便漂。
    'THEORY-ADVANTAGE.md', 'PASSPORT.md', 'RUN_RECORD.md',
    # 2026-12-09：M7 写着 240/240、M12 写着 40 URLs 0 dead，两条都早就不是真的。
    'METHODOLOGY.md',
]

CLAIMS = [
    ('checks', r'(\d+)\s+checks'),
    ('reason codes', r'(\d+)\s+reason codes'),
    ('field slots', r'(\d+)\s+field slots'),
    ('fixtures', r'(\d+)\s+fixtures'),
    ('suites', r'(\d+)\s+suites'),
    # 只认"记录集本身"的说法（后面紧跟 × / : ），不认"12 records linked by digest"
    # 这类讲链长的句子，也不认 45/45 这种分数。
    ('records', r'(?<![\d/])(\d+)\s+records(?=\s*[×/:])'),
    ('coverage', r'claims (\d+\.\d)%'),
]


def derived():
    src = open(CHECKER, encoding='utf-8').read()
    seq = re.search(r'SEQ = \[(.*?)\]', src, re.S)
    n_checks = len(re.findall(r"'(?:[^']+)'", seq.group(1))) if seq else 0
    codes = {c for c in re.findall(r"'([A-Z][A-Z_]{4,})'", src) if c != 'PASS'}
    fixtures = [f for f in os.listdir(FIXTURES)
                if f.startswith('fx_') and f.endswith('.json') and not f.endswith('.eval-result.json')]
    exp = json.load(open(os.path.join(FIXTURES, 'EXPECTED.json'), encoding='utf-8'))['expected']
    runner = open(os.path.join(ROOT, 'demos', 'run_paris_pack.py'), encoding='utf-8').read()
    suites = len(re.findall(r"\('(?:local|d4|a22|a18|c45)',", runner))
    cmap = json.load(open(os.path.join(HERE, '..', 'claims_map.json'), encoding='utf-8'))
    total = cmap.get('total_claims') or 0
    mapped = cmap.get('mapped_claims') or 0
    coverage = round(100.0 * mapped / total, 1) if total else round(100.0 * (cmap.get('coverage') or 0), 1)
    return {
        'checks': n_checks,
        'reason codes': len(codes),
        'field slots': len(exp) * n_checks,
        'fixtures': len(exp),
        'records': len(exp),
        'files': len(fixtures),
        'suites': suites,
        'coverage': coverage,
    }



def _mapped_check(problems):
    """METHODOLOGY 里的 "X/Y mapped" 必须等于 claims_map.json 的台账。

    2026-12-09：M7 那句 240/240 至少两周没对过（真值 215/240），而 CLAIMS 的正则
    认不出 "X/Y mapped" 这种形状，所以补一条专用判据。
    """
    with open(os.path.join(HERE, '..', 'claims_map.json'), encoding='utf-8') as fh:
        cm = json.load(fh)
    want = (int(cm.get('mapped_claims') or 0), int(cm.get('total_claims') or 0))
    meth = os.path.normpath(os.path.join(HERE, 'METHODOLOGY.md'))
    if not os.path.exists(meth):
        return
    with open(meth, encoding='utf-8', errors='replace') as fh:
        lines = list(fh)
    for lineno, line in enumerate(lines, 1):
        for mm in re.finditer(r'(\d+)/(\d+) mapped', line):
            got = (int(mm.group(1)), int(mm.group(2)))
            if got != want:
                problems.append((os.path.relpath(meth, ROOT), lineno, 'mapped',
                                 '%d/%d' % got, '%d/%d' % want))


def main():
    quiet = '--quiet' in sys.argv
    truth = derived()
    problems = []
    for name, pattern in CLAIMS:
        want = truth[name]
        rx = re.compile(pattern, re.I)
        for doc in DOCS:
            path = os.path.normpath(os.path.join(HERE, doc))
            if not os.path.exists(path):
                continue
            for lineno, line in enumerate(open(path, encoding='utf-8', errors='replace'), 1):
                for m in rx.finditer(line):
                    got = float(m.group(1)) if name == 'coverage' else int(m.group(1))
                    if name == 'field slots' and got < 100:
                        continue
                    if got != want:
                        problems.append((os.path.relpath(path, ROOT), lineno, name, got, want))
    _mapped_check(problems)
    if '--quiet' not in sys.argv:
        for rel, lineno, name, got, want in problems:
            if isinstance(got, float) or isinstance(want, float):
                print('%-28s:%d  %s says %s, artefact says %s' % (rel, lineno, name, got, want))
            else:
                print('%-28s:%d  %s says %s, artefact says %s' % (rel, lineno, name, got, want))
    print('facts consistent: %d checks, %d reason codes, %d slots, %d records, %d suites, claims %.1f%%'
          % (truth['checks'], truth['reason codes'], truth['field slots'], truth['fixtures'],
             truth['suites'], truth['coverage'])
          if not problems else 'facts disagree in %d place(s)' % len(problems))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
