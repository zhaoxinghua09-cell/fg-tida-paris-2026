#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""consolidate-v1.py — merge the earlier draft's structure into the reviewed v0.3 and issue v1.0."""
import io
import sys

ROOT = "work/itu-paris-contribution-20261110/"

index = ROOT + "src/doc/index.rst"
text = io.open(index, encoding="utf-8").read()

text = text.replace(
    "   * - Status\n     - Draft for filing. Individual capacity. Not adopted, agreed or endorsed.",
    "   * - Status\n     - Draft v1.0 for filing. Individual capacity. Not adopted, agreed or endorsed.",
)

summary = """
Summary of what is proposed
---------------------------

This contribution offers (i) one minimal, machine-checkable property —
act-content binding — for the decision record discussed in themes#60;
(ii) three candidate coordination terms (reference register, evidence, gate
input) with their boundaries; and (iii) a runnable check with expected output.
It proposes no new work item, no new mandate and no preferred technology. The
asks are threefold: consider the terms, consider the property, and note that
the narrative is available.

Three readings this contribution avoids
---------------------------------------

- It is **not a new work item**: Chapter 2 maps it to existing ToR work; the
  meeting decides the disposition.
- It does **not prefer a technology**: the property is digest-neutral and the
  check is implementation-neutral.
- A passing check is **not an approval**: it is one property of one record,
  and Annex B states its limits.
"""

text = text.replace("\nAction requested\n----------------", summary + "\nAction requested\n----------------", 1)

history_old = """   * - v0.3
     - 2026-11-10
     - Draft for filing
     - This document.
   * - v0.2
     - 2026-11-10
     - Withdrawn
     - Posted in error to a working-group charter issue and withdrawn the same
       day. Not a contribution; superseded by this document."""

history_new = """   * - v1.0
     - 2026-11-10
     - Consolidated for filing
     - This document. Merges the reviewed v0.3 with the structure of the earlier
       draft; supersedes all earlier versions listed here.
   * - v0.3
     - 2026-11-10
     - Superseded
     - spec-template draft reviewed by four perspectives; folded into v1.0.
   * - v0.2.1
     - 2026-11-10
     - Withdrawn
     - 11,520 bytes, SHA-256 da825992. Signature corrected; still blocked on
       four points; posted in error to a working-group charter issue and
       withdrawn the same day.
   * - v0.2
     - 2026-11-10
     - Withdrawn
     - 11,717 bytes, SHA-256 227a7f9f. Superseded."""

text = text.replace(history_old, history_new, 1)

ipr = """
Intellectual property
---------------------

The text is © 2026 Xinghua Zhao (ORCID 0009-0001-0512-1237). All rights
reserved. The check implementation is Apache-2.0. No trademark, no DOI and no
canonical identifier is asserted. Nothing in this contribution asserts an IPR
claim over the Focus Group's use of the terms, which are offered as
coordination labels.
"""

text = text.replace("\nForeword\n--------", ipr + "\nForeword\n--------", 1)

io.open(index, "w", encoding="utf-8", newline="\n").write(text)

# README version
readme = ROOT + "README.md"
t = io.open(readme, encoding="utf-8").read()
t = t.replace("# FG-TIDA input document — act-content binding (v0.3)", "# FG-TIDA input document — act-content binding (v1.0)")
t = t.replace("**Status**: filed as an input document for discussion (v0.3, 2026-11-10).",
              "**Status**: draft v1.0 for filing (2026-11-10).")
io.open(readme, "w", encoding="utf-8", newline="\n").write(t)

# tag references v0.3 -> v1.0 (references + annex)
for rel in ("src/doc/chapters/07_references.rst", "src/doc/chapters/08_annex.rst"):
    p = ROOT + rel
    s = io.open(p, encoding="utf-8").read()
    s = s.replace("tag ``v0.3``", "tag ``v1.0``")
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)

print("consolidated to v1.0")
