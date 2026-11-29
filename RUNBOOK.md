# RUNBOOK — re-run in five minutes (for FG-TIDA colleagues)

> Goal: take this repository and run all 11 suites with **one command**, no credentials, no git.
> Tested on Windows 11 / Python 3.13 (3.10+ should work), 2026-11-29.

## 1 One command

```bash
python demos/run_paris_pack.py --fetch ./_work
```

It will:

1. download the four repositories from `codeload.github.com` at their pinned commits, and unpack them with Python's built-in `tarfile`;
2. run the 11 suites in order;
3. write `demos/run_report.json`;
4. **exit 0 only if all 11 match**.

Expected last line:

```
PASS 11 / FAIL 0 / SKIP 0
```

## 2 What you need

| Item | Requirement | Note |
|---|---|---|
| Python | 3.10+ | standard library only; no `pip install` |
| Network | access to `codeload.github.com` | download only, nothing uploaded |
| node | optional | without node the JS wire suite is recorded as **SKIP** — not a pass, not a failure |
| Credentials | **none** | anonymous throughout |
| git | **not needed** | `--fetch` uses tarballs; use `--clone` only if you want git |

## 3 Three ways to run

```bash
python demos/run_paris_pack.py --fetch ./_work   # recommended: no git, no credentials
python demos/run_paris_pack.py --clone ./_work   # if git is available
python demos/run_paris_pack.py --from  ./_work   # if you already have a copy
```

## 4 Common snags (ones we hit)

1. **Unpacking with `tar.exe` on Windows fails** on repositories with non-ASCII paths ("Invalid empty pathname"). `--fetch` uses Python's `tarfile` and is unaffected; for manual extraction use 7-Zip or Python.
2. **`node` not on PATH**: the JS suite is recorded as SKIP. For a full 8/8, add node to PATH and run again.
3. **`SKIP` is not `PASS`**: SKIP is listed separately in the report, and exit 0 means "nothing failed", not "everything ran".

## 5 What this command does not prove

- Not independent verification: the person running it is still you and me. The `note` field in `run_report.json` says "A run by the author is not independent verification".
- Not that the conclusions are right: only that these tests, on these inputs, produced these results.
- Not a substitute for reading: the claims and boundaries are in `FINAL_PACK.md` and `pages/*`.

## 6 If you only read one page

- Overview: `pages/pack-map.html` (one screen)
- The three groups: `pages/wg-sheet-wg0/1/2.html`
- Gaps: `pages/our-gaps.html`
- Citations: `SOURCES.md`

## Link check

```bash
python uc30/check_links.py --write   # 404/410 fail; 403/network warn
```
