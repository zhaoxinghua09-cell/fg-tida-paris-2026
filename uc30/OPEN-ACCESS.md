# UC30 open access and licensing (2026-11-29)

> Rule: **open by default, closed by nothing.** No account, no allowlist, no credential, no network is required to read, run or re-use the record set.

## 1. Licenses

| Artefact | License | File |
|---|---|---|
| Documents, fixtures, pages, data | **CC BY 4.0** | `LICENSE` |
| Code (`uc30/*.py`, `demos/*.py`) | **MIT** | `LICENSE-CODE` |

Both are OSI/CC-approved permissive licenses. Re-use, forking, commercial use and redistribution are allowed with attribution; no permission is required from us.

## 2. Verification needs no account

Every core check runs **offline, with the Python standard library only**:

```bash
python uc30/check_uc30.py --self-test     # 50/50
python uc30/check_uc30.py --report        # 900 field slots
python uc30/verify_chain.py --self-test   # 12/12 + tamper control
python uc30/crosswalk_eval_result.py --self-test  # 50/50 statements
```

No token, no login, no `pip install`, no network. A reader can copy the folder to an air-gapped machine and get the same verdicts.

## 3. All entry points are open

| Entry point | What an implementer does | Where |
|---|---|---|
| JSON Schema (draft 2020-12) | produce or validate any record | `uc30/schema/evidence_record.schema.json` |
| Record fixtures | copy the shape | `uc30/fixtures/*.json` |
| Checker | run the 18 checks on their own record | `uc30/check_uc30.py <record>` |
| Chain manifest | link a full lifecycle by digest | `uc30/chains/full/chain.json` |
| Crosswalk emitter | carry the record as in-toto eval-result | `uc30/crosswalk_eval_result.py` |
| Python import | `from uc30.check_uc30 import fields` | stdlib only |
| Multi-format export | in-toto / DSSE / CSV / VC-shaped credential | `uc30/export_record.py` |
| Adapter matrix | every sub-block x target x blocker | `uc30/INTEROP.md` |

There is **no allowlist, no registration, no vendor SDK and no hosted dependency**. Any implementation — a manufacturer, a hospital, a CRO, an open-source project — can emit a record and be checked without asking us.

## 4. UIBC: same rule, wider surface

The UIBC repositories are public and **Apache-2.0**:

- `UIBC/spec` — draft specification, Apache-2.0;
- `UIBC/vectors` — executable conformance fixtures, Apache-2.0;
- `UIBC/uibc-bench` — public assurance bench, Apache-2.0.

"Support all access" for UIBC means:

1. **Open license**: any implementation can read, implement and redistribute.
2. **Public interfaces**: a record/vector package is a file; submission is a public issue/PR, not a private channel.
3. **No gatekeeping**: nothing in UC30 or UIBC requires an account, a partner agreement or a proprietary runtime to be checked.
4. **No credential in the verification path**: verification is hash- and schema-based.

## 5. What is not promised

- No hosted verification service is offered; open source is not a SaaS commitment.
- No trademark license; the names are used for identification only.
- No claim of adoption by ITU, W3C or any regulator.
- A public license does not make a record true; it makes it inspectable.
