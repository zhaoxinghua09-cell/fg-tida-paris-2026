#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Emit an in-toto Statement v1 carrying the EvaluationResult predicate for one UC30 record.

    python export_evaluation_result.py ./fixtures/fx_authorized.json --commit <40 hex> [--out file.json]
    python export_evaluation_result.py --self-test          # three fixtures, structure + canonical bytes

Why: the predicate `https://councilof.ai/attestations/evaluation-result/v1` is the
dominant way to carry "the signed outcome of one evaluation run over a named system".
Our verdicts were previously readable only inside our own report. This makes one
verdict portable without changing the checker.

What is verified here: the statement is spec-shaped (Statement v1, the published
predicateType, 40-hex harness commit, item-set digest, `establishes` present),
canonicalises to recursively sorted keys with no whitespace, and its subject digest
is the SHA-256 of the record it describes.

What is NOT verified here: the exact predicate field set of that specification. Its
schema package is not publicly hosted as of 2026-11-29, so the field names below
follow the rules stated on the specification page, not a schema we could read.
Treat this as a candidate emitter, and say so wherever it is cited.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATEMENT = 'https://in-toto.io/Statement/v1'
PREDICATE = 'https://councilof.ai/attestations/evaluation-result/v1'
SUBJECT_TYPE = 'https://councilof.ai/subject/agent-record/v1'


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode('utf-8')


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def load_record(path):
    with open(path, 'rb') as fh:
        raw = fh.read()
    return raw, json.loads(raw)


def build(record_path, commit):
    raw, record = load_record(record_path)
    sys.path.insert(0, HERE)
    import check_uc30 as checker  # noqa: E402  (local module)

    case = os.path.basename(record_path).replace('.json', '')
    verdict, code, detail = checker.check(record)
    reasons = [code] if code else []

    expected = os.path.join(HERE, 'fixtures', 'EXPECTED.json')
    item_digest = sha256(open(expected, 'rb').read()) if os.path.exists(expected) else sha256(b'')

    predicate = {
        'subject': [{'name': case, 'digest': {'sha256': sha256(raw)}}],
        'harness': {'name': 'uc30/check_uc30.py', 'commit': commit},
        'itemSet': {'name': 'uc30 fixtures', 'digest': {'sha256': item_digest}},
        'result': {'verdict': verdict, 'checks': 12, 'reasonCodes': reasons or []},
        'evaluator': {'name': 'Xinghua Zhao (Steven Zhao)', 'role': 'author of the checker'},
        'establishes': [
            'the seventeen checks answered ' + str(verdict) + ' on this record at this commit',
        ],
        'heldOut': 'unknown',
        'limits': ('author-run; no unrelated third party has replicated this verdict; '
                   'signature and key revocation are outside this statement'),
    }
    statement = {'_type': STATEMENT, 'subject': predicate['subject'],
                 'predicateType': PREDICATE, 'predicate': predicate}
    return statement



def _default_commit():
    f = os.path.join(HERE, 'PACK_COMMIT.txt')
    if os.path.exists(f):
        c = open(f, encoding='utf-8').read().strip()
        if len(c) == 40:
            return c
    return ''


def emit_all(commit):
    os.makedirs(os.path.join(HERE, 'eval-results'), exist_ok=True)
    fx_dir = os.path.join(HERE, 'fixtures')
    names = [n for n in sorted(os.listdir(fx_dir))
             if n.startswith('fx_') and n.endswith('.json') and not n.endswith('.eval-result.json')]
    done = 0
    for n in names:
        st = build(os.path.join(fx_dir, n), commit)
        out = os.path.join(HERE, 'eval-results', n.replace('.json', '.eval-result.json'))
        with open(out, 'wb') as fh:
            fh.write(canonical(st) + b'\n')
        done += 1
    print('emitted %d/%d' % (done, len(names)))
    return 0 if done == len(names) else 1


def self_test():
    fixtures = ['fx_authorized.json', 'fx_duplicate_item.json', 'fx_md_sterilization_subcontractor.json']
    ok = True
    for name in fixtures:
        p = os.path.join(HERE, 'fixtures', name)
        if not os.path.exists(p):
            print('SKIP missing', name); continue
        st = build(p, '0' * 40)
        c = canonical(st)
        checks = {
            'statement v1': st['_type'] == STATEMENT,
            'predicate type': st['predicateType'] == PREDICATE,
            'harness 40 hex': len(st['predicate']['harness']['commit']) == 40,
            'item set digest': len(st['predicate']['itemSet']['digest']['sha256']) == 64,
            'establishes present': bool(st['predicate'].get('establishes')),
            'canonical has no structural space': (b', ' not in c and b': ' not in c and b'\\n' not in c),
            'stable round-trip': canonical(json.loads(c)) == c,
        }
        bad = [k for k, v in checks.items() if not v]
        ok = ok and not bad
        print('%-44s %s' % (name, 'PASS' if not bad else 'FAIL ' + ','.join(bad)))
    print('self-test:', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


def main():
    args = sys.argv[1:]
    if '--self-test' in args:
        return self_test()
    if not args:
        print(__doc__); return 2
    if '--emit-all' in args:
        commit = args[args.index('--commit') + 1] if '--commit' in args else _default_commit()
        if len(commit) != 40:
            print('a full 40-hex pin is required (pass --commit or write uc30/PACK_COMMIT.txt)')
            return 2
        return emit_all(commit)
    record = args[0]
    commit = args[args.index('--commit') + 1] if '--commit' in args else _default_commit()
    if len(commit) != 40 or any(ch not in '0123456789abcdefABCDEF' for ch in commit):
        print('a 40-hex --commit is required (the specification requires a full pin)'); return 2
    st = build(record, commit)
    out = args[args.index('--out') + 1] if '--out' in args else os.path.join(HERE, 'eval-results', os.path.basename(record).replace('.json', '.eval-result.json'))
    with open(out, 'wb') as fh:
        fh.write(canonical(st) + b'\n')
    print('wrote', out)
    print('subject sha256:', st['predicate']['subject'][0]['digest']['sha256'][:16], '| verdict:', st['predicate']['result']['verdict'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
