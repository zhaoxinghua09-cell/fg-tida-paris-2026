# R4 — record fields against MDR Annex II and 510(k) slots (draft, unverified)

Status: **draft**. No regulatory reader has checked this. It is written so that a regulatory reader can
reject specific lines instead of the whole idea — that is the only use it has.

The distinction that governs everything below: **our record is evidence about a document, not the document.**
A digest and a producer prove *which* artefact was produced by *whom* under *what authority*; it does not
prove the artefact is any good. So the record can attach where a submission already asks "which controlled
document, and where is it?" It cannot stand in for content.

## Slot map

| Our field | MDR 2017/745, Annex II | 510(k), 21 CFR 807.87 / 807.92 | What still has to come from the manufacturer |
|---|---|---|---|
| `artifact_sha256`, `item_id`, `batch.leaves` | §4(d) — "precise identity of the controlled documents offering evidence of conformity … cross-reference to the location of such evidence within the full technical documentation" | §807.87(f) — statement of similarity/difference "accompanied by data"; §807.92(a)(4) — description of the device and its significant characteristics | the document itself, its approval status, its language versions |
| `produced_by`, `grant.grantee`, `registry.members` | §3(a)-(c) — design stages, processes and their validation, "identification of all sites … where design and manufacturing activities are performed" | §807.87(b) establishment registration number; §807.92(a)(1) submitter identity | legal entity, registration number, site qualification records |
| `authority_ref`, `grant.scope`, `grant.expires_at`, `gate_version` | §4 — justification, validation and verification of the solutions adopted; the reference architecture's own §4(a)-(d) chain | §807.87(g) — where a change "could significantly affect safety or effectiveness", supporting data showing the consequences were considered | the change-control record and its approval signatures |
| `state_version` | §4(d) cross-reference chain (a state marker is what makes the cross-reference resolvable) | §807.87(g) same slot — the "before" state that the change is measured against | the device master record / PLM revision |
| `claims.claim`, `claims.source`, `claims.basis` | §6 — "results and critical analyses of all verifications and validation tests" | §807.87(h) → §807.92(b)(1)-(3) — nonclinical and clinical tests, and the conclusions drawn | protocols, reports, raw data, statistical analysis |
| `batch.committed_at`, `order` | §4 (evidence must exist at the time conformity is asserted) | §807.87(e) proposed labeling "sufficient to describe the device" as of submission | submission date and the actual 510(k) cover letter |
| `registry.registry_root` | none directly; supports §3(c) site/actor identification | none directly | — (this is our addition, not a regulatory slot) |

Annex II's six sections, in the order the regulation lists them, are: (1) device description and specification,
including variants and accessories; (2) information supplied by the manufacturer; (3) design and manufacturing
information; (4) general safety and performance requirements; (5) benefit-risk analysis and risk management;
(6) product verification and validation.<RichMediaReference>["https://www.legislation.gov.uk/eur/2017/745/annex/II/adopted?view=extent"]</RichMediaReference>

The 510(k) content list is §807.87(a)-(k), and the summary contents are §807.92(a)(1)-(6) and (b)(1)-(3).<RichMediaReference>["https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-807/subpart-E/section-807.87"]</RichMediaReference>

## What is deliberately missing

- **No slot for §1 device description, §2 labelling or §5 benefit-risk.** Nothing in a provenance record
  belongs there; claiming otherwise would be the exact overreach this draft exists to avoid.
- **No eSTAR section numbers.** eSTAR is a submission *format* maintained by FDA and revised; pinning section
  numbers here without a current copy would create a false precision.
- **No class-specific annexes** (Annex IX classification, Annex XVI, IVDR contrasts). Out of scope.

## What a regulatory reader has to decide

1. Is "cross-reference to the location of evidence" (§4(d)) satisfied by a content digest plus a producer
   identity, or does the notified body require the document's own revision block?
2. For §807.87(g), is a state-version marker sufficient evidence that the "before" state was the one assessed,
   or must it be the PLM revision string?
3. Does attaching a provenance layer to §6 change the review burden, or merely add a second thing to check?

Until those three are answered by someone who does this for a living, this table stays a draft. It must not be
pasted into a submission, and it must not be described as a mapping "to MDR/FDA requirements" without the word
draft in the same sentence.
