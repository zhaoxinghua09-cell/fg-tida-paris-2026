Annex A — Record format, sample and expected output
===================================================

A.1 Record format
-----------------

.. code-block:: json

   {
     "record_id": "<string>",
     "decided_at": "<ISO 8601 timestamp>",
     "outcome": "<string>",
     "consulted": {"policy": "<id>", "version": "<id>"},
     "act": {
       "action": "<string>",
       "resource": "<instance id>",
       "parameters": {"<key>": "<string or integer>"},
       "principal": "<instance id>",
       "audience": "<instance id>"
     },
     "act_binding": {"algorithm": "sha256", "digest": "sha256:<hex>"}
   }

A.2 Sample record
-----------------

This is the record shipped in the repository as ``record.json``:

.. code-block:: json

   {
     "record_id": "DEC-2026-1110-001",
     "decided_at": "2026-11-10T10:00:00Z",
     "outcome": "permit",
     "consulted": {
       "policy": "pol-42",
       "version": "3"
     },
     "act": {
       "action": "release-model",
       "resource": "model:fraud-v3",
       "parameters": {
         "region": "eu",
         "threshold": "0.82"
       },
       "principal": "org-a/agent-01",
       "audience": "org-b"
     },
     "act_binding": {
       "algorithm": "sha256",
       "digest": "sha256:884db20b7b2ce338ef0da4983bdb4da3b837dc88fa1868bcf5a23f96fce7dfe8"
     }
   }

The normalized act (the exact bytes hashed) is:

.. code-block:: text

   {"action":"release-model","audience":"org-b","parameters":{"region":"eu","threshold":"0.82"},"principal":"org-a/agent-01","resource":"model:fraud-v3"}

A.3 Command and expected output
-------------------------------

.. code-block:: shell

   $ python act_content_check.py record.json
   exit=0 act-content binding satisfied

.. list-table::
   :header-rows: 1
   :widths: 14 86

   * - Exit
     - Meaning
   * - 0
     - act-content binding satisfied
   * - 1
     - no binding object, or an assignable UUID only
   * - 2
     - substitution: missing act-describing field, class-level placeholder, or digest mismatch
   * - 3
     - a value cannot be canonicalized under the byte rule (floating-point number)
   * - 4
     - invalid JSON / not an object

A.4 Self-test vectors
---------------------

The check ships with seven vectors. Expected output (verbatim):

.. code-block:: text

   $ python act_content_check.py --selftest
   [PASS] valid                    exit=0 expected=0  act-content binding satisfied
   [PASS] substituted-act          exit=2 expected=2  binding mismatch: record does not bind the act content it presents
   [PASS] uuid-only                exit=1 expected=1  assignable label only (uuid) is not act-content binding
   [PASS] missing-principal        exit=2 expected=2  act is missing act-describing field(s): principal
   [PASS] class-level-placeholder  exit=2 expected=2  act value is a class-level placeholder; instance-level values are required
   [PASS] float-value              exit=3 expected=3  floating-point value cannot be canonicalized under the byte rule
   [PASS] reordered-fields         exit=0 expected=0  act-content binding satisfied
   SELFTEST OK (7 vectors)

The vectors cover: a valid record, a substituted act, an assignable label
only, a missing field, a class-level placeholder, a floating-point value, and
a reordered-field input. They do not prove determinism or distinguishing
beyond the cases shown; those follow from the byte rule and the digest, and
can be tested independently.

Annex B — Reproducibility and its current limits
================================================

B.1 Public location
-------------------

The source, the sample record and the expected output are published together
with this filing at:

.. code-block:: text

   https://github.com/zhaoxinghua09-cell/fgtida-paris-input-2026

The immutable reference for this filing is the tag ``v1.0``. Files:

- ``act_content_check.py`` — the check (single file, standard library only);
- ``record.json`` — the sample record used in Annex A;
- ``expected-output.txt`` — the captured output reproduced above.

B.2 Environment
---------------

The reported runs were executed offline with Python 3.13, standard library
only, no network dependency, no installation step. The byte rule uses Unicode
code-point order for keys and admits no floating-point numbers, so a conforming
implementation in another language can reproduce the same digest.

B.3 What is reproducible
------------------------

- **Method** — the property, the normalization and the invariants are stated
  in Chapter 4 and implemented in one file.
- **Command** — one command, given above.
- **Output** — the expected stdout and exit codes are reproduced verbatim.

A reader can therefore re-run the check and verify the claim "this record
satisfies the property" without asking the author.

B.4 Current limits (stated, not hidden)
---------------------------------------

- The property has **not** been validated by an independent third party. It is
  offered for the working group to test.
- The check detects substitution against a pinned binding only; it does not
  establish record authenticity. The two preconditions in Chapter 4 are
  required for that.
- The check covers the property only. It does not evaluate the decision value,
  authorization validity or evidence quality (themes#42/#43), execution
  identity, or TOCTOU.
- The minimum set of act-describing fields is this document's proposal; the
  working group may extend or replace it.
- The check is a property check on a record, not a policy; a passing result is
  not a certification, an endorsement or a regulatory acceptance.
