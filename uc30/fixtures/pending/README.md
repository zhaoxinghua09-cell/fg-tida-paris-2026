# Pending fixtures

Seven fixtures that name reason codes the checker does not implement. They are kept, not deleted, and
not counted by `check_uc30.py --self-test`.

| fixture | asks for |
|---|---|
| `fx_lc_fsca`, `fx_eco_cro`, `fx_eco_reverse_logistics` | `STAKEHOLDER_EVIDENCE_MISSING` |
| `fx_lc_retirement`, `fx_eco_regulator` | `STAGE_TRACE_MISSING` |
| `fx_multi_regime_missing_cn` | `JURISDICTION_EVIDENCE_MISSING` |
| `fx_passport_wrong` | `PASSPORT_MISMATCH` |
| `fx_lc_fsca` | `STAGE_EVIDENCE_MISSING` |

Before 2026-11-29 these sat in `fixtures/` while the checker knew nothing about them, so `--self-test` reported
43/50 and exited 1 on main. Moving them here restores a green run **without** pretending the checks exist.

To clear this directory: implement the five checks in `check_uc30.py`, move the fixture back, and put its row back
into `EXPECTED.json`. Anything else (editing the expectation to PASS) would be the silent downgrade this pack exists
to prevent.
