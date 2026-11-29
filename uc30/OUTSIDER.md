# UC30 — clean-room outsider run (2026-11-29)

> This is an **anonymous-clone, clean-directory** run, not a G5 unrelated human. The distinction matters: access and reproducibility are tested; independence is not.

## Environment

- Clone: `git clone --depth 1 https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026.git`
- HEAD: `2de9404` (code); pages fix `a7595caf`
- OS: Windows 11 · Python 3.13.15 / 3.12.13 / 3.10.20 · Node v24.21.0 (historical run; current release is 52 fixtures)
- No token, no `_work`, no local UC30 output.

## Results

| Command | Result |
|---|---|
| `python uc30/check_uc30.py --self-test` | **35/35** (all three Python versions) |
| `--metric` | 35 artefacts, decided 35 / cannot determine 0 |
| `--report` | 35 records / **525** field slots, 16 fail / 6 not-evaluable |
| schema over 35 fixtures (historical; current release 50) | **35/35 `VALID (shape only)`** |
| negative control: one digest changed | **FAIL / INCLUSION_MISMATCH** |
| `python demos/run_paris_pack.py --fetch ._work` | **PASS 11 / FAIL 0 / SKIP 0** (Node on PATH; without Node: 10 PASS / 1 SKIP) |

`run_report.json` is written by the runner; the per-case lines are the runner's own output.

## What this does not cover

- Linux/macOS; Python 3.11; other Node versions.
- Visual rendering of `pages/*.pdf`.
- Independence: the runner is still the author's machine. **G5 was 0 at the time; now 2 receipts (2026-11-29).**
- One page (`panorama`) was found stale at `12 checks` during this run and fixed on `main` (`a7595caf`); that is evidence the visual check is part of the test, not decoration.
