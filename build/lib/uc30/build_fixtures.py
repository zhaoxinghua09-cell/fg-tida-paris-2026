# -*- coding: utf-8 -*-
"""UC30 fixture factory: one normal record plus nine records each broken in exactly one place. All synthetic, no production data.

    python build_fixtures.py
"""
import copy, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
os.makedirs(FX, exist_ok=True)

NOTE = ('Synthetic fixture for use case 30. No production data, no customer data, no real device. '
        'Organisation, people and device names are placeholders; digests are computed over placeholder text.')

MEMBERS = [
    {'member_id': 'a1', 'kind': 'agent', 'human_owner': 'h1', 'role': 'prepare-deliverable'},
    {'member_id': 'a2', 'kind': 'agent', 'human_owner': 'h1', 'role': 'verify-claims'},
    {'member_id': 'h1', 'kind': 'human', 'human_owner': 'h1', 'role': 'accountable-release'},
]

GRANT = {'grant_id': 'g-1', 'granted_by': 'h1', 'grantee': 'a1',
         'scope': ['prepare-deliverable', 'record-verification', 'accountable-release'],
         'issued_at': '2026-11-20T08:00:00Z', 'expires_at': '2026-12-05T00:00:00Z', 'gate_version': 'gate-0.3'}

ITEMS = [
    ('d1', 'draft-deliverable', 'a1', '2026-11-24T09:10:00Z', 'psv-07', 'placeholder body: draft v1'),
    ('d2', 'verification-note', 'a2', '2026-11-25T13:40:00Z', 'psv-07', 'placeholder body: claim check'),
    ('d3', 'release-block-decision', 'h1', '2026-11-26T08:30:00Z', 'psv-07', 'placeholder body: release decision'),
]

CLAIMS = {
    'd1': {'claim': 'the draft deliverable exists as produced by a1 under grant g-1',
           'source': 'placeholder draft v1', 'basis': 'bytes hashed into the batch'},
    'd2': {'claim': 'every assertion in the draft was checked by an agent that is not its producer',
           'source': 'placeholder claim-check note', 'basis': 'bytes hashed into the batch'},
    'd3': {'claim': 'release was decided by the accountable human, not by either agent',
           'source': 'placeholder release decision', 'basis': 'bytes hashed into the batch'},
}

COMMIT = '2026-11-26T09:00:00Z'


def h(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def root_of(members):
    return 'sha256:' + h(canon(members))


def fresh():
    ev = [{'item_id': i, 'kind': k, 'artifact_sha256': h(t), 'produced_at': t, 'produced_by': by,
           'authority_ref': 'g-1', 'state_version': sv} for i, k, by, t, sv, txt in ITEMS]
    return {
        'case': 'base', 'note': NOTE,
        'registry': {'team': 'team-placeholder', 'members': copy.deepcopy(MEMBERS), 'registry_root': root_of(MEMBERS)},
        'grant': copy.deepcopy(GRANT),
        'evidence': ev,
        'claims': copy.deepcopy(CLAIMS),
        'batch': {'batch_id': 'b-1', 'committed_at': COMMIT,
                  'leaves': [{'item_id': e['item_id'], 'artifact_sha256': e['artifact_sha256']} for e in ev]},
    }


VARIANTS = []


def variant(name, note, mutate):
    d = fresh()
    d['case'] = name
    d['note'] = NOTE + ' ' + note
    mutate(d)
    VARIANTS.append(d)


variant('fx_authorized', 'All conditions hold.', lambda d: None)
variant('fx_tampered_evidence', 'Batch leaf for d2 still carries the pre-edit digest.',
        lambda d: d['batch']['leaves'][1].__setitem__('artifact_sha256', '0' * 64))
variant('fx_unauthorized_same_shape', 'Grant expired before the batch was committed.',
        lambda d: d['grant'].__setitem__('expires_at', '2026-11-01T00:00:00Z'))
variant('fx_unclaimed_item', 'd3 carries no written claim.',
        lambda d: d['claims'].pop('d3'))
variant('fx_unversioned_item', 'd2 carries no process-state version.',
        lambda d: d['evidence'][1].pop('state_version'))
variant('fx_scope_not_covering', 'Grant scope covers preparation only; d2 is verification.',
        lambda d: d['grant'].__setitem__('scope', ['prepare-deliverable']))
variant('fx_order_violation', 'd3 was produced after the batch commit.',
        lambda d: d['evidence'][2].__setitem__('produced_at', '2026-11-27T10:00:00Z'))
variant('fx_duplicate_item', 'd1 appears twice with different digests.',
        lambda d: (d['evidence'].append(dict(d['evidence'][0], artifact_sha256='1' * 64)),
                   d['batch']['leaves'].append({'item_id': 'd1', 'artifact_sha256': '1' * 64})))
variant('fx_registry_drift', 'Published root was computed over a roster that no longer matches.',
        lambda d: d['registry'].__setitem__('registry_root', root_of(MEMBERS[:-1])))
variant('fx_unenrolled_producer', 'd2 was produced by a3, who is not in the roster.',
        lambda d: d['evidence'][1].__setitem__('produced_by', 'a3'))

for d in VARIANTS:
    p = os.path.join(FX, d['case'] + '.json')
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print('%-34s %6d B' % (os.path.basename(p), os.path.getsize(p)))

EXPECTED = [
    ('fx_authorized', 'PASS', None),
    ('fx_tampered_evidence', 'FAIL', 'INCLUSION_MISMATCH'),
    ('fx_unauthorized_same_shape', 'NOT EVALUABLE', 'AUTHORITY_NOT_CURRENT'),
    ('fx_unclaimed_item', 'FAIL', 'CLAIM_UNMAPPED'),
    ('fx_unversioned_item', 'FAIL', 'STATE_VERSION_MISSING'),
    ('fx_scope_not_covering', 'FAIL', 'SCOPE_NOT_COVERING'),
    ('fx_order_violation', 'FAIL', 'ORDER'),
    ('fx_duplicate_item', 'FAIL', 'DUPLICATE_ITEM'),
    ('fx_registry_drift', 'FAIL', 'REGISTRY_ROOT_MISMATCH'),
    ('fx_unenrolled_producer', 'NOT EVALUABLE', 'PRODUCER_NOT_ENROLLED'),
]

json.dump({'self_test': 'python check_uc30.py --self-test',
           'expected': [{'case': c, 'verdict': v, 'reason': r} for c, v, r in EXPECTED],
           'note': 'Fixed before running. If any line differs, the instrument is wrong, not the fixture.'},
          open(os.path.join(FX, 'EXPECTED.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('%-34s %d rows' % ('EXPECTED.json', len(EXPECTED)))
