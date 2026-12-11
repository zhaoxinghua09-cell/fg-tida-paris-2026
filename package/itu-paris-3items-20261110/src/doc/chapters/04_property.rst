Proposed property: act-content binding
======================================

This chapter states the property precisely enough to be checked. It is a
property of a *record*, not a protocol, and it does not prescribe an
implementation.

Preconditions
-------------

The property has two preconditions that belong to the surrounding system, not
to the check. They are stated here because without them the property does not
close the substitution gap:

1. **The binding is fixed at decision time.** The digest is written when the
   decision is made, before the act executes.
2. **The record is protected.** The record is signed, or held in an
   append-only store, so that the act and the binding cannot be rewritten
   together.

If both an act and its digest can be rewritten by the same party, that party
can compute a new matching digest and the check will pass. The check detects
substitution *against a pinned binding*; it does not establish record
authenticity. This is stated rather than assumed, because the difference
matters to anyone deploying the property.

Definition
----------

A decision record satisfies **act-content binding** if and only if all four
conditions hold:

1. the record contains the act-describing fields of the act it decided, at
   minimum: ``action``, ``resource``, ``parameters``, ``principal``,
   ``audience``;
2. the record contains a binding value computed as a digest over the
   normalized form of those fields;
3. a verifier recomputes the digest from the fields the record presents and
   the values match;
4. an assignable label alone — for example a random UUID — is not accepted as
   a binding.

The minimum field set is a starting point. The Focus Group may extend it; the
property is about *the fields the FG agrees describe the act*, not about this
particular list.

Normalization and byte rule
---------------------------

A digest is only reproducible if its input is. The normalization is therefore
part of the property.

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Rule
     - Meaning
   * - Keep act-describing fields only
     - action, resource, parameters, principal, audience (or the FG's agreed
       set); nothing else enters the digest.
   * - Instance-level values
     - values identify the instance: a concrete resource identifier, a
       concrete principal and audience. Class-level placeholders such as
       ``*``, ``any`` or an empty parameter object are rejected by the check.
   * - Byte rule
     - UTF-8 JSON object, keys in Unicode code-point order, no insignificant
       whitespace. Strings, integers, booleans, null, arrays and objects are
       admitted; floating-point numbers are rejected, because their rendering
       differs between languages.
   * - Excluded fields
     - ``outcome``, ``consulted`` and ``decided_at`` are decision attributes,
       not act content; they are outside the digest by design (see Non-goals).
   * - Absent field fails
     - a missing act-describing field is a failure, not an empty string.

Invariants
----------

.. list-table::
   :header-rows: 1
   :widths: 26 74

   * - Invariant
     - Statement
   * - Determinism
     - the same normalized act yields the same digest on every conforming
       implementation of the byte rule;
   * - Distinguishing
     - two acts differing in any act-describing field cannot yield the same
       digest (under the collision resistance of the chosen digest);
   * - Non-substitutability
     - a record carrying only an assignable label (UUID) does not satisfy the
       property, because the label does not bind the content.

Non-goals
---------

The property deliberately does not cover:

- **record authenticity** — the preconditions above cover it; the check does
  not;
- **the decision value** — ``outcome``, ``consulted`` and ``decided_at`` are
  decision attributes, not act content. If the FG wants the decision value
  itself bound, that is a separate property, and this document does not claim
  it;
- **execution identity** — who or what executed the act;
- **TOCTOU** — whether the act changed between decision and execution (a
  separate control; acts already under way remain open on themes#60);
- **authorization validity** — whether the decision was right (see themes#42
  and themes#43 for evidence grading and verdicts);
- **evidence quality** — the property checks that the record binds its act,
  not that the evidence behind the decision is strong;
- **storage or reconstruction format** — the property is format-neutral.

Why a digest and not a schema
-----------------------------

A schema can require a field to exist; it cannot ensure that the field
describes *this* act rather than a class of acts. A digest over the normalized
content is the smallest construct that turns "the record names the act" from a
formatting rule into a checkable statement. It is also implementation-neutral:
any digest with collision resistance works, and the choice is left to the
drafters.
