Candidate coordination terms
============================

The three terms below are offered as **coordination labels**, not as
inventions. Each is mapped to the existing term it is closest to, and to the
difference that makes it worth having a separate label at all. The FG may
keep, rename or drop any of them.

.. list-table::
   :header-rows: 1
   :widths: 16 40 44

   * - Candidate
     - Proposed meaning
     - Existing term / difference
   * - **Reference register**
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
       and not the agent record discussed in themes#43.
   * - **Evidence**
     - A verifiable record of what was consulted and what happened, with the
       quality of the evidence kept separate from the validity of the
       authorization.
     - Close to the evidence record in themes#43 and the grading axis in themes#42.
       Difference: no new field, no new signature requirement, and no new
       grading scale; the label exists to keep quality and validity from
       collapsing into one verdict.
   * - **Gate input**
     - The *input side* of the decision point discussed in themes#59 and
       themes#60 — as read in this contribution, not a second decision point.
       It supplies the content on
       which a decision is made; the decision and its five values remain where
       they are.
     - Close to the input side of the #60 decision point. Difference: as read in this
       contribution, the term deliberately excludes the output side, so that a gate cannot be read as
       producing a verdict of its own.

.. figure:: ../images/act-content-binding.png
   :width: 100%
   :alt: The three candidate terms positioned against the decision record.

   Figure 2 — The three terms, and where each sits relative to the decision
   record. The figure is also used in Chapter 3; it is the same object seen
   from two angles.

Boundaries that travel with the terms
-------------------------------------

The following sentences are part of the proposal, not commentary:

- The terms describe **relations between existing mechanisms**; they do not
  designate a registry technology, an evidence format, or a gate policy.
- "Reference register" does **not** introduce a register of agents; it names
  the conferral record already specified, as read at decision time.
- "Evidence" does **not** introduce a new grading scale or a new signature
  requirement; it keeps quality and validity separate.
- "Gate input" does **not** introduce a fail-closed binary; the five decision
  values remain those of themes#60, and ``indeterminate`` is a reportable
  result rather than ``block``.

What the terms do not claim
---------------------------

- No term is claimed as novel; each is a coordination label over work already
  under discussion.
- No term is claimed to be adopted, agreed or endorsed by the FG.
- No term implies a preferred vendor, product or implementation.


