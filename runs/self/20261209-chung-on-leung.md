# Independent run receipt — chung-on-leung (2026-12-09)

- Third-party re-run reported on Issue #26; an independent read-out, not operated by `zhaoxinghua09-cell` / `LGD-Eval` / `stevenzhao07`.
- Clone HEAD `492f004` (an older pinned baseline, not the current main).
- Runner: Chung On Leung, individual participant. No organisation represented; no endorsement of this suite is implied, in either direction.
- OS: Linux x86_64 (isolated container); Python 3.13.5; no network access for the five offline commands.
- Working tree clean before and after the run.
- Commands, exactly as shipped on 9 December, unchanged and in the listed order (runner reports no divergence) — all exit 0:
  - `python uc30/check_uc30.py --self-test` → `self-test 52/52 as expected`
  - `python demos/must_reject.py` → 5/5 behaved as expected
  - `python uc30/prove_red.py` → 5/5 proven able to fail
  - `python uc30/neighbours/check_competitors.py --check` → matches `neighbours_20261209.json` (7 rows)
  - `python uc30/facts.py --quiet` → facts consistent: 19 checks, 18 reason codes, 988 slots, 52 records, 15 suites, claims 89.6%
- Not run: `demos/run_paris_pack.py --fetch`; the node/JavaScript wire suite is not covered by this read-out.
- Second independent run at this commit: the first is `runs/self/20261209-tech4biz-yasha.md` (macOS 15.6, Python 3.12.7). The two runners used different operating systems and different Python versions and reported the same five readings — that is the useful part: the readings do not depend on the platform.
- A reproduction is a reproduction: it shows these values are reproducible at this commit, not that the suite's judgements are correct, and nothing here speaks for any later commit. Not adoption, not certification.
