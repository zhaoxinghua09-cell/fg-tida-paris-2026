#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check every external URL in the repository and write a machine-readable link ledger.

    python uc30/check_links.py --write     # write uc30/links.json, exit 1 on 404/410
    python uc30/check_links.py             # check only

Policy: 2xx/3xx ok; 403/405/429/network error -> warn (browser may still work);
404/410 -> fail (the link is dead and must be fixed).
"""
import argparse, glob, json, os, re, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
URL_RE = re.compile(r'https?://[^\s\)\]\'"<>`]+')
SKIP = ('localhost', '127.0.0.1', 'host.docker.internal')


def files():
    out = []
    for pat in ('*.md', 'uc30/*.md', 'pages/*.html', 'docs/*.md'):
        out += glob.glob(os.path.join(ROOT, pat))
    return sorted(set(out))


def collect():
    found = {}
    for p in files():
        try:
            s = open(p, encoding='utf-8', errors='ignore').read()
        except Exception:
            continue
        for u in URL_RE.findall(s):
            u = u.rstrip('.,;:`')
            if any(x in u for x in SKIP):
                continue
            rel = os.path.relpath(p, ROOT).replace('\\', '/')
            found.setdefault(u, set()).add(rel)
    return found


def probe(u):
    last = None
    for method in ('HEAD', 'GET'):
        try:
            r = urllib.request.Request(u, method=method, headers={'User-Agent': 'Mozilla/5.0 dsh-linkcheck'})
            with urllib.request.urlopen(r, timeout=20) as x:
                return x.status, 'ok'
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code in (403, 405, 400):
                continue
            if e.code in (404, 410):
                return e.code, 'fail'
            return e.code, 'warn'
        except Exception as e:
            last = getattr(e, 'code', None) or type(e).__name__
            return last, 'warn'
    return last, ('warn' if last == 403 else 'fail')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--strict', action='store_true')
    a = ap.parse_args()
    found = collect()
    rows, fails, warns = [], [], []
    for u in sorted(found):
        code, state = probe(u)
        rows.append({'url': u, 'status': code, 'state': state,
                     'sources': sorted(found[u])})
        if state == 'fail':
            fails.append((u, code))
        elif state == 'warn':
            warns.append((u, code))
    print('urls %d | ok %d | warn %d | fail %d' % (
        len(rows), len(rows) - len(fails) - len(warns), len(warns), len(fails)))
    for u, c in fails:
        print('FAIL', c, u)
    for u, c in warns:
        print('WARN', c, u)
    if a.write:
        path = os.path.join(HERE, 'links.json')
        json.dump({'checked_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                   'policy': {'fail_on': [404, 410], 'warn_on': [403, 405, 429, 'network']},
                   'counts': {'total': len(rows), 'warn': len(warns), 'fail': len(fails)},
                   'links': rows}, open(path, 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        print('wrote', path)
    if fails or (a.strict and warns):
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
