The gap: a decision record that does not identify its act
=======================================================

The decision record row discussed in themes#60 records, at minimum: the
outcome, what was consulted, and which version was read. What it does not
currently require is the **content of the act the decision was about**.

Two different acts can therefore present the same record. For example, a
record may state:

- operation type: ``release-model``;
- outcome: ``permit``;
- consulted: policy ``v3``;
- version read: ``v3``.

That record is consistent with releasing *any* model under the same operation
type and the same policy. If the record is later replayed — by an auditor, a
reconstruction tool, or an enforcement point — it cannot distinguish the act it
actually decided from a different act of the same type.

.. figure:: ../images/act-content-binding.png
   :width: 100%
   :alt: A record without content binding accepts a substituted act; a record with act-content binding fails on substitution.

   Figure 1 — Why operation type and parameters are not enough: the record is
   replayed onto a different act without any check failing.

Why this is a governance gap rather than a formatting one
---------------------------------------------------------

An operation-contract hash fixes the *contract* — the operation type and its
parameters — but not the *act*: which resource instance was released, to which
audience, and on whose authority. The decision can therefore be:

- **replayed** onto a different act of the same type, and
- **reconstructed** after the fact with the wrong target, and
- **audited** against a record that is internally consistent but identifies
  the wrong act.

Each of these is a silent failure in the sense that no check fails. The
property proposed in the next chapter turns it into a checkable failure, once
the binding is pinned at decision time and the record is protected
(Chapter 4, Preconditions).

A worked minimal case
---------------------

.. list-table::
   :header-rows: 1
   :widths: 22 34 44

   * - Step
     - Without binding
     - With binding
   * - Actor proposes an act
     - ``release-model`` on ``model:fraud-v3`` to ``org-b``
     - same
   * - Decision is recorded
     - operation type, outcome, consulted version
     - above, plus a digest over the act-describing fields
   * - Act is substituted before execution
     - record still matches; no failure
     - recomputation at enforcement differs; check fails with exit code 2
   * - Audit after the fact
     - record is consistent but ambiguous
     - record identifies exactly the act it decided

The case is deliberately small. The claim is not that every decision needs
this property; the claim is that the property is cheap, falsifiable, and
useful wherever a decision record is used to reconstruct what happened.
