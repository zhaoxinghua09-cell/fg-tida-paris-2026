#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify an EvaluationResult statement the way the specification says to read one.

    python verify_eval_result.py statement.json        # VALID / INVALID / UNCHECKABLE
    python verify_eval_result.py --self-test           # nine local vectors

The point of this module is the third verdict: `UNCHECKABLE` is decided **before**
anything else is checked, and it is never reported as `INVALID`. "I could not check
this" and "this is forged" are different facts.

What is checked here, against the published rules (not a schema we could read):
  -- the statement is in-toto Statement v1 with the EvaluationResult predicateType;
  -- the harness commit is a full 40-hex pin (a truncated pin is not a pin);
  -- the item-set digest and the subject digest are 64-hex SHA-256 values;
  -- `establishes` is present and non-empty;
  -- the statement canonicalises to bytes we can recompute (sorted keys, no structural space).
Signature verification is out of scope: no key material is handled here, and a
verifying signature would still say nothing about whether the key is revoked now.
"""
import hashlib
import json
import os
import sys

STATEMENT = 'https://in-toto.io/Statement/v1'
PREDICATE = 'https://councilof.ai/attestations/evaluation-result/v1'
HEX40 = set('0123456789abcdefABCDEF')


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode('utf-8')


def is_hex(s, n):
    return isinstance(s, str) and len(s) == n and all(c in HEX40 for c in s)


def verify(st):
    """Return (verdict, reasons). UNCHECKABLE is decided before INVALID."""
    reasons = []
    # Stage 1 — can this be checked at all?
    if not isinstance(st, dict):
        return 'UNCHECKABLE', ['not an object']
    if st.get('_type') != STATEMENT:
        return 'UNCHECKABLE', ['not an in-toto Statement v1']
    if st.get('predicateType') != PREDICATE:
        return 'UNCHECKABLE', ['unknown predicateType']
    pred = st.get('predicate')
    if not isinstance(pred, dict):
        return 'UNCHECKABLE', ['no predicate object']
    commit = (pred.get('harness') or {}).get('commit')
    if not is_hex(commit, 40):
        return 'UNCHECKABLE', ['harness commit is not a full 40-hex pin (truncated pin is not a pin)']
    # Stage 2 — now it can be checked, so failures are INVALID.
    subj = st.get('subject')
    if not isinstance(subj, list) or not subj:
        reasons.append('subject missing')
    else:
        d = (subj[0].get('digest') or {}).get('sha256')
        if not is_hex(d, 64):
            reasons.append('subject digest is not sha256')
    item = ((pred.get('itemSet') or {}).get('digest') or {}).get('sha256')
    if not is_hex(item, 64):
        reasons.append('item-set digest is not sha256')
    if not pred.get('establishes'):
        reasons.append('establishes absent')
    payload = canonical(st)
    if canonical(json.loads(payload)) != payload:
        reasons.append('not canonicalisable')
    if reasons:
        return 'INVALID', reasons
    return 'VALID', ['structure holds; signature and key revocation not checked']


def self_test():
    base = {
        '_type': STATEMENT,
        'subject': [{'name': 'fx_authorized', 'digest': {'sha256': 'a' * 64}}],
        'predicateType': PREDICATE,
        'predicate': {
            'harness': {'name': 'uc30/check_uc30.py', 'commit': 'b' * 40},
            'itemSet': {'name': 'uc30 fixtures', 'digest': {'sha256': 'c' * 64}},
            'result': {'verdict': 'PASS'},
            'establishes': ['the checks hold'],
        },
    }
    def clone(**kw):
        s = json.loads(json.dumps(base))
        for k, v in kw.items():
            s[k] = v
        return s
    truncated = json.loads(json.dumps(base))
    truncated['predicate']['harness']['commit'] = 'b' * 8
    no_est = json.loads(json.dumps(base))
    del no_est['predicate']['establishes']
    bad_digest = json.loads(json.dumps(base))
    bad_digest['subject'][0]['digest']['sha256'] = 'zz'
    vectors = [
        ('valid statement', base, 'VALID'),
        ('wrong statement type', clone(_type='https://example/Statement/v0'), 'UNCHECKABLE'),
        ('unknown predicate type', clone(predicateType='https://example/pred'), 'UNCHECKABLE'),
        ('truncated pin', truncated, 'UNCHECKABLE'),
        ('missing subject', clone(subject=[]), 'INVALID'),
        ('bad subject digest', bad_digest, 'INVALID'),
        ('no establishes', no_est, 'INVALID'),
        ('predicate not an object', clone(predicate='x'), 'UNCHECKABLE'),
        ('empty object', {}, 'UNCHECKABLE'),
    ]
    ok = 0
    for name, st, want in vectors:
        got, why = verify(st)
        good = got == want
        ok += 1 if good else 0
        print('%-26s want %-11s got %-11s %s' % (name, want, got, 'ok' if good else 'FAIL ' + ','.join(why)))
    print('vectors %d/%d' % (ok, len(vectors)))
    return 0 if ok == len(vectors) else 1


if __name__ == '__main__':
    if '--self-test' in sys.argv:
        sys.exit(self_test())
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    st = json.load(open(sys.argv[1], encoding='utf-8'))
    verdict, why = verify(st)
    print(verdict, '|', '; '.join(why))
    sys.exit(0 if verdict == 'VALID' else 1 if verdict == 'INVALID' else 2)
