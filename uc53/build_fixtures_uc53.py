# -*- coding: utf-8 -*-
"""Build the UC53 lifecycle fixtures: one normal record plus seven each broken in one place. All synthetic."""
import copy, datetime, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
os.makedirs(FX, exist_ok=True)

NOTE = ('Synthetic fixture for use case 53. No production data, no patient data, no real device. '
        'Organisation, people and device names are placeholders.')

MEMBERS = [
    {'member_id': 'a1', 'kind': 'agent', 'human_owner': 'h1', 'role': 'verify'},
    {'member_id': 'h1', 'kind': 'human', 'human_owner': 'h1', 'role': 'release'},
    {'member_id': 'a3', 'kind': 'agent', 'human_owner': 'h1', 'role': 'monitor'},
]
GRANT = {'grant_id': 'g-3', 'granted_by': 'h1', 'grantee': 'a1',
         'scope': ['verify', 'release', 'monitor'],
         'issued_at': '2026-11-10T08:00:00Z', 'expires_at': '2026-12-20T00:00:00Z',
         'max_check_age_hours': 24, 'gate_version': 'gate-0.4'}

STAGES = [
    ('candidate', 'intake-record', 'a1', '2026-11-12T09:00:00Z', 1, 'placeholder intake'),
    ('verified', 'verification-report', 'a1', '2026-11-18T14:00:00Z', 2, 'placeholder verification'),
    ('released', 'release-decision', 'h1', '2026-11-20T10:30:00Z', 3, 'placeholder release'),
    ('monitored', 'monitoring-log', 'a3', '2026-11-27T07:00:00Z', 4, 'placeholder monitoring'),
]


def h(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def root_of(m):
    return 'sha256:' + h(canon(m))


def fresh():
    ev, stages = [], []
    for i, (name, kind, by, at, ver, txt) in enumerate(STAGES, 1):
        item = 'e%d' % i
        ev.append({'item_id': item, 'kind': kind, 'artifact_sha256': h(txt), 'produced_at': at, 'produced_by': by})
        chk = (datetime.datetime.fromisoformat(at.replace('Z', '+00:00'))
               - datetime.timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M:%SZ')
        stages.append({'stage': name, 'entered_at': at, 'entered_by': by, 'authority_ref': 'g-3',
                       'authority_checked_at': chk,
                       'state_version': ver, 'evidence': [item]})
    return {'case': 'base', 'note': NOTE,
            'registry': {'team': 'team-placeholder', 'members': copy.deepcopy(MEMBERS), 'registry_root': root_of(MEMBERS)},
            'grant': copy.deepcopy(GRANT),
            'stages': stages,
            'evidence': ev,
            'batch': {'committed_at': '2026-11-27T09:00:00Z',
                      'leaves': [{'item_id': e['item_id'], 'artifact_sha256': e['artifact_sha256']} for e in ev]}}


VAR = []


def variant(name, note, mutate):
    d = fresh()
    d['case'] = name
    d['note'] = NOTE + ' ' + note
    mutate(d)
    VAR.append(d)


variant('fx_good_lifecycle', 'All four stages, evidence, authority and versions hold.', lambda d: None)
variant('fx_skipped_verification', 'released is entered with no verified stage before it.',
        lambda d: (d['stages'].pop(1), [d['batch']['leaves'].pop(1)]))
variant('fx_release_without_evidence', 'The release decision carries a monitoring log, not the release record.',
        lambda d: d['evidence'][2].__setitem__('kind', 'monitoring-log'))
variant('fx_evidence_not_in_batch', 'The verification digest is edited after the batch was committed.',
        lambda d: d['batch']['leaves'][1].__setitem__('artifact_sha256', '0' * 64))
variant('fx_expired_grant_at_release', 'Grant expired before the release transition.',
        lambda d: d['grant'].__setitem__('expires_at', '2026-11-19T00:00:00Z'))
variant('fx_scope_not_covering_monitor', 'Grant scope covers verify and release only; monitoring is out of scope.',
        lambda d: d['grant'].__setitem__('scope', ['verify', 'release']))
variant('fx_state_version_reused', 'The release stage reuses version 2 instead of advancing.',
        lambda d: d['stages'][2].__setitem__('state_version', 2))
variant('fx_withdrawn_then_monitored', 'A withdrawal is entered, then a monitoring stage follows it.',
        lambda d: (d['stages'].insert(3, {'stage': 'withdrawn', 'entered_at': '2026-11-22T11:00:00Z',
                                          'entered_by': 'h1', 'authority_ref': 'g-3',
                                          'authority_checked_at': '2026-11-22T09:00:00Z', 'state_version': 4,
                                          'evidence': ['e3']}),
                   d['stages'][4].__setitem__('state_version', 5)))
variant('fx_stale_authority_check', 'The release relies on an authority check five days old; the policy allows 24 hours.',
        lambda d: d['stages'][2].__setitem__('authority_checked_at', '2026-11-15T10:30:00Z'))

for d in VAR:
    p = os.path.join(FX, d['case'] + '.json')
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print('%-36s %6d B' % (os.path.basename(p), os.path.getsize(p)))

EXPECTED = [
    ('fx_good_lifecycle', 'PASS', None),
    ('fx_skipped_verification', 'FAIL', 'STAGE_SKIPPED'),
    ('fx_release_without_evidence', 'FAIL', 'GATE_EVIDENCE_MISSING'),
    ('fx_evidence_not_in_batch', 'FAIL', 'INCLUSION_MISMATCH'),
    ('fx_expired_grant_at_release', 'NOT EVALUABLE', 'AUTHORITY_NOT_CURRENT'),
    ('fx_scope_not_covering_monitor', 'FAIL', 'SCOPE_NOT_COVERING'),
    ('fx_state_version_reused', 'FAIL', 'STATE_VERSION_NOT_ADVANCED'),
    ('fx_withdrawn_then_monitored', 'FAIL', 'WITHDRAWAL_NOT_TERMINAL'),
    ('fx_stale_authority_check', 'FAIL', 'STALE_AUTHORITY_CHECK'),
]
json.dump({'self_test': 'python check_uc53.py --self-test',
           'expected': [{'case': c, 'verdict': v, 'reason': r} for c, v, r in EXPECTED],
           'note': 'Fixed before the first run.'},
          open(os.path.join(FX, 'EXPECTED.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('%-36s %d rows' % ('EXPECTED.json', len(EXPECTED)))
