#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""must_reject.py — 一条命令跑完"该拒的必须拒"。

为什么要有这个：一份校验器说"通过"很容易，难的是它**在输入被动过之后会不会照旧说通过**。
外人复跑时最想知道的不是"你能不能跑绿"，而是"你绿的时候，是不是因为什么都放行"。

    python demos/must_reject.py

它做五件事，全部在本机、不联网、不动仓里的文件（改的都是临时副本）：

  1. 原样的报告必须过                                   期望 exit 0
  2. 改一处计划但把摘要一起重算（自洽了）也必须被拒     期望 exit 3
     —— 这条是重点：只比"报告自己自洽"是挡不住的
  3. 从报告里删掉一行结果也必须被拒                     期望 exit 3
  4. 把 plan_digest 整段拿掉必须被拒（判"无法核对"）     期望 exit 4
  5. 报告文件不存在时必须被拒                           期望非 0

第 2 条用的是"改计划 + 重算摘要"，所以它检验的正是"报告里的计划必须等于仓里 plan.json"
这条约束——没有它，任何人改计划都能顺手产出一份自洽的假报告。

exit 0：五条全部按期望表现（即"该拒的都拒了"）；
exit 1：有一条没按期望表现（打印是哪条）。
"""
# NOSONAR 说明（本文件 2 处）：报告路径来自命令行，是 demo 的输入；读之前先 isfile 判过。
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
VERIFIER = os.path.join(HERE, 'verify_plan_digest.py')
# 用哪份报告来打：优先 run_report.json；它若还是旧格式（没有 plan），退到本机实跑那份。
# 两份都在仓里，所以这条命令不需要联网，也不需要先跑 pack。
CANDIDATES = [
    os.path.join(HERE, 'run_report.json'),
    os.path.join(HERE, 'run_report.local-20261208.json'),
    os.path.join(HERE, 'run_report.linux-20261208.json'),
]


def pick_report():
    for p in CANDIDATES:
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        if d.get('plan') and d.get('plan_digest'):
            return p
    return None


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(obj):
    return 'sha256:' + hashlib.sha256(canonical(obj).encode('utf-8')).hexdigest()


def run_verifier(path):
    p = subprocess.run([sys.executable, VERIFIER, path],  # NOSONAR
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


def main():
    base_path = sys.argv[1] if len(sys.argv) > 1 else pick_report()
    if not base_path:
        print('[无法开始] 没找到带 plan / plan_digest 的报告。')
        print('           先跑一次 demos/run_paris_pack.py，或在命令行里指定一份报告。')
        return 1
    print('拿这份报告来打：%s' % os.path.relpath(base_path, os.path.dirname(HERE)))
    base = json.load(open(base_path, encoding='utf-8'))  # NOSONAR
    if not base.get('plan') or not base.get('plan_digest'):
        print('[无法开始] %s 没有 plan / plan_digest（旧格式报告）' % base_path)
        return 1

    td = tempfile.mkdtemp(prefix='must_reject_')
    cases = []

    def write(name, obj):
        p = os.path.join(td, name)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(obj, f, ensure_ascii=False)
        return p

    # 1. 原样
    cases.append(('原样的报告必须过', run_verifier(base_path)[0], 0))

    # 2. 改计划 + 重算摘要（自洽），仍必须被拒
    tampered = json.loads(json.dumps(base))
    suites = tampered['plan'].get('suites') or []
    if suites:
        # 把第一条的期望值改掉，并把摘要按改后的计划重算 —— 报告内部完全自洽
        first = suites[0]
        first[2] = str(first[2]) + '-tampered'
        tampered['plan_digest'] = digest(tampered['plan'])
    p2 = write('selfconsistent.json', tampered)
    cases.append(('改计划并重算摘要（自洽）必须被拒', run_verifier(p2)[0], 3))

    # 3. 删一行结果
    dropped = json.loads(json.dumps(base))
    if dropped.get('rows'):
        dropped['rows'] = dropped['rows'][:-1]
    p3 = write('dropped_row.json', dropped)
    cases.append(('删掉一行结果必须被拒', run_verifier(p3)[0], 3))

    # 4. 拿掉摘要
    nodig = json.loads(json.dumps(base))
    nodig.pop('plan_digest', None)
    p4 = write('no_digest.json', nodig)
    cases.append(('没有 plan_digest 必须被拒', run_verifier(p4)[0], 4))

    # 5. 文件不存在
    rc5, _ = run_verifier(os.path.join(td, 'does_not_exist.json'))
    cases.append(('报告文件不存在必须被拒', rc5, None))

    ok = 0
    print('must-reject 自检（%d 条）' % len(cases))
    for name, got, want in cases:
        if want is None:
            good = got != 0
            shown = '非 0'
        else:
            good = got == want
            shown = str(want)
        print('  %-38s exit=%-3s 期望 %-4s %s'
              % (name, got, shown, 'OK' if good else 'MISMATCH'))
        ok += 1 if good else 0
    shutil.rmtree(td, ignore_errors=True)

    print('结论：%d/%d 按期望表现' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


if __name__ == '__main__':
    sys.exit(main())