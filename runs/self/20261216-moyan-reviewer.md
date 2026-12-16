# Independent run receipt — moyan-reviewer (2026-12-16)

- Runner: moyan-reviewer, independent rerun by the SixU AI coordination line (Muse), on the
  invitation of chung on leung, as self-described in the receipt. Not an author run.
- Source: https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026/issues/26#issuecomment-7765443933
- Confirmation: https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026/issues/26#issuecomment-7768087221
- Pinned commit: `492f004c2761d69a92e9375a8ebc0b0c9c9fea5e` (older pinned baseline, not current main).
- Environment: Linux x86_64 (kernel 7.0.0-57-generic), Python 3.12.3, git 2.43.0; working tree
  clean before and after, HEAD unchanged.
- Commands, all exit 0:
  - `python3 -m uc30.cli self-test` → `self-test 52/52 as expected`
  - `python3 demos/must_reject.py` → 5/5 behaved as expected
  - `python3 uc30/prove_red.py` → 5/5 proven able to fail
  - `python3 uc30/neighbours/check_competitors.py --check` → matches `neighbours_20261209.json` (7 rows)
  - `python3 uc30/facts.py --quiet` → facts consistent: 19 checks, 18 reason codes, 988 slots,
    52 records, 15 suites, claims 89.6%
- Discrepancies: none. Third environment at this pin, after macOS 15.6 / Python 3.12.7
  (tech4biz-yasha) and Linux x86_64 / Python 3.13.5 (chung-on-leung); same five readings.
- Not run: `demos/run_paris_pack.py --fetch`. Reproducibility at this commit only; not adoption,
  not certification, not an endorsement in either direction.
