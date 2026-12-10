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
    # 2026-12-08：页面自己说"这一页给了命令、日期是那天"，出处就是这一页本身 + 一条检查
    # （uc30/check_page_commands.py 断言每个这么写的页面里真有命令块）。
    'page_commands': 'README.md § Run it yourself (a runnable python command), asserted by uc30/check_page_commands.py',
    # 2026-12-09：register 的四个数不是一个说法，是一条命令的输出。源就是这个脚本和它落下的 json。
    'register_scan': 'register/scan_register.py output register/SCAN-20261209.json (public API recount)',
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
    ('wg1_005_text', r'80 of 100|sixteen ways|silent failure|sixteen such passes|sixteen failure modes'
                     r'|first passed a (?:visible )?placeholder|scanner failure is reported as ours'),
    ('ai_advantage', r'45/45|three Python versions'),
    ('lifecycle_doc', r'12 lifecycle stages|lifecycle stage|stage evidence|ecosystem part|parties'),
    ('runs_ai', r'n=12|eight dimensions'),
    ('commit_pins', r'a22 @|a18 @|@ [0-9a-f]{6,8}\b'),
    ('uc53_record', r'120 hours|uc53 lifecycle'),
    ('nine_gates', r'twelve gates|nine requirements|nine-to-gate'),
    # 2026-12-08 逐句复核后补的六条：源早就在仓里，只是没有规则认它。
    ('lifecycle_doc', r'exit condition and the failure'),
    ('d4_suite', r'each failure names a code|from one pinned commit'),
    ('sources_md', r'AAuth'),
    ('runs_ai', r'DeepSeek-V3|external model'),
    ('document_control', r'format-corrected|\bv31\b|\bv32\b'),
    ('page_commands', r'Every claim below is paired with a command'),
    ('page_commands', r"reproducible with the command"),
    ('register_scan', r'Recounted 2026-12-09|scan_register'),
]

CLAIM_HINT = re.compile(r'PASS|FAIL|NOT EVALUABLE|sha256|SHA-256|DOI|\b(11|23|276|12|15)\b|submitted|Filed', re.I)


def sentences(text):
    # 2026-12-09：只摘 class="sr" 的 th（1px + clip，挪出可视区的列名），它们不是页面对读者说的话，
    # 留着会被拼进下一句正文，把 "... WG0-001 ..." 变成 "... Item id What it is How to check it WG0-001 ..."。
    # 注意不能整段摘 <thead>：其他页的 thead 是真表头（"Our item / What this group can take"），摘了会动 240 这个总数。
    # 写法取窄：只认本仓自己写出的那一种 th（class="sr" scope="col"），不做模糊匹配。
    # 第一版写成 `<th[^>]*class="sr"[^>]*>.*?</th>`，Sonar 判 S8786（回溯超线性）——正则能吃任意长度就别怪它慢。
    text = re.sub(r'<th class="sr" scope="col">[^<]{1,80}</th>', ' ', text)
    text = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', text, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text)
    parts = re.split(r'(?<=[.!?])\s+', text)
    return [p.strip() for p in parts if len(p.strip()) > 40 and CLAIM_HINT.search(p)]


# v18：承诺。这些话没有真假可言，只有守不守，所以不进"可核断言"的分母；
# 它们照旧逐条列出来，谁都能对着看我们守没守。
PROMISE = re.compile(
    r'that is our problem, not yours'
    r'|costs us more than a PASS you withhold'
    r'|Recorded as a (?:third-party|finding against us)'
    r'|How we will read your result'
    r'|What we record, and what we will not'
    r'|That failure was ours, reported as it happened'
    r'|All suites PASS, on your machine'
    r'|Some rows FAIL'
    r'|If you take it further'
    r'|never .a group adoption', re.I)

CHECKABLE = re.compile(r'\d|sha256|SHA-256|DOI|https?://|\.json|\.py|submitted|Filed|PASS|FAIL|NOT EVALUABLE', re.I)
PROVENANCE = re.compile(r'drawn on|drawn \d|produced by us on|reproducible with the command|generated on|read on \d', re.I)


def classify(sentence):
    """checkable | provenance | narrative. Provenance is page metadata, not a claim about the world."""
    if PROVENANCE.search(sentence):
        return 'provenance'
    if PROMISE.search(sentence):
        return 'promise'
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
    provenance = provenance_mapped = 0
    promise = 0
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
            elif kind == 'promise':
                promise += 1
            elif kind == 'provenance':
                # v18：页面元信息（哪天生成的、图画法）不是"关于世界的主张"，
                # 不进可核断言的分母。它仍有出处——这一页本身，另由 check_page_commands 断言。
                provenance += 1
            else:
                checkable_total += 1
                if sid:
                    checkable_mapped += 1
            if sid:
                mapped += 1
                if kind == 'provenance':
                    provenance_mapped += 1
        out['pages'].append({'page': rel, 'claims': claims})
    out['total_claims'] = total
    out['mapped_claims'] = mapped
    out['coverage'] = round(mapped / total, 4) if total else 0.0
    out['narrative_claims'] = narrative
    out['promise_claims'] = promise
    out['provenance_claims'] = provenance
    out['provenance_mapped'] = provenance_mapped
    out['checkable_claims'] = checkable_total
    out['checkable_mapped'] = checkable_mapped
    out['checkable_coverage'] = round(checkable_mapped / checkable_total, 4) if checkable_total else 0.0
    json.dump(out, open(os.path.join(ROOT, 'claims_map.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    pc = 100.0 * mapped / total if total else 0
    cc = 100.0 * checkable_mapped / checkable_total if checkable_total else 0
    print('all %d/%d (%.1f%%) | checkable %d/%d (%.1f%%) | promise %d | provenance %d (mapped %d)'
          % (mapped, total, pc, checkable_mapped, checkable_total, cc,
             promise, provenance, provenance_mapped))
    if '--md' in sys.argv:
        unmapped = [c['sentence'] for pg in out['pages'] for c in pg['claims'] if not c['source']]
        lines = ['# CLAIMS-MAP — which sentence rests on which source', '',
                 'Generated by `uc30/claims_map.py`; numbers are recomputed on each run, never hand-edited.', '',
                 '| Item | Value |', '|---|---|',
                 '| Public pages scanned | %d |' % len(pages),
                 '| Claims found | %d |' % total,
                 '| Claims mapped to a source | %d |' % mapped,
                 '| Coverage (all claims) | **%d / %d = %.1f%%** |' % (mapped, total, 100.0 * mapped / total if total else 0),
                 '| Page metadata (not scored) | %d (mapped %d) |' % (provenance, provenance_mapped),
                 '| Commitments (not scored, no truth value) | %d |' % promise,
                 '| Narrative sentences (not scored) | %d |' % narrative,
                 '| Checkable claims | %d |' % checkable_total,
                 '| Checkable coverage | **%d / %d = %.1f%%** |' % (checkable_mapped, checkable_total,
                                                                    100.0 * checkable_mapped / checkable_total if checkable_total else 0),
                 '',
                 'The first row counts every sentence that carries a number, including page metadata.',
                 'The checkable row is the one to read: metadata is not a claim about the world,',
                 'and a promise has no source to be checked against. Both are reported, neither is dropped.',''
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
