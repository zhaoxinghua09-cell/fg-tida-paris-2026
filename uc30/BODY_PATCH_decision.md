# No patch needed — a claim on our page was withdrawn

**Status: nothing to send.** This file used to hold a proposed insertion for issue #30, on the premise that our body never states the decision as a question. That premise was wrong. The record is kept so the error is not silently deleted.

## What happened

On 2026-11-29 we compared #30 against six neighbouring cases (#14, #25, #42, #44, #49, #77) and concluded, from a single-line regex, that our body opens the Requirements section without a decision sentence. The same regex also said #49 lacked one.

Reading the bodies again with a line-wrapped match disproved both:

- **#30**, character **2,134**: `**Decision required** *(at the moment the agent acts, what does the party on the receiving end have to decide? Write it as a question)*: "May this manufacturer's agent-produced compliance artefact be accepted into the regulatory record as evidence produced under valid, traceable authority?"`
- **#49**, character **1,797**: `Decision required: May this agent instance perform this specific transaction, for this patient, with this recipient, data set, purpose and time window…?`

All seven cases in the comparison ask the question. Where they sit, read off the same bodies: #42 at 1,488 · #14 at 1,684 · #77 at 1,715 · #25 at 1,719 · #49 at 1,797 · #30 at 2,134 · #44 at 13,556.

## What survives from the original observation

A cosmetic point only, smaller than the first version implied: our sentence sits later than the others and inside the template's own bracketed instruction, so a reader meets the bracketed text first. That is a layout preference, not a missing element. No edit to the posted issue is proposed.

## Where the correction is recorded

- `UC30_vs_neighbours.pdf` — box "Corrected the same afternoon", and a column removed because it distinguished nothing.
- The lint that caught it: `uc_lint/lint_uc_template.py --self-test`, whose assertions now pin `has_decision_question` for #30 and #14.
- Root page row for use case 30, reworded to say the gap was not real.

A page that claims a gap and then finds the gap was in its own reading is worth more than a page that quietly changes its mind.
