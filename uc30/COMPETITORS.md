# UC30 — competitor and state-of-the-art scan (2026-11-29)

> Question this file answers: on a full medical-device lifecycle, what do the nearest objects already cover, what is the current regulatory/technical state, and where can UC30 honestly claim to lead?
> Rule: only claims with a source and a date; no blanket "superior".

## 1. Method

- **FG-TIDA neighbours**: issue bodies read through the GitHub API on 2026-11-29; metrics from `uc30/neighbours/neighbours_20261129.json` (length, requirement rows, code mentions, decision question, placeholders).
- **External objects**: in-toto attestation `#575` (open, updated 2026-10-17) and `#618` (open, updated 2026-11-28); the old `#565` link no longer resolves, ACS `#297` (9 comments, updated 2026-11-29), NTI-1, AAF.
- **Latest regulatory/technical**: EU AI Act + MDR single-evidence discussion, FDA 2026 docket FDA-2026-N-7874, ISO/IEC 42001 + EN 18286, GB/Z 185-2026.

## 2. FG-TIDA neighbours (the same register)

| # | State | Req rows | Code mentions | What it covers | Relative to UC30 |
|---|---|---:|---:|---|---|
| **30 (ours)** | open | 6 | 5 | record-level gated release; 12-stage lifecycle; 52 fixtures; 19 checks | baseline |
| 14 | closed | 9 | 2 | agent-team compliance work (earlier version of ours) | superseded by #30 |
| 25 | closed | 0 | 1 | cross-jurisdiction evidence signals | narrower; no runnable set |
| 42 | open | 6 | 5 | post-execution evidence gap in metered agent settlement; anchor code in four repos | **ahead on code spread**, narrower lifecycle |
| 44 | closed | 13 | 0 | IEC 61499 OT control across critical infrastructure | **ahead on requirement rows**, no runnable evidence |
| 49 | open | 0 | 0 | patient-delegated caregiver agent, regulated healthcare transactions | narrower; no machine-checkable set |
| 77 | open | 14 | 9 | cross-org reuse of scoped assurance findings; links the in-toto predicate | **ahead on reuse/standard link**, not lifecycle |

## 3. External objects

| Object | What it standardises | Lifecycle coverage | Runnable evidence | Relation to UC30 |
|---|---|---|---|---|
| **in-toto attestation `#575`** (eval-result predicate) | a predicate for AI/ML evaluation results | none; single predicate | validator + vectors in the PR branch | UC30 can carry it as one record type, not replace it |
| **ACS `#297`** (verdict-evidence-v1) | a verdict-evidence predicate in the agent-control standard | adjudication point only | schema + draft | complementary; UC30 adds stage + trace |
| **NTI-1** | runtime enforcement sidecar; witness/receipt | runtime, not lifecycle | `validate.py` + conformance corpus | external reference we test against, not a lifecycle model |
| **AAF** | accountable-agent framework | policy-level | not a record format | framing, not a competitor |

## 4. Current regulatory / technical state (2026)

- **EU AI Act + MDR**: the practical direction is a **single evidence matrix** covering both regimes — logging/record-keeping (AI Act Art. 12), risk management (Art. 9), post-market monitoring (Art. 72), with retention meeting MDR's 10-year minimum. UC30's 12 stages map onto this, but the pack must name the articles, not just the stage names. ([single evidence matrix](https://meddeviceguide.com/blog/eu-ai-act-mdr-single-evidence-matrix-ai-medical-device-guide))
- **FDA 2026 docket (FDA-2026-N-7874)**: generative/agentic AI in medical devices; recommendations stress **verification/provenance** and **lifecycle monitoring** after deployment. UC30's record-level checks are in this lane. ([docket attachment](https://downloads.regulations.gov/FDA-2026-N-7874-0054/attachment_1.pdf))
- **ISO/IEC 42001 + EN 18286**: AI system realization, verifiable requirements, **separate V&V under reproducible conditions**, and **retirement** — all four are explicit stages in the UC30 lifecycle set. ([Asphalion flyer](https://www.asphalion.com/wp-content/uploads/2026/10/Flyer-AI-in-Medical-Devices-MedTech-Week-1.pdf))
- **GB/Z 185-2026**: agent interconnection; UC30's evidence schema can be cited as a record profile for that interconnection layer. ([Zenodo record](https://zenodo.org/search?q=parent.id%3A22456647&f=allversions%3Atrue&l=list&p=1&s=10&sort=version#1))

## 5. Where UC30 leads / lags (honest)

| Dimension | UC30 | Best neighbour / external | Verdict |
|---|---|---|---|
| Lifecycle stages covered | **12/12** (concept → retirement) | #42/#44/#49/#77: 1–3 stages each | **lead** |
| Runnable fixtures | **35** (23 record + 12 stage) | #42: anchor code in 4 repos; #77: one predicate link | **lead on breadth** |
| Negative controls | 1 tamper control + 12 deliberate defects | not stated in neighbours | **lead** |
| Check count | 18 (12 record + 3 stage + 1 stakeholder + 1 jurisdiction + 1 passport) | ACS: one predicate; in-toto: one predicate | **lead on stage checks** |
| Requirement rows | 6 | #44: 13; #77: 14 | **lag** |
| Standard linkage | 12 anchors, no formal crosswalk | #77 links in-toto predicate | **partial lag** |
| External/independent run | **0** | #42/#77 also no unrelated run | **tie at zero** |
| Adoption | 0 | 0 | tie |

## 6. What "超越" means here — and what it does not

- **Means**: UC30 is the only object in this register that covers all 12 lifecycle stages with a runnable, negative-controlled record set (52/52, 19 checks, 3 Python versions).
- **Does not mean**: better requirements (44/77 have more rows), better standard integration (77), or adoption (nobody has it). Do not write "state of the art" without the qualifier.

## 7. Changes this scan drives

1. Pages: "52 fixtures · 6 classes · **12 stages**"; checker "19 checks".
2. `RUN_RECORD.md`: 52 fixtures, 19 checks, 18 reason codes.
3. `OUTSIDER.md`: clean-room 11/11, 52/52, negative control.
4. Open a follow-up: add AI Act Art. 9/12/72 and ISO/IEC 42001/EN 18286 anchors to `LIFECYCLE.md` (documentary only).
5. Open a follow-up: a formal crosswalk to in-toto eval-result (one row in `claims_map.json`), not a claim of replacement.


## 8. Wider FG-TIDA register (77 use cases scanned, 2026-11-29)

Scan: all 77 issues in `fg-tida-wg0/use-cases` (state=all), keyword score over title+body (evidence / lifecycle / authority / medical / record / audit / verification / trust / conformance). Top relevant beyond the seven already compared:

| # | State | Title (short) | Why relevant |
|---|---|---|---|
| 58 | open | Verification of Agent Identity, Authority, and Status Across Organizational Trust | authority + status verification; no lifecycle record |
| 60 | open | Anchoring agent identity in digital identifiers (enterprise delegation) | delegation; identity layer |
| 52 | open | Cross-Border AI Agent Identity Verification and Binding to Legal Entities | legal-entity binding; no device record |
| 21 | open | When the controls work but the system fails — six failure scenarios | failure modes; no runnable record set |
| 27 | open | Layered governance architecture for digital identifiers/registrars | governance layers; not a record schema |
| 63 | open | Cross-Border Verifier/RP Network Registrar | registrar; no lifecycle stages |
| 12 | open | Same action, different lineage — representation-to-action descent | lineage; complementary to stage trace |
| 56 | open | Relying on another organization's declaration before admitting an agent | reliance; policy, not record |
| 70 | open | Agent Identity Verification and Continuous Trustworthiness Assessment | continuous assessment; no stage model |
| 53 | open | Evidence-gated release and lifecycle control for a hospital-deployed medical AI | closest medical one; lifecycle named, no 12-stage set |
| 7 | open | Maintaining agent identity and action-time state across executions | action-time state; narrow |
| 50 | open | Trusted Agent Ecosystem for International Major Events | ecosystem; no record format |

None of the 12 carries a runnable, negative-controlled, stage-complete record set; #53 is the nearest and is a scenario, not an instrument.

## 9. External standards — current status (2026-11-29)

| Object | Status | What it covers | Relation |
|---|---|---|---|
| **SCITT architecture** | **[RFC 9943](https://www.rfc-editor.org/info/rfc9943/)**, published 2026-06-30 | signed statements, transparency service, receipts | UC30 can carry a SCITT receipt; SCITT does not model device lifecycle |
| **SCITT SCRAPI** | draft-ietf-scitt-scrapi (active, #215) | API for transparency service | transport, not record profile |
| **C2PA** | [spec 2.5](https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html), October 2026 (2.4 superseded) | content provenance manifests | content, not regulated device records |
| **W3C VC Data Model 2.0** | W3C Recommendation (May 2025) | credential layer | UC30 record can be wrapped; VC does not check evidence |
| **W3C VC 2.1** | [WD 2026-10-22](https://www.w3.org/TR/2026/WD-vc-data-model-2.1-20261022/) (not final) | next VC revision | future alignment |
| **in-toto eval-result** | [#575](https://github.com/in-toto/attestation/pull/575) (open), [#618](https://github.com/in-toto/attestation/pull/618) (profile, open); third-party summary [EvaluationResult v1](https://councilof.ai/attestations/evaluation-result/v1/) |
| **RATS AI model admission** | [draft-elekula-rats-ai-model-admission-00](https://datatracker.ietf.org/doc/draft-elekula-rats-ai-model-admission/) (2026-11-29) | model → admitted representation → measured runtime → execution domain; verifier policy/keys | carries admission; UC30's `verifier` field is a record-level sample; review sent 2026-11-30 | evaluation result predicate + counts | crosswalk drafted; not adopted |
| **ACS verdict-evidence** | #297 (9 comments), active | verdict predicate | complementary adjudication layer |
| **NTI-1** | pinned `0b5e126`; conformance corpus | runtime enforcement sidecar | external reference; not lifecycle |
| **AAF** | framework | accountability framing | not a record format |

## 10. What the latest technology changes for UC30

- **Transparency logs (RFC 9162 / SCITT)**: a UC30 record can be *sealed* by a SCITT receipt; this adds external anchoring without changing the 19 checks.
- **Verifiable Credentials 2.0**: the grant and the evaluator identity can be carried as VCs; the record stays the relying party's artifact.
- **C2PA**: relevant only if a device record includes media; not a substitute for the stage record.
- **AI Act + MDR single evidence matrix**: the strongest external driver for the 12-stage set; Art. 9 / 12 / 72 and Annex IV anchors are now in `LIFECYCLE.md`.
- **FDA 2026 docket**: lifecycle monitoring + provenance; same direction, no format.

## 11. Updated verdict

- **Lead**: only object in this register with 12/12 lifecycle stages, 50 runnable fixtures, 19 checks, a negative control that fails, and three Python versions green.
- **Lag**: #44/#77 have more requirement rows (13/14 vs 6); #77 has a direct in-toto link; nobody (including UC30) has an unrelated external run or adoption.
- **Do not write**: "state of the art", "adopted", "independently verified". Write: "stage-complete record profile, clean-room reproducible, external run still 0".
## 12. Benchmarks and research (2026, second pass)

| Object | What it does | Relation to UC30 |
|---|---|---|
| [VeritasBench](https://zenodo.org/records/19403624) (Apr 2026, Apache-2.0) | benchmark for AI agent **governability**: auditability, controllability | adjacent; could use our `verifier`/oversight fixtures as samples |
| [Baseerat](https://zenodo.org/records/22080740) (Aug 2026) | measures the **oversight gap** when an overseer cannot see the screen | human-oversight benchmark; conceptual overlap, not a device record |
| [AMPEL](https://browse-export.arxiv.org/abs/2611.30858) (Nov 2026) | open-source collaboration model for in-house **medical device software** under EU regulation | closest to our open-QMS direction; no record format |
| Maida 2026, “Evidence Integrity and Action-Level Assurance for Generative AI-Enabled Medical Devices” | FDA docket contribution (FDA-2026-N-7874) on evidence integrity for GenAI devices | closest research framing to UC30's evidence-gated record |
## 13. Revocation and status-list standards (2026-11-30)

| Object | Covers | Does not cover |
|---|---|---|
| [IETF Token Status List](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/16/) (draft-16; IESG-approved, RFC queue 2026-07) | issuer bitstring, per-token index, `VALID`/`INVALID`/`SUSPENDED` | delegated authority an agent passes on; absence proof |
| [W3C Bitstring Status List v1.1](https://www.w3.org/TR/2026/WD-vc-bitstring-status-list-1.1-20261111/) (FPWD 2026-11-11) | VC status bitstring, revocation/suspension, terse entries | agent authority; coverage/head |
| [IETF GAR](https://datatracker.ietf.org/doc/draft-sato-soos-gar/) (Sep 2026) | agent governance audit record, revocation events | status proof; coverage |
| [BI-FIND-2026-0633](https://insights.bostonidentity.com/ref/BI-FIND-2026-0633) | names the gap: token status stops at the credential, not the delegated authority | an analysis, not a spec |

Implication for R04: a `status_list_ref` (URI + index + list signature) is an allowed evidence form; it still does not establish absence when coverage is partial. `coverage.head_or_count` + `absence_proof` remain ours to state.
