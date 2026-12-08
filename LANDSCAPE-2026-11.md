# Landscape update — what changed around us, 2026-11-29

> Scope: work published or updated in 2026 that bears on the same object as our eleven items — an agent action, its evidence, and the authority behind it. Five links were re-fetched on 2026-11-29 from the home machine (200); two Zenodo records could not be resolved from here (DNS) and are recorded as such, not as verified.

## 1 What appeared

| Work | What it says | Where we already stand | What we lack |
|---|---|---|---|
| **draft-chueayen-attestation-receipts-05** — Enforcement Attestation Receipts for AI Inference and Agent Action Decisions ([txt](https://www.ietf.org/archive/id/draft-chueayen-attestation-receipts-05.txt)) | A consumed or expired approval MUST be refused and the refusal recorded as **BLOCKED**; an approval made under one policy version MUST NOT allow an action under a changed version; approvals expire in minutes | Our role: one not-evaluated blocks a pass; grant currency and scope coverage are named checks | **Consumption** (one-shot approval) and **policy-version binding** are not among our 17 checks |
| **NIST — 10 principles for AI agent identity and authorisation** (Nov 2026, [summary](https://www.biometricupdate.com/202611/nist-sets-10-principles-for-ai-agent-identity-and-authorization), [second account](https://www.secureworld.io/industry-news/nists-10-tenets-agentic-ai-identity)) | Distinct agent identities, limited delegation, revocable permissions, independent audit trails, human-in-the-loop thresholds, deterministic access decisions, immutable evidence | Our two axes (what was demonstrated / who accepted it) and the gate record | No mapping of our 17 checks to the ten principles; no statement on determinism vs probabilistic signals |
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

We do not claim to be ahead of any of the works above. On the axes that matter — standards status, independence vocabulary, regulator-facing documents, reasoning-level audit — we are **behind** several of them, and the table says where. What we can defend is narrower and checkable: eleven submitted contributions, one record schema with three outcomes, fifty fixtures that run from one command, and a blind pack whose verdicts can be frozen before the answers are read.

## 4 Sources and their state

Five links returned 200 on 2026-11-29 from the home machine. Two Zenodo records (`23716937`, `19602435`) did not resolve here (DNS); they are recorded in `SOURCES.md` as **unverified landing pages**, with the caveat that a DOI or a citation is not the same as a page we read.

**Re-fetched 2026-12-09 from a different machine and a different network** (a cloud host, no proxy, no cache). All **27** links cited in §1, §5 and §6, plus the six on `pages/peers-matrix.html`, returned **200** — the landscape is still pointing at pages that a reader can open. The Zenodo block persists, but the reason code changes and that matters:

- `doi.org/api/handles/…` returns **200 / responseCode=1** for both DOIs — the identifiers resolve.
- `zenodo.org` itself returns **403 with a challenge page (763 bytes)** — for both DOI redirects, for the six record landing pages, and for `zenodo.org/api/records/…`.

So: the records are **not missing**, they are **blocked to this class of client**. On 2026-11-29 we wrote DNS because DNS was the failure here; the honest generalisation is "the landing page has never been read by us from any machine", and a 403 is not a resolution of that. Recorded as unverified in `SOURCES.md`, unchanged, with the reason corrected.

## 5 Second pass, same day: six more that arrived in November 2026

| Work | What it says | Where we stand | What we lack |
|---|---|---|---|
| **OpenID Foundation — Agent Auth (AAuth) Working Group**, announced 2026-11-24 ([announcement](https://www.openid.net/announcing-the-agent-auth-aauth-working-group/)) | Agent identity with proof of possession on every request, no pre-registration and no shared secrets; separate person identity | Our gate record carries "on whose authority", not a proof-of-possession binding at request time | **No AAuth-compatible binding** between an action and a live possession proof |
| **draft-sharif-openid-agent-identity** ([datatracker](https://datatracker.ietf.org/doc/draft-sharif-openid-agent-identity/)) | Agent identity claims for autonomous agents, scope strings such as `payments.transfer.initiate` | Our `scope_covers_act` check asserts scope coverage generically | No mapping to a concrete claims vocabulary or scope syntax |
| **in-toto predicate: EvaluationResult v1** ([councilof.ai](https://councilof.ai/attestations/evaluation-result/v1/)) | The signed outcome of one evaluation run over a named system, with a frozen subject | Same object as our evidence receipts, in the dominant attestation ecosystem | **We emit no in-toto predicate**; our receipts are ours alone |
| **DIF KYA-OS Task Force** ([DIF blog](https://blog.identity.foundation/kya-os/)) | KYA-OS renamed and stewarded inside DIF's Trusted AI Agents WG | — | No participation, no reference |
| **ISO/IEC 42001 for AI agents — what auditors ask for** (2026, [Arthur](https://www.arthur.ai/column/iso-42001-ai-agents-auditor-evidence)) | An agent with tool access and autonomy stretches the AIMS boundary; clause 4.3 scoping becomes the hard part | Our device fixtures are engineering evidence, not AIMS artefacts | No mapping from our records to 42001 clauses |
| **EU AI Act GPAI enforcement since 2026-08-02** ([Taylor Wessing note](https://www.taylorwessing.com.cn/de/insights-and-events/insights/2026/08/gpai-obligations-under-the-eu-ai-act), *unreachable from this machine on 2026-11-29*) | GPAI obligations now enforced through Arts. 88–94 | Not addressed | No statement on whether our scheme helps a GPAI provider |

### What changes in our own materials because of the second pass

- **O16** (new): no AAuth-style proof-of-possession binding — recorded, not fixed.
- **O17** (new): no in-toto `EvaluationResult` emission — the cheapest interoperable win, and it is not done.
- **O18** (new): no PCCP-scope mapping for device AI, now that the AI-specific PCCP guidance is final (Aug 2025) and the general one is still a draft ([summary](https://meddeviceguide.com/blog/fda-predetermined-change-control-plan-pccp-ai-ml-guide)).

**None of these is a wording problem.** Two are interoperability gaps (AAuth, in-toto), one is a regulatory-scope gap (PCCP). They are listed so the next version starts from the true edge, not from the sentence we wish were true.

## 6 Third pass: the evaluation-and-attestation lane is getting crowded

| Work | What it adds | Where we stand | What we changed or recorded |
|---|---|---|---|
| **agent-evidence-vectors** (Zenodo 23289601, v0.17.7, 2026-10-10; *landing page unreachable here*) | Execute-and-attest: the consumer recomputes the outcome from bytes, instead of trusting a producer's verdict | Our checker is execute-and-attest for records, but our receipts assert the verdict | No change; recorded as a gap family, not a single row |
| **Agent Passport System (APS)** [draft-pidlisnyi-aps-04](https://datatracker.ietf.org/doc/html/draft-pidlisnyi-aps-04) | Per-record fulfilment codes (`FULFILMENT_ACCEPTED`, `…_SCHEMA_INVALID`, `…_NOT_BOUND_TO_BOUND`, `…_OUTCOME_NOT_FULFILLED`, `…_NOT_YET_ATTESTED`, `…_NOT_APPLICABLE_TO_KIND`) | Our 17 checks carry 11 reason codes, not a fulfilment vocabulary | Recorded: our codes are not alignable as published |
| **Open Action Record (OAR)** [draft-malhotra-scitt-oar](https://datatracker.ietf.org/doc/draft-malhotra-scitt-oar/) (Nov 2026) | Authority, approval and outcome evidence for agent actions, in SCITT | Same object, SCITT-native | Recorded: we are not SCITT-native |
| **eio-agents** ([PyPI 0.8.4](https://pypi.org/project/eio-agents/0.8.4/)) | Evaluation claim schema with per-claim predicates and quoted evidence | Overlaps our claim→evidence mapping | Recorded |
| **Epistemic Continuity** (Zenodo 23897026, 2026-11-02; *unreachable here*) | SSCAR set beside EU AI Act Art. 12, NIST AI RMF, ISO/IEC 42001 | Our compliance mapping is thinner | Recorded |
| **W3C AI-agent memory interop list** ([2026Nov/0001](https://lists.w3.org/Archives/Public/public-ai-agent-memory-interop/2026Nov/0001.html)) | "Absent evidence must not read as a pass"; retention under 21 CFR 820 / ISO 13485 4.2.5 | Our core rule, independently stated on a W3C list | **Quoted**: the closest external echo of our position we have found |

### What changed because of the third pass

- **O17 moved from "not done" to "partial"**: `uc30/export_evaluation_result.py` now emits an in-toto Statement v1 with the published `EvaluationResult/v1` predicateType, a full 40-hex pin, item-set digest, `establishes`, and canonical bytes; self-test 3/3, plus a three-verdict reader (`uc30/verify_eval_result.py`, 9 local vectors) and both wired into the pack as suites 12 and 13. The predicate **field set is not claimed conformant** — the schema package is not publicly hosted, and saying otherwise would repeat today's W3C mistake in a new place.
- The predicate's own three verdicts (`VALID` / `INVALID` / `UNCHECKABLE`) are worth borrowing for our receipt vocabulary: `UNCHECKABLE` decided first is exactly what our "not evaluated blocks a pass" means.

## 7 What their verification contract teaches us (read, then applied)

The Council of AI publishes a full how-to-verify ([HOW-TO-VERIFY.md](https://councilof.ai/signed/HOW-TO-VERIFY.md), fetched 200, 2026-11-29). Five rules in it are worth copying, and one of them we had already: absence must not read as a pass.

1. **Three states, never two.** `VALID` / `INVALID` / `UNCHECKABLE`, and `UNCHECKABLE` is decided before anything else runs. An unresolvable key or a refused fetch must never be reported as `INVALID` — "could not check" and "forged" are different facts. Our `verify_eval_result.py` now does exactly this (nine local vectors, including a truncated pin).
2. **A verifying signature says nothing about revocation now.** Offline verification is a computation over the parameters you hold; whether the key is still valid is a fact about the present. Any verdict we republish must state the date its parameters were fetched.
3. **Pin the key from the issuer's DID, not from the artefact.** A card carrying its own key proves only self-consistency. We have no DID and no key, which is why our statements are recorded as unsigned (O19) rather than dressed up.
4. **Canonicalisation is a trap with two rules.** Their estate has artefacts under CPython `json.dumps` (Rule A, `0.0`) and under JavaScript/JCS (Rule B, `0`); applying the wrong one reports an intact chain as broken — 117 of 335 cards. Our statements are Python-canonicalised and self-consistent, and we say which rule we use.
5. **A 403 is not an invalid card.** Their CDN refuses the default Python user-agent, and their rule is: report `UNCHECKABLE`, never `INVALID`, never a guessed number. This is the same shape as our weather on the day we could not resolve Zenodo.

**Blocked, stated plainly:** the 33-vector conformance corpus (`047d2693…`) and the predicate schema are not in the public tree we can enumerate, so **O17 stays partial** — spec-shaped, self-tested, not conformant. We will not call it conformant without running that corpus.

## 8 What is not obtainable, and one set that is

- The EvaluationResult conformance corpus (`047d2693…`, 33 vectors) and its schema package are **not in the public tree**: the Council of AI repository (`CSOAI-ORG/councilof-ai`, branch `master`, 56,597 files) contains no `gspc-card-verifier` path, and the specification page itself says the package is not publicly hosted. **O17 therefore stays partial**; we will not call the emitter conformant.
- One runnable set does exist in that tree and is worth reading: `docs/ietf/measurement-capsule-01/test-vectors/` — `vectors.json` plus `check_vectors.py` (a generator and a checker). It is a different object (measurement capsules, not evaluation results), so it does not close O17, but it is the shape of a conformance kit we could mirror for our own statements.
- Their estate also publishes a full verification recipe with the failure modes we adopted in section 7 (three states, revocation-as-present-tense, two canonicalisation rules, 403-is-not-invalid).

## 9 Peer evidence that the rollback boundary is real (2026-11-29)

In the W3C AI Agent Memory list, the ALAYA-999 project (use case 2026Nov/0021) reports that the R5/R7 exchange about
the rollback boundary prompted them to test the same question, that they reproduced the failure — a restored older
memory state passed to a simulated model while its Ed25519 test signature still verified — and that they fixed it so
the current state reaches the model and the older restored state is blocked before delivery, with a missing or
mismatched reference also blocking delivery. Their published memory and trusted reference agree on sequence 110 and the
same SHA-256 digest. They state the deployment assumption we raised: the trusted reference must remain protected and
outside the memory backup being restored.

Their words: the exchange *prompted* them to test it. That is a peer confirming the boundary is worth testing, not a
peer adopting our schema, and we record it that way. [PR #21](https://github.com/cesaragliardi-creator/alaya-999-public/pull/21)

## 10 A question on the AAF thread that is exactly our problem (2026-11-29)

The W3C "Accountable Agents Framework (AAF)" thread carries a question from Alan Karp that lands on the same join we
have been building: *"If you don't know the delegation parent for revocation, how do you know that the delegation is a
subset of the delegator's permissions?"*

Our answer, stated as a rule rather than an opinion:

1. A subset claim is only checkable against the parent link. If the parent cannot be resolved, the claim is **not
   evaluable** — and "not evaluable" must not be reported as "denied". That is the same three-state discipline we
   adopted for evaluation results (section 7) and the reason our UC30 checker separates `NOT EVALUABLE` from `FAIL`.
2. The subset check itself is mechanical: every `delegation[].scope` element must appear in `mandate.scope`
   (`device_family`, `artefact_types`), and the checker names the first element that does not. That check ships in
   `uc30/check_uc30.py` and is exercised by `fx_lc_*` / `fx_eco_*` fixtures.
3. Revocation is a property of the present, not of the signed bytes: knowing the parent does not tell you whether the
   parent is still valid now. A receipt that verifies says nothing about revocation state (section 7, rule 2).

Status: **sent 2026-11-29 22:56 to `public-agentprotocol@w3.org`.** The address came from the quoted original in Larry Lewis's reply (his `Cc` line); our own copies carried no `To`/`List-Id`, so it was not guessable from the headers we held. Earlier note, kept for the record: it should not be sent blind. Our copies carry no `To`/`List-Id` header, so the list address is not
recoverable from the mail itself; guessing it would either bounce or land in the wrong group. The reply stays drafted at
`reports/fg-tida-pack/emails/email-aaf-subset-question.md` until the address is confirmed. Parallel threads on delegation
revocation do exist on `public-credentials` ([example](https://lists.w3.org/Archives/Public/public-credentials/2026Jan/0129.html)),
which is where we would look first.

## 11 SCITT receipts MMR profile: what moved in -01 (2026-11-29)

The SCITT list carried a note that `draft-ietf-scitt-receipts-mmr-profile` is at -01, with the diff against -00 at
<https://author-tools.ietf.org/iddiff?url2=draft-ietf-scitt-receipts-mmr-profile-01>. No question was asked; it is a
pointer. Recorded because it is the profile our in-toto emission would sit next to (section 6), and because the MMR
profile is the one that would let a UC30 batch commit be witnessed without us operating a log.

We are not claiming to implement it. The emitter produces an in-toto Statement, unsigned (O19), and says so.

### The open question on the AAF thread, and the answer we would give (not yet posted)

Tymofii Pidlisnyi asked the group: *when an individual authorization is revoked while the agent's registration
remains active, does that also revoke the authority inherited by its sub-agents?*

Our answer, held for the next day because we posted on this thread once already (one post per recipient and subject
per 24 hours is our own rule):

1. **Registration and authorization are different objects.** Revoking an authorization must not silently revoke the
   registration, and revoking the registration must not silently leave child authority running. A model that has only
   one of the two cannot say which happened.
2. **Inherited authority derives from the authorization, so it stops when the authorization is revoked** — but the
   record has to say *when* it learned that. Revocation is a fact about the present (section 7, rule 2); a verifier
   that never fetched the revocation state has not revoked anything, it has merely not looked.
3. **The cascade needs an owner.** Either the issuer cascades on revocation (and child verifiers receive a signal) or
   the verifier walks the parent chain at decision time (and must then treat an unresolvable parent as `UNCHECKABLE`,
   not as `denied`). Naming which one is the missing sentence in AAF.

His nine runnable cases are author-produced, at `aps-conformance-suite/tree/55957c3/candidates/aeoess-aaf-ag3-rv2`, and
he says so himself. We record that as an author-produced set, not as independent validation.
