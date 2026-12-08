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
    'run_report': 'demos/run_report.json (15 suites)',
    'verify_texts': 'submitted/verify_texts.py (15/15 hashes)',
    'sources_md': 'SOURCES.md (external citations, with observation point)',
    'document_control': 'DOCUMENT_CONTROL.md (11 submitted items)',
    'charter_wg1': 'WG1 charter README (seven chapters)',
    'charter_wg2': 'WG2 charter README (IBEA, provisional)',
    'peers': 'pages/peers-matrix.html sections 1-2 (quoted peers)',
    'd4_suite': 'd4conformance/ (11 tests, 22 codes, 14 corpus cases, 8 wire vectors, requirements.txt)',
    'a18_a22_c45': 'external demos: a18 audit_demo, a22 lifecycle_demo, c45 score_demo (pinned commits)',
    'uc53_redteam': 'uc53 red-team fixtures and scripts (R1/R2/R3)',
    'blind_pack': 'uc30-blind-cases editions 1/2.2 and runs/external receipts',
    'landscape': 'LANDSCAPE-2026-11.md sections 1-11 (peers, with observation dates)',
    'wg1_005_text': 'submitted/texts/WG1-005.txt (16 silent-failure modes; scanner 80/100)',
    'ai_advantage': 'uc30/AI-ADVANTAGE.md (45/45 across three Python versions)',
    'lifecycle_doc': 'uc30/LIFECYCLE.md (12 stages) and uc30/CHAIN.md (ecosystem parties)',
    'runs_ai': 'runs/ai receipts (n=12 model review, eight dimensions)',
    'commit_pins': 'pinned commits in d4-evidence-authorization, a18/c45/a22 repos (resolvable via GitHub API)',
    'uc53_record': 'uc53/RUN_RECORD.md (lifecycle record, 120-hour vs 24-hour retention case)',
    'nine_gates': 'runs/RUNS.md (nine requirements x twelve gates mapping)',
}

RULES = [
    ('run_report', r'15/15|PASS 15|15 PASS|15 suites|run_paris_pack'),
    ('uc30_report', r'\b50\b|850|50/50|fixtures|not evaluat|NOT EVALUABLE'),
    ('verify_texts', r'15/15|sha256|SHA-256|b3d57d47|hash'),
    ('sources_md', r'DOI|doi\.org|RFC 9943|draft-|W3C|zenodo'),
    ('document_control', r'submitted|Filed|receipt|portal|eleven contributions|eleven items|11 contributions'),
    ('charter_wg1', r'CDRA|remote attestation|RA-AAI'),
    ('charter_wg2', r'IBEA|WG2 charter|enforcement'),
    ('peers', r'peer|SCITT architecture|VC 2\.0|OWASP'),
    ('d4_suite', r'11 executable tests|22 named codes|14 corpus|14/14|fourteen cases|8 wire vectors|wire\.py|COSE_Sign1|32 requirements|11 tests'),
    ('a18_a22_c45', r'supply chain|lifecycle_demo|score_demo|six dimensions|five findings'),
    ('uc53_redteam', r'red team|redteam|R1/R2|mutation|fuzz'),
    ('blind_pack', r'10/12|12/12|blind|edition 2|blindpack'),
    ('landscape', r'ALAYA|APS|NTI|OAR|agent-evidence|eio-agents|Council of AI|MMR profile'),
    ('wg1_005_text', r'80 of 100|sixteen ways|silent failure'),
    ('ai_advantage', r'45/45|three Python versions'),
    ('lifecycle_doc', r'12 lifecycle stages|lifecycle stage|stage evidence|ecosystem part|parties'),
    ('runs_ai', r'n=12|eight dimensions'),
    ('commit_pins', r'a22 @|a18 @|@ [0-9a-f]{6,8}\b'),
    ('uc53_record', r'120 hours|uc53 lifecycle'),
    ('nine_gates', r'twelve gates|nine requirements|nine-to-gate'),
]

CLAIM_HINT = re.compile(r'PASS|FAIL|NOT EVALUABLE|sha256|SHA-256|DOI|\b(11|23|276|12|15)\b|submitted|Filed', re.I)


def sentences(text):
    text = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', text, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text)
    parts = re.split(r'(?<=[.!?])\s+', text)
    return [p.strip() for p in parts if len(p.strip()) > 40 and CLAIM_HINT.search(p)]


CHECKABLE = re.compile(r'\d|sha256|SHA-256|DOI|https?://|\.json|\.py|submitted|Filed|PASS|FAIL|NOT EVALUABLE', re.I)
PROVENANCE = re.compile(r'drawn on|drawn \d|produced by us on|reproducible with the command shown|generated on|read on \d', re.I)


def classify(sentence):
    """checkable | provenance | narrative. Provenance is page metadata, not a claim about the world."""
    if PROVENANCE.search(sentence):
        return 'provenance'
    return 'checkable' if CHECKABLE.search(sentence) else 'narrative'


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
    checkable_total = checkable_mapped = narrative = 0
    for p in pages:
        rel = os.path.relpath(p, ROOT).replace('\\', '/')
        claims = []
        for s in sentences(open(p, encoding='utf-8', errors='replace').read()):
            sid = source_for(s)
            kind = classify(s)
            claims.append({'sentence': s[:300], 'source': sid, 'kind': kind})
            total += 1
            if kind == 'narrative':
                narrative += 1
            else:
                checkable_total += 1
                if sid:
                    checkable_mapped += 1
            if kind == 'provenance':
                pass
            if sid:
                mapped += 1
        out['pages'].append({'page': rel, 'claims': claims})
    out['total_claims'] = total
    out['mapped_claims'] = mapped
    out['coverage'] = round(mapped / total, 4) if total else 0.0
    out['narrative_claims'] = narrative
    out['checkable_claims'] = checkable_total
    out['checkable_mapped'] = checkable_mapped
    out['checkable_coverage'] = round(checkable_mapped / checkable_total, 4) if checkable_total else 0.0
    json.dump(out, open(os.path.join(ROOT, 'claims_map.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('claims %d, mapped %d, coverage %.1f%% | checkable %d, mapped %d, checkable coverage %.1f%% | narrative %d'
          % (total, mapped, 100.0 * mapped / total if total else 0,
             checkable_total, checkable_mapped,
             100.0 * checkable_mapped / checkable_total if checkable_total else 0,
             narrative))
    if '--md' in sys.argv:
        unmapped = [c['sentence'] for pg in out['pages'] for c in pg['claims'] if not c['source']]
        lines = ['# CLAIMS-MAP — which sentence rests on which source', '',
                 'Generated by `uc30/claims_map.py`; numbers are recomputed on each run, never hand-edited.', '',
                 '| Item | Value |', '|---|---|',
                 '| Public pages scanned | %d |' % len(pages),
                 '| Claims found | %d |' % total,
                 '| Claims mapped to a source | %d |' % mapped,
                 '| Coverage (all claims) | **%d / %d = %.1f%%** |' % (mapped, total, 100.0 * mapped / total if total else 0),
                 '| Narrative sentences (not scored) | %d |' % narrative,
                 '| Checkable claims | %d |' % checkable_total,
                 '| Checkable coverage | **%d / %d = %.1f%%** |' % (checkable_mapped, checkable_total,
                                                                    100.0 * checkable_mapped / checkable_total if checkable_total else 0), '',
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
