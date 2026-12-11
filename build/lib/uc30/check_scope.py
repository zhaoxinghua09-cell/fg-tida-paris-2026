#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_scope.py — 说"可验证/能证明"的文档，必须同时写清楚它不证明什么。

Why this exists
    2026-12-09：核竞品指纹时读到 Allowly 自己 spec §7.1 的限句——回执不独立证明
    签署时间、动作发生过、用户知情。他们把"回执能干什么"的边界写进了规范。
    我们这边散着写过几次"does not prove"，但没有一处机制强迫它出现：
    31 份 uc30 文档里 12 份用了 verifiable / proves / full-chain 却没有一句否定。

What it checks
    A 声明词：verifiab / proves / prove that / full-chain / tamper-evident
    B 限定句：does not prove / cannot prove / not proof / does not establish / is not a proof / does not show
    一个文件有 A 无 B，就是一种"只说了能证明什么"的写法。

    baseline 的作用不是放行，是记账：现有 12 份按文件名登记在 SCOPE-BASELINE.json 里，
    每份带一句为什么今天没改。新增的（不在 baseline 里）直接红。
    baseline 里某份后来补上了限定句 → 报"可以摘掉"，提醒把名单缩短。

Usage
    python uc30/check_scope.py            # 检查；新违规 exit 1
    python uc30/check_scope.py --list     # 只打印全量分类，永远 exit 0
    python uc30/check_scope.py --selftest # 4 个夹具
"""
import argparse
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASELINE = os.path.join(HERE, 'SCOPE-BASELINE.json')

CLAIM = re.compile(r'verifiab|proves\b|prove that|full-chain|tamper-evident', re.I)
LIMIT = re.compile(r'does not prove|cannot prove|not proof|does not establish'
                   r'|is not a proof|does not show|不证明|不能证明', re.I)

SCAN = [('uc30', '*.md'), ('pages', '*.html'), ('.', '*.md')]


def classify(text):
    return bool(CLAIM.search(text)), bool(LIMIT.search(text))


def walk():
    out = []
    for sub, pat in SCAN:
        d = os.path.join(ROOT, sub)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(pat.lstrip('*')):
                continue
            p = os.path.join(d, name)
            rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
            if rel in ('uc30/SCOPE-BASELINE.json',):
                continue
            out.append((rel, p))
    return out


def load_base():
    if not os.path.exists(BASELINE):
        return {}
    with open(BASELINE, encoding='utf-8') as fh:
        data = json.load(fh)
    return {k: v for k, v in data.get('files', {}).items()}


def run(paths, base):
    claims_only, both, clean = [], [], []
    for rel, p in paths:
        with open(p, encoding='utf-8', errors='replace') as fh:
            has_claim, has_limit = classify(fh.read())
        if has_claim and has_limit:
            both.append(rel)
        elif has_claim:
            claims_only.append(rel)
        else:
            clean.append(rel)
    new = [r for r in claims_only if r not in base]
    stale = [r for r in both if r in base]
    return claims_only, both, clean, new, stale


def selftest():
    cases = [
        ('verifiable with one command\n', 'claim, no limit', True),
        ('verifiable with one command\nDoes not prove: the records are true.\n',
         'claim + limit', False),
        ('stage trace across the lifecycle\n', 'neither', False),
        ('tamper-evident and proves the order\n不证明：记录为真\n', 'both (zh)', False),
    ]
    ok = 0
    for text, name, expect in cases:
        has_claim, has_limit = classify(text)
        bad = has_claim and not has_limit
        if bad == expect:
            ok += 1
            print('  PASS  %-22s claim=%s limit=%s' % (name, has_claim, has_limit))
        else:
            print('  FAIL  %-22s claim=%s limit=%s 期望 bad=%s'
                  % (name, has_claim, has_limit, expect))
    print('selftest %d/%d' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()

    base = load_base()
    claims_only, both, clean, new, stale = run(walk(), base)
    print('扫了 %d 份：有声明词 %d（其中带限定句 %d）｜无声明词 %d'
          % (len(claims_only) + len(both) + len(clean), len(both) + len(claims_only),
             len(both), len(clean)))
    if a.list:
        for r in claims_only:
            tag = 'baseline' if r in base else 'NEW'
            print('  [%s] %s' % (tag, r))
        return 0
    if new:
        print('新出现"只说不证明"的文件 %d 份（不在 baseline 内）：' % len(new))
        for r in new:
            print('  %s' % r)
    if stale:
        print('baseline 里这几份已经补上限定句，可以从名单摘掉：')
        for r in stale:
            print('  %s' % r)
    if new:
        print('scope check: FAIL')
        return 1
    print('scope check: OK（baseline %d 份，%d 份已可摘）' % (len(base), len(stale)))
    return 0


if __name__ == '__main__':
    sys.exit(main())