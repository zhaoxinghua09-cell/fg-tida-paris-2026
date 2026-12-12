# Independent run receipt — tech4biz-yasha (2026-12-09)

- Third-party re-run reported on Issue #26; an independent read-out, not operated by `zhaoxinghua09-cell` / `LGD-Eval` / `stevenzhao07`.
- Clone HEAD `492f004` (an older pinned baseline, not the current main).
- OS: macOS 15.6; Python 3.12.7; node was not exercised.
- Commands (all exit 0):
  - `python -m uc30.cli self-test` → `self-test 52/52 as expected`
  - `python demos/must_reject.py` → 5/5 behaved as expected
  - `python uc30/prove_red.py` → 5/5 self-tests proven able to fail
  - `python uc30/neighbours/check_competitors.py --check` → matches `neighbours_20261209.json` (7 rows)
  - `python uc30/facts.py --quiet` → facts consistent: 19 checks, 18 reason codes, 988 slots, 52 records, 15 suites, claims 89.6%
- Not run: `demos/run_paris_pack.py --fetch`; the node/JavaScript wire suite is not covered by this read-out.
- Minimal-only receipt on the older pinned baseline: not adoption, not certification, not a 5/5.
