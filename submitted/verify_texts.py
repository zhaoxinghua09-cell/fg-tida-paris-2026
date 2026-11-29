#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify every submitted file we publish against its recorded SHA-256.

    python submitted/verify_texts.py            # human output, exit 0 only if all match
    python submitted/verify_texts.py --quiet    # one line

Covers: the four submitted documents, the seven text contributions, and the four
Word contributions as re-sent (v32) when they are present under assets/.
No network, no credentials.
"""
import hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# filename -> sha256 (first 16 is enough; full hash computed for display)
EXPECT = {
    os.path.join('submitted', 'UC30-contribution-v0.2.pdf'): 'b3d57d47066307a5',
    os.path.join('submitted', 'UC30-deck-7.5min.pdf'): '73de2bbd65e86f47',
    os.path.join('submitted', 'UC30-onepager-EN.pdf'): 'c2ed831fd0fbe74e',
    os.path.join('submitted', 'UC30-speaker-notes-7.5min.md'): 'c5895c0b98f56188',
    os.path.join('submitted', 'texts', 'WG0-001.txt'): '1ec265589dfe338a',
    os.path.join('submitted', 'texts', 'WG0-002-part1.txt'): '98ab65533f7a130a',
    os.path.join('submitted', 'texts', 'WG0-002-part2.txt'): '01bedbdb4d1ee90b',
    os.path.join('submitted', 'texts', 'WG1-001.txt'): '3020e0c3a087a9f6',
    os.path.join('submitted', 'texts', 'WG1-005.txt'): '6cc628f53df238f6',
    os.path.join('submitted', 'texts', 'WG2-001.txt'): 'bb5d7d0bbd7ff29d',
    os.path.join('submitted', 'texts', 'INCUBATION-004.txt'): '7545e7106a85dc26',
}
# the four Word files as re-sent (v32), if the archive copy is present
OPTIONAL = {
    os.path.join('assets', 'd4-evidence-authz.docx'): 'acdd4a729827eb87',
    os.path.join('assets', 'a22-trust-lifecycle.docx'): '82292d399d68553f',
    os.path.join('assets', 'a18-skill-supply-chain.docx'): 'bba06ab85b203f18',
    os.path.join('assets', 'c45-skill-metrics.docx'): '64fa6af90b72889d',
}


def sha16(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()[:16]


def main():
    quiet = '--quiet' in sys.argv
    rows, bad, missing = [], 0, 0
    for rel, want in list(EXPECT.items()) + list(OPTIONAL.items()):
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            if rel in OPTIONAL:
                rows.append(('SKIP', rel, want, '-'))
                continue
            rows.append(('MISSING', rel, want, '-'))
            missing += 1
            continue
        got = sha16(p)
        ok = got == want
        rows.append(('OK' if ok else 'FAIL', rel, want, got))
        bad += 0 if ok else 1
    if not quiet:
        for st, rel, want, got in rows:
            print('%-8s %-52s want %s  got %s' % (st, rel.replace(os.sep, '/'), want, got))
    total = len([r for r in rows if r[0] != 'SKIP'])
    print('hash check: %d/%d match, %d missing, %d failed' % (total - bad - missing, total, missing, bad))
    return 0 if bad == 0 and missing == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
