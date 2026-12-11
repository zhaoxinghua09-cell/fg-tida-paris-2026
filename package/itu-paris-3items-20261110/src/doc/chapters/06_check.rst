The minimal check
=================

The property in Chapter 4 is small enough to run as one command against one
record. This chapter describes the check; Annex A gives the exact record
format, sample record and expected output.

What the check does
-------------------

.. list-table::
   :header-rows: 1
   :widths: 8 38 54

   * - Step
     - Action
     - Failure signal
   * - 1
     - Read the record; require an ``act`` object and an ``act_binding``
       object.
     - exit 1 if the binding object is absent or uses an assignable label
       (UUID) only.
   * - 2
     - Require the act-describing fields and instance-level values.
     - exit 2 if a field is absent or a class-level placeholder (``*``,
       ``any``) is used.
   * - 3
     - Apply the byte rule and reject values it does not admit.
     - exit 3 on a floating-point number.
   * - 4
     - Recompute the digest and compare it with the value the record carries.
     - exit 2 on mismatch: the record does not bind the act it presents.
   * - 5
     - Report the result.
     - exit 0 when all four conditions of the property hold.

The check is deliberately a *property* check, not a policy engine: it does not
decide whether an act should be permitted, and it does not evaluate evidence
quality. It answers one question: does this record, under a pinned binding,
identify the act it decided?

Command and exit codes
----------------------

.. code-block:: shell

   python act_content_check.py record.json
   python act_content_check.py --selftest

.. list-table::
   :header-rows: 1
   :widths: 12 88

   * - Exit
     - Meaning
   * - 0
     - act-content binding satisfied
   * - 1
     - no binding object, or an assignable UUID only
   * - 2
     - substitution: missing field, class-level placeholder, or digest mismatch
   * - 3
     - a value cannot be canonicalized under the byte rule (floating-point number)
   * - 4
     - invalid JSON / not an object

Reproducibility statement
-------------------------

The check is implemented as a single script that uses only the Python standard
library and runs offline. Its source, the sample record and the expected output
are published together with the filing (Annex B). The expected output is
reproduced verbatim in Annex A, so a reader can compare without running
anything.

What is not claimed
-------------------

- The check is **not** a certification, an endorsement or a regulatory
  acceptance.
- A passing result means the four conditions of the property hold for the
  record presented, under the stated preconditions; it says nothing about the
  correctness of the decision.
- The property has **not** been validated by an independent third party; it is
  offered as a candidate that a working group can test and, if it prefers,
  replace.
