#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the five ecosystem-stakeholder fixtures and register them in EXPECTED.json.

    python uc30/build_ecosystem_fixtures.py
"""
import hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def h(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def root_of(members):
    return 'sha256:' + hashlib.sha256(canon(members).encode('utf-8')).hexdigest()


STAGES = {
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

CASES = {
    'fx_eco_logistics': dict(stage='production', klass='IIb', stakeholders=['manufacturer', 'logistics'],
                             map_all=True, predecessor=True, subject='cold-chain distribution and chain-of-custody record'),
    'fx_eco_metrology': dict(stage='vv', klass='IIa', stakeholders=['manufacturer', 'metrology_lab'],
                             map_all=True, predecessor=True, subject='calibration certificate with traceability and uncertainty budget'),
    'fx_eco_hospital': dict(stage='postmarket', klass='IIb', stakeholders=['hospital', 'regulator'],
                            map_all=True, predecessor=True, subject='hospital acceptance test and clinical-use record'),
    'fx_eco_cro': dict(stage='clinical', klass='III', stakeholders=['sponsor', 'cro'],
                       map_all=False, predecessor=True, subject='clinical investigation site agreement and monitoring report'),
    'fx_eco_regulator': dict(stage='registration', klass='III', stakeholders=['manufacturer', 'notified_body'],
                             map_all=True, predecessor=False, subject='notified-body certificate scope and registration record'),
    'fx_eco_patient': dict(stage='clinical', klass='IIb', stakeholders=['patient', 'manufacturer'],
                           map_all=True, predecessor=True, subject='patient consent, withdrawal and delegated authority record'),
    'fx_eco_contract_manufacturer': dict(stage='production', klass='IIb', stakeholders=['manufacturer', 'contract_manufacturer'],
                                         map_all=True, predecessor=True, subject='contract-manufacturer release authority and batch record'),
    'fx_eco_reverse_logistics': dict(stage='fsca', klass='III', stakeholders=['logistics', 'hospital', 'regulator'],
                                     map_all=False, predecessor=True, subject='reverse logistics and field-action execution record'),
    'fx_eco_secondary_distributor': dict(stage='postmarket', klass='IIa', stakeholders=['distributor', 'pharmacy'],
                                         map_all=True, predecessor=True, subject='secondary distributor to pharmacy handover and stock record'),
    'fx_eco_notified_body_audit': dict(stage='registration', klass='III', stakeholders=['manufacturer', 'notified_body'],
                                       map_all=True, predecessor=True, subject='notified-body audit trail beyond certificate scope'),
}


def build(name, c):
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
             'leaves': [{'artifact_sha256': h('uc30-eco-%s-%s' % (name, i)), 'item_id': i} for i in items]}
    claims = {i: {'basis': 'bytes hashed into the batch',
                  'claim': 'the %s artefact exists under grant g-1' % i,
                  'source': 'synthetic note %s' % i} for i in items}
    evidence = [{'artifact_sha256': h('uc30-eco-%s-%s' % (name, i)), 'authority_ref': 'g-1',
                 'item_id': i, 'kind': k, 'produced_at': t, 'produced_by': p, 'state_version': 'psv-07'}
                for i, k, p, t in zip(items, kinds, producers, at)]
    stake = c['stakeholders']
    if c['map_all']:
        sev = {s: items[n] for n, s in enumerate(stake)}
    else:
        sev = {stake[0]: 'd1'}  # deliberate: the CRO has no evidence item
    reqs = STAGES[c['stage']]
    provided = {r: items[n] for n, r in enumerate(reqs)}
    lc = {'stage': c['stage'], 'requirements': reqs, 'provided': provided,
          'stakeholders': stake, 'stakeholder_evidence': sev}
    if c['predecessor']:
        lc['predecessor'] = 'uc30://record/predecessor-' + c['stage']
        lc['predecessor_digest'] = 'sha256:' + h('uc30-predecessor-' + c['stage'])
    return {
        'case': name, 'device_context': 'synthetic-ecosystem-device', 'subject': c['subject'],
        'batch': batch, 'claims': claims, 'evidence': evidence,
        'grant': {'expires_at': '2026-12-20T00:00:00Z', 'gate_version': 'gate-0.3',
                  'grant_id': 'g-1', 'granted_by': 'h1', 'grantee': 'a1',
                  'issued_at': '2026-11-20T08:00:00Z',
                  'scope': ['prepare-deliverable', 'record-verification', 'accountable-release']},
        'registry': {'members': members, 'registry_root': root_of(members), 'team': 'team-synthetic'},
        'note': 'Synthetic ecosystem fixture for use case 30. No production data, no customer data, no real device.',
        'device_class': c['klass'], 'lifecycle': lc,
    }


def main():
    exp_path = os.path.join(FX, 'EXPECTED.json')
    exp = json.load(open(exp_path, encoding='utf-8'))
    have = {r['case'] for r in exp['expected']}
    for name, c in CASES.items():
        doc = build(name, c)
        json.dump(doc, open(os.path.join(FX, name + '.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1, sort_keys=True)
        if name not in have:
            if name == 'fx_eco_cro':
                row = {'case': name, 'verdict': 'FAIL', 'reason': 'STAKEHOLDER_EVIDENCE_MISSING'}
            elif name == 'fx_eco_regulator':
                row = {'case': name, 'verdict': 'NOT EVALUABLE', 'reason': 'STAGE_TRACE_MISSING'}
            elif name == 'fx_eco_reverse_logistics':
                row = {'case': name, 'verdict': 'FAIL', 'reason': 'STAKEHOLDER_EVIDENCE_MISSING'}
            else:
                row = {'case': name, 'verdict': 'PASS', 'reason': None}
            exp['expected'].append(row)
            have.add(name)
    json.dump(exp, open(exp_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ecosystem fixtures written:', len(CASES), '| EXPECTED rows:', len(exp['expected']))


if __name__ == '__main__':
    main()
