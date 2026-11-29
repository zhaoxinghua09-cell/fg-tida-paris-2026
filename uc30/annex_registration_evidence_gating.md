# Annex (one page) — three coordination terms already used in the eleven contributions

**Status:** for discussion. No adoption, no new framework, no certification is requested.
**Purpose:** the eleven contributions already use three words for three different questions. This annex names them once, so a reader does not have to infer the split from eleven documents.

## 1. The three terms, defined narrowly

| Term | Question it answers | What makes it hold | Where it appears in the submitted set |
|---|---|---|---|
| **Registration** | *Who is on the roster, and under which root?* | a published roster root; every producer and grantee resolves to a member | WG0-002 (glossary), WG1-001 (coordination terms), WG2-001 (actor definition), a22 (stage 1), INCUBATION-004 (registry lookup) |
| **Evidence** | *What was claimed, by whom, against which version, and can it be recomputed?* | claim + source; state version; artefact hash in a committed batch | WG0-002, WG1-001, WG1-005 (silent failures), WG0-001 (requirements), d4 (two axes), a22, c45, INCUBATION-004, UC30 (per-check record) |
| **Gating** | *Does the authority in force, for this scope, allow this act — and can it refuse?* | scope present; scope covers the act; authority current; refusal is a recorded outcome | WG0-002, WG1-001, WG2-001 (gate record), WG0-001, c45 (a gate must discriminate), UC30 (three outcomes) |

## 2. Why these three and not a new vocabulary

Each is already load-bearing in at least six of the eleven submissions; none is introduced here for the first time. The annex does not rename anything in the filed documents and does not ask the group to adopt labels — it only shows that the split is already present, and that a record which answers all three is checkable without contacting the producer.

## 3. What the split buys, concretely

- **Registration** makes "who produced this" decidable without a directory call.
- **Evidence** makes "what was claimed and on what version" decidable without the producer's private state.
- **Gating** makes "was it allowed, at that scope, at that time" decidable, and makes refusal a first-class outcome rather than an absence.

A record missing any one of the three degrades to a different failure: unregistered → inconclusive; unevidenced → unverifiable; ungated → a filter that cannot refuse.

## 4. Boundary

- Submitted is not adopted; this annex asserts no group decision.
- No organisation is represented; the author is an individual expert.
- Where a filed document uses the author's own terminology, that terminology is the author's, not a proposal for the group's glossary. The three terms above are the neutral rendering.

---

*One page. Companion: `uc30/COMPLETION.md` (what is built and re-runnable), `SOURCES.md` (citations), `RUNBOOK.md` (one command to re-run).*
