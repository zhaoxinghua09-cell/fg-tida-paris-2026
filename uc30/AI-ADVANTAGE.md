# UC30 — AI-native advantages: proactivity, pluggability, multi-regulation, multi-country (2026-11-29)

> Four claims, each tied to a field, a check and a fixture. No model name is hard-coded; no jurisdiction is the default.

## 1. AI 主动性 (proactivity, with authority)

A proactive agent acts before being asked. The record therefore has to prove **who let it act, for what, until when**:

| Element | Field / check | Fixture |
|---|---|---|
| the agent is an actor, not a tool | `evidence.produced_by` = `member_id` of an `agent` | every fixture |
| a human is accountable | `registry.members[].human_owner` | every fixture |
| the act cites its grant | `authority_ref` = `grant_id` | `fx_unauthorized_same_shape` |
| the grant was live at action time | `grant_current` | `fx_md_expired_grant` |
| the act stayed in scope | `scope_covers_act` | `fx_md_ifu_revision_scope` |

**Advantage**: autonomy without anonymity — a proactive agent can act, and the record still answers "under whose authority, when".

## 2. AI 可插拔 (pluggable by design)

- No model, vendor or runtime field exists in the schema. Any producer with a `member_id` can write a record.
- The checker is stdlib-only; it does not import a model, an SDK or a hosted service.
- One record exports to **in-toto / CSV / VC-shaped credential** (`export_record.py`, 45/45 → 50/50 self-test).
- UIBC `spec` / `vectors` / `uibc-bench` are **Apache-2.0**, so any implementation can plug in without a partnership.

**Advantage**: swap the model, keep the record. The contract is the JSON, not the vendor.

## 3. 多法规 (multi-regulation in one record)

| Regime | Anchor used | Where |
|---|---|---|
| EU MDR | Annex II/III, Art. 83–88 | `LIFECYCLE.md`, `fx_md_*` |
| US FDA | 21 CFR 820.30/50/70/75/100/806 | `THEORY-ADVANTAGE.md`, `fx_md_*` |
| China NMPA | registration review, GMP | `fx_multi_regime` |
| ISO | 13485, 14971, 62304, 62366-1, 42001 | `CHAIN-BENCHMARK.md` |
| AI Act | Art. 6/9/12/15/72, Annex IV | `LIFECYCLE.md` |

New check: **`jurisdiction_evidence`** — if a record declares `jurisdictions: ["EU","US","CN"]`, each jurisdiction must have an evidence item; missing one fails `JURISDICTION_EVIDENCE_MISSING` (`fx_multi_regime_missing_cn`).

**Advantage**: one record can state which regimes it serves and prove each; no per-country fork of the schema.

## 4. 多国家 (multi-country, cross-border)

- `jurisdictions` is an open enum (EU / US / CN / JP / CA / AU) and can be extended without breaking old records.
- `fx_cross_border_patient` covers a patient-data record used in two jurisdictions, with both evidence items present.
- Cross-border caveat: GDPR/PIPL data-transfer rules are **not** modelled; the record only carries the evidence references. That is a named gap, not a silent claim.

## 5. Evidence for these four claims

| Claim | Evidence |
|---|---|
| AI proactivity is gated | `fx_md_expired_grant`, `fx_unauthorized_same_shape` |
| AI is pluggable | schema has no model field; `export_record.py` 50/50 |
| Multi-regulation | `fx_multi_regime` (EU+US+CN) |
| Multi-country | `fx_cross_border_patient` (EU+CN) |
| Missing jurisdiction evidence fails | `fx_multi_regime_missing_cn` |

## 6. Non-claims

- Not a claim that any specific model is safe or compliant.
- Not a mutual-recognition claim; each regulator still decides.
- No data-transfer legal advice; GDPR/PIPL mapping is a gap.
- "Pluggable" means **no lock-in in the record format**, not that every vendor will integrate.
