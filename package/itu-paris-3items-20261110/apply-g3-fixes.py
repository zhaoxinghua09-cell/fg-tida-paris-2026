#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""apply-g3-fixes.py — apply G3 review dispositions to the contribution."""
import io
import sys

ROOT = "work/itu-paris-contribution-20261110/src/doc/"

FIXES = [
    # ---- 05_terms: reference register paragraph + duplicate sentence ----
    (ROOT + "chapters/05_terms.rst",
     '''   * - **Reference register**
     - The conferral record specified in themes#5, as read at decision time;
       "versioned" means the version read, which is already a row of the
       decision inputs (themes#60, row 5). Its entries *are* conferral
       records; it adds no field, no record type and no encoding, and it is
       not a register of agents.
     - Identical to the conferral record of themes#5 (per the discussion in #5 and PR #15).
       Difference: names the record *as read*, so a decision can state which
       version it relied on. Not the agent registration discussed under
       the agent registration discussed in themes#5, and not the agent record discussed in themes#43.''',
     '''   * - **Reference register**
     - The conferral record specified in themes#5, as read at decision time.
       "Versioned" means the version read, which is one of the decision inputs
       listed in themes#60 (the row on the copy consulted, recency and
       reachability, as published on 2026-11-10). Its entries are conferral
       records; it adds no field, no record type and no encoding, and it is
       not a register of agents.
     - An alias for the conferral record of themes#5 (discussed in #5 and
       PR #15); naming and ownership remain with #5 and the terminology work.
       Difference: names the record *as read*, so a decision can state which
       version it relied on. Not the agent registration discussed in themes#5,
       and not the agent record discussed in themes#43.'''),
    (ROOT + "chapters/05_terms.rst",
     "themes#60 — not a second decision point. It supplies the content on",
     "themes#60 — as read in this contribution, not a second decision point.\n       It supplies the content on"),
    (ROOT + "chapters/05_terms.rst",
     "Difference: the term\n       deliberately excludes the output side,",
     "Difference: as read in this\n       contribution, the term deliberately excludes the output side,"),
    # ---- 06_check: soften falsify ----
    (ROOT + "chapters/06_check.rst",
     'A reader can therefore falsify the claim "this record satisfies the property"\nwithout asking the author.',
     'A reader can therefore re-run the check and verify the claim "this record\nsatisfies the property" without asking the author.'),
    # ---- 01: soften falsify + add source-record request ----
    (ROOT + "chapters/01_what_this_asks.rst",
     "A testable property that a third party can falsify with one command\n       (Annex A).",
     "A testable property that a third party can re-run and check with one\n       command (Annex A)."),
    (ROOT + "chapters/01_what_this_asks.rst",
     "This contribution does not ask the Focus Group to adopt any mechanism, to",
     "If any part of this contribution is used, the contributor would welcome a\nrecord of this document as its source.\n\nThis contribution does not ask the Focus Group to adopt any mechanism, to"),
    # ---- index: non-duplication wording + suggested receiving groups ----
    (ROOT + "index.rst",
     "addresses the non-duplication requirement of ToR §2 (Rec. ITU-T A.7): the\nproposal supplies a record-level property and coordination labels; it does not\nreopen the architecture or the trust-control-plane work already discussed in\nthe Focus Group's open threads.",
     "is offered for the Focus Group's determination under the non-duplication\nrequirement of ToR §2 (Rec. ITU-T A.7): the proposal supplies a record-level\nproperty and coordination labels; it does not reopen the architecture or the\ntrust-control-plane work already discussed in the Focus Group's open threads.\nThe contributor suggests that A1 (terms) is addressed to the terminology work\nand A2 (property) to the #60 discussion; the meeting decides."),
    # ---- 07: Circular date clarity + repo publication wording ----
    (ROOT + "chapters/07_references.rst",
     '''   dateline Geneva, **8 October 2026**; the ITU web page for this circular also
   records a posting date of 19 October 2026 (public document).''',
     '''   dateline Geneva, **8 October 2026** (from the DOCX itself). The ITU landing
   page for the same circular records metadata `Date: 2026-10-05` and
   `Posted: 2026-10-19`; the DOCX carries no posting date.'''),
    (ROOT + "chapters/07_references.rst",
     '''12. This document, its source and the check implementation, published with
    this filing:
    https://github.com/zhaoxinghua09-cell/fgtida-paris-input-2026
    (tag ``v0.3`` is the immutable reference for this filing).''',
     '''12. This document, its source and the check implementation, **to be published
    before the filing** at:
    https://github.com/zhaoxinghua09-cell/fgtida-paris-input-2026
    The tag ``v0.3`` is created when the repository is published; until then the
    immutable reference is the SHA-256 of this document recorded in the filing
    cover.'''),
    # ---- 02: exact #60 title, drop PR #15 row, state wording ----
    (ROOT + "chapters/02_context.rst",
     """   * - themes#60
     - Decision inputs listed by object; five decision values
     - open, discussion""",
     """   * - themes#60
     - "[Joint: WG2 + #59] Inputs the enforcement point reads at decision time,
       by object"
     - open (observed 2026-11-10)"""),
    (ROOT + "chapters/02_context.rst",
     """   * - themes#15
     - Definitions and record vocabulary
     - open, discussion
""",
     ""),
    (ROOT + "chapters/02_context.rst",
     "     - State at filing",
     "     - State (observed 2026-11-10)"),
]

ok = 0
for path, old, new in FIXES:
    with io.open(path, encoding="utf-8") as f:
        text = f.read()
    if old not in text:
        print("MISS:", path, "|", old[:60].replace("\n", " / "))
        continue
    text = text.replace(old, new, 1)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    ok += 1

print("APPLIED %d/%d" % (ok, len(FIXES)))
sys.exit(0 if ok == len(FIXES) else 1)
