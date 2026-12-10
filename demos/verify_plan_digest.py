#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_plan_digest.py — 从一份 run_report.json 自己重建计划，核对摘要。

为什么要有这个：报告里写 "PASS 11 / FAIL 0" 只说明那天跑成了；不说明跑的是哪份计划。
计划一改（加一条 case、换一个 pin、把期望从 50/50 改成 52/52），过去那份报告仍然"看起来对"。
所以计划本身要能摘要，而且摘要要能从报告里重建——不是从仓里重建，是从**这一份报告**重建。

    python demos/verify_plan_digest.py                       # 自己挑一份带摘要的报告
    python demos/verify_plan_digest.py path/to/report.json

exit 0：摘要对得上，且报告里的行与计划一一对应；
exit 3：摘要对不上（计划被改过）或行与计划不一一对应；
exit 4：报告里没有 plan / plan_digest（老格式），无法核对。

不带参数时按 REPORT_PREFERENCE 的顺序挑第一份带 plan 的报告：`run_report.json` 是
`run_paris_pack.py` 刚写出的那份，应优先；旧格式（没有 plan/plan_digest）会被跳过，
继续回落到两份 2026-12-08 的已提交报告。干净 clone 上若没有新报告，仍能核对旧报告。
"""
# NOSONAR 说明：报告路径来自命令行，是 demo 的输入；读之前先 isfile 判过。
import hashlib
import json
import os
import sys


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


REPORT_PREFERENCE = ('run_report.json',
                     'run_report.local-20261208.json',
                     'run_report.linux-20261208.json')


def pick_report(here):
    """挑第一份带 plan + plan_digest 的报告；都没有就返回 None。"""
    for name in REPORT_PREFERENCE:
        p = os.path.join(here, name)
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        if d.get('plan') and d.get('plan_digest'):
            return p
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = pick_report(here) or os.path.join(here, 'run_report.json')
        print('用这份报告：%s' % os.path.basename(path))
    if not os.path.isfile(path):
        print('[无法核对] 不是普通文件：%r' % path)
        return 1
    rep = json.load(open(path, encoding='utf-8'))  # NOSONAR
    plan, got = rep.get('plan'), rep.get('plan_digest')
    if not plan or not got:
        print('[无法核对] %s 里没有 plan / plan_digest（旧格式报告）' % path)
        return 4

    want = 'sha256:' + hashlib.sha256(canonical(plan).encode('utf-8')).hexdigest()
    print('报告里的 plan_digest  %s' % got)
    print('从报告重建的计划摘要  %s' % want)
    if want != got:
        print('[DRIFT] 摘要对不上：这份报告的计划被改过，或者报告不是这份计划跑出来的。')
        return 3

    # 第二条：报告里的计划必须就是仓里 demos/plan.json 那份。
    # 只比"报告自洽"是不够的——把报告里的计划改一处、摘要跟着重算，自洽依然成立。
    repo_plan_path = os.path.join(here, 'plan.json')
    if os.path.exists(repo_plan_path):
        repo_plan = json.load(open(repo_plan_path, encoding='utf-8'))
        repo_digest = 'sha256:' + hashlib.sha256(canonical(repo_plan).encode('utf-8')).hexdigest()
        print('仓里 plan.json 的摘要  %s' % repo_digest)
        if repo_digest != got:
            print('[DRIFT] 这份报告跑的不是仓里现在这份计划：计划被改过而报告没重跑。')
            return 3
    else:
        print('[注意] 仓里没有 demos/plan.json，只核了报告自洽。')

    # 行与计划一一对应：同一条 (key, cmd, expected) 只能出现一次，且计划里的每条都要有一行。
    # 报告里的 repo 字段写的是目录名（d4-evidence-authorization），计划里的键是短名（d4），
    # 所以先按 plan.repos 的 dir 反查；查不到的一律当作 local（本仓内跑的套件）。
    dir2key = {v['dir']: k for k, v in plan['repos'].items()}
    # 报告里的 cmd 去掉了解释器（plan 写 python X，报告写 X），所以两边都去掉第一个 token 再比。
    want_rows = sorted((str(s[0]), ' '.join(list(s[1])[1:]), str(s[2])) for s in plan['suites'])
    have = []
    for r in rep.get('rows', []):
        name = str(r.get('repo'))
        have.append((dir2key.get(name, 'local'), str(r.get('cmd')), str(r.get('expected'))))
    have = sorted(have)
    missing = [w for w in want_rows if w not in have]
    extra = [h for h in have if h not in want_rows]
    print('计划 %d 条，报告 %d 行，缺 %d，多 %d' % (len(want_rows), len(have), len(missing), len(extra)))
    for w in missing:
        print('  缺：%s | %s | %s' % w)
    for e in extra:
        print('  多：%s | %s | %s' % e)
    if missing or extra:
        return 3

    s = rep.get('summary') or {}
    print('结论：摘要一致，行与计划一一对应；当次读数 PASS %s / FAIL %s / SKIP %s。'
          % (s.get('pass'), s.get('fail'), s.get('skip')))
    return 0


if __name__ == '__main__':
    sys.exit(main())