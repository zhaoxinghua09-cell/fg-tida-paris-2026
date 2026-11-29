#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Export a UC30 record to common interchange shapes (stdlib only).

    python uc30/export_record.py --case uc30/fixtures/fx_lc_design.json --format in-toto|csv|vc
    python uc30/export_record.py --self-test

Formats:
  in-toto  : Statement v1 + eval-result v0.1 predicate (same mapping as crosswalk_eval_result.py)
  csv      : flat one-row view for QMS / spreadsheet import
  vc       : W3C VC 2.0-shaped credential (UNSIGNED; no issuer key is shipped)

None of these is an adoption claim. `vc` is a shape only: no proof, no DID, no registry.
"""
import argparse, base64, csv, glob, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
sys.path.insert(0, HERE)
try:
    try:
        from .crosswalk_eval_result import statement as _stmt
    except ImportError:
        from crosswalk_eval_result import statement as _stmt
except Exception:
    _stmt = None


def in_toto(doc):
    if _stmt is None:
        raise SystemExit('crosswalk_eval_result.py not importable')
    return _stmt(doc)


def dsse(doc):
    st = in_toto(doc)
    payload = json.dumps(st, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    return {
        'payloadType': 'application/vnd.in-toto+json',
        'payload': base64.b64encode(payload).decode('ascii'),
        'signatures': [],
    }


def flat(doc):
    lc = doc.get('lifecycle') or {}
    rows = []
    for e in doc.get('evidence', []):
        rows.append({
            'case': doc.get('case'), 'stage': lc.get('stage'),
            'stakeholders': '|'.join(lc.get('stakeholders') or []),
            'item_id': e.get('item_id'), 'kind': e.get('kind'),
            'produced_by': e.get('produced_by'), 'produced_at': e.get('produced_at'),
            'authority_ref': e.get('authority_ref'), 'state_version': e.get('state_version'),
            'artifact_sha256': e.get('artifact_sha256'),
        })
    return rows


def vc(doc):
    lc = doc.get('lifecycle') or {}
    return {
        '@context': ['https://www.w3.org/ns/credentials/v2'],
        'type': ['VerifiableCredential', 'Uc30EvidenceRecord'],
        'issuer': 'urn:uc30:unsigned',          # no DID/key is shipped
        'issuanceDate': doc['batch']['committed_at'],
        'credentialSubject': {
            'id': 'urn:uc30:' + str(doc.get('case')),
            'case': doc.get('case'),
            'stage': lc.get('stage'),
            'stakeholders': lc.get('stakeholders') or [],
            'evidence': [{'item_id': e.get('item_id'), 'kind': e.get('kind'),
                          'sha256': e.get('artifact_sha256')} for e in doc.get('evidence', [])],
        },
        'proof': None,  # explicitly unsigned
    }


def self_test():
    cases = [f for f in glob.glob(os.path.join(FX, '*.json')) if not f.endswith('EXPECTED.json')]
    ok = 0
    for f in cases:
        doc = json.load(open(f, encoding='utf-8'))
        st = in_toto(doc)
        assert st['predicate']['result'] in ('pass', 'fail', 'cannotDetermine')
        env = dsse(doc)
        assert env['payloadType'] == 'application/vnd.in-toto+json' and env['payload'] and env['signatures'] == []
        rows = flat(doc)
        assert rows and all(r['case'] for r in rows)
        c = vc(doc)
        assert c['type'][1] == 'Uc30EvidenceRecord' and c['proof'] is None
        buf = io.StringIO()
        csv.DictWriter(buf, fieldnames=list(rows[0].keys())).writeheader()
        csv.DictWriter(buf, fieldnames=list(rows[0].keys())).writerows(rows)
        assert buf.getvalue().count('\n') >= 2
        ok += 1
    print('interop self-test %d/%d records -> in-toto + dsse + csv + vc' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--case', default='')
    ap.add_argument('--format', default='in-toto', choices=['in-toto', 'dsse', 'csv', 'vc'])
    ap.add_argument('--out', default='')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.case:
        print(__doc__)
        return 2
    doc = json.load(open(a.case, encoding='utf-8'))
    if a.format == 'in-toto':
        out = json.dumps(in_toto(doc), ensure_ascii=False, indent=1)
    elif a.format == 'dsse':
        out = json.dumps(dsse(doc), ensure_ascii=False, indent=1)
    elif a.format == 'vc':
        out = json.dumps(vc(doc), ensure_ascii=False, indent=1)
    else:
        env = dsse(doc)
        assert env['payloadType'] == 'application/vnd.in-toto+json' and env['payload'] and env['signatures'] == []
        rows = flat(doc)
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
        out = buf.getvalue()
    if a.out:
        open(a.out, 'w', encoding='utf-8', newline='' if a.format == 'csv' else '\n').write(out)
        print('wrote', a.out)
    else:
        print(out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
