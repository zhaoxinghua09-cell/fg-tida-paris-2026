# Word-by-word speaker script · 7.5 minutes, five parts (final)

> Basis: the WG0 chair structure recorded in Muse channel reply `_133` (2026-11-25 23:14); P4/P5 updated 2026-11-26 under three review notes. **7.5 minutes is a hard ceiling.**
> Measured (script word count): **1,040 words in the main body** (P1–P5), plus 90 in P6. At 150 wpm the main body runs about **6:56**; at 140 wpm about **7:26**. P6 is used only if you finish before 6:50; otherwise omit it — either way it stays inside the 7.5-minute hard limit.
> Factual boundary: everything comes from `FG-TIDA/use-cases#30`; no new claims, no numbers without a first-hand source.

## Timing (measured word counts)

| Part | Slide | Words | Seconds (@150wpm) | Cumulative |
|---|---|---|---|---|
| Opening | P1 | 91 | 36 | 0:36 |
| 1 · one sentence + failure mode | P2 | 150 | 60 | 1:36 |
| 2 · the scenario | P3 | 299 | 120 | 3:36 |
| 3 · why it matters | P4 | 267 | 107 | 5:23 |
| 4 · three landing points + one term | P5 | 233 | 93 | 6:56 |
| 5 · Q&A backup (only if finished before 6:50) | P6 | 90 | 36 | 7:32, or 6:56 if omitted |

## P1 · Opening (0:37)

Good morning. I am Steven Zhao, an independent expert. This is use case 30, filed in the WG0 use-cases register. It is a Health-sector case, cross-border between the EU and the US: an agent team carries out regulated medical-device compliance work, and the question I want to put to this group is what an auditor can rely on afterwards.

Put more sharply: the question is not who the agent is. It is whether a relying party can establish that this agent may perform this specific action, under these conditions, at this time.

## P2 · 1 | one sentence + failure mode (1:37)

In one sentence: the agent team produces compliance artefacts — a change-impact assessment, a post-market surveillance report, evidence collected for a submission — and a regulator later has to verify that each artefact was produced under valid, traceable authority. Today that chain cannot be reconstructed.

The failure mode is not a wrong answer. It is a missing answer. When the record cannot show whether an artefact was produced under a valid mandate, the result is neither a pass nor a fail; it is inconclusive. And inconclusive gets rounded into a pass, because human review sees a plausible document and approves it. Nothing in the artefact says which checks were run, and nothing says which could not be.

Identity is not authority, and authority is not evidence. The record has to carry all three, or the relying party is guessing.

That rounding is the thing I would like this group to make expensive.

## P3 · 2 | the scenario (3:37)

Four actors. The manufacturer is principal and deployer. The agent team is a lead agent plus task agents, one role per workflow step. The regulatory auditor is the relying party. And an attestation service records the authority grants and the evidence-generation events.

Three mandates hold this together, each under its own regime. The manufacturer's compliance owner grants the lead agent the right to run the change-impact assessment for a designated device — EU MDR and FDA's quality-system regulation. The lead agent grants task agents the right to produce specified evidence artefacts inside the workflow scope, and that scope is set by the manufacturer's own quality-system procedures. The third grant is on the receiving side: the manufacturer lets the auditor inspect authority records and evidence events, under MDR Annex IX and ISO 13485 audit requirements.

Where it breaks: three delegation hops, each able to change the scope that later matters. One hop changes the workflow scope; another changes the evidence set, because a task agent may be authorized for a different device family than its lead; the last changes the audience, because the auditor sees only a subset of what the manufacturer holds. Each change is legitimate; what is missing is the link between hops, as it stood at the time. The action is consequential and irreversible, because the artefact becomes legal evidence — a verdict given once is not a draft. And it crosses jurisdictions, so the same record has to be consumable by two regimes.

What exists today is four facts in four places: identity in an IAM system, the mandate in a signed document, the process state in document control, the evidence events in logs. What does not exist is one record that binds the four, and that a relying party can verify without access to the producer's private state.

## P4 · 3 | why it matters (5:05)

Today's mitigation is human review of every artefact, system logs without cross-agent authority semantics, and manual reconstruction after the fact. That is slow, partial, and not reproducible by a second party — and reproducibility by a second party is exactly the test for reliance.

The consequence is not one bad document: every later question about that artefact — a notified-body question, an inspector sample, a corrective action — restarts the reconstruction, in two regimes that ask for it in different shapes. That cost recurs: people re-reading documents to rebuild a chain that was never recorded.

I want to be exact about the evidence grade. This use case is a scenario drawn from regulated practice. It is not a documented incident, and it is a pilot, not a deployment at a manufacturer. Two documented regulator cases exist in adjacent practice — a drug cGMP warning letter in April 2026, where AI-produced records were the finding, and GxP responses about AI-generated content in June — and neither is a device agent-team incident. I cite them for the pattern, not as this case. I am not claiming an incident I cannot show, and I am not claiming that a system already works. What I do claim is narrower and checkable: that the four facts exist in the manufacturer's systems today, and that the binding between them does not.

The stake is the one I said at the start. In a safety context, the failure we cannot see is an inconclusive that reads as a pass. Human review cannot fix that, because the reviewer is looking at the document, not at the record of what was checked.

## P5 · 4 | three landing points, one term (6:44)

This case asks the group to place four facts where the group already works. It is not an adoption request.

The mandate belongs with WG2: stable identity, version, and per-hop attenuation, so a later change of scope cannot be read back into an earlier artefact. The state question belongs with WG1: what a relying party can verify, and how fresh that verification is — which is why the record names the state it was compared against, not only the state at production. The outside view belongs with WG1 as well, because a second party can only exist if the producer's private state is not required. And the words "not evaluated" belong in D1/D2 as a term: an outcome, not a silence.

That last one is worth naming precisely. If naming the unevaluated checks is optional, an implementation under schedule pressure omits exactly the field that makes the record honest, and the omission leaves no trace. A term makes the gap countable across dossiers; a footnote does not.

If the group takes one sentence from this session, take this: silence must never become a pass. A verifier that cannot see a gap will read it as success, and in a regulated workflow that is the failure mode with a safety cost.

The full text — five requirements, seven checks and the metric — is in use-cases 30, sections 5 and 6, and the contribution filed today carries the revision.

## P6 · 5 | Q&A backup (0:36; add if fast, drop if slow)

Three answers I keep short. "Is this just logging?" — logs record what a system did; this record answers what a relying party may rely on, and it has a slot for "not evaluated". "Is it deployed anywhere?" — no; it is a pilot, and I claim no independent validation. "Whose regime does it follow?" — neither one alone; EU MDR documentation and FDA evidence both have to be able to consume it.

Thank you. I am happy to take questions, and the filed case is open for comment in the use-cases repository.

## Before you speak (three hard rules)

- [ ] In P4, "scenario, not a documented incident" and "pilot, not a deployment" must be read as written, and not softened under questioning (`_133` instruction 3)
- [ ] No percentage, duration or sample size appears anywhere without a first-hand source
- [ ] Time it: 6:56 at 150 wpm, 7:26 at 140 wpm; if the chair raises a card, jump to the last sentence of P5 and drop P6





