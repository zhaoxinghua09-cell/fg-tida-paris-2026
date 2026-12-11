#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild the chain manifest from the records that are actually on disk.

The old version of this script generated records for 12 hard-coded stages and
could not reproduce the 24-record archive. This version does one thing only:

    python uc30/build_chain.py --check   # compare recomputed root with chain.json
    python uc30/build_chain.py --write   # rewrite chain.json from the records

It does **not** invent records. The records are the source of truth; the
manifest is derived from them. Adding a stage means adding its record first.
"""
import argparse
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'chains', 'full')

try:
    from .check_uc30 import STAGES as _STAGES
except ImportError:  # direct execution
    import sys
    sys.path.insert(0, os.path.dirname(HERE))
    from uc30.check_uc30 import STAGES as _STAGES

STAGES = list(_STAGES)


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(doc):
    return 'sha256:' + hashlib.sha256(canon(doc).encode('utf-8')).hexdigest()


def build():
    missing = [s for s in STAGES if not os.path.exists(os.path.join(OUT, s + '.json'))]
    if missing:
        raise SystemExit('missing records: %s' % ','.join(missing))
    digests = []
    for stage in STAGES:
        with open(os.path.join(OUT, stage + '.json'), encoding='utf-8') as fh:
            digests.append(digest(json.load(fh)))
    root = 'sha256:' + hashlib.sha256('|'.join(digests).encode('utf-8')).hexdigest()
    with open(os.path.join(OUT, 'passport.json'), encoding='utf-8') as fh:
        passport = json.load(fh)
    return {
        'chain': 'full-lifecycle',
        'stages': STAGES,
        'records': digests,
        'chain_root': root,
        'subject_id': passport['identity']['subject_id'],
        'passport_root': passport['passport_root'],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args()
    manifest = build()
    path = os.path.join(OUT, 'chain.json')
    if a.write:
        json.dump(manifest, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('chain written: %d stages, root %s' % (len(STAGES), manifest['chain_root'][:20]))
        return 0
    if not os.path.exists(path):
        print('chain.json missing; run --write')
        return 2
    with open(path, encoding='utf-8') as fh:
        current = json.load(fh)
    if current.get('stages') != STAGES:
        print('stages mismatch: chain.json has %d, code has %d' % (len(current.get('stages', [])), len(STAGES)))
        return 1
    if current.get('records') != manifest['records']:
        print('records mismatch')
        return 1
    if current.get('chain_root') != manifest['chain_root']:
        print('root mismatch: chain.json %s, recomputed %s' % (current.get('chain_root'), manifest['chain_root']))
        return 1
    print('chain consistent: %d stages, root %s' % (len(STAGES), manifest['chain_root']))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
