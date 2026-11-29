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
]

CLAIMS = [
    ('checks', r'(\d+)\s+checks'),
    ('reason codes', r'(\d+)\s+reason codes'),
    ('field slots', r'(\d+)\s+field slots'),
    ('fixtures', r'(\d+)\s+fixtures'),
]


def derived():
    src = open(CHECKER, encoding='utf-8').read()
    seq = re.search(r'SEQ = \[(.*?)\]', src, re.S)
    n_checks = len(re.findall(r"'(?:[^']+)'", seq.group(1))) if seq else 0
    codes = {c for c in re.findall(r"'([A-Z][A-Z_]{4,})'", src) if c != 'PASS'}
    fixtures = [f for f in os.listdir(FIXTURES)
                if f.startswith('fx_') and f.endswith('.json') and not f.endswith('.eval-result.json')]
    exp = json.load(open(os.path.join(FIXTURES, 'EXPECTED.json'), encoding='utf-8'))['expected']
    return {
        'checks': n_checks,
        'reason codes': len(codes),
        'field slots': len(exp) * n_checks,
        'fixtures': len(exp),
        'files': len(fixtures),
    }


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
                    got = int(m.group(1))
                    if name == 'field slots' and got < 100:
                        continue
                    if got != want:
                        problems.append((os.path.relpath(path, ROOT), lineno, name, got, want))
    if '--quiet' not in sys.argv:
        for rel, lineno, name, got, want in problems:
            print('%-28s:%d  %s says %d, artefact says %d' % (rel, lineno, name, got, want))
    print('facts consistent: %d checks, %d reason codes, %d slots, %d records'
          % (truth['checks'], truth['reason codes'], truth['field slots'], truth['fixtures'])
          if not problems else 'facts disagree in %d place(s)' % len(problems))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
