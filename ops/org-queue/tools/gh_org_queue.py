"""Enumerate open issues/PRs across our GitHub organisations.

The three-account triage only covered repositories owned by the accounts themselves;
organisation repositories (UIBC, SynomosAI, NOSAI-Federation, ...) were never scanned.

    python tools/gh_org_queue.py --orgs UIBC,SynomosAI --out queue.json
"""
import argparse, json, os, sys, time, urllib.error, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

OURS = {'zhaoxinghua09-cell', 'LGD-Eval', 'stevenzhao07'}
BASE = 'https://api.github.com'


def get(path):
    req = urllib.request.Request(BASE + path, headers={
        'Authorization': 'Bearer ' + os.environ['GH_TOKEN'],
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'dsh-org-queue'})
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 502, 503):
                time.sleep(2); continue
            return {'error': e.code}
    return {'error': 'retry'}


def days(iso):
    import datetime
    t = datetime.datetime.strptime(iso, '%Y-%m-%dT%H:%M:%SZ')
    return (datetime.datetime.utcnow() - t).days


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--orgs', required=True)
    ap.add_argument('--out', default='org-queue.json')
    a = ap.parse_args()

    rows = []
    for org in [o.strip() for o in a.orgs.split(',') if o.strip()]:
        for page in range(1, 4):
            q = urllib.parse.quote('org:%s state:open' % org)
            d = get('/search/issues?q=%s&per_page=100&page=%d&sort=updated&order=desc' % (q, page))
            items = d.get('items') or []
            for it in items:
                repo = it['repository_url'].split('/repos/')[1]
                rows.append(dict(
                    org=org, repo=repo, number=it['number'],
                    kind='PR' if 'pull_request' in it else 'ISSUE',
                    title=it['title'], author=it['user']['login'],
                    ours=it['user']['login'] in OURS,
                    age_days=days(it['created_at']),
                    idle_days=days(it['updated_at']),
                    comments=it['comments'],
                ))
            if len(items) < 100:
                break
            time.sleep(1)

    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)

    from collections import Counter
    print('rows=%d' % len(rows))
    for k in ('PR', 'ISSUE'):
        sub = [r for r in rows if r['kind'] == k]
        print('%s: total=%d ours=%d external=%d' % (k, len(sub), sum(r['ours'] for r in sub),
                                                    sum(not r['ours'] for r in sub)))
    print('\nby org:')
    for (org, kind), n in sorted(Counter((r['org'], r['kind']) for r in rows).items()):
        print('  %-18s %-6s %d' % (org, kind, n))
    print('\noldest 10:')
    for r in sorted(rows, key=lambda x: -x['age_days'])[:10]:
        print('  %-52s #%-4s %-5s age=%-4d idle=%-4d %s' %
              (r['repo'], r['number'], r['kind'], r['age_days'], r['idle_days'], r['title'][:40]))
    print('OUT=' + a.out)


if __name__ == '__main__':
    main()
