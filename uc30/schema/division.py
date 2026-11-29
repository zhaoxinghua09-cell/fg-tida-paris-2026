# -*- coding: utf-8 -*-
"""Division of labour: the schema owns shape, check_uc30 owns semantics. Runs the eleven fixtures plus three negative controls and prints one table.

    python division.py            # print and write division_20261129.json
"""
import glob, importlib.util, io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(os.path.dirname(HERE), 'fixtures')
sys_dir = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location('ck30', os.path.join(sys_dir, 'check_uc30.py'))
ck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ck)

import jsonschema

V = jsonschema.Draft202012Validator(json.load(io.open(os.path.join(HERE, 'evidence_record.schema.json'), encoding='utf-8')))


def schema_errors(doc):
    return sorted(V.iter_errors(doc), key=lambda e: list(e.absolute_path))


def checker(doc):
    verdict, reason, _ = ck.check(doc)
    return verdict, reason


rows = []
for f in sorted(glob.glob(os.path.join(FX, '*.json'))):
    if 'EXPECTED' in f:
        continue
    doc = json.load(io.open(f, encoding='utf-8'))
    errs = schema_errors(doc)
    v, r = checker(doc)
    rows.append({'case': os.path.basename(f)[:-5],
                 'schema': 'valid' if not errs else 'invalid',
                 'schema_why': (list(errs[0].absolute_path) and '/'.join(map(str, errs[0].absolute_path)) + ' ' + errs[0].validator) if errs else '',
                 'checker': v, 'reason': r})

# three negative controls: shape broken, semantics unchanged
good = json.load(io.open(os.path.join(FX, 'fx_authorized.json'), encoding='utf-8'))
ctl = []
c1 = json.loads(json.dumps(good))
del c1['batch']['committed_at']
ctl.append(('no committed_at', c1, 'the commit time is how a reader knows the batch existed before the gift'))
c2 = json.loads(json.dumps(good))
c2['evidence'][0]['state_version'] = 7
ctl.append(('state_version as integer', c2, 'a version written as a number cannot carry the producer\'s prefix'))
c3 = json.loads(json.dumps(good))
c3['evidence'][0]['artifact_sha256'] = c3['evidence'][0]['artifact_sha256'].upper()
ctl.append(('uppercase digest', c3, 'a digest in the wrong case is the same bytes to a human and a different string to a machine'))

for name, doc, why in ctl:
    errs = schema_errors(doc)
    v, r = checker(doc)
    rows.append({'case': 'control: ' + name, 'schema': 'valid' if not errs else 'invalid',
                 'schema_why': ('/'.join(map(str, errs[0].absolute_path)) + ' ' + errs[0].validator) if errs else '',
                 'checker': v, 'reason': r, 'why': why})

out = os.path.join(HERE, 'division_20261129.json')
io.open(out, 'w', encoding='utf-8', newline='').write(json.dumps(rows, ensure_ascii=False, indent=1))
for r in rows:
    print('%-34s schema %-8s %-18s checker %-14s %s' % (r['case'], r['schema'], r['schema_why'], r['checker'], r['reason'] or ''))
fx = [r for r in rows if not r['case'].startswith('control')]
print('fixtures %d | schema catches %d | checker catches %d' % (
    len(fx), sum(1 for r in fx if r['schema'] == 'invalid'),
    sum(1 for r in fx if r['checker'] != 'PASS')))
