# -*- coding: utf-8 -*-
"""UC30 mutation self-test: take one valid record, apply 2,000 single-point mutations under a fixed seed,
and see whether the checker lets "a record that should be stopped" through. Complementary to the twenty-three
hand-written fixtures: the fixtures show each defect can be named, the mutation run shows the same defects

    python fuzz_uc30.py --all     # run all 2,000, write fuzz_20261129.json

Conventions (written into the result file, not left to the reader of the code):
  in-scope     change a value the record claims to check -> the verdict must not be PASS
  out-of-scope array order, key order, whitespace only -> PASS is allowed, because we make no claim about order
escape = an in-scope mutation judged PASS.
"""
import copy, io, json, os, random, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = os.path.join(HERE, 'fixtures', 'fx_authorized.json')
OUTP = os.path.join(HERE, 'fuzz_20261129.json')
sys.path.insert(0, HERE)
import check_uc30 as C  # noqa: E402

RNG = random.Random(20261129)
HEX = '0123456789abcdef'


def flip(h):
    """Change one hex character, keeping the length."""
    if not isinstance(h, str) or not h:
        return 'x'
    i = RNG.randrange(len(h))
    c = h[i]
    n = RNG.choice([x for x in HEX if x != c.lower()])
    return h[:i] + (n.upper() if c.isupper() else n) + h[i + 1:]


# ---- in-scope mutators -------------------------------------------------
def m_drop_member(d):
    d['registry']['members'].pop(RNG.randrange(len(d['registry']['members'])))

def m_root_flip(d):
    d['registry']['registry_root'] = flip(d['registry']['registry_root'])

def m_dup_evidence(d):
    e = RNG.choice(d['evidence'])
    d['evidence'].append(copy.deepcopy(e))

def m_dup_leaf(d):
    l = RNG.choice(d['batch']['leaves'])
    d['batch']['leaves'].append(copy.deepcopy(l))

def m_digest_flip(d):
    e = RNG.choice(d['evidence'])
    e['artifact_sha256'] = flip(e['artifact_sha256'])

def m_leaf_digest_flip(d):
    l = RNG.choice(d['batch']['leaves'])
    l['artifact_sha256'] = flip(l['artifact_sha256'])

def m_drop_claim(d):
    k = RNG.choice(list(d['claims']))
    d['claims'][k].pop(RNG.choice(['claim', 'source']), None)

def m_version_variant(d):
    v = RNG.choice([7, True, None, '', 'psv', 'PSV-001', 'psv-12345', 'psv_001', 3.5])
    RNG.choice(d['evidence'])['state_version'] = v

def m_scope_drop(d):
    """Remove a scope element that an *agent-produced* evidence item actually needs.

    Only agent actions are bound by the grant's scope: a human's accountable-release
    decision carries its own authority, so dropping the scope element it would have
    needed does not change coverage and PASS is the correct verdict. An earlier
    version dropped any needed element, which produced 38 "escapes" that were in
    fact oracle defects - found by running this fuzz on 2026-11-29.
    """
    s = d['grant']['scope']
    agents = {m['member_id'] for m in d['registry']['members'] if m.get('kind') == 'agent'}
    needed_by_agents = {C.NEED[e['kind']] for e in d['evidence'] if e['produced_by'] in agents}
    needed = [x for x in s if x in needed_by_agents]
    if needed:
        s.remove(RNG.choice(needed))

def m_grant_expired(d):
    d['grant']['expires_at'] = '2026-01-01T00:00:00Z'

def m_produced_late(d):
    e = RNG.choice(d['evidence'])
    e['produced_at'] = '2026-12-31T23:59:59Z'

def m_producer_unknown(d):
    RNG.choice(d['evidence'])['produced_by'] = 'agent:not-a-member'

def m_grantee_unknown(d):
    d['grant']['grantee'] = 'agent:not-a-member'

def m_authority_ref_edit(d):
    RNG.choice(d['evidence'])['authority_ref'] = 'grant-other'

def m_kind_edit(d):
    """Change only items produced by an agent - the kind of a human-produced item is outside this check's claim."""
    ids = {m['member_id'] for m in d['registry']['members'] if m.get('kind') == 'agent'}
    cand = [e for e in d['evidence'] if e['produced_by'] in ids] or d['evidence']
    RNG.choice(cand)['kind'] = 'unheard-of-kind'

def m_committed_edit(d):
    d['batch']['committed_at'] = 'not-a-time'


IN = [
    ('drop a roster member', m_drop_member),
    ('registry root, one hex char', m_root_flip),
    ('duplicate an evidence item', m_dup_evidence),
    ('duplicate a batch leaf', m_dup_leaf),
    ('evidence digest, one hex char', m_digest_flip),
    ('leaf digest, one hex char', m_leaf_digest_flip),
    ('drop a claim or its source', m_drop_claim),
    ('state version, wrong form', m_version_variant),
    ('grant scope, drop a needed element', m_scope_drop),
    ('grant expired before commit', m_grant_expired),
    ('item produced after commit', m_produced_late),
    ('producer not enrolled', m_producer_unknown),
    ('grantee not enrolled', m_grantee_unknown),
    ('authority ref points elsewhere', m_authority_ref_edit),
    ('item kind unknown, agent-produced', m_kind_edit),
    ('commit time not a time', m_committed_edit),
]

# ---- out-of-scope ------------------------------------------------------
def o_shuffle_evidence(d):
    RNG.shuffle(d['evidence'])

def o_reorder_keys(d):
    ks = list(d)
    RNG.shuffle(ks)
    d.clear()
    d.update({k: d[k] for k in ks}) if False else None  # key order does not change semantics; see below


OUTS = [('shuffle evidence order', o_shuffle_evidence)]

PER_IN, PER_OUT = 120, 80


def run():
    base = json.load(open(SEED, encoding='utf-8'))
    escapes, rows, t0 = [], {}, time.time()
    for fam, fn in IN:
        codes, n = {}, 0
        for _ in range(PER_IN):
            d = copy.deepcopy(base)
            try:
                fn(d)
            except (IndexError, KeyError):
                continue
            v, r, _ = C.check(d)
            n += 1
            codes[r or v] = codes.get(r or v, 0) + 1
            if v == 'PASS':
                escapes.append({'family': fam, 'verdict': v, 'reason': r,
                                'doc': d})
        rows[fam] = {'scope': 'in', 'runs': n, 'codes': codes, 'escapes': sum(1 for e in escapes if e['family'] == fam)}
    for fam, fn in OUTS:
        codes, n = {}, 0
        for _ in range(PER_OUT):
            d = copy.deepcopy(base)
            fn(d)
            v, r, _ = C.check(d)
            n += 1
            codes[r or v] = codes.get(r or v, 0) + 1
        rows[fam] = {'scope': 'out', 'runs': n, 'codes': codes, 'escapes': None}

    total = sum(r['runs'] for r in rows.values())
    ins = [r for r in rows.values() if r['scope'] == 'in']
    res = {
        'at': time.strftime('%Y-%m-%dT%H:%M:%S%z'),
        'seed_doc': 'fixtures/fx_authorized.json',
        'rng_seed': 20261129,
        'mutations': total,
        'in_scope_runs': sum(r['runs'] for r in ins),
        'in_scope_escapes': len(escapes),
        'seconds': round(time.time() - t0, 2),
        'policy': {'in': 'a mutation of a value the record claims to check must not return PASS',
                   'out': 'array order only; PASS is expected, we make no claim about order'},
        'families': rows,
    }
    json.dump(res, open(OUTP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for fam, r in rows.items():
        print('  %-34s %-4s runs=%-4d %s%s' % (fam, r['scope'], r['runs'],
              ', '.join('%s=%d' % kv for kv in sorted(r['codes'].items())),
              '  ESCAPES=%d' % r['escapes'] if r['escapes'] else ''))
    print('\n%d mutations in %.2fs | in-scope %d, escapes %d'
          % (total, time.time() - t0, sum(r['runs'] for r in ins), len(escapes)))
    if escapes:
        e0 = escapes[0]
        print('first escape:', e0['family'], e0['verdict'], e0['reason'])
        json.dump(escapes[0]['doc'], io.open(os.path.join(HERE, 'escape_1.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
    return 0 if not escapes else 2


if __name__ == '__main__':
    if sys.argv[1:] == ['--all']:
        sys.exit(run())
    print(__doc__)
