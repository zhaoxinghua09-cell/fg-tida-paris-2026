#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a full-lifecycle record chain (12 stages) and link each record to its predecessor by digest.

    python uc30/build_chain.py            # writes uc30/chains/full/*.json + chain.json
"""
import hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'chains', 'full')
PASSPORT = {'subject_id': 'dev-ip400', 'udi': '(01)09501101530003', 'manufacturer': 'synthetic-manufacturer', 'model': 'IP-400'}
STAGES = ['concept', 'design', 'risk', 'vv', 'clinical', 'supplier', 'production',
          'registration', 'postmarket', 'capa', 'fsca', 'retirement']
REQS = {
    'concept': ['need_statement', 'intended_use', 'classification'],
    'design': ['design_input', 'design_output', 'design_review'],
    'risk': ['risk_plan', 'risk_analysis', 'risk_control'],
    'vv': ['unit_verification', 'integration_test', 'usability_validation'],
    'clinical': ['clinical_evaluation', 'pmcf_plan', 'pmcf_report'],
    'supplier': ['supplier_audit', 'incoming_qc', 'supplier_approval'],
    'production': ['process_validation', 'batch_record', 'release_decision'],
    'registration': ['technical_documentation', 'udi_assignment', 'submission_record'],
    'postmarket': ['pms_report', 'vigilance_record', 'trend_report'],
    'capa': ['root_cause', 'corrective_action', 'effectiveness_check'],
    'fsca': ['fsca_plan', 'customer_notification', 'recall_decision'],
    'retirement': ['retention_plan', 'disposal_record', 'final_review'],
}
STAKE = {
    'concept': ['manufacturer'], 'design': ['manufacturer'], 'risk': ['manufacturer'],
    'vv': ['manufacturer', 'metrology_lab'], 'clinical': ['sponsor', 'cro', 'patient'],
    'supplier': ['supplier'], 'production': ['manufacturer', 'contract_manufacturer'],
    'registration': ['manufacturer', 'notified_body'], 'postmarket': ['hospital', 'distributor'],
    'capa': ['manufacturer'], 'fsca': ['logistics', 'hospital', 'regulator'],
    'retirement': ['manufacturer'],
}


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def h(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def root_of(members):
    return 'sha256:' + h(canon(members))


def build(stage, prev, prev_digest):
    name = 'chain_%s' % stage
    members = [
        {'human_owner': 'h1', 'kind': 'agent', 'member_id': 'a1', 'role': 'prepare-deliverable'},
        {'human_owner': 'h1', 'kind': 'agent', 'member_id': 'a2', 'role': 'verify-claims'},
        {'human_owner': 'h1', 'kind': 'human', 'member_id': 'h1', 'role': 'accountable-release'},
    ]
    items = ['d1', 'd2', 'd3']
    kinds = ['draft-deliverable', 'verification-note', 'release-block-decision']
    producers = ['a1', 'a2', 'h1']
    at = ['2026-12-08T09:10:00Z', '2026-12-09T13:40:00Z', '2026-12-10T08:30:00Z']
    batch = {'batch_id': 'b-' + name, 'committed_at': '2026-12-10T09:00:00Z',
             'leaves': [{'artifact_sha256': h('chain-%s-%s' % (stage, i)), 'item_id': i} for i in items]}
    claims = {i: {'basis': 'bytes hashed into the batch', 'claim': 'the %s artefact exists' % i,
                  'source': 'synthetic note %s' % i} for i in items}
    evidence = [{'artifact_sha256': h('chain-%s-%s' % (stage, i)), 'authority_ref': 'g-1',
                 'item_id': i, 'kind': k, 'produced_at': t, 'produced_by': p, 'state_version': 'psv-07'}
                for i, k, p, t in zip(items, kinds, producers, at)]
    reqs = REQS[stage]
    provided = {r: items[n] for n, r in enumerate(reqs)}
    stake = STAKE[stage]
    sev = {s: items[n % len(items)] for n, s in enumerate(stake)}
    passport_root = 'sha256:' + h(canon(PASSPORT))
    lc = {'stage': stage, 'requirements': reqs, 'provided': provided,
          'stakeholders': stake, 'stakeholder_evidence': sev,
          'subject_id': PASSPORT['subject_id'], 'passport_root': passport_root}
    if prev:
        lc['predecessor'] = 'chains/full/%s.json' % prev
        lc['predecessor_digest'] = prev_digest
    return {
        'case': name, 'device_context': 'synthetic-full-chain', 'subject': 'full-chain %s record' % stage,
        'batch': batch, 'claims': claims, 'evidence': evidence,
        'grant': {'expires_at': '2026-12-20T00:00:00Z', 'gate_version': 'gate-0.3', 'grant_id': 'g-1',
                  'granted_by': 'h1', 'grantee': 'a1', 'issued_at': '2026-11-20T08:00:00Z',
                  'scope': ['prepare-deliverable', 'record-verification', 'accountable-release']},
        'registry': {'members': members, 'registry_root': root_of(members), 'team': 'team-synthetic'},
        'note': 'Synthetic full-chain record. No production data.',
        'device_class': 'IIb', 'lifecycle': lc,
    }


def main():
    os.makedirs(OUT, exist_ok=True)
    prev, prev_digest = None, None
    digests = []
    for stage in STAGES:
        doc = build(stage, prev, prev_digest)
        p = os.path.join(OUT, stage + '.json')
        json.dump(doc, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        digests.append('sha256:' + h(canon(doc)))
        prev = stage
        prev_digest = digests[-1]
    chain_root = 'sha256:' + h('|'.join(digests))
    manifest = {'chain': 'full-lifecycle', 'stages': STAGES, 'records': digests, 'chain_root': chain_root,
                'subject_id': PASSPORT['subject_id'], 'passport_root': 'sha256:' + h(canon(PASSPORT))}
    json.dump(manifest, open(os.path.join(OUT, 'chain.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump({'identity': PASSPORT, 'passport_root': 'sha256:' + h(canon(PASSPORT))},
              open(os.path.join(OUT, 'passport.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('chain written: %d stages, root %s' % (len(STAGES), chain_root[:20]))


if __name__ == '__main__':
    main()
