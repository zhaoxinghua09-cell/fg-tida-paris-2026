# UC30 lifecycle coverage — product lifecycle vs QMS (2026-12-12)

> Question: “全生命周期都要覆盖” — cover what, exactly? This page separates **product lifecycle phases** from **QMS system processes**, so “full” has a testable meaning.

## 1. Current 24 stages

Main chain: `concept → design → risk → vv → clinical → supplier → production → registration → postmarket → capa → fsca → retirement`

Cross-cutting: `sterilization`, `labeling`, `installation_service`, `cybersecurity`, `software`, `complaints`, `clinical_investigation`, `benefit_risk`, `packaging_transport`, `supplier_change`, `multi_jurisdiction`, `pccp`

## 2. ISO 13485 mapping

| ISO 13485 | Process | UC30 today | Verdict |
|---|---|---|---|
| 7.1 | realization planning | concept/design | covered |
| 7.2 | customer requirements | concept | covered |
| 7.3 | design & development | design | covered |
| **7.3.8** | **design transfer** | production (implied) | **gap** |
| 7.4 | purchasing | supplier | covered |
| 7.5.1 | production control | production | covered |
| 7.5.2 | cleanliness/contamination | sterilization (partial) | partial |
| 7.5.5 | sterilization | sterilization | covered |
| 7.5.8 | identification / **UDI** | labeling (no UDI item) | **gap** |
| 7.5.9 | traceability | batch record | partial |
| 7.5.11 | preservation / packaging | packaging_transport | covered |
| 7.6 | monitoring & measurement | vv / clinical | covered |
| 8.2.1 | feedback / complaints | complaints | covered |
| 8.2.2 | management review | — | **QMS process, not a product stage** |
| 8.2.3 | regulatory reporting | fsca | covered |
| 8.5 | improvement | capa | covered |
| MDR | PMCF | postmarket (no PMCF item) | **gap** |
| IEC 62366 | usability engineering | vv (no use spec / summative) | **gap** |

## 3. What “full product lifecycle” would be

Add four stages:

1. `design_transfer`
2. `udi`
3. `pmcf`
4. `usability`

Target: **28 stages, 101 fixtures, 28 records, 21 checks** (checks unchanged).

## 4. What is **not** a lifecycle stage

These are **QMS system processes**, not product phases:

- document control
- management review
- training & competence
- general change control
- supplier qualification (already in supplier)
- CAPA (already a stage)
- risk management (already a stage)

Putting them into the chain would inflate the model without adding a phase. They should be **cross-cutting controls**, checked separately if needed.

So the accurate claim is:

> **28 stages cover the product realization lifecycle; QMS system processes remain cross-cutting, not stage-counted.**

## 5. Blocker before implementation

`uc30/build_chain.py` still defines only **12** stages, while `uc30/chains/full/` has **24**. It cannot reproduce the current root. Adding 4 stages on top of a builder that cannot rebuild the current 24 would produce an unverifiable chain.

Order:

1. Fix the builder until it reproduces the current 24 records and root `663baf78…`.
2. Add the four stages → 28 records, new root.
3. Update 8 fixtures, EXPECTED 101, CI counts, release 0.8.0.
4. Re-anchor TSA.

**Until step 1 passes, “全生命周期覆盖 28 阶段” is a target, not a delivered fact.**
This coverage map **does not prove** QMS conformity; it only states which product-lifecycle stages have records. QMS system processes remain cross-cutting and are not counted as stages.
