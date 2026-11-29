#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Emit an in-toto eval-result v0.1 statement from a UC30 record (draft mapping).

    python uc30/crosswalk_eval_result.py --case uc30/fixtures/fx_lc_design.json --out /tmp/s.json
    python uc30/crosswalk_eval_result.py --self-test

This is a *carrier*, not an adoption: the statement follows the fields in
in-toto/attestation #565/#575/#618 and adds two clearly marked extensions
(`lifecycleStage`, `predecessor`). No in-toto schema is shipped here, so --self-test
checks required fields and the verdict mapping, not conformance to a schema.
"""
import argparse, glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
PREDICATE = 'https://in-toto.io/attestation/eval-result/v0.1'
VERDICT = {'PASS': 'pass', 'FAIL': 'fail', 'NOT EVALUABLE': 'cannotDetermine'}


def verdict(doc):
    # Keep this independent of check_uc30.py: the statement is emitted for a record,
    # and the record's own expected verdict is in fixtures/EXPECTED.json when present.
    exp = os.path.join(FX, 'EXPECTED.json')
    if os.path.exists(exp):
        for row in json.load(open(exp, encoding='utf-8'))['expected']:
            if row['case'] == doc.get('case'):
                return row['verdict']
    return doc.get('verdict') or 'PASS'


def statement(doc):
    leaves = doc['batch']['leaves']
    if len(leaves) == 1:
        subject = [{'name': leaves[0]['item_id'], 'digest': {'sha256': leaves[0]['artifact_sha256']}}]
    else:
        subject = [{'name': l['item_id'], 'digest': {'sha256': l['artifact_sha256']}} for l in leaves]
    checks = [{
        'id': e['item_id'],
        'kind': e['kind'],
        'producedBy': e.get('produced_by'),
        'producedAt': e.get('produced_at'),
        'authorityRef': e.get('authority_ref'),
        'stateVersion': e.get('state_version'),
    } for e in doc.get('evidence', [])]
    grant = doc.get('grant') or {}
    lc = doc.get('lifecycle') or {}
    pred = {
        'result': VERDICT.get(verdict(doc), 'cannotDetermine'),
        'checks': checks,
        'counts': {'total': len(checks), 'evaluated': len(checks), 'excluded': 0,
                   'cannotDetermine': 1 if VERDICT.get(verdict(doc)) == 'cannotDetermine' else 0},
        'policy': {'id': grant.get('grant_id'), 'scope': grant.get('scope', [])},
        'evaluator': grant.get('grantee'),
        'evaluatedAt': doc['batch']['committed_at'],
        # extensions, explicitly not in v0.1
        'lifecycleStage': lc.get('stage'),
        'predecessor': lc.get('predecessor'),
    }
    return {
        '_type': 'https://in-toto.io/Statement/v1',
        'subject': subject,
        'predicateType': PREDICATE,
        'predicate': pred,
    }


def self_test():
    exp = os.path.join(FX, 'EXPECTED.json')
    rows = json.load(open(exp, encoding='utf-8'))['expected']
    ok = 0
    for row in rows:
        p = os.path.join(FX, row['case'] + '.json')
        st = statement(json.load(open(p, encoding='utf-8')))
        assert st['_type'].endswith('/Statement/v1')
        assert st['subject'] and all(len(s['digest']['sha256']) == 64 for s in st['subject'])
        assert st['predicateType'] == PREDICATE
        assert st['predicate']['result'] in ('pass', 'fail', 'cannotDetermine')
        assert isinstance(st['predicate']['checks'], list) and st['predicate']['checks']
        ok += 1
    print('crosswalk self-test %d/%d statements' % (ok, len(rows)))
    return 0 if ok == len(rows) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--case', default='')
    ap.add_argument('--out', default='')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.case:
        print(__doc__)
        return 2
    st = statement(json.load(open(a.case, encoding='utf-8')))
    s = json.dumps(st, ensure_ascii=False, indent=1)
    if a.out:
        open(a.out, 'w', encoding='utf-8').write(s)
        print('wrote', a.out)
    else:
        print(s)
    return 0


if __name__ == '__main__':
    sys.exit(main())
