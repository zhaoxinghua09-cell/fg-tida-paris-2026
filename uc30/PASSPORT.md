# UC30 — UBIC Passport as the subject line, the record chain as the state line (2026-11-29)

> Naming: **UBIC** owns identity/passport/registry (TH-AIG-001); **UIBC** is the competition/empirical layer; **UC30** is the record profile. This file joins them without mixing the names.

## 1. Two lines, one lifecycle

| Line | Question | Artifact |
|---|---|---|
| **Subject line (UBIC passport)** | *what* is the device/subject, and is it the same one at every stage? | `uc30/chains/full/passport.json` |
| **State line (UC30 chain)** | *what happened* at each stage, with which evidence, after which record? | `uc30/chains/full/<stage>.json` + `chain.json` |

The passport is the needle; the chain is the thread. Each stage record carries `subject_id` and `passport_root`, so a record that cites a different device is caught.

## 2. Passport object

```json
{
  "identity": {
    "subject_id": "dev-ip400",
    "udi": "(01)09501101530003",
    "manufacturer": "synthetic-manufacturer",
    "model": "IP-400"
  },
  "passport_root": "sha256:9f8301dc…"
}
```

`passport_root` = SHA-256 over the canonical identity object. The same root must appear in every stage record.

## 3. Checks

| Check | Rule | Reason |
|---|---|---|
| `passport_subject` (per record) | `subject_id` and `passport_root` appear together, root is `sha256:<64 hex>` | `PASSPORT_MISMATCH` |
| `verify_chain` (chain) | every record cites the passport's `subject_id` and `passport_root`; all 12 stages present; predecessor digests match | hard fail on any mismatch |

Fixtures: `fx_passport_linked` (PASS), `fx_passport_wrong` (FAIL: root without subject id).

## 4. Run

```bash
python uc30/build_chain.py                 # writes 12 records + chain.json + passport.json
python uc30/verify_chain.py --self-test    # 23/24 stages, passport match, tamper control
python uc30/check_uc30.py --self-test      # 56/101 fixtures
```

## 5. What this proves

- A reader can follow **one device** from concept to retirement: the subject never changes, the state does.
- A record citing another device breaks the chain at `verify_chain`, not in review.
- The chain root changes if any stage or the passport changes.

## 6. Boundary

- Identity is synthetic (UDI placeholder); no real device, no PII.
- The passport is a **record-level subject**, not a legal identity document and not a UDI database submission.
- No adoption by UBIC/ITU/W3C; naming per `docs/UIBC-NAMING-FINAL.md` (passport → UBIC, not UIBC).
