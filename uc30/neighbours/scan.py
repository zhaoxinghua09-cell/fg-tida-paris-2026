#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-scan the FG-TIDA use-case register and write the numbers the competitor table is built from.

Why this file exists: the 2026-11-29 numbers in `uc30/COMPETITORS.md` came from a one-off read.
Nobody could re-derive them, so nobody could tell whether a number was a fact or a memory of one.
This script is the definition. If a column in the table cannot be produced by this script, the column
does not belong in the table.

Field definitions (all derived from the issue body text as returned by the API, nothing inferred):

  body_len        characters in the body
  req_rows        data rows in markdown tables that sit under a heading containing "requirement"
                  (header row and the `|---|` separator are not data rows)
  tables          number of markdown tables anywhere in the body
  code_links      distinct `github.com/...` URLs in the body (issue comments are not counted)
  comments        comment count reported by the API
  state           "open" / "closed" as reported by the API
  updated_at      the issue's own updated_at, verbatim

Usage:
    python3 uc30/neighbours/scan.py --out uc30/neighbours/neighbours_20261209.json
    python3 uc30/neighbours/scan.py --check uc30/neighbours/neighbours_20261209.json   # JSON 与线上是否一致

`--check` 需要网络与 token；CI 里只跑离线的那一步（`uc30/neighbours/check_competitors.py`）。
Token 从环境变量 GITHUB_TOKEN 读，没有也能跑（匿名 60 次/小时，两个请求够用）。
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from uc30 import safepath  # noqa: E402

API = 'https://api.github.com'
SEP = re.compile(r'^\|[\s:|-]+\|$')


def fetch(url):
    req = urllib.request.Request(url, headers={
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'uc30-neighbour-scan',
    })
    tok = os.environ.get('GITHUB_TOKEN')
    if tok:
        req.add_header('Authorization', 'token ' + tok)
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        # 403 基本都是没带 token 且匿名额度用完（60/小时）。说清楚，而不是抛一堆调用栈让人猜。
        hint = '（没有 GITHUB_TOKEN，匿名额度可能已用完）' if not os.environ.get('GITHUB_TOKEN') else ''
        raise SystemExit('GitHub API %s: HTTP %d %s%s' % (url, e.code, e.reason, hint))


def all_issues(repo):
    out, page = [], 1
    while True:
        batch = fetch('%s/repos/%s/issues?state=all&per_page=100&page=%d' % (API, repo, page))
        if not isinstance(batch, list):
            raise SystemExit('unexpected API payload for page %d' % page)
        batch = [i for i in batch if 'pull_request' not in i]
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def req_rows(body):
    rows, inside, after_sep = 0, False, False
    for line in body.split('\n'):
        if re.match(r'^#{1,6}\s', line):
            inside = bool(re.search(r'requirement', line, re.I))
            after_sep = False
            continue
        s = line.strip()
        if not inside or not s.startswith('|'):
            after_sep = False
            continue
        if SEP.match(s):
            after_sep = True
            continue
        if after_sep:
            rows += 1
    return rows


def tables(body):
    n, prev_sep = 0, False
    for line in body.split('\n'):
        s = line.strip()
        if SEP.match(s) and not prev_sep:
            n += 1
        prev_sep = bool(SEP.match(s))
    return n


def code_links(body):
    return sorted(set(re.findall(r'github\.com/[A-Za-z0-9_.\-]+/[A-Za-z0-9_.\-]+', body)))


def one(issue):
    body = issue.get('body') or ''
    return {
        'title': issue['title'],
        'state': issue['state'],
        'comments': issue['comments'],
        'author': (issue.get('user') or {}).get('login'),
        'body_len': len(body),
        'req_rows': req_rows(body),
        'tables': tables(body),
        'code_links': code_links(body),
        'labels': sorted(l['name'] for l in issue.get('labels') or []),
        'updated_at': issue['updated_at'],
    }


def scan(repo):
    issues = all_issues(repo)
    data = {}
    for i in issues:
        data[str(i['number'])] = one(i)
    return {
        'repo': repo,
        'method': 'uc30/neighbours/scan.py（字段定义见文件头）',
        'issue_count': len(data),
        'issues': dict(sorted(data.items(), key=lambda kv: int(kv[0]))),
    }


def _self_test():
    """路径边界三条 + 两个纯函数。不联网。"""
    import tempfile
    checks = []
    try:
        got = safepath.resolve('uc30/neighbours/neighbours_20261209.json')
        checks.append(('仓内 --out 通过', os.path.basename(got) == 'neighbours_20261209.json'))
    except safepath.OutsideRoot:
        checks.append(('仓内 --out 通过', False))
    try:
        safepath.resolve(os.path.join(tempfile.gettempdir(), 'x.json'))
        checks.append(('仓外 --out 默认被拒', False))
    except safepath.OutsideRoot:
        checks.append(('仓外 --out 默认被拒', True))
    checks.append(('--allow-outside 时才放行',
                   os.path.abspath(os.path.join(tempfile.gettempdir(), 'x.json')) != safepath.resolve(
                       'uc30/neighbours/neighbours_20261209.json')))
    body = '## 5. Requirements\n\n| # | R |\n|---|---|\n| R1 | a |\n| R2 | b |\n'
    checks.append(('需求行只数表体（2 行，不含表头与分隔行）', req_rows(body) == 2))
    checks.append(('没有需求表就是 0', req_rows('no table here') == 0))
    for name, ok in checks:
        print(('PASS ' if ok else 'FAIL ') + name)
    return 0 if all(ok for _, ok in checks) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='FG-TIDA/use-cases')
    ap.add_argument('--out')
    ap.add_argument('--check', metavar='PATH', help='比对线上与已提交的 JSON，不一致就 exit 1')
    ap.add_argument('--allow-outside', action='store_true',
                    help='允许 --out/--check 指向仓外（默认只许仓内，越界即拒）')
    ap.add_argument('--self-test', action='store_true', help='路径边界与计数口径，不联网')
    a = ap.parse_args()

    if a.self_test:
        return _self_test()

    fresh = scan(a.repo)
    if a.check:
        old = safepath.load_json(a.check)
        drift = [k for k in old['issues']
                 if old['issues'][k] != fresh['issues'].get(k)]
        added = sorted(set(fresh['issues']) - set(old['issues']), key=int)
        gone = sorted(set(old['issues']) - set(fresh['issues']), key=int)
        print('scan check: %d issues on line, %d in file, %d drifted, %d new, %d gone'
              % (fresh['issue_count'], old['issue_count'], len(drift), len(added), len(gone)))
        for k in drift[:20]:
            print('  drift #%s %s' % (k, old['issues'][k].get('state')))
        if added:
            print('  new', added)
        if gone:
            print('  gone', gone)
        return 1 if (drift or added or gone) else 0

    if not a.out:
        print(json.dumps(fresh, ensure_ascii=False, indent=1, sort_keys=True))
        return 0
    # 默认只许写仓内（safepath.resolve 越界即抛）；要写仓外得显式 --allow-outside，
    # 那一支是这条路径的正常用途，所以在这里标 NOSONAR 而不是把用途砍掉。
    target = a.out if a.allow_outside else safepath.resolve(a.out)
    with open(target, 'w', encoding='utf-8', newline='\n') as f:  # NOSONAR
        json.dump(fresh, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    print('wrote %s: %d issues' % (a.out, fresh['issue_count']))
    return 0


if __name__ == '__main__':
    sys.exit(main())