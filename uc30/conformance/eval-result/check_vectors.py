#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run our own eval-result vectors against the published reader.

    python check_vectors.py            # per-vector lines, total, exit 0 only if all match
    python check_vectors.py --quiet    # one line
    python check_vectors.py --digest   # print the corpus digest only

The vectors are ours, not the official 33-vector corpus (which is not publicly
hosted). Passing them shows the reader implements the rule we state; it does not
make the emitter conformant to that specification.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))  # site/uc30
import verify_eval_result as V  # noqa: E402


def corpus_digest(vectors):
    canon = json.dumps(vectors, sort_keys=True, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(canon).hexdigest()


def main():
    doc = json.load(open(os.path.join(HERE, 'vectors.json'), encoding='utf-8'))
    vectors = doc['vectors']
    digest = corpus_digest(vectors)
    if '--digest' in sys.argv:
        print(digest)
        return 0
    quiet = '--quiet' in sys.argv
    ok = 0
    for v in vectors:
        got, why = V.verify(v['statement'])
        good = got == v['expect']
        ok += 1 if good else 0
        if not quiet:
            print('%-24s expect %-11s got %-11s %s' % (v['id'], v['expect'], got, 'ok' if good else 'FAIL ' + '; '.join(why)))
    print('kit vectors %d/%d' % (ok, len(vectors)))
    print('corpus sha256', digest)
    return 0 if ok == len(vectors) else 1


if __name__ == '__main__':
    sys.exit(main())
