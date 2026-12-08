# -*- coding: utf-8 -*-
"""UC53 checker: evidence-gated release and lifecycle control. Decides section by section, aggregates to PASS / FAIL / NOT EVALUABLE.

    python check_uc53.py --self-test
    python check_uc53.py --metric
    python check_uc53.py --fields
"""
import hashlib, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')

STAGE_ORDER = ['candidate', 'verified', 'released', 'monitored']
NEED = {'candidate': 'intake-record', 'verified': 'verification-report',
        'released': 'release-decision', 'monitored': 'monitoring-log'}
SCOPE = {'candidate': 'verify', 'verified': 'verify', 'released': 'release', 'monitored': 'monitor',
         'withdrawn': 'release'}

SEQ = ['registry_root', 'stage_order', 'withdrawal_terminal', 'gate_evidence', 'inclusion',
       'state_version', 'producer_enrolled', 'grantee_enrolled', 'scope_covers', 'check_age', 'grant_current']


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def dt(s):
    """ISO-8601 with Z, +08:00 or naive — return an aware UTC datetime, or None."""
    try:
        d = datetime.datetime.fromisoformat(str(s))
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=datetime.timezone.utc)
    return d.astimezone(datetime.timezone.utc)


def root_of(m):
    return 'sha256:' + hashlib.sha256(canon(m).encode('utf-8')).hexdigest()


def fields(doc):
    out = {}
    reg = doc.get('registry') or {}
    members = reg.get('members') or []
    ids = {m['member_id'] for m in members}
    st = doc.get('stages') or []
    ev = {e['item_id']: e for e in (doc.get('evidence') or [])}
    leaves = {l['item_id']: l['artifact_sha256'] for l in (doc.get('batch') or {}).get('leaves') or []}
    g = doc.get('grant') or {}

    out['registry_root'] = ('ok', None, '') if root_of(members) == reg.get('registry_root') \
        else ('fail', 'REGISTRY_ROOT_MISMATCH', 'roster does not hash to the published root')

    names = [s['stage'] for s in st]
    seq = [n for n in names if n in STAGE_ORDER]
    gap = [i for i, n in enumerate(seq) if n != STAGE_ORDER[i]]
    times = [dt(s['entered_at']) for s in st]
    order_bad = bool(gap) or any(a is None or b is None or a >= b for a, b in zip(times, times[1:]))
    out['stage_order'] = ('fail', 'STAGE_SKIPPED', 'stages are %s; expected %s in order' % (names, STAGE_ORDER)) \
        if order_bad else ('ok', None, '')

    wd = [i for i, n in enumerate(names) if n == 'withdrawn']
    later = bool(wd) and wd[0] != len(names) - 1
    out['withdrawal_terminal'] = ('fail', 'WITHDRAWAL_NOT_TERMINAL', 'a stage follows the withdrawal') \
        if later else ('ok', None, '')

    bad = [s['stage'] for s in st if s['stage'] != 'withdrawn'
           and not any(ev.get(i, {}).get('kind') == NEED.get(s['stage']) for i in s.get('evidence') or [])]
    out['gate_evidence'] = ('fail', 'GATE_EVIDENCE_MISSING', '%s has no %s among its evidence' % (bad[0], NEED[bad[0]])) \
        if bad else ('ok', None, '')

    bad = [i for s in st for i in s.get('evidence') or [] if leaves.get(i) != ev.get(i, {}).get('artifact_sha256')]
    out['inclusion'] = ('fail', 'INCLUSION_MISMATCH', 'evidence %s is not the artefact in the committed batch' % bad[0]) \
        if bad else ('ok', None, '')

    vers = [s.get('state_version') for s in st]
    typed = all(type(v) is int for v in vers)
    adv = typed and all(vers[i + 1] > vers[i] for i in range(len(vers) - 1))
    out['state_version'] = ('fail', 'STATE_VERSION_NOT_ADVANCED',
                            'versions are %s; integers that strictly advance are required' % vers) \
        if not adv else ('ok', None, '')

    out['grantee_enrolled'] = ('ok', None, '') if g.get('grantee') in ids \
        else ('ne', 'AUTHORITY_NOT_CURRENT', 'grantee is not an enrolled member')
    bad = [s['stage'] for s in st if s['entered_by'] not in ids]
    bad_prod = sorted({i for s in st for i in s.get('evidence') or []
                       if i not in ev or ev[i].get('produced_by') not in ids})
    if bad or bad_prod:
        out['producer_enrolled'] = ('ne', 'PRODUCER_NOT_ENROLLED',
                                    'unenrolled actor entered %s; unenrolled or missing producer for %s'
                                    % (bad[0] if bad else '-', bad_prod[0] if bad_prod else '-'))
    else:
        out['producer_enrolled'] = ('ok', None, '')

    scope = g.get('scope') or []
    bad = [s['stage'] for s in st if SCOPE.get(s['stage']) not in scope]
    out['scope_covers'] = ('fail', 'SCOPE_NOT_COVERING', '%s needs %s, scope is %s' % (bad[0], SCOPE[bad[0]], scope)) \
        if bad else ('ok', None, '')

    win = g.get('max_check_age_hours')
    stale = []
    for s in st:
        c = s.get('authority_checked_at')
        if not c:
            stale.append((s['stage'], 'no check time'))
            continue
        try:
            age = (datetime.datetime.fromisoformat(s['entered_at'].replace('Z', '+00:00'))
                   - datetime.datetime.fromisoformat(c.replace('Z', '+00:00'))).total_seconds() / 3600.0
        except ValueError:
            stale.append((s['stage'], 'unreadable timestamps'))
            continue
        if not isinstance(win, (int, float)) or age > win or age < 0:
            stale.append((s['stage'], '%.1f h old, policy %s h' % (age, win)))
    out['check_age'] = ('fail', 'STALE_AUTHORITY_CHECK', '%s relied on a check %s' % (stale[0][0], stale[0][1])) \
        if stale else ('ok', None, '')

    exp = dt(g.get('expires_at')) if g.get('expires_at') else None
    bad = [s['stage'] for s in st if not (exp and dt(s['entered_at']) and dt(s['entered_at']) < exp)]
    out['grant_current'] = ('ne', 'AUTHORITY_NOT_CURRENT',
                            'grant expires %s, stage %s entered %s' % (g.get('expires_at'), bad[0],
                                                                       [s for s in st if s['stage'] == bad[0]][0]['entered_at'])) \
        if bad else ('ok', None, '')
    return out


def check(doc):
    f = fields(doc)
    for k in SEQ:
        if f[k][0] == 'fail':
            return 'FAIL', f[k][1], f[k][2]
    for k in SEQ:
        if f[k][0] == 'ne':
            return 'NOT EVALUABLE', f[k][1], f[k][2]
    return 'PASS', None, 'all %d fields hold across %d stages' % (len(SEQ), len(doc['stages']))


def one(p, quiet=False):
    # 2026-12-09：case 名来自 EXPECTED.json 内容（S2083）。夹具在仓内，越界即 exit 2。
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'uc30'))
    import safepath
    doc = safepath.load_json(p)
    v, r, d = check(doc)
    if not quiet:
        print('%-14s %-34s %-26s %s' % (v, os.path.basename(p), r or '-', d))
    return v, r


def self_test():
    exp = json.load(open(os.path.join(FX, 'EXPECTED.json'), encoding='utf-8'))['expected']
    ok = 0
    for row in exp:
        v, r = one(os.path.join(FX, row['case'] + '.json'))
        same = v == row['verdict'] and r == row['reason']
        ok += 1 if same else 0
        if not same:
            print('   expected %s/%s — instrument disagrees' % (row['verdict'], row['reason']))
    print('\nself-test %d/%d as expected' % (ok, len(exp)))
    return 0 if ok == len(exp) else 1


def metric():
    exp = json.load(open(os.path.join(FX, 'EXPECTED.json'), encoding='utf-8'))['expected']
    decided, hist = 0, {}
    for row in exp:
        v, r = one(os.path.join(FX, row['case'] + '.json'), quiet=True)
        if v in ('PASS', 'FAIL'):
            decided += 1
        hist[r or v] = hist.get(r or v, 0) + 1
    print('artefacts %d | decided %d | cannot determine %d' % (len(exp), decided, len(exp) - decided))
    print('reason-code histogram:', ', '.join('%s=%d' % kv for kv in sorted(hist.items())))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--self-test']:
        sys.exit(self_test())
    if a == ['--metric']:
        sys.exit(metric())
    if a == ['--fields']:
        exp = [r['case'] for r in json.load(open(os.path.join(FX, 'EXPECTED.json'), encoding='utf-8'))['expected']]
        print('case\t' + '\t'.join(SEQ) + '\tverdict\treason')
        for c in exp:
            doc = json.load(open(os.path.join(FX, c + '.json'), encoding='utf-8'))
            f = fields(doc)
            v, r, _ = check(doc)
            print(c + '\t' + '\t'.join({'ok': 'ok', 'fail': 'FAIL', 'ne': 'NE'}[f[k][0]] for k in SEQ)
                  + '\t' + v + '\t' + (r or '-'))
        sys.exit(0)
    if len(a) == 1:
        sys.exit(0 if one(a[0])[0] != 'FAIL' else 1)
    print(__doc__)
