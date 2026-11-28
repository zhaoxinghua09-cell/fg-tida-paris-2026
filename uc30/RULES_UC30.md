# Two rules this case was missing — proposed wording, not agreed text

Both are written here as candidate sentences for use case 30. They are not normative, not agreed with the
group, and not part of any deliverable. Their only purpose is to make two gates answerable instead of blank.
If a reviewer rejects the wording, the gate goes back to blank — that is the correct outcome, not a failure.

## R1 — stopping rule (for Q4)

> Work closes when either every applicable gate has an evidenced input, or the declared window has run out
> — 72 hours from the first reviewer request for a documentary check, five business days for an escalation
> that needs an authority answer. At closure, anything unresolved is recorded as an irreducible unknown
> with a named owner; it is never averaged into a pass.

Why it is written this way: the failure this rule prevents is a run that never closes and therefore never has
to say "we do not know". A deadline plus an explicit "unresolved" bucket is the minimum that makes the
difference between obtainable knowledge and irreducible uncertainty visible.

## R2 — admissibility test (for Q3)

> An option counts as a supported option only if every claim it rests on carries four things: an identified
> source, a digest of the bytes relied on, a producer enrolled in the register, and a grant current at the
> moment the option is offered. Missing any one of them makes the option an exploratory candidate, not a
> supported one.

Why it is written this way: "supported" is otherwise a word about how confident the author feels. The four
conditions are all checkable by someone who does not trust us, and three of them are already implemented in
`check_uc30.py` (digest, enrolment, current grant).

## Status of these two

| Rule | Written | Applied in a run | Reviewed by anyone outside |
|---|---|---|---|
| R1 stopping rule | 2026-11-29, us | no | no |
| R2 admissibility | 2026-11-29, us | partly, through `check_uc30.py` | no |
