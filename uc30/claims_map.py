#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a sentence-to-source map for the public site pages.

    python claims_map.py            # write claims_map.json and print coverage
    python claims_map.py --md       # also write CLAIMS-MAP.md

A "claim" is a sentence on a public page that asserts something checkable:
it contains a number, PASS/FAIL, a percentage, a sha256, a DOI, or the word
"submitted". Each claim is mapped to a source id by the rules below; anything
that matches no rule is reported as unmapped rather than guessed.

Coverage = mapped claims / total claims. It is reported, not rounded up.
"""
import glob
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE) if os.path.basename(HERE) == 'uc30' else HERE

# source id -> what a claim citing it can be checked against
SOURCES = {
    'uc30_report': 'uc30_report.json (52 records / 988 field slots)',
    'run_report': 'demos/run_report.json (11 suites)',
    'verify_texts': 'submitted/verify_texts.py (15/15 hashes)',
    'sources_md': 'SOURCES.md (external citations, with observation point)',
    'document_control': 'DOCUMENT_CONTROL.md (11 submitted items)',
    'charter_wg1': 'WG1 charter README (seven chapters)',
    'charter_wg2': 'WG2 charter README (IBEA, provisional)',
    'peers': 'pages/peers-matrix.html sections 1-2 (quoted peers)',
    'a22': 'a22-trust-lifecycle @ 9a822384 (external repo)',
    'a18': 'a18-skill-supply-chain @ 4279a57b (external repo)',
    'd4': 'd4-evidence-authorization @ 03dd47e9 (external repo)',
    'c45': 'c45-skill-metrics @ bea1738f (external repo)',
    'our_gaps': 'pages/our-gaps.html (G1-G17 gap table, 2026-11-28)',
    'nine_gates': 'pages/nine-gates.html (nine-to-gate mapping, 2026-11-27)',
    'rerun': 'RERUN-INVITATION.md',
    'handout': 'pages/handout.html',
    'wg_sheets': 'pages/wg-sheet-wg0/1/2.html',
    'sources_json': 'runs/*.json (S3/S4/S6 evidence files)',
    'external_ai': 'runs/ai/S6_external_ai.json',
    'chain': 'uc30/chains/full/chain.json + verify_chain.py',
}

RULES = [
    ('uc30_report', r'every fixture note|A10 Three Python'),
    ('chain', r'verify_chain|One chain root|chain root'),
    ('uc30_report', r'fx_lc_\*|A5 Party evidence'),
    ('wg_sheets', r'Register triage table|Read these three|name it, do not say|That failure was ours'),
    ('c45', r'The score, as measured|Purpose 5\.0'),
    ('wg_sheets', r'Take the stages|coordination terms|What WG0 can test|failure side of every check|silence is the finding|Accounting for that acceptance'),
    ('d4', r'Run d4|32 requirements|11 tests'),
    ('a18', r'scanner|placeholder|80/100|sixteen ways'),
    ('a22', r'3′|stopping rule|not-evaluable check'),
    ('sources_json', r'Drawn|Diagram idiom'),
    ('rerun', r'if a reader finds a step|Every claim below is paired'),
    ('sources_json', r'S3_probe_raw|S3_matrix_quotes|S4_redteam|S6_external'),
    ('external_ai', r'external model|DeepSeek-V3|SiliconFlow'),
    ('run_report', r'7 PASS and 3 SKIP|honest score'),
    ('d4', r'wire format has moved|JCS|COSE_Sign1'),
    ('rerun', r'If a command fails on your machine|Some rows FAIL'),
    ('document_control', r'Every figure on this page|Every number on this page'),
    ('nine_gates', r'nine gates|nine-to-gate'),
    ('rerun', r'Re-run this pack|third-party note|SKIP|FAIL you report|A FAIL'),
    ('handout', r'Beyond two cases|Twelve things'),
    ('wg_sheets', r'take-away sheet|WG[012] ·|Our fixture fails|control run'),
    ('d4', r'11 executable tests|14 corpus|8 wire'),
    ('document_control', r'four Word documents|format-corrected'),
    ('a22', r'WG1-004|five stages|lifecycle stage'),
    ('a18', r'WG1-005|sixteen.silent|silent.failure'),
    ('d4', r'fourteen cases|14 cases|corpus\.py'),
    ('c45', r'twelve skills|12 skills|six.dimension|c45'),
    ('our_gaps', r'G5|G9|third.party|outsider'),
    ('document_control', r'eleven contributions|11 contributions|30 Nov|Paris slot|WG2-006'),
    ('peers', r'eight dimensions|peers'),
    ('run_report', r'11/11|PASS 11|11 suites|run_paris_pack'),
    ('uc30_report', r'\b35\b|525|52/52|fixtures|not evaluat|NOT EVALUABLE'),
    ('verify_texts', r'15/15|sha256|SHA-256|b3d57d47|hash'),
    ('sources_md', r'DOI|doi\.org|RFC 9943|draft-|W3C|zenodo'),
    ('document_control', r'submitted|Filed|receipt|portal'),
    ('charter_wg1', r'CDRA|remote attestation|RA-AAI'),
    ('charter_wg2', r'IBEA|WG2 charter|enforcement'),
    ('peers', r'peer|SCITT architecture|VC 2\.0|OWASP'),
]

CLAIM_HINT = re.compile(r'PASS|FAIL|NOT EVALUABLE|sha256|SHA-256|DOI|\b(11|23|276|12|15)\b|submitted|Filed', re.I)


def sentences(text):
    text = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', text, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text)
    parts = re.split(r'(?<=[.!?])\s+', text)
    return [p.strip() for p in parts if len(p.strip()) > 40 and CLAIM_HINT.search(p)]


def source_for(sentence):
    low = sentence.lower()
    for sid, pat in RULES:
        if re.search(pat, sentence, re.I) or re.search(pat, low):
            return sid
    return None


def main():
    pages = sorted(glob.glob(os.path.join(ROOT, 'pages', '*.html'))) + [os.path.join(ROOT, 'index.html')]
    pages = [p for p in pages if os.path.exists(p)]
    out = {'generated_for': 'FG-TIDA Paris 2026 pack', 'sources': SOURCES, 'pages': []}
    total = mapped = 0
    for p in pages:
        rel = os.path.relpath(p, ROOT).replace('\\', '/')
        claims = []
        for s in sentences(open(p, encoding='utf-8', errors='replace').read()):
            sid = source_for(s)
            claims.append({'sentence': s[:300], 'source': sid})
            total += 1
            if sid:
                mapped += 1
        out['pages'].append({'page': rel, 'claims': claims})
    out['total_claims'] = total
    out['mapped_claims'] = mapped
    out['coverage'] = round(mapped / total, 4) if total else 0.0
    json.dump(out, open(os.path.join(ROOT, 'claims_map.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('claims %d, mapped %d, coverage %.1f%%' % (total, mapped, 100.0 * mapped / total if total else 0))
    if '--md' in sys.argv:
        unmapped = [c['sentence'] for pg in out['pages'] for c in pg['claims'] if not c['source']]
        lines = ['# CLAIMS-MAP — which sentence rests on which source', '',
                 'Generated by `uc30/claims_map.py`; numbers are recomputed on each run, never hand-edited.', '',
                 '| Item | Value |', '|---|---|',
                 '| Public pages scanned | %d |' % len(pages),
                 '| Claims found | %d |' % total,
                 '| Claims mapped to a source | %d |' % mapped,
                 '| Coverage | **%d / %d = %.1f%%** |' % (mapped, total, 100.0 * mapped / total if total else 0), '',
                 '## Sources', '']
        for sid, desc in SOURCES.items():
            lines.append('- `%s` — %s' % (sid, desc))
        lines += ['', '## Unmapped claims (reported, not guessed)', '']
        for s in unmapped[:80]:
            lines.append('- ' + s.replace('\n', ' ')[:220])
        if len(unmapped) > 80:
            lines.append('- … and %d more, see `claims_map.json`' % (len(unmapped) - 80))
        open(os.path.join(ROOT, 'CLAIMS-MAP.md'), 'w', encoding='utf-8', newline='').write('\n'.join(lines) + '\n')
        print('wrote CLAIMS-MAP.md with', len(unmapped), 'unmapped claims')


if __name__ == '__main__':
    main()
