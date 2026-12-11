# Benchmarks, standards and UC30 — comparison (2026-11-30)

> One row per object; one column per dimension that matters to a relying party. No aggregate score. "Lead" means only what the cell says, not "better overall".

| Object | Scope | Record-level checks | Negative controls | Verifier identity | Offline runnable | Licence | External receipt |
|---|---|---|---|---|---|---|---|
| **UC30** | 23-stage device lifecycle model + 12 roles | **21 checks, 91 fixtures** | **yes** (tamper, missing evidence, expired grant) | **`lifecycle.verifier`** (optional) | yes (stdlib) | CC BY 4.0 / MIT | **G5 = 2** (minimal; one full-pack partial) |
| **RATS AI model admission** (draft-elekula, 2026-11-29) | model → runtime admission protocol | conformance §17, negative tests §18 | required by §18 | verifier policy/keys; not implementation version | no (CBOR/COSE) | IETF draft | none |
| **VeritasBench** (Zenodo 19403624) | agent governability benchmark | benchmark dimensions | benchmark controls | not applicable | likely | Apache-2.0 | n/a |
| **Baseerat** (Zenodo 22080740) | oversight-gap benchmark | benchmark parity | sighted control | not applicable | n/a | n/a | n/a |
| **Maida 2026** (FDA docket) | evidence integrity positions | prose positions | "test the oversight" | "evaluate the evaluator" | no public fixtures | public comment | none |
| **AMPEL** (arXiv 2611.30858) | open-source in-house MDSW pathway | process, not record | n/a | n/a | n/a | open | n/a |
| **in-toto eval-result** (#575/#618) | attestation predicate/profile | predicate fields | profile can define | not in predicate | yes (statement) | Apache-2.0 | none |
| **SCITT** (RFC 9943) | transparency/receipts | receipt semantics | n/a | not defined | yes (service) | IETF | none |
| **C2PA 2.5** | media provenance | manifests/signatures | conformance | signer identity | yes (tools) | open spec | 151 applicants |

## Where UC30 leads (narrow)

1. **Device-lifecycle coverage**: 23 stages and 12 roles in one record set; none of the others has that.
2. **Runnable negative controls**: 52 fixtures, three Python versions, tamper rejection.
3. **Verifier identity at record level**: RATS pins operator/policy, not implementation version; UC30 now has `implementation/version/runtime/crypto_backend`.

## Where UC30 lags (explicit)

1. **RATS**: runtime measurement, epoch/status/revocation, CBOR/COSE/EAT — UC30 has none; it can only carry a reference.
2. **in-toto / SCITT**: standard-track carrier and transparency; UC30 is a profile that can be carried, not a standard.
3. **VeritasBench / Baseerat**: validated benchmarks with published methodology; UC30's fixtures are self-authored.
4. **Adoption**: zero standards adoption, one Linux-heavy external receipt set (G5=2), no Windows external run.

## What "全面超越" can and cannot mean

- **Can**: "on device-lifecycle record checkability and open runnable fixtures, UC30 is ahead of the objects above; on runtime attestation, standards status and independent adoption, it is behind."
- **Cannot**: "comprehensively ahead", "state of the art", "validated by".
