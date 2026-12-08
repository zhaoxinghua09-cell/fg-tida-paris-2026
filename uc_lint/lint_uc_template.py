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
    ap.add_argument('--allow-outside', action='store_true',
                    help='允许 --json 写到仓外（默认拒绝）')
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))

    if a.self_test:
        # 2026-12-09：原来的自测读 uc_lint/bodies/*.json，而那个目录不在仓里——
        # 从公开仓克隆后跑 --self-test 直接 FileNotFoundError。一个跑不起来的自测等于没有。
        # 改成内联夹具：不依赖任何外部文件，断言的是判定逻辑本身。
        filled = ('Title: A case with a real title\n'
                  'Sector: medical devices\n'
                  'Decision required: whether to accept the record shape below?\n'
                  '## 1. Requirements\n' + ('Requirement one is written out at length. ' * 4) + '\n')
        bare = 'Title: A case\nSector: x\n'
        a1 = lint(filled, 'A case with a real title')
        a2 = lint(bare, 'A case')
        checks = [
            # 2026-12-09：原来这里写的是 `a1['n_fields'] == len(LABELS)`，两边都由 BASE 算出来，
            # 于是把某个必填字段从 BASE 里删掉，这个自测照样绿（变异实测抓到的）。
            # 改成钉"某一行的有无"，这样删字段/改标签会被抓。
            ('有 Title 行判 filled', a1['fields']['title'] == 'filled'),
            ('没有 Title 行判 absent', lint('Sector: medical devices\n', 'x')['fields']['title'] == 'absent'),
            ('有 Sector 行判 filled', lint('Sector: medical devices\n', 'x')['fields']['sector'] == 'filled'),
            ('有 Requirements 段判 filled', a1['fields']['requirements'] == 'filled'),
            ('无 Requirements 段判 absent', a2['fields']['requirements'] == 'absent'),
            ('决策句能识别', a1['has_decision_question']),
            ('短正文不算填满', a2['n_filled'] < a1['n_filled']),
        ]
        for name, ok in checks:
            print('  %s  %s' % ('PASS' if ok else 'FAIL', name))
        bad = sum(1 for _, ok in checks if not ok)
        print('self-test %d/%d' % (len(checks) - bad, len(checks)))
        return 0 if bad == 0 else 1

    # 2026-12-09：--file / --dir 是命令行输入（S8707）。草稿本来就在仓里，越界就 exit 2。
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'uc30'))
    import safepath
    try:
        if a.file:
            files = [safepath.resolve(a.file)]
        else:
            base = safepath.resolve(a.dir)
            files = sorted(glob.glob(os.path.join(base, '*.json')),
                           key=lambda f: int(os.path.basename(f)[:-5]))
    except safepath.OutsideRoot as e:
        print(e, file=sys.stderr)
        return 2
    if not files:
        # 2026-12-09：以前 --dir 打错也照样打印 "cases 0" 并 exit 0——一个在输入不存在时通过检查的检查。
        print('没有输入文件：%s' % (a.file or a.dir), file=sys.stderr)
        return 2
    rows = []
    for f in files:
        j = safepath.load_json(f)
        r = lint(j['body'], j['title'])
        r.update({'n': j['n'], 'title': j['title'], 'state': j['state'], 'comments': j['comments'],
                  'author': j['author'], 'len': len(j['body'])})
        rows.append(r)
    if a.json:
        try:
            target = a.json if a.allow_outside else safepath.resolve(a.json)
        except safepath.OutsideRoot as e:
            print(e, file=sys.stderr)
            print('若确实要写到仓外，加 --allow-outside。', file=sys.stderr)
            return 2
        io.open(target, 'w', encoding='utf-8', newline='').write(json.dumps(  # NOSONAR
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
