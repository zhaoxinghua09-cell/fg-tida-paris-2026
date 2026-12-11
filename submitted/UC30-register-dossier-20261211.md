# UC30 — Use-Case Register dossier (2026-12-11, for WG0 review)

> This is a **register-review dossier**, not a new submission and not a standard. It updates the numbers in issue #30 and states the boundary. Nothing here is adopted.

## 1. Identification

| Field | Value |
|---|---|
| Use case | **#30** — Agent-team delivery of regulated medical-device compliance work |
| Title | Verifiable authority and evidence semantics for regulated medical-device deliverables |
| Submitter | Xinghua Zhao (individual expert; no organisation represented) |
| Contact | `zhaoxinghua06@126.com` |
| Sector | Health; regulated medical-device software compliance |
| Cross-border | EU + US |
| Action type | Consequential, partly irreversible (submission artefacts become legal evidence) |
| Embodied | No |

## 2. Situation (3 sentences)

A regulated medical-device manufacturer uses a multi-agent team to perform compliance work. A regulatory auditor must later verify that each artefact was produced by an agent acting under valid, traceable authority at the time of production. Today the auditor cannot reconstruct that chain — who mandated the team, under what scope, at which process-state version — because authority grants and evidence events are not recorded in a checkable form.

## 3. Decision required

> “May this manufacturer's agent-produced compliance artefact be accepted into the regulatory record as evidence produced under valid, traceable authority?”

## 4. Why it cannot be decided today

- Authority grants and production events have no stable identity + state-version semantics.
- Logs exist at system level but do not bind **(agent identity, mandate, process-state version, evidence event)** into one unit.
- Manual reconstruction is slow, partial, and not reproducible.

## 5. What UC30 actually provides (0.7.0)

| Item | Value |
|---|---|
| Lifecycle model | **24 stages**, from concept to retirement, plus sterilization, labeling, installation/service, cybersecurity, software, complaints, clinical investigation, benefit-risk, packaging/transport, supplier change, multi-jurisdiction, PCCP |
| Chain | **24 records**, each linked by `predecessor_digest`, each citing the passport |
| Fixtures | **93**, one positive + one `_missing` negative per stage |
| Checks | **21**, three-valued (PASS / FAIL / NOT EVALUABLE), fail-closed |
| Package | `uc30==0.7.0` (PyPI), CLI + read-only MCP server |
| Reproducibility | one command; CI 3.10/3.12/3.13; self-test 93/93; chain 24/24 + tamper |
| External anchor | RFC3161 timestamp (Sectigo + rfc3161.ai.moda) on a named commit |
| PCCP | a `pccp` record stage + `PCCP-CROSSWALK.md` to `LGD-Eval/pccp-bench` |

## 6. What it does **not** prove

- Not a regulatory finding, not a QMS, not a certification.
- No real patient/device data; all fixtures are synthetic.
- No independent signature verification of records.
- No adoption by ITU, W3C, in-toto or any regulator.
- The 30 November session selection is **not** a register entry.

## 7. Register-entry question

If WG0 has a register review step, the concrete question is: **what fields or evidence does it require beyond this dossier?** If it requires a WG decision, the decision record is the missing pointer.

## 8. Evidence links

- Pack: `github.com/zhaoxinghua09-cell/fg-tida-paris-2026`
- Record profile: `uc30/`
- Run: `python demos/run_paris_pack.py --fetch ./_work`
- PyPI: `pypi.org/project/uc30/0.7.0/`
- Filed contribution: `FG-TIDA-WG0-056` v0.2
- Crosswalk: `uc30/PCCP-CROSSWALK.md`
- Re-run invitation: `RERUN-INVITATION.md`

## 9. Status

Prepared for register review; **not submitted as a new contribution**, not adopted, no register entry claimed. The private email to the WG0 chair (2026-12-11) asks only for the process and the missing pointer.
