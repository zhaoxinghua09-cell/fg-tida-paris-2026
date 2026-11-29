# UC30 — competitor and state-of-the-art scan (2026-11-29)

> Question this file answers: on a full medical-device lifecycle, what do the nearest objects already cover, what is the current regulatory/technical state, and where can UC30 honestly claim to lead?
> Rule: only claims with a source and a date; no blanket "superior".

## 1. Method

- **FG-TIDA neighbours**: issue bodies read through the GitHub API on 2026-11-29; metrics from `uc30/neighbours/neighbours_20261129.json` (length, requirement rows, code mentions, decision question, placeholders).
- **External objects**: in-toto attestation `#565` (37 comments, updated 2026-11-29), ACS `#297` (9 comments, updated 2026-11-29), NTI-1, AAF.
- **Latest regulatory/technical**: EU AI Act + MDR single-evidence discussion, FDA 2026 docket FDA-2026-N-7874, ISO/IEC 42001 + EN 18286, GB/Z 185-2026.

## 2. FG-TIDA neighbours (the same register)

| # | State | Req rows | Code mentions | What it covers | Relative to UC30 |
|---|---|---:|---:|---|---|
| **30 (ours)** | open | 6 | 5 | record-level gated release; 12-stage lifecycle; 35 fixtures; 15 checks | baseline |
| 14 | closed | 9 | 2 | agent-team compliance work (earlier version of ours) | superseded by #30 |
| 25 | closed | 0 | 1 | cross-jurisdiction evidence signals | narrower; no runnable set |
| 42 | open | 6 | 5 | post-execution evidence gap in metered agent settlement; anchor code in four repos | **ahead on code spread**, narrower lifecycle |
| 44 | closed | 13 | 0 | IEC 61499 OT control across critical infrastructure | **ahead on requirement rows**, no runnable evidence |
| 49 | open | 0 | 0 | patient-delegated caregiver agent, regulated healthcare transactions | narrower; no machine-checkable set |
| 77 | open | 14 | 9 | cross-org reuse of scoped assurance findings; links the in-toto predicate | **ahead on reuse/standard link**, not lifecycle |

## 3. External objects

| Object | What it standardises | Lifecycle coverage | Runnable evidence | Relation to UC30 |
|---|---|---|---|---|
| **in-toto attestation `#565`** (eval-result predicate) | a predicate for AI/ML evaluation results | none; single predicate | validator + vectors in the PR branch | UC30 can carry it as one record type, not replace it |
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
| Check count | 15 (12 record + 3 stage) | ACS: one predicate; in-toto: one predicate | **lead on stage checks** |
| Requirement rows | 6 | #44: 13; #77: 14 | **lag** |
| Standard linkage | 12 anchors, no formal crosswalk | #77 links in-toto predicate | **partial lag** |
| External/independent run | **0** | #42/#77 also no unrelated run | **tie at zero** |
| Adoption | 0 | 0 | tie |

## 6. What "超越" means here — and what it does not

- **Means**: UC30 is the only object in this register that covers all 12 lifecycle stages with a runnable, negative-controlled record set (35/35, 15 checks, 3 Python versions).
- **Does not mean**: better requirements (44/77 have more rows), better standard integration (77), or adoption (nobody has it). Do not write "state of the art" without the qualifier.

## 7. Changes this scan drives

1. Pages: "35 fixtures · 6 classes · **12 stages**"; checker "15 checks".
2. `RUN_RECORD.md`: 35 fixtures, 15 checks, 13 reason codes.
3. `OUTSIDER.md`: clean-room 11/11, 35/35, negative control.
4. Open a follow-up: add AI Act Art. 9/12/72 and ISO/IEC 42001/EN 18286 anchors to `LIFECYCLE.md` (documentary only).
5. Open a follow-up: a formal crosswalk to in-toto eval-result (one row in `claims_map.json`), not a claim of replacement.
