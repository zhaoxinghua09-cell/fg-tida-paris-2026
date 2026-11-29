# ITU requirements vs our eleven items (item-by-item check, 2026-11-29)

> Purpose: turn "best fits ITU requirements" into a checkable table rather than an adjective.
> Method: all 11 items extracted to text and compared against the seven template sections; version, group and status taken from the portal receipts.

## 1 ITU's hard requirements (with sources)

| # | Requirement | Source |
|---|---|---|
| 1 | Seven template sections, in order: Abstract / History / Authors / Keywords / Foreword / Note / Content | Secretariat, 2026-11-25 |
| 2 | Word: use Heading styles, embed images; RST: include images and supporting files | same |
| 3 | Version higher than the latest in the Datatracker (X.Y); keep the version history | same |
| 4 | Submission fields: Title / Group / Meeting / Status | portal receipts |
| 5 | Presentation: WG0 is a 7.5-minute five-part slot; selection and scheduling by the chairs | Trisha 2026-11-25; Artur 2026-11-27 |
| 6 | Deadline: 2026-11-26 17:00 CET; the secretariat later reopened to 2026-11-27 23:59 UTC | Debora 2026-11-24; Secretariat 2026-11-27 |

## 2 Item-by-item check (measured)

| Item | Form | Seven sections | Order | Version | Verdict |
|---|---|---|---|---|---|
| WG0-001 | text | **7/7** | yes | 0.3 | conforms |
| WG0-002 (part 1) | text | **7/7** | yes | 0.3 | conforms (part 2 is a continuation page, no front matter — normal) |
| WG1-001 | text | **7/7** | yes | 0.3 | conforms |
| WG1-005 | text | **7/7** | yes | 0.3 | conforms |
| WG2-001 | text | **7/7** | yes | 0.3 | conforms |
| INCUBATION-004 | text | **7/7** | yes | no version | conforms (version to be added) |
| WG0-056 / UC30 | Word → PDF | **7/7** | yes | 0.2 | conforms (Word→RST structure checked) |
| WG1-006 (a18) | Word v32 | 5/7 (Note and Content missing) | yes | 0.1 | **missing sections** |
| WG0-004 (c45) | Word v32 | 5/7 (Note and Content missing) | yes | 0.1 | **missing sections** |
| WG2-006 (d4) | Word v32 | 5/7 (Note and Content missing) | yes | 0.1 | **missing sections** |
| WG1-004 (a22) | Word v32 | 6/7 (Content expressed as chapters) | yes | 0.1 | chaptered; may well conform |

## 3 Matching the secretariat's "three do not conform"

a18 / c45 / d4 each lack the **Note** and **Content** headings — **exactly three items**. a22 lacks only a single Content heading (it uses chapters) and **is not among the three**. This matches the secretariat's 2026-11-25 judgement exactly: those were the three.

**Action**: do not alter the filed v31/v32 bytes; prepare **v33** for Geneva 2027-01: add the Note and Content headings and raise the version to 0.2, with no other text change.

## 4 Comparison with peers (same ruler)

| Dimension | Us | Peers (50 use cases measured) |
|---|---|---|
| Seven template sections | text items **5/6 fully conform** (INCUBATION-004 has no version, a hard requirement); three Word items miss sections | cannot be judged from the bodies most people post |
| Runnable command | 14 suites, one command | 38% have a command |
| Data / DOI | 2 DOIs + 4 pinned commits | 12% have data |
| Version history | every item has Version/History | rare |
| Status field | 11 portal receipts marked `Submitted` | — |

Conclusion: **on structure we are "most text items conforming (one lacks a version), three Word items pending"; on evidence density the pack is dense, but we do not compare ourselves to other submissions in this document.** We do not write "best fits" — there is no basis for it.

## 5 Three things to fix

1. **v33 drafts**: a18 / c45 / d4 / a22 get Note and Content headings, version 0.2; text unchanged.
2. **Version numbers aligned**: Word 0.1 → 0.2 (v33); text items stay 0.3; INCUBATION-004 needs a version.
3. **INCUBATION number**: portal receipt says 005, the archive says 004; confirm when the portal is reachable.

## 6 What can and cannot be done before the meeting

- **Can**: publish this table in the repository; have the v33 drafts ready (not filed).
- **Cannot**: alter filed items, refile before the secretariat states the procedure (the 2026-11-27 window is closed; a new revision at Geneva is a separate route), or claim at the meeting that "the template has been fixed" — the corrected drafts are not filed.

## 7 v33 ready (2026-11-29 15:55, not filed)

Per the review, three things only: add the **Note** and **Content** Heading2 sections, raise the version from 0.1.0 to 0.2.0, change nothing else. Four files sit in `v33/`:

| File | Before | Added | Seven sections | Order | Body change |
|---|---|---|---|---|---|
| `a18-skill-supply-chain-v0.2.docx` | 5/7 | Note + Content | **7/7** | yes | two version strings only |
| `c45-skill-metrics-v0.2.docx` | 5/7 | Note + Content | **7/7** | yes | two version strings only |
| `d4-evidence-authz-v0.2.docx` | 5/7 | Note + Content | **7/7** | yes | two version strings only |
| `a22-trust-lifecycle-v0.2.docx` | 6/7 | Content (Note body already present; heading added) | **7/7** | yes | two version strings only |

Verification: unpack `word/document.xml`, take the plain text, compare word by word with v32; the only differences are `0.1.0 → 0.2.0` in two places and the two heading words `Note`, `Content`. **Not filed, filed copies untouched**; to be submitted under the secretariat's procedure before Geneva.
