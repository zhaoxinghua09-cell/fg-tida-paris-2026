#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the twelve full-lifecycle fixtures (one per stage) and register them in EXPECTED.json.

Run from the repository root or from uc30/:
    python uc30/build_lifecycle_fixtures.py
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')

STAGES = {
    'concept':      (['need_statement', 'intended_use', 'classification'], 'I'),
    'design':       (['design_input', 'design_output', 'design_review'], 'IIa'),
    'risk':         (['risk_plan', 'risk_analysis', 'risk_control'], 'IIb'),
    'vv':           (['unit_verification', 'integration_test', 'usability_validation'], 'IIb'),
    'clinical':     (['clinical_evaluation', 'pmcf_plan', 'pmcf_report'], 'III'),
    'supplier':     (['supplier_audit', 'incoming_qc', 'supplier_approval'], 'IIa'),
    'production':   (['process_validation', 'batch_record', 'release_decision'], 'IIb'),
    'registration': (['technical_documentation', 'udi_assignment', 'submission_record'], 'III'),
    'postmarket':   (['pms_report', 'vigilance_record', 'trend_report'], 'IIb'),
    'capa':         (['root_cause', 'corrective_action', 'effectiveness_check'], 'IIa'),
    'fsca':         (['fsca_plan', 'customer_notification', 'recall_decision'], 'III'),
    'retirement':   (['retention_plan', 'disposal_record', 'final_review'], 'IIa'),
}

ANCHOR = {
    'concept': 'ISO 13485:2016 7.2; MDR Annex II 1.1',
    'design': 'ISO 13485 7.3; 21 CFR 820.30',
    'risk': 'ISO 14971:2019 4-7; 21 CFR 820.30(g)',
    'vv': 'IEC 62304:2006+A1 5-7; IEC 62366-1:2015 5',
    'clinical': 'MDR Annex XIV; MDCG 2020-1',
    'supplier': 'ISO 13485 7.4; 21 CFR 820.50',
    'production': 'ISO 13485 7.5; 21 CFR 820.70/820.75',
    'registration': 'MDR Annex II/III; 21 CFR 807; UDI (MDR Art. 27)',
    'postmarket': 'MDR Art. 83-86; 21 CFR 803/806',
    'capa': '21 CFR 820.100; ISO 13485 8.5.2/8.5.3',
    'fsca': 'MDR Art. 87-88; 21 CFR 806',
    'retirement': 'ISO 13485 4.2.5; MDR Annex II 6',
}


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def h(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def root_of(members):
    return 'sha256:' + hashlib.sha256(canon(members).encode('utf-8')).hexdigest()


def build(stage, reqs, klass):
    case = 'fx_lc_%s' % stage
    members = [
        {'human_owner': 'h1', 'kind': 'agent', 'member_id': 'a1', 'role': 'prepare-deliverable'},
        {'human_owner': 'h1', 'kind': 'agent', 'member_id': 'a2', 'role': 'verify-claims'},
        {'human_owner': 'h1', 'kind': 'human', 'member_id': 'h1', 'role': 'accountable-release'},
    ]
    items = ['d1', 'd2', 'd3']
    kinds = ['draft-deliverable', 'verification-note', 'release-block-decision']
    producers = ['a1', 'a2', 'h1']
    at = ['2026-12-08T09:10:00Z', '2026-12-09T13:40:00Z', '2026-12-10T08:30:00Z']
    batch = {'batch_id': 'b-' + case, 'committed_at': '2026-12-10T09:00:00Z',
             'leaves': [{'artifact_sha256': h('uc30-lc-%s-%s' % (case, i)), 'item_id': i} for i in items]}
    claims = {i: {'basis': 'bytes hashed into the batch',
                  'claim': 'the %s artefact for stage %s exists under grant g-1' % (i, stage),
                  'source': 'synthetic note %s' % i} for i in items}
    evidence = [{'artifact_sha256': h('uc30-lc-%s-%s' % (case, i)), 'authority_ref': 'g-1',
                 'item_id': i, 'kind': k, 'produced_at': t, 'produced_by': p, 'state_version': 'psv-07'}
                for i, k, p, t in zip(items, kinds, producers, at)]
    provided = {r: items[n] for n, r in enumerate(reqs)}
    if stage == 'fsca':
        provided.pop('customer_notification', None)  # deliberate FAIL
    lifecycle = {'stage': stage, 'requirements': reqs, 'provided': provided,
                 'standard_refs': [ANCHOR[stage]]}
    if stage != 'concept' and stage != 'retirement':
        lifecycle['predecessor'] = 'uc30://record/%s' % case
        lifecycle['predecessor_digest'] = 'sha256:' + h('uc30-predecessor-%s' % stage)
    doc = {
        'case': case,
        'device_context': 'synthetic-%s-device' % stage,
        'subject': 'full-lifecycle fixture: %s stage' % stage,
        'batch': batch,
        'claims': claims,
        'evidence': evidence,
        'grant': {'expires_at': '2026-12-20T00:00:00Z', 'gate_version': 'gate-0.3',
                  'grant_id': 'g-1', 'granted_by': 'h1', 'grantee': 'a1',
                  'issued_at': '2026-11-20T08:00:00Z',
                  'scope': ['prepare-deliverable', 'record-verification', 'accountable-release']},
        'registry': {'members': members, 'registry_root': root_of(members), 'team': 'team-synthetic'},
        'note': 'Synthetic full-lifecycle fixture for use case 30. No production data, no customer data, no real device.',
        'device_class': klass,
        'lifecycle': lifecycle,
    }
    return doc


def main():
    os.makedirs(FX, exist_ok=True)
    exp_path = os.path.join(FX, 'EXPECTED.json')
    exp = json.load(open(exp_path, encoding='utf-8'))
    have = {r['case'] for r in exp['expected']}
    for stage, (reqs, klass) in STAGES.items():
        doc = build(stage, reqs, klass)
        p = os.path.join(FX, doc['case'] + '.json')
        json.dump(doc, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        if doc['case'] not in have:
            if stage == 'fsca':
                row = {'case': doc['case'], 'verdict': 'FAIL', 'reason': 'STAGE_EVIDENCE_MISSING'}
            elif stage == 'retirement':
                row = {'case': doc['case'], 'verdict': 'NOT EVALUABLE', 'reason': 'STAGE_TRACE_MISSING'}
            else:
                row = {'case': doc['case'], 'verdict': 'PASS', 'reason': None}
            exp['expected'].append(row)
            have.add(doc['case'])
    json.dump(exp, open(exp_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('fixtures written:', len(STAGES), '| EXPECTED rows:', len(exp['expected']))


if __name__ == '__main__':
    main()
