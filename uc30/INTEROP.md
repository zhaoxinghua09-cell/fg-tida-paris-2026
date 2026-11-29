# UC30 interoperability — every sub-block, every adapter, and where a third party blocks us (2026-11-29)

> Rule: each sub-block exposes a **file or a CLI**; no adapter needs an account. If another system refuses an open record, that is recorded as a blocker, not hidden.

## 1. Sub-blocks and their open surfaces

| Sub-block | Surface | Adapter file |
|---|---|---|
| Record schema | JSON Schema (draft 2020-12) | `schema/evidence_record.schema.json` |
| Checker | CLI + Python import, stdlib only | `check_uc30.py` |
| Fixtures | plain JSON | `fixtures/*.json` |
| Chain | manifest + verifier | `chains/full/chain.json`, `verify_chain.py` |
| Stage/stakeholder model | optional `lifecycle` object | schema + `LIFECYCLE.md`, `ECOSYSTEM.md` |
| in-toto carrier | Statement v1 + eval-result predicate | `crosswalk_eval_result.py` |
| Multi-format export | in-toto / **DSSE** / CSV / VC | `export_record.py` |
| UIBC (external) | Apache-2.0 spec, vectors, bench | `UIBC/spec`, `UIBC/vectors`, `UIBC/uibc-bench` |
| AITB (external) | Apache-2.0 bench | `AITB-Bench/aitb-bench` |

## 2. Adapter matrix

| Target | Direction | Status | Path | Blocker (if any) |
|---|---|---|---|---|
| in-toto `eval-result` v0.1 | export | **runnable, draft** | `crosswalk_eval_result.py`, `export_record.py --format in-toto` | predicate not merged upstream; `lifecycleStage`/`predecessor` are extensions |
| CSV / spreadsheet / QMS import | export | **runnable** | `export_record.py --format csv` | none |
| W3C VC Data Model 2.0 | export | **shape only** | `export_record.py --format vc` | no issuer DID/key is shipped; `proof: null` |
| SCITT (RFC 9943) | export | **shape only** | statement shape via in-toto export | no public transparency-service account; submission would need one |
| GUAC (OpenSSF) | export | **runnable (structure)** | `export_record.py --format dsse` | DSSE envelope only; signatures empty; GUAC ingestion not executed |
| RATS AI model admission | mapping | **crosswalk draft** | `RATS-CROSSWALK.md` | no CBOR/COSE/EAT; no runtime measurement, epoch or status object |
| MCP clients (DSH/Claude/Cursor) | export | **runnable (local)** | `uc30/uc30_mcp.py --stdio` | read-only, stdlib; no network; path allowlist |
| ACS verdict-evidence | mapping | **draft** | field names in `CROSSWALK-IN-TOTO.md` | predicate not merged |
| NTI-1 conformance corpus | mapping | **draft** | `COMPETITORS.md` / matrix pack | their runner format owns the interface |
| C2PA | — | **not applicable** | — | only relevant if a record carries media |
| FHIR / HL7 | — | **gap (named)** | — | not built; a hospital reader would need it |

## 3. What "best adaptability" means here

- **No lock-in**: the record is JSON; the schema is public; the checker is stdlib; the CSV export imports into any QMS/Excel.
- **Multiple shapes**: one record → in-toto statement, DSSE envelope, flat CSV, VC-shaped credential; the chain adds a root digest for a whole lifecycle.
- **No gatekeeping**: no account, allowlist, SDK or hosted service in the verification path.
- **Blockers are explicit**: SCITT write access, VC issuer key, FHIR mapping are listed as blockers/gaps — if a third party will not let us in, we say so instead of pretending the adapter exists.

## 4. Not claimed

- No certified connector; no guarantee that an external system accepts the shape.
- No adoption by in-toto, SCITT, W3C or any QMS vendor.
- "All access" means **open licence + open file interfaces + no account**, not a promise that every closed platform will onboard us.
