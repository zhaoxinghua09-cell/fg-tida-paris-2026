# UC30 — requirements map, at case scope

Use case 30 states five requirements, four of them Must. This table says, for each, what would evidence
it, what we actually hold today, and what is missing. Nothing here is a claim that the case is met.

| # | Requirement (case text, abbreviated) | What would evidence it | What we hold today | Status |
|---|---|---|---|---|
| R1 | Each agent action bound to the mandate under which it acted, with the mandate identified by stable identity and version | per-item `authority_ref` equal to the run's grant id; producer enrolled in the registry; grant carrying a version | fixtures carry `authority_ref: g-1` and `gate_version`; `check_uc30.py` returns `AUTHORITY_NOT_CURRENT` when the grant is expired, the grantee is not enrolled, or an item cites another grant | **have — fixture scope** |
| R2 | Evidence events recorded with a state-version marker so the auditor can reconstruct the process state at production | a `state_version` on every evidence item, and a failure when one is missing | fixtures carry `psv-07`; `fx_unversioned_item` returns `STATE_VERSION_MISSING` | **have — fixture scope** |
| R3 | Authority records and evidence events independently verifiable without the producing system's private state | a checker that runs from the record alone, offline, with no call to us | `check_uc30.py` reads only the JSON: no network, no signature service, no database | **have — fixture scope** |
| R4 | Record format maps onto regulatory submission requirements (EU MDR technical documentation; FDA 510(k)/PMA evidence) | a mapping table from record fields to MDR/FDA documentation slots | a **draft** slot map, `R4_SLOTS_DRAFT.md`, unread by any regulatory reader | **draft only — no evidence** |
| R5 | State changes between attestation and reliance explicitly marked as not evaluated | a per-field "not evaluated" marker, not only a whole-record verdict | `python check_uc30.py --report` writes all 120 field slots with status `ok` / `fail` / `ne` to `uc30_report.json`; 8 fail, 2 ne, on synthetic records | **have at tool level — fixtures only** |

## The case's own metric, implemented

The case says: report the fraction of artefacts for which every check returns a pass or a named reason code,
as a count plus a reason-code histogram, never as a composite score; an artefact that cannot be decided
counts against the metric.

```
python check_uc30.py --metric
artefacts 5 | decided 5 | cannot determine 0
reason-code histogram: AUTHORITY_NOT_CURRENT=1, CLAIM_UNMAPPED=1, INCLUSION_MISMATCH=1, PASS=1, STATE_VERSION_MISSING=1
```

That is five fixtures, not five real submissions. The metric is implemented; the denominator is still ours.

## What this map does not do

- It does not show that a real manufacturer's artefacts pass. It shows that the checks can decide.
- R4 is a draft, not evidence: `R4_SLOTS_DRAFT.md` maps six field groups onto Annex II §3/§4/§6 and 21 CFR
  807.87/807.92 slots, and lists the three questions only a regulatory reader can answer. Until those are
  answered it counts as **nothing** in this table.
- R5 is now produced at tool level, not inferred: the report names the field that is not evaluable. It still
  runs over the ten synthetic records; on a real record the reader gets the same per-field report only if
  somebody feeds it a real record, and nobody has.
