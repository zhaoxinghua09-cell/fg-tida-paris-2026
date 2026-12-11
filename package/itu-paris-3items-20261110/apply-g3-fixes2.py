#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""apply-g3-fixes2.py — second pass."""
import io
import sys

ROOT = "work/itu-paris-contribution-20261110/src/doc/"

FIXES = [
    (ROOT + "chapters/08_annex.rst",
     'A reader can therefore falsify the claim "this record satisfies the property"\nwithout asking the author.',
     'A reader can therefore re-run the check and verify the claim "this record\nsatisfies the property" without asking the author.'),
    (ROOT + "chapters/02_context.rst",
     "     - open, discussion",
     "     - open"),
    (ROOT + "chapters/02_context.rst",
     "     - open, discussion; no pen claimed by this document",
     "     - open; no pen claimed by this document"),
    (ROOT + "chapters/02_context.rst",
     "     - open, discussion; this document references the row layout as published",
     "     - open; the inputs are cited as published on 2026-11-10"),
    (ROOT + "index.rst",
     "Nothing in this document is asserted as adopted, agreed or endorsed.",
     "Participation is open to any individual from an ITU member country under\nCircular 179 §5 and Rec. ITU-T A.7; this document is submitted on that basis.\n\nNothing in this document is asserted as adopted, agreed or endorsed."),
]

ok = 0
for path, old, new in FIXES:
    text = io.open(path, encoding="utf-8").read()
    if old not in text:
        print("MISS:", path, "|", old[:70].replace("\n", " / "))
        continue
    io.open(path, "w", encoding="utf-8", newline="\n").write(text.replace(old, new, 1))
    ok += 1
print("APPLIED %d/%d" % (ok, len(FIXES)))
sys.exit(0 if ok == len(FIXES) else 1)
