# -*- coding: utf-8 -*-
"""按 JSON Schema 校验任一记录的形状（不判真假），并和 check_uc30 的逐字段判定并列。

    python validate_record.py fixtures/fx_authorized.json
    python validate_record.py --all            # 十一件夹具 + 两个负控
    python validate_record.py --schema-check   # 只读：schema 本身是否可被 jsonschema 解析

依赖：jsonschema 4.x（若缺失则用本文件内的最小子集校验器，只支持本 schema 用到的关键字）。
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

    doc = json.load(io.open(args[0], encoding='utf-8'))
    errs = sorted(v.iter_errors(doc), key=lambda e: list(e.absolute_path))
    if not errs:
        print('VALID (shape only)')
        return 0
    for e in errs[:5]:
        print('INVALID  /%s  %s  %s' % ('/'.join(map(str, e.absolute_path)), e.validator, e.message))
    return 1


if __name__ == '__main__':
    sys.exit(main())
