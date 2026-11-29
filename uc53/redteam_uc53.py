# -*- coding: utf-8 -*-
"""Red team: throw two records that are "shaped correctly but should be stopped" at our own checker.

Write no expectation first; see what the instrument says. If it is breached, fix the instrument, and only then write the expectation into EXPECTED.json.
"""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
base = json.load(open(os.path.join(FX, 'fx_good_lifecycle.json'), encoding='utf-8'))

# R1: a verification-report produced by someone not enrolled. Every stage entrant conforms; only the evidence producer does not.
r1 = json.loads(json.dumps(base))
r1['case'] = 'rt_evidence_from_unenrolled'
r1['note'] = base['note'] + ' Red-team probe: stage entrants are enrolled, the evidence producer is not.'
for e in r1['evidence']:
    if e['kind'] == 'verification-report':
        e['produced_by'] = 'x9'

# R2: the version number is JSON true standing in for the integer 1. true equals 1 in Python and fools an "increasing number" test.
r2 = json.loads(json.dumps(base))
r2['case'] = 'rt_version_as_boolean'
r2['note'] = base['note'] + ' Red-team probe: the first stage states its version as true, not 1.'
r2['stages'][0]['state_version'] = True

for d in (r1, r2):
    p = os.path.join(FX, d['case'] + '.json')
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print('built', os.path.basename(p))
