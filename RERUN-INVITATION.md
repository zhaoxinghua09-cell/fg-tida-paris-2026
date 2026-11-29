# RERUN INVITATION — one command, a few minutes, no credentials

We are asking for one thing: **run this once and tell us what you got.** It is the only result we cannot produce for ourselves.

## What to run (pick one)

**A. Minimal, offline, ~5 seconds** — checks the record instrument only:

```bash
git clone --depth 1 https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026.git
cd fg-tida-paris-2026
python uc30/check_uc30.py --self-test
```

Expected: `self-test 52/52 as expected`.

**B. Full pack, ~5 minutes, needs network for four pinned repos** — checks the whole contribution:

```bash
git clone --depth 1 https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026.git
cd fg-tida-paris-2026
python demos/run_paris_pack.py --fetch ./_work
```

Expected last line: `PASS 11 / FAIL 0 / SKIP 0`.

**Pinned release (optional, recommended for a citable receipt):**

```bash
git clone --branch uc30-release-20261129-v4 --depth 1 \
  https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026.git
```

- Python 3.10+ (tested on 3.10 / 3.12 / 3.13); standard library only; no `pip install`.
- No account, no token, no credentials.
- `node` is optional: if missing, the JavaScript wire suite is recorded as `SKIP`, not as a pass.
- The full pack clones four public repositories at pinned commits; if GitHub is unreachable, say so and send the minimal run instead.

## What to send back

Open an issue, or reply with:

```
OS / Python version:
node present: yes / no
which run: minimal / full / pinned
exit code:
last line:
anything that failed, verbatim:
```

## What we will do with it

- Add it to `runs/self/` with your handle and the date, and to `runs/SHA256SUMS.txt`.
- If it differs from ours, say so on the front page rather than quietly keep ours.
- It counts as one independent receipt (G5); it is not an endorsement.

## What you are not asked to do

- You are not asked to endorse, adopt, or certify anything.
- You are not asked to agree with the conclusions.
- You are not asked to sign your name to a judgement; a terminal transcript with the OS and Python version is enough.

## Why it matters

Every number in this repository was produced by the author. A run by someone with no relation to us is the difference between "the author says it works" and "it worked somewhere else". That is the one gap `RUNBOOK.md` cannot close by itself.
