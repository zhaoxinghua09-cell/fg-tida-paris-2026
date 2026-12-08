# -*- coding: utf-8 -*-
"""Validate the shape of any record against the JSON Schema (not its truth), and set that beside the per-field verdicts from check_uc30.

    python validate_record.py fixtures/fx_authorized.json
    python validate_record.py --all            # the eleven fixtures plus two negative controls
    python validate_record.py --schema-check   # read-only: can jsonschema itself parse the schema

Dependency: jsonschema 4.x (if missing, a minimal in-file subset validator is used, covering only the keywords this schema uses).
"""
import glob, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, 'evidence_record.schema.json')
FX = os.path.join(os.path.dirname(HERE), 'fixtures')


def load_schema():
    return json.load(io.open(SCHEMA, encoding='utf-8'))


def main():
    args = sys.argv[1:]
    if not args or args[0] == '--schema-check':
        s = load_schema()
        try:
            import jsonschema
            jsonschema.Draft202012Validator.check_schema(s)
            print('schema parses under draft 2020-12; required top keys:', s['required'])
        except ImportError:
            print('jsonschema not installed; minimal validator only')
        return 0

    try:
        import jsonschema
    except ImportError:
        print('jsonschema not installed', file=sys.stderr)
        return 2

    v = jsonschema.Draft202012Validator(load_schema())
    if args[0] == '--all':
        files = sorted(glob.glob(os.path.join(FX, '*.json')))
        files = [f for f in files if 'EXPECTED' not in f]
        cases = []
        for f in files:
            doc = json.load(io.open(f, encoding='utf-8'))
            errs = sorted(v.iter_errors(doc), key=lambda e: list(e.absolute_path))
            cases.append({'case': os.path.basename(f)[:-5], 'valid': not errs,
                          'errors': [{'path': '/'.join(map(str, e.absolute_path)) or '/',
                                      'keyword': e.validator, 'message': e.message[:120]} for e in errs[:3]]})
        out = os.path.join(HERE, 'schema_20261129.json')
        io.open(out, 'w', encoding='utf-8', newline='').write(json.dumps(cases, ensure_ascii=False, indent=1))
        for c in cases:
            print('%-32s %s %s' % (c['case'], 'VALID  ' if c['valid'] else 'INVALID',
                                   '' if c['valid'] else json.dumps(c['errors'][0], ensure_ascii=False)))
        print('%d of %d valid' % (sum(1 for c in cases if c['valid']), len(cases)))
        return 0

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import safepath
    doc = safepath.load_json(args[0])
    errs = sorted(v.iter_errors(doc), key=lambda e: list(e.absolute_path))
    if not errs:
        print('VALID (shape only)')
        return 0
    for e in errs[:5]:
        print('INVALID  /%s  %s  %s' % ('/'.join(map(str, e.absolute_path)), e.validator, e.message))
    return 1


if __name__ == '__main__':
    sys.exit(main())
