Act-content binding in the decision record and three candidate coordination terms
=================================================================================

Contribution to the first meeting of ITU-T FG-TIDA, Paris, 30 November – 1 December 2026.

.. list-table::
   :header-rows: 0
   :widths: 20 80

   * - Title
     - Act-content binding in the decision record and three candidate coordination terms
   * - Source
     - Mr Xinghua Zhao, independent expert, in his individual capacity
   * - Contact
     - zhaoxinghua06@126.com (China)
   * - Date
     - 2026-11-10
   * - Meeting
     - ITU-T FG-TIDA, first meeting, Paris, 30 November – 1 December 2026
   * - Agenda item
     - To be allocated by the Focus Group
   * - Action requested
     - Consider A1, A2 and A3 in Chapter 1
   * - Status
     - Draft v1.0 for filing. Individual capacity. Not adopted, agreed or endorsed.

Abstract
--------

A decision record can name the operation type and the parameters of an act,
and still not identify which act it decided. Such a record can be replayed
onto a different act without any check failing. This contribution states the
gap, proposes one minimal machine-checkable property for the decision-record
row under discussion, and offers three candidate coordination terms with
their boundaries against existing work. It proposes no new work item and no
preferred technology. Annex A gives a falsifiable check with a runnable
script; Annex B states what is and is not reproducible today.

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

Action requested
----------------

- **A1** — consider the three candidate terms in Chapter 5 as coordination
  terms for the terminology work.
- **A2** — consider act-content binding (Chapter 4) as a candidate property
  for the decision-record row discussed in themes#60.
- **A3** — note that the lifecycle narrative is available, if the Focus Group
  wishes to use it.

History
-------

.. list-table::
   :header-rows: 1
   :widths: 12 18 20 50

   * - Version
     - Date
     - Status
     - Note
   * - v1.0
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
       four points; posted in error to a working-group charter issue
       (github.com/fg-tida-wg1/wg1-cdra-charter/issues/5) and withdrawn the same
       day (observed 2026-11-10).
   * - v0.2
     - 2026-11-10
     - Withdrawn
     - 11,717 bytes, SHA-256 227a7f9f. Superseded.

Authors
-------

.. list-table::
   :header-rows: 1
   :widths: 26 34 40

   * - Name
     - Capacity
     - Contact
   * - Xinghua Zhao
     - Independent expert, individual capacity
     - zhaoxinghua06@126.com

ORCID: 0009-0001-0512-1237.

Keywords
--------

decision record, act content, substitution, evidence, gate, lifecycle,
reproducibility, terminology.

Intellectual property
---------------------

The text is © 2026 Xinghua Zhao (ORCID 0009-0001-0512-1237). All rights
reserved. The check implementation is Apache-2.0. No trademark, no DOI and no
canonical identifier is asserted. Nothing in this contribution asserts an IPR
claim over the Focus Group's use of the terms, which are offered as
coordination labels.

Foreword
--------

This document is offered in an individual capacity. It is not a position of
any organisation and does not represent any working group.

The contribution maps to work already described in the Terms of Reference —
terminology and definitions (ToR §3.1), use cases (ToR §3.3), and trust
frameworks and lifecycle management (ToR §4.3). It respects the exclusions in
ToR §2 (agentic AI protocols; AI governance; digital identity content) and
is offered for the Focus Group's determination under the non-duplication
requirement of ToR §2 (Rec. ITU-T A.7): the proposal supplies a record-level
property and coordination labels; it does not reopen the architecture or the
trust-control-plane work already discussed in the Focus Group's open threads.
The contributor suggests that A1 (terms) is addressed to the terminology work
and A2 (property) to the #60 discussion; the meeting decides.

Participation is open to any individual from an ITU member country under
Circular 179 §5 and Rec. ITU-T A.7; this document is submitted on that basis.

Nothing in this document is asserted as adopted, agreed or endorsed. Where an
existing thread already covers a point, the thread is cited and the
contribution defers to it.

.. toctree::
   :maxdepth: 2
   :numbered:
   :hidden:

   chapters/01_what_this_asks
   chapters/02_context
   chapters/03_gap
   chapters/04_property
   chapters/05_terms
   chapters/06_check
   chapters/07_references
   chapters/08_annex

