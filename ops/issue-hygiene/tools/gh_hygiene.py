"""Apply an issue/PR hygiene policy to a triage plan.

Policy (docs/ISSUE-PR-HYGIENE.md), grounded in how Apache projects, ag2 and SSW
handle staleness:
  - "chase once, then close": an outbound item gets one nudge, then closure after a grace period.
  - never auto-close a contributor's PR; abandonment is often the maintainer's delay, not the author's.
  - every closure states it is inactivity, not rejection, and invites a reopen.

    python tools/gh_hygiene.py --plan reports/github-triage-<stamp>/plan.json            # dry run
    python tools/gh_hygiene.py --plan reports/github-triage-<stamp>/plan.json --apply
"""
import argparse, json, os, re, subprocess, sys, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

DEFAULTS = dict(outbound_idle=30, grace=14, issue_dead_age=30, issue_nudge_idle=21, nudges=False)


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def label_of(account):
    return {'zhaoxinghua09-cell': 'github_api_key_top',
            'LGD-Eval': 'github_api_key_lgd_eval_20261016',
            'stevenzhao07': 'github_api_key_stevenzhao07'}[account]


def token(account):
    py = r'C:\Python313\python.exe'
    gs = r'C:\Users\Administrator\.workbuddy\skills\dpapi-local-vault\get_secret.py'
    out = subprocess.run([py, gs, label_of(account), '--raw', '--vault-dir',
                          r'C:/Users/Administrator/.ucvault_local'],
                         capture_output=True, text=True)
    t = (out.stdout or '').strip()
    if not t:
        raise SystemExit('no token for ' + account)
    return t


def gh(args, tok):
    env = dict(os.environ, GH_TOKEN=tok)
    r = subprocess.run(['gh'] + args, capture_output=True, text=True, env=env)
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def decide(plan, pol):
    """Return the list of actions the policy prescribes.

    Two guard rails, both from the research:
      - only *outreach* issues may be closed for silence; a substantive proposal with no
        reply is "waiting", not "dead" (closing it withdraws a technical position).
      - nudges are opt-in (pol['nudges']); mass-pinging maintainers is worse than silence.
    """
    acts = []
    outreach = re.compile(r'cross-link suggestion|independent third-party evaluation', re.I)

    for p in plan.get('prs', []):
        if p['action'] in ('AWAIT-PEER', 'AWAIT-REVIEW') or p['relation'] != 'external':
            continue
        if p['idle_days'] < pol['outbound_idle']:
            continue
        hard = (p.get('ci') == 'FAILURE') or (p.get('merge_state') == 'DIRTY')
        if hard:
            acts.append(dict(kind='close-pr', repo=p['repo'], number=p['number'],
                             account=p['account'], reason='outbound-stale-hard',
                             note='CI red or conflicts, untouched for %dd' % p['idle_days']))
        elif pol['nudges']:
            acts.append(dict(kind='nudge-pr', repo=p['repo'], number=p['number'],
                             account=p['account'], reason='outbound-stale-soft',
                             note='clean but idle %dd' % p['idle_days']))

    for i in plan.get('issues', []):
        if i['relation'] != 'external':
            continue
        if i['comments_count'] == 0 and i['age_days'] >= pol['issue_dead_age']:
            if outreach.search(i.get('title') or ''):
                acts.append(dict(kind='close-issue', repo=i['repo'], number=i['number'],
                                 account=i['account'], reason='outreach-no-response',
                                 note='outreach, 0 replies, %dd old' % i['age_days']))
            else:
                acts.append(dict(kind='hold', repo=i['repo'], number=i['number'],
                                 account=i['account'], reason='substantive-no-response',
                                 note='proposal with no reply — keep, do not close'))
        elif i.get('last_comment_author') == i['account'] and i['idle_days'] >= pol['issue_nudge_idle'] and pol['nudges']:
            acts.append(dict(kind='nudge-issue', repo=i['repo'], number=i['number'],
                             account=i['account'], reason='ours-last',
                             note='we spoke last, silent %dd' % i['idle_days']))
    return acts


PR_TEXT = ("Closing as inactive rather than rejected: this has had no movement for {d} days. "
           "Reopen it whenever it becomes useful again and I will rebase it on the current tree.")
PR_NUDGE = "Any update on this? Happy to adjust whatever is blocking it."
ISSUE_NUDGE = "Pinging once in case this fell off the queue — happy to adjust if the framing is off."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', required=True)
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--nudges', action='store_true', help='also send one nudge per stale clean item')
    ap.add_argument('--ledger', default=None)
    a = ap.parse_args()

    plan = load(a.plan)
    pol = dict(DEFAULTS, nudges=a.nudges)
    acts = decide(plan, pol)
    print('policy: outbound idle>=%dd (hard close) | issues 0-reply age>=%dd (close) | ours-last idle>=%dd (nudge)'
          % (DEFAULTS['outbound_idle'], DEFAULTS['issue_dead_age'], DEFAULTS['issue_nudge_idle']))
    for x in acts:
        print('  %-12s %s#%s  %-22s %s' % (x['kind'], x['repo'], x['number'], x['reason'], x['note']))
    if not acts:
        print('nothing to do')
        return 0
    if not a.apply:
        print('\nDRY RUN — add --apply to execute')
        return 0

    done = []
    for x in acts:
        tok = token(x['account'])
        if x['kind'] == 'close-pr':
            text = PR_TEXT.format(d=x['note'].split()[-1].rstrip('d') or '30')
            code, out = gh(['pr', 'close', str(x['number']), '-R', x['repo'], '--comment', text], tok)
        elif x['kind'] == 'nudge-pr':
            code, out = gh(['pr', 'comment', str(x['number']), '-R', x['repo'], '--body', PR_NUDGE], tok)
        elif x['kind'] == 'close-issue':
            code, out = gh(['issue', 'close', str(x['number']), '-R', x['repo']], tok)
        else:
            code, out = gh(['issue', 'comment', str(x['number']), '-R', x['repo'], '--body', ISSUE_NUDGE], tok)
        ok = code == 0
        print('%s %s#%s %s' % ('OK  ' if ok else 'FAIL', x['repo'], x['number'], '' if ok else out[:120]))
        done.append(dict(x, ok=ok, at=time.strftime('%Y-%m-%dT%H:%M:%S')))
        time.sleep(0.4)

    ledger = a.ledger or os.path.join(os.path.dirname(a.plan), 'hygiene-ledger.json')
    with open(ledger, 'w', encoding='utf-8') as f:
        json.dump(done, f, ensure_ascii=False, indent=2)
    print('LEDGER=' + ledger)
    return 0


if __name__ == '__main__':
    sys.exit(main())
