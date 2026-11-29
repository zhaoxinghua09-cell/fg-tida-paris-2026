# -*- coding: utf-8 -*-
"""红队：拿两件“形状合法、内容该被拦”的记录去撞自己的判别器。

不写预期，先看仪器说什么；撞穿了再改仪器，改完才把预期写进 EXPECTED.json。
"""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
base = json.load(open(os.path.join(FX, 'fx_good_lifecycle.json'), encoding='utf-8'))

# R1：verification-report 由一个未入册的人产出。阶段进入者都合规，只是证据的产出者不是。
r1 = json.loads(json.dumps(base))
r1['case'] = 'rt_evidence_from_unenrolled'
r1['note'] = base['note'] + ' Red-team probe: stage entrants are enrolled, the evidence producer is not.'
for e in r1['evidence']:
    if e['kind'] == 'verification-report':
        e['produced_by'] = 'x9'

# R2：版本号用 JSON true 顶替整数 1。true 在 Python 里等于 1，能骗过“数值递增”的判断。
r2 = json.loads(json.dumps(base))
r2['case'] = 'rt_version_as_boolean'
r2['note'] = base['note'] + ' Red-team probe: the first stage states its version as true, not 1.'
r2['stages'][0]['state_version'] = True

for d in (r1, r2):
    p = os.path.join(FX, d['case'] + '.json')
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print('built', os.path.basename(p))
