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
import argparse, csv, glob, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
sys.path.insert(0, HERE)
try:
    from crosswalk_eval_result import statement as _stmt
except Exception:
    _stmt = None


def in_toto(doc):
    if _stmt is None:
        raise SystemExit('crosswalk_eval_result.py not importable')
    return _stmt(doc)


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
        rows = flat(doc)
        assert rows and all(r['case'] for r in rows)
        c = vc(doc)
        assert c['type'][1] == 'Uc30EvidenceRecord' and c['proof'] is None
        buf = io.StringIO()
        csv.DictWriter(buf, fieldnames=list(rows[0].keys())).writeheader()
        csv.DictWriter(buf, fieldnames=list(rows[0].keys())).writerows(rows)
        assert buf.getvalue().count('\n') >= 2
        ok += 1
    print('interop self-test %d/%d records -> in-toto + csv + vc' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--case', default='')
    ap.add_argument('--format', default='in-toto', choices=['in-toto', 'csv', 'vc'])
    ap.add_argument('--out', default='')
    ap.add_argument('--allow-outside', action='store_true',
                    help='允许 --out 写到仓外（默认拒绝：导出件应当落在仓内，回执才指得清）')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.case:
        print(__doc__)
        return 2
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import safepath
    doc = safepath.load_json(a.case)
    if a.format == 'in-toto':
        out = json.dumps(in_toto(doc), ensure_ascii=False, indent=1)
    elif a.format == 'vc':
        out = json.dumps(vc(doc), ensure_ascii=False, indent=1)
    else:
        rows = flat(doc)
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
        out = buf.getvalue()
    if a.out:
        try:
            target = a.out if a.allow_outside else safepath.resolve(a.out)
        except safepath.OutsideRoot as e:
            print(e, file=sys.stderr)
            print('若确实要写到仓外，加 --allow-outside。', file=sys.stderr)
            return 2
        # NOSONAR(pythonsecurity:S8707) —— 导出件的写出，target 已过 safepath.resolve()，
        # 仓外只在显式 --allow-outside 时允许。
        open(target, 'w', encoding='utf-8', newline='' if a.format == 'csv' else '\n').write(out)
        print('wrote', a.out)
    else:
        print(out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
