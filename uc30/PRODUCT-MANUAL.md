# UC30 product manual (v0.8.0)

> Product manual for `uc30==0.8.0`. It describes what the tool does, how to install it, the 28-stage profile, the record format, verdict semantics, the chain, the MCP server and the limits. It is **not** a QMS manual, a certification guide or a regulatory submission.

## 1. What UC30 is

UC30 checks whether a medical-device lifecycle record is **checkable**: the record declares its evidence, the evidence exists in the committed batch, the predecessor is bound, the grant is current, and a missing item fails closed.

It is:

- a record profile — 28 stages, three canonical requirement names per stage;
- a checker — 21 field checks plus stage/lifecycle checks;
- a chain verifier — 28 records, predecessor digests, manifest root;
- an exporter — in-toto, DSSE, CSV, VC-shaped JSON;
- an MCP server — four read-only tools.

It is not:

- a QMS, eQMS, PLM or document-control system;
- a certification, regulatory determination or clinical evaluation;
- a multi-tenant service (no RBAC/SSO/Part 11/SLA);
- a source of real patient or device data (fixtures are synthetic).

## 2. Five-minute quick start

```bash
python -m pip install uc30==0.8.0
uc30 self-test
uc30 check path/to/record.json
uc30 chain
uc30 export uc30/fixtures/fx_authorized.json --format in-toto
```

From source:

```bash
python -m uc30.cli self-test
python -m uc30.cli check uc30/fixtures/fx_authorized.json
python -m uc30.cli chain
```

Expected: `self-test 101/101 as expected`, `PASS` for `fx_authorized`, and `chain: 28 stages, sha256:08d62299…`.

## 3. Architecture

```
record.json
  ├─ batch      leaves: item_id + artifact_sha256
  ├─ claims     one claim per item
  ├─ evidence   item bytes + producer/time/state version
  ├─ grant      grantee, scope, issued/expires
  ├─ registry   members + registry_root
  ├─ lifecycle  stage, requirements, provided, predecessor
  ├─ verifier   optional declared checks
  └─ absence    optional detached absence proof
        ↓
check_uc30.py → PASS / FAIL / NOT EVALUABLE + reason
        ↓
build_chain.py → chain.json (28 records, root)
verify_chain.py → root/records/passport
```

## 4. Core concepts

| Concept | Meaning |
|---|---|
| record | one JSON document for one stage |
| batch | committed leaves; every item must be in it |
| claim | the sentence an item is supposed to support |
| evidence | item bytes + metadata |
| grant | who may do what until when |
| registry | enrolled members and roles |
| lifecycle | stage, requirements, provided mapping, predecessor |
| verdict | PASS / FAIL / NOT EVALUABLE; fail-closed |
| chain | ordered records, each with predecessor_digest |
| passport | identity + passport_root; binds subject |

## 5. Install

### PyPI

```bash
python -m pip install uc30==0.8.0
```

Requires Python 3.10+. The core checker has no third-party runtime dependencies.

### Source

```bash
git clone https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026.git
cd fg-tida-paris-2026
python -m uc30.cli self-test
```

### MCP

```json
{
  "mcpServers": {
    "uc30": { "command": "uc30-mcp", "args": ["--stdio"] }
  }
}
```

## 6. CLI

| Command | What it does |
|---|---|
| `uc30 check <record>` | check one record; `--not-before`, `--min-state-version` |
| `uc30 report` | write `uc30_report.json` |
| `uc30 self-test` | run 101 fixtures; expect 101/101 |
| `uc30 chain [dir]` | verify 28-record chain + passport |
| `uc30 export <record> --format {in-toto,dsse,csv,vc}` | export |
| `uc30 mcp` | MCP server on stdio |

Exit codes: `0` expected; `1` mismatch/failure; `2` usage/IO. A FAIL record is an expected outcome for a negative fixture; read the reason, not only the exit code.

## 7. The 28 stages

Full table with the three canonical requirements per stage: `uc30/STAGE-MATRIX.md`.

Stage evidence is validated against that table, **not** against the record's self-declared `lifecycle.requirements`.

## 8. Record format

Required top-level sections:

- `case` — record id.
- `batch` — `batch_id`, `committed_at`, `leaves[]` (`item_id`, `artifact_sha256`).
- `claims` — one claim per item.
- `evidence` — `item_id`, `artifact_sha256`, `kind`, `produced_by`, `produced_at`, `state_version`, `authority_ref`.
- `grant` — `grant_id`, `grantee`, `granted_by`, `issued_at`, `expires_at`, `scope[]`.
- `registry` — `members[]`, `registry_root`.
- `lifecycle` — `stage`, `requirements[]`, `provided{}`, optional `predecessor`, `predecessor_digest`, `stakeholders`, `jurisdictions`, `verifier`, `passport_root`.

Optional: `subject`, `device_context`, `device_class`, `verifier`, `absence`, `delegation_chain`.

Schema: `schema/evidence_record.schema.json`; validator: `schema/validate_record.py`.

## 9. Verdict and checks

The 21 checks are:

`registry_root`, `duplicate_item`, `inclusion`, `claim`, `state_version`, `grantee_enrolled`, `scope_present`, `grant_current`, `producer_enrolled`, `authority_ref`, `scope_covers_act`, `order`, `stage_declared`, `stage_evidence`, `stage_trace`, `stakeholder_evidence`, `jurisdiction_evidence`, `passport_subject`, `verifier_declared`, `absence`, `delegation_chain`.

Rules:

- PASS requires every required check to hold.
- FAIL means a check ran and failed.
- NOT EVALUABLE means the input was absent or unknown; it is **not** PASS.
- Missing evidence never becomes a silent pass.

## 10. Reason codes (25)

`ABSENCE_PROOF_MISSING`, `ABSENCE_ROOT_MISMATCH`, `AUTHORITY_NOT_CURRENT`, `CLAIM_UNMAPPED`, `DELEGATION_CYCLE`, `DISPOSED_ITEM_REAPPEARED`, `DUPLICATE_ITEM`, `EXPIRY_WIDENING`, `GRANTEE_BINDING`, `INCLUSION_MISMATCH`, `JURISDICTION_EVIDENCE_MISSING`, `ORDER`, `PASSPORT_MISMATCH`, `PREDECESSOR_DIGEST_MISSING`, `PRODUCER_NOT_ENROLLED`, `REGISTRY_ROOT_MISMATCH`, `SCOPE_NOT_COVERING`, `SCOPE_WIDENING`, `STAGE_EVIDENCE_MISSING`, `STAGE_TRACE_MISSING`, `STAGE_UNKNOWN`, `STAKEHOLDER_EVIDENCE_MISSING`, `STATE_VERSION_MALFORMED`, `STATE_VERSION_MISSING`, `VERIFIER_INCOMPLETE`.

## 11. Chain, root and anchor

- `chain.json` lists `stages`, `records` (one digest per record) and `chain_root`.
- `verify_chain.py` recomputes each record digest and the root; `chain.json` must match.
- A tail record is bound by the root; replacing it changes the root.
- `build_chain.py --check` compares the recomputed root with `chain.json`; `--write` rewrites the manifest from the records.
- `anchors/` holds RFC3161 receipts (Sectigo, rfc3161.ai.moda) for a named commit. The anchor proves bytes existed at a time; it does not prove the content is true.

## 12. Export

| Format | Use |
|---|---|
| `in-toto` | Statement v1 with EvaluationResult predicate |
| `dsse` | DSSE envelope around the statement |
| `csv` | flat fields for a spreadsheet |
| `vc` | VC-shaped JSON for interoperability experiments |

Exports are not signatures. A DSSE envelope without a signer is a container, not an attestation.

## 13. MCP server

| Tool | Input | Output |
|---|---|---|
| `uc30_check` | `record_path` | verdict, reason, detail |
| `uc30_verify_chain` | `chain_dir` (optional) | ok, root/message, stages |
| `uc30_export` | `record_path`, `format` | exported object |
| `uc30_fields` | `record_path` | per-field table |

Resource: `uc30://chain/full`. The server is read-only and does not write records.

## 14. Workflows

### Single record

```bash
uc30 check my_record.json
```

### Full lifecycle

1. Create one record per stage (28).
2. Set `lifecycle.stage` and the three canonical requirements.
3. Link each record to the previous digest.
4. Run `uc30 chain ./chains/full`.

### CI gate

```bash
uc30 self-test
uc30 chain
```

Fail the job on non-zero exit. A FAIL fixture is expected negative, not a broken tool; compare with `EXPECTED.json`.

### MCP agent

1. Start `uc30-mcp --stdio`.
2. Call `uc30_check` with a local path.
3. Use `uc30_fields` for a per-field table.
4. Use `uc30_export` only as a container; sign separately.

## 15. Security and operations

- No network calls in the core checker.
- No credentials are read by the checker or MCP server.
- Records may contain sensitive metadata; the tool does not encrypt them.
- Do not put patient data in fixtures.
- Verify the package hash/DOI before deployment.
- Pin the version in CI.

## 16. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `STAGE_EVIDENCE_MISSING` | canonical requirement not provided, or item absent | add item and map it |
| `STAGE_TRACE_MISSING` | non-concept stage has no predecessor | add predecessor/digest |
| `INCLUSION_MISMATCH` | evidence hash not in batch leaves | add leaf or fix hash |
| `CLAIM_UNMAPPED` | item has no claim | add a claim |
| `AUTHORITY_NOT_CURRENT` | grant expired/not yet valid | fix issued/expires |
| `SCOPE_NOT_COVERING` | grant scope lacks the action | widen scope or change action |
| `STATE_VERSION_MISSING` | no `psv-NNN` | add state_version |
| `NOT EVALUABLE` | input absent/unknown | do not treat as PASS |
| chain root mismatch | record changed after manifest | rerun `build_chain.py --write` only if intentional |

## 17. Versioning, license, support

- Version: `0.8.0`; tag `uc30-release-20261211-v23`.
- Code: MIT; content: CC-BY-4.0.
- Source DOI: `10.5281/zenodo.25092173`.
- Issues: GitHub repository.
- No SLA. No certification support. No regulatory advice.

## Appendix A — fixture commands

```bash
uc30 self-test
uc30 check uc30/fixtures/fx_lc_risk.json
uc30 check uc30/fixtures/fx_lc_risk_missing.json
uc30 chain
uc30 export uc30/fixtures/fx_authorized.json --format dsse
```
