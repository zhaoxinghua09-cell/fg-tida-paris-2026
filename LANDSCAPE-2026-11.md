# Landscape update — what changed around us, 2026-11-29

> Scope: work published or updated in 2026 that bears on the same object as our eleven items — an agent action, its evidence, and the authority behind it. Five links were re-fetched on 2026-11-29 from the home machine (200); two Zenodo records could not be resolved from here (DNS) and are recorded as such, not as verified.

## 1 What appeared

| Work | What it says | Where we already stand | What we lack |
|---|---|---|---|
| **draft-chueayen-attestation-receipts-05** — Enforcement Attestation Receipts for AI Inference and Agent Action Decisions ([txt](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-05.txt)) | A consumed or expired approval MUST be refused and the refusal recorded as **BLOCKED**; an approval made under one policy version MUST NOT allow an action under a changed version; approvals expire in minutes | Our role: one not-evaluated blocks a pass; grant currency and scope coverage are named checks | **Consumption** (one-shot approval) and **policy-version binding** are not among our 12 checks |
| **NIST — 10 principles for AI agent identity and authorisation** (Nov 2026, [summary](https://www.biometricupdate.com/202611/nist-sets-10-principles-for-ai-agent-identity-and-authorization), [second account](https://www.secureworld.io/industry-news/nists-10-tenets-agentic-ai-identity)) | Distinct agent identities, limited delegation, revocable permissions, independent audit trails, human-in-the-loop thresholds, deterministic access decisions, immutable evidence | Our two axes (what was demonstrated / who accepted it) and the gate record | No mapping of our 12 checks to the ten principles; no statement on determinism vs probabilistic signals |
| **draft-noa-scitt-ai-agent-receipt-01** ([txt](https://www.ietf.org/archive/id/draft-noa-scitt-ai-agent-receipt-01.txt)) | Action receipt with explicit non-claims; signer-relationship vocabulary; 17-row self-reported gap table | We adopted the non-claim discipline and the gap-table form (`our-gaps`) | Their vocabulary of independence is still finer than ours |
| **KYA-OS trust layer**, donated to DIF TAAWG ([position statement](https://w3c.github.io/ecommerce-for-humans-and-AI-Agents-workshop/position_statement/KYA-OS_Position_Statement.pdf)) | Agent-visible → agent-actionable trust layer for commerce; stewardship moved to DIF | We stay in the verification lane, not the commerce lane | No engagement with DIF TAAWG; our work is not referenced there |
| **Tracekit** — tamper-evident intent-reasoning-action auditing, arXiv 2609.35659 ([abs](https://arxiv.org/abs/2609.35659)) | Records intent, reasoning and action as one tamper-evident chain | Our chain-order and append-only checks cover the action chain | **Reasoning** is not an object in our record at all |
| **PoEP** — proof of execution protocol (Zenodo record 19602435, *unreachable from this machine*) | SHA-256 + signatures + Merkle trees + smart-contract verification | Overlaps our hash-and-verify core | No Merkle inclusion proof of our own |
| **Evidence Integrity and Action-Level Assurance for Generative AI-Enabled Medical Devices** (Zenodo record 23716937, *unreachable from this machine*; answers FDA docket FDA-2026-N-7874) | Action-level assurance written for the medical-device regulator | Same vertical as our twelve device fixtures | No FDA-facing document from us; our device work is engineering, not a regulatory submission |
| **FDA CSU/CSA 2026 guidance and January 2026 CDS guidance** (referenced in [this audit checklist](https://pharmacystandards.org/caidra-examination/section-24-5-deliverable-ai-audit-readiness-checklist/)) | Production-software assurance vs device software; clinician-review test for CDS | Our device scenarios are device-side | No mapping to the 2026 CSU/CSA scope |

## 2 Three things we take, and change

1. **Consumption** becomes a named gap, not a silent absence: an approval that was already used once must not allow a second action. Recorded as **O13** in `pages/our-gaps.html`; it is a checker change, not a wording change, so it waits for a version bump.
2. **Policy-version binding** becomes **O14**: an approval made under policy v1 must not allow an action under v2. Our `state_version` check covers the record's version, not the policy's.
3. **The NIST ten principles** get a mapping table before any claim about alignment; recorded as **O15**, with the mapping to be published only when it is complete.

## 3 What we do not claim

We do not claim to be ahead of any of the works above. On the axes that matter — standards status, independence vocabulary, regulator-facing documents, reasoning-level audit — we are **behind** several of them, and the table says where. What we can defend is narrower and checkable: eleven submitted contributions, one record schema with three outcomes, twenty-three fixtures that run from one command, and a blind pack whose verdicts can be frozen before the answers are read.

## 4 Sources and their state

Five links returned 200 on 2026-11-29 from the home machine. Two Zenodo records (`23716937`, `19602435`) did not resolve here (DNS); they are recorded in `SOURCES.md` as **unverified landing pages**, with the caveat that a DOI or a citation is not the same as a page we read.
