# RERUN INVITATION — one command, five minutes, no credentials

We are asking for one thing: **run this once and tell us what you got.** It is the only result we cannot produce for ourselves.

## What to run

```bash
git clone --depth 1 https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026.git
cd fg-tida-paris-2026
python demos/run_paris_pack.py --fetch ./_work
```

- Python 3.10+ (tested on 3.13); standard library only; no `pip install`.
- No account, no token, no credentials.
- `node` is optional: if it is missing, the JavaScript wire suite is recorded as `SKIP`, not as a pass.
- On a clean machine the run takes about two minutes.

Expected last line:

```
PASS 13 / FAIL 0 / SKIP 0
```

## What to send back

Either open an issue with the command output, or fill this in:

```
OS / Python version:
node present: yes / no
exit code:
last line:
anything that failed, verbatim:
```

## What we will do with it

- Add it to `runs/self/` with your handle and the date, and to `runs/SHA256SUMS.txt`.
- If it differs from ours, we will say so on the front page rather than quietly keep ours.

## What you are not asked to do

- You are not asked to endorse, adopt, or certify anything.
- You are not asked to agree with the conclusions.
- You are not asked to sign your name to a judgement; a terminal transcript with the OS and Python version is enough.

## Why it matters

Every number in this repository was produced by the author. A run by someone with no relation to us is the difference between "the author says it works" and "it worked somewhere else". That is the one gap `RUNBOOK.md` cannot close by itself.
