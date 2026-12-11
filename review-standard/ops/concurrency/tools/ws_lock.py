"""Advisory locks for shared workspace artefacts, so two sessions stop overwriting
each other inside the same checkout.

`site_lock.py` covers the published site directory. This generalises the same idea
to any resource that more than one session may edit — the checker, the standard,
a report family — and adds a TTL so a crashed session does not block the workspace
forever.

    python tools/ws_lock.py status
    python tools/ws_lock.py check  --key tools/pre-release-check.mjs   # exit 0 free/mine, 3 held
    python tools/ws_lock.py acquire --key tools/pre-release-check.mjs --why "P21 fix"
    python tools/ws_lock.py release --key tools/pre-release-check.mjs

The lock is a file under .state/locks/<key>.json. It is advisory: nothing prevents
an edit, it only makes the second writer visible before they start.
"""
import argparse
import datetime
import hashlib
import json
import os
import socket
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCKDIR = os.path.join(ROOT, '.state', 'locks')
# 30 minutes, not 120: edits in this workspace come in short bursts, and a forgotten
# lock (observed 2026-12-11: held 32 min on files untouched for the whole time) blocks
# the other session far longer than any real edit takes.
DEFAULT_TTL = 30  # minutes


def session_tag():
    sid = os.environ.get('DSH_SESSION_ID')
    return sid.replace('session-', '')[:8] if sid else ''


def holder_default():
    # Keep the holder ASCII-only: Windows hostnames are often non-ASCII and would end up
    # mojibake in the lock file and in console output.
    host = socket.gethostname().encode('ascii', 'ignore').decode('ascii') or 'host'
    tag = session_tag()
    if tag:
        return tag + '@' + host
    return '%s:%d' % (host, os.getpid())


def qualify(holder):
    """Append the session id to a hand-supplied holder.

    Both sessions in this workspace run as agent "lead", so an explicit --holder lead
    made two different sessions indistinguishable in the lock file (observed 2026-12-11).
    Qualifying it keeps the human-readable part and adds the discriminator.
    """
    tag = session_tag()
    if not tag or '#' in (holder or ''):
        return holder
    return '%s#%s' % (holder, tag)


def path_for(key):
    h = hashlib.sha1(key.encode('utf-8')).hexdigest()[:16]
    safe = ''.join(c if c.isalnum() or c in '._-' else '_' for c in key)[:48]
    return os.path.join(LOCKDIR, '%s-%s.json' % (safe, h))


def read(path):
    if not os.path.exists(path):
        return None
    try:
        return json.load(open(path, encoding='utf-8'))
    except Exception:
        return {'holder': 'unreadable', 'since': '?', 'why': '?'}


def age_minutes(rec):
    try:
        t = datetime.datetime.fromisoformat(rec['since'])
        return (datetime.datetime.now() - t).total_seconds() / 60.0
    except Exception:
        return 1e9


def is_stale(rec, ttl):
    return rec is not None and age_minutes(rec) > ttl


def cmd_status(a):
    if not os.path.isdir(LOCKDIR):
        print('no locks'); return 0
    files = sorted(os.listdir(LOCKDIR))
    if not files:
        print('no locks'); return 0
    for f in files:
        rec = read(os.path.join(LOCKDIR, f))
        stale = is_stale(rec, a.ttl)
        print('%-46s %s  holder=%s since=%s%s' % (
            f, 'STALE' if stale else 'HELD ', rec.get('holder'), rec.get('since'),
            ('  why=' + str(rec.get('why'))) if rec.get('why') else ''))
    return 0


def cmd_check(a):
    rec = read(path_for(a.key))
    if rec is None:
        print('free  key=%s' % a.key); return 0
    if rec.get('holder') == a.holder:
        print('mine  key=%s since=%s' % (a.key, rec.get('since'))); return 0
    stale = is_stale(rec, a.ttl)
    print('%s  key=%s holder=%s since=%s why=%s' % (
        'STALE' if stale else 'HELD', a.key, rec.get('holder'), rec.get('since'), rec.get('why')))
    return 0 if stale else 3


def cmd_acquire(a):
    os.makedirs(LOCKDIR, exist_ok=True)
    p = path_for(a.key)
    rec = read(p)
    if rec and rec.get('holder') != a.holder:
        if not is_stale(rec, a.ttl) and not a.steal:
            print('HELD by %s since %s: %s' % (rec.get('holder'), rec.get('since'), rec.get('why')))
            print('another session is editing this; wait, or --steal "<reason>" if it is gone')
            return 2
        if not a.steal and is_stale(rec, a.ttl):
            print('taking over a STALE lock (holder %s, %s min old)' % (rec.get('holder'), int(age_minutes(rec))))
    data = {'key': a.key, 'holder': a.holder, 'since': datetime.datetime.now().isoformat(timespec='seconds'),
            'why': a.why or '', 'ttl_min': a.ttl, 'pid': os.getpid()}
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False)
    print('acquired:', json.dumps(data, ensure_ascii=False))
    return 0


def cmd_release(a):
    p = path_for(a.key)
    rec = read(p)
    if rec is None:
        print('already free'); return 0
    if rec.get('holder') != a.holder:
        print('held by %s, not %s; refusing' % (rec.get('holder'), a.holder)); return 2
    os.remove(p); print('released  key=%s' % a.key); return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['status', 'check', 'acquire', 'release'])
    ap.add_argument('--key', default='', help='resource key, e.g. tools/pre-release-check.mjs')
    ap.add_argument('--why', default='')
    ap.add_argument('--holder', default=None)
    ap.add_argument('--ttl', type=int, default=DEFAULT_TTL, help='minutes before a lock is considered stale')
    ap.add_argument('--steal', action='store_true', help='take a lock held by another session (say why)')
    a = ap.parse_args()
    a.holder = qualify(a.holder) if a.holder else holder_default()
    if a.cmd in ('check', 'acquire', 'release') and not a.key:
        print('--key required'); return 2
    return {'status': cmd_status, 'check': cmd_check,
            'acquire': cmd_acquire, 'release': cmd_release}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
