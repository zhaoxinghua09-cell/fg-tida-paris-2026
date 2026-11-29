# BENCHMARK — where we sit among comparable material (measured 2026-11-29)

> Convention: compare only **checkable** axes; every row carries a number and a source; **never write "comprehensively ahead"** — that sentence has no recomputable basis and would breach this workspace's §IA.6.
> Data: the 50 issues currently in `fg-tida-wg0/use-cases` (plus 27 pull requests), classified one by one; see `benchmark_uc_issues_20261129.json`.

## 1 In this room, what can actually be run?

| Item | Count | Share |
|---|---|---|
| Issues in total | 50 | — |
| Body contains a repository link | 32 | 64% |
| Body contains a runnable command | 19 | **38%** |
| Body contains data or a DOI | 6 | **12%** |
| Mentions slides | 21 | 42% |
| Body contains an image | 2 | 4% |
| **Text only (no link, command, data or image)** | 12 | **24%** |

Finding: **"runnable command" is a minority here (38%), and "data or DOI" a small minority (12%).** UC30 sits in that small minority: six repository links, a command, DOIs, charts and a timed script.

## 2 Axis by axis (us vs the field)

| Axis | Typical peer | UC30 today | Verdict |
|---|---|---|---|
| Re-runnable demo | 38% have a command | `--fetch` runs 13 suites in one command, 13/13 PASS | **ahead** |
| Data / checkable artefacts | 12% have data or a DOI | two Zenodo DOIs + four pinned commits + 11 run reports | **ahead** |
| Stated evidence boundaries | rare | seven "what this does not claim" clauses in ch. 6 + the twelve rows of `our-gaps` | **ahead** |
| Visualisation | 4% have an image | 18 visual pages + a per-group flow | **ahead** |
| Negative controls | rare | d4 negative control; uc30 includes FAIL and not-evaluable cases; aitb negative control | **ahead** |
| Discussion activity | #21 has 71 comments | #30 has 4, all ours | **behind** |
| Presence in the room | most attend | remote only; WG0 is strictly in-person | **behind** |
| External validation | a few have a third-party re-run | 1 receipt (10/12, blindness limited); G9 still 0 | **behind** |
| Seat / editorial role | others have one | none | **behind** |

## 3 The accurate version of "best"

Can be written:

> On five checkable axes — re-runnable, checkable artefacts, stated boundaries, visualisation, negative controls — this pack is denser than most of the room (38% have a command; 12% have data). On discussion activity, presence in the room, external validation and seat, we are behind, and none of those four can be fixed by writing files.

Must not be written: comprehensively ahead, unique, first of its kind, nobody else has done it.

## 4 Three things still missing before "take it and use it"

1. **An organiser's entry point**: `RUNBOOK.md` (written) plus the one-page `FINAL_PACK.md` (present).
2. **"One line of use + one verification command" per item**: done for the three WG sheets; the six text items (WG0-001/002, WG1-001/005, WG2-001, INCUBATION-004) still have only a hash — **no runnable check**. That is the most common shape in the field, and the place where we can open further distance.
3. **Third-party re-run**: `OUTSIDER_KIT/` exists; a person is missing.
