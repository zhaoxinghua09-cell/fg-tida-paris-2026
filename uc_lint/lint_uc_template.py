# -*- coding: utf-8 -*-
"""Field self-check for the FG-TIDA use-case template (third revision).

The lessons of all three revisions stay in the comments, because half the value of this file is what it got wrong:
  revision 1 only checked whether a label was present -> it counted the template's own hint text as filled in;
  revision 2 took the paragraph after the label and stripped hints -> it still wrote labels with escaped asterisks, which tripped the site's path-style ban;
  revision 3 strips bold markers first, writes labels as "word + synonym in brackets + colon", never uses escaped asterisks, and recognises requirements/references only by subsection heading.

Usage:
  python lint_uc_template.py --dir bodies --json lint_20261129.json
  python lint_uc_template.py --file bodies/30.json
  python lint_uc_template.py --self-test
"""
import argparse, glob, io, json, os, re, sys

# (field, label form, whether it is recognised as a subsection heading)
BASE = [
    ('title', 'Title', False),
    ('submitting_org', 'Submitting (organization|organisation)', False),
    ('contact_name', 'Contact name', False),
    ('contact_email', 'Contact email', False),
    ('sector', 'Sector', False),
    ('plain_language', 'Plain language description', False),
    ('actor', 'Actor', False),
    ('action', 'Action', False),
    ('decision_required', 'Decision (required|to be made|needed)', False),
    ('problem', 'Problem encountered', False),
    ('mitigation', '(Current|Existing) mitigation', False),
    ('residual_gap', 'Residual gap', False),
    ('taxonomy_roles', 'Taxonomy roles|Roles involved', False),
    ('mandates', 'Mandates( in this case)?', False),
    ('cross_border', 'Cross-border', False),
    ('embodied', 'Embodied', False),
    ('action_type', 'Agent action type', False),
    ('org_boundary', 'Cross(es)? (organisational|organizational) boundary', False),
    ('risk_level', 'Risk level', False),
    ('theme_relevance', 'Theme relevance', False),
    ('requirements', r'##\s*\d*\.?\s*Requirements', True),
    ('references', r'##\s*\d*\.?\s*References', True),
]
LABELS = [(n, [b if sec else b + r'[^:]{0,160}:']) for n, b, sec in BASE]

# selection fields (checkbox rows, tables) cannot be told apart literally between "filled" and "template"; the page is not scored, only named
UNSCORED = ['mandates', 'cross_border', 'embodied', 'action_type', 'org_boundary',
            'risk_level', 'theme_relevance']

INSTRUCTION = re.compile(r'(Replace the angle-bracket|Complete every field|tick all that apply|'
                         r'Write it as a question|Describe the functional interaction|'
                         r'3 sentences max|where relevant|use one line per|copy the template)', re.I)
PLACEHOLDER = re.compile(r'<[^>\n]{1,80}>')
MIN = {'title': 4, 'submitting_org': 6, 'contact_name': 6, 'contact_email': 12, 'sector': 6,
       'risk_level': 6, 'cross_border': 10, 'embodied': 10, 'action_type': 10, 'org_boundary': 12}
MIN_CHARS = 60


def segment(body, label_regex):
    m = re.search(label_regex, body, re.I)
    if not m:
        return None
    tail = body[m.end():]
    cut = re.search(r'\n(?:\*\*|#{1,4}\s)', tail)
    return tail[:cut.start()] if cut else tail[:1200]


def clean(seg):
    out = []
    for ln in seg.splitlines():
        s = ln.strip()
        if not s or s.startswith('>') or s.startswith('|---') or set(s) <= set('|: -'):
            continue
        if INSTRUCTION.search(s):
            s = INSTRUCTION.sub('', s)
        s = PLACEHOLDER.sub('', s)
        s = re.sub(r'[*_`>#|]', ' ', s)
        out.append(s)
    return re.sub(r'\s+', ' ', ' '.join(out)).strip()


def lint(body, title=''):
    fields, detail = {}, {}
    body = body.replace('**', '')  # strip bold markers first; labels match as "word + colon"
    for name, pats in LABELS:
        seg = None
        for p in pats:
            seg = segment(body, p)
            if seg is not None:
                break
        if seg is None:
            fields[name] = 'absent'
            detail[name] = 0
            continue
        txt = clean(seg)
        need = MIN.get(name, MIN_CHARS)
        if name == 'title' and re.search(r'<[^>\n]{2,60}>', title):
            fields[name] = 'boilerplate'
        else:
            fields[name] = 'filled' if len(txt) >= need else ('boilerplate' if txt else 'empty')
        detail[name] = len(txt)
    return {'fields': fields, 'chars': detail,
            'n_filled': sum(1 for v in fields.values() if v == 'filled'), 'n_fields': len(LABELS),
            'placeholders': sorted(set(PLACEHOLDER.findall(body))),
            'title_placeholder': bool(re.search(r'<[^>\n]{2,60}>', title)),
            'has_decision_question': bool(re.search(r'Decision (required|to be made|needed)[\s\S]{0,420}?\?',
                                                    body, re.I))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir')
    ap.add_argument('--file')
    ap.add_argument('--self-test', action='store_true')
    ap.add_argument('--json')
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))

    if a.self_test:
        got = {}
        for n in (30, 14, 49):
            j = json.load(io.open(os.path.join(here, 'bodies', '%d.json' % n), encoding='utf-8'))
            got[n] = lint(j['body'], j['title'])
        assert got[30]['has_decision_question'] and got[14]['has_decision_question'], 'decision sentence'
        assert got[49]['has_decision_question'], '49 asks it too'
        assert got[30]['fields']['requirements'] == 'filled', '30 requirements filled'
        assert got[49]['fields']['requirements'] != 'filled', '49 has no requirement section'
        print('self-test 5/5 as expected; filled #30 %d #14 %d #49 %d'
              % (got[30]['n_filled'], got[14]['n_filled'], got[49]['n_filled']))
        return 0

    files = ([a.file] if a.file else
             sorted(glob.glob(os.path.join(a.dir, '*.json')), key=lambda f: int(os.path.basename(f)[:-5])))
    rows = []
    for f in files:
        j = json.load(io.open(f, encoding='utf-8'))
        r = lint(j['body'], j['title'])
        r.update({'n': j['n'], 'title': j['title'], 'state': j['state'], 'comments': j['comments'],
                  'author': j['author'], 'len': len(j['body'])})
        rows.append(r)
    if a.json:
        io.open(a.json, 'w', encoding='utf-8', newline='').write(json.dumps(
            {'fields': [f for f, _ in LABELS], 'rows': rows}, ensure_ascii=False, indent=1))
    n = len(rows)
    print('cases %d | fields %d' % (n, len(LABELS)))
    for f, _ in LABELS:
        print('  %-16s filled %2d/%d  scaffold %2d  no label %2d' % (
            f, sum(1 for r in rows if r['fields'][f] == 'filled'), n,
            sum(1 for r in rows if r['fields'][f] == 'boilerplate'),
            sum(1 for r in rows if r['fields'][f] == 'absent')))
    print('decision question present', sum(1 for r in rows if r['has_decision_question']), '/', n)
    print('median filled', sorted(r['n_filled'] for r in rows)[n // 2],
          '| placeholder titles', sum(1 for r in rows if r['title_placeholder']),
          '| leftover <...>', sum(1 for r in rows if r['placeholders']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
