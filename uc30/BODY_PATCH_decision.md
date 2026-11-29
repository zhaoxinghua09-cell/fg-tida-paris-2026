# #30 body patch — one sentence, not yet sent

**Status: written, unsent.** Edits to a posted issue are external writes. Nothing below has been posted; it runs when Steven says so.

## Why

Reading six neighbours on 2026-11-29 (#42, #44, #77 all do this; #49, #25 do not), three of them put the decision in one sentence before any table. Ours (#30) opens the Requirements section directly. A reader arriving from the register has to assemble the question from six requirement rows. #14, the closed earlier version of this case, does state it.

## The insertion

Place after the "Residual gap" paragraph and before `## 5. Requirements`:

> **Decision required:** May this client rely on this batch of machine-produced regulatory evidence for submission, and later, can a regulator confirm which release that batch was gated by — with the authority, the evidence and the authority-check time each named in the record rather than in the vendor's own logs?

Optionally a second line, so the reader knows what an answer looks like:

> An answer is one of: rely (gated, current), rely with conditions (named gap), or not rely (named failure). The instrument in `check_uc30.py` returns exactly these three, and the fixture set shows each.

## What it does not touch

No requirement row is added, removed or reworded. The eleven fixtures and the twelve field checks are unchanged. If the sentence is not wanted, the page still stands — this is a readability patch, not an evidence claim.

## Evidence for the claim that others do this

- #42 body, §2: "**Decision required**: Can a relying party who was not present at settlement time independently confirm what the agent was charged and received, without trusting the gateway's own logs?"
- #44 body, §2: decision stated as a question before the requirements table.
- #77 body, §2: "**Decision required:** Which findings can B rely on for the exact package and stated deployment profile…"

Row-by-row comparison and counts: `UC30_vs_neighbours.pdf`.
