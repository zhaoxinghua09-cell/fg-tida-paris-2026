# UC30 — master advantage inventory (2026-11-29)

> One line: **we own the theory, the record, the offline check and the whole chain.** Every advantage below has a field, a command or a fixture behind it.
> Counts: **50 fixtures · 18 checks · 17 reason codes · 900 field slots · 50/50 · 11/11 suites · claims 100% · chain root `sha256:64cb9b95…` · passport root `sha256:9f8301dc…`.**

## 1. Our own theory (why the rest is possible)

| # | Advantage | Evidence |
|---|---|---|
| A1 | **LGD three laws** — registered / evidenced / gated — are fields and checks, not a preface | `THEORY-ADVANTAGE.md` §1 |
| A2 | **Capability ≠ Authority** — four separate checks (grantee, currency, reference, scope) | `fx_md_expired_grant`, `fx_md_ifu_revision_scope` |
| A3 | **Evidence-gated release** — PASS / FAIL / NOT EVALUABLE, no composite score | `fx_md_class3_pacemaker_vigilance` |
| A4 | **Lifecycle governance** — 12 stages, each declares its evidence | `fx_lc_*` |
| A5 | **Full-ecosystem governance** — 10 party fixtures, not only the manufacturer | `fx_eco_*` |

## 2. Record advantages (记录)

| # | Advantage | Evidence |
|---|---|---|
| A6 | Field-by-field verdicts, not prose review | 50/50 self-test |
| A7 | 17 reason codes name what broke | `--metric` histogram |
| A8 | One not-evaluated blocks a pass | fail-closed rule |
| A9 | Negative controls prove the instrument can fail | tamper control, `fx_eco_cro`, `fx_eco_reverse_logistics` |
| A10 | Every claim carries a source | `claims` + `CLAIM_UNMAPPED` |
| A11 | Stage evidence is a slot | `lifecycle.requirements/provided` |
| A12 | Party evidence is a slot | `stakeholder_evidence` |
| A13 | Jurisdiction evidence is a slot | `jurisdiction_evidence`, `fx_multi_regime` |
| A14 | Passport subject line (UBIC) threads the record | `subject_id` / `passport_root`, `fx_passport_linked` |
| A15 | Predecessor digest links every stage | `predecessor_digest`, `verify_chain` |
| A16 | One chain root for the whole lifecycle | `chain.json` `sha256:64cb9b95…` |

## 3. Offline re-verifiability (离线可复核)

| # | Advantage | Evidence |
|---|---|---|
| A17 | Standard library only; no `pip install` | `check_uc30.py` imports |
| A18 | No account, token, allowlist or network | `OPEN-ACCESS.md` |
| A19 | Runs air-gapped; same verdicts | clean-room run |
| A20 | Python 3.10 / 3.12 / 3.13 all 50/50 | clean clone, 2026-11-29 |
| A21 | One command for 11 suites | `run_paris_pack.py --fetch` |
| A22 | Exports to in-toto / CSV / VC without a service | `export_record.py` 50/50 |

## 4. Full ecosystem chain (全生态链)

| # | Advantage | Evidence |
|---|---|---|
| A23 | 12 lifecycle stages, concept → retirement | `LIFECYCLE.md` |
| A24 | 10 parties: supplier, contract mfr, logistics, metrology, hospital, CRO, regulator, patient, distributor, reverse logistics | `ECOSYSTEM.md` |
| A25 | Multi-regulation: EU MDR, US 820, CN NMPA, ISO, AI Act | `fx_multi_regime` |
| A26 | Multi-country: open `jurisdictions` enum, cross-border patient fixture | `fx_cross_border_patient` |
| A27 | Passport + chain: one device from concept to retirement | `PASSPORT.md`, `CHAIN.md` |

## 5. Openness and integration

| # | Advantage | Evidence |
|---|---|---|
| A28 | Content CC BY 4.0, code MIT | `LICENSE`, `LICENSE-CODE` |
| A29 | No lock-in; one record → three interchange shapes | `INTEROP.md` |
| A30 | UIBC spec/vectors/bench are Apache-2.0 | GitHub licence metadata |
| A31 | Blockers are named, not hidden (SCITT write, VC key, FHIR) | `INTEROP.md` §2 |

## 6. What is not claimed

- Not a new device standard; ISO 13485 / 14971 / 62304 remain the references.
- Not adopted by ITU, W3C, in-toto or any regulator.
- External independent run (G5) = **2 receipts** (2026-11-29, Linux; minimal 50/50 twice; one full-pack 10/1 due missing optional `cbor2`, fixed in v6); still not adoption.
- "Best" here means **the record-level checkability and the chain**, not the clinical or regulatory judgment.

## 7. The shortest version

**Theory → fields → checks → fixtures → chain → passport → offline run.** Each arrow is a file in this repository; each claim is a test, not an adjective.
