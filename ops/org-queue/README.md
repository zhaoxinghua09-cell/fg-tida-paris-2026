# Organisation queue coverage

The per-account triage covered repositories owned by the three accounts (36/8/3 PRs, 72/9/8 issues). It silently missed every repository owned by an **organisation** — 6 organisations, ~77 repositories, **100 open items** (44 PRs, 56 issues) were never looked at.

This tool closes that blind spot.

## What it does

    python tools/gh_org_queue.py --orgs UIBC,SynomosAI,AITB-Bench,NOSAI-Federation,Medxpert-org,LGD-AI --out queue.json

Pages through `search/issues?q=org:<name> state:open`, and flags each item **ours** (authored by one of the three accounts) or **external**, with age and idle days.

## Why the split matters

The hygiene policy (`ops/issue-hygiene`) forbids auto-closing a contributor's PR. So the first question about any organisation item is not "how old is it" but "whose is it":

- **ours** — may be merged, rebased or closed under the normal policy;
- **external** — never closed for staleness, no matter the age.

## First run (2026-12-11)

| org | issues | PRs |
|---|---|---|
| UIBC | 8 | 13 |
| SynomosAI | 17 | 0 |
| NOSAI-Federation | 31 | 14 |
| Medxpert-org | 0 | 15 |
| AITB-Bench | 0 | 1 |
| LGD-AI | 0 | 1 |

100 items: 36 ours (14 PRs, 22 issues), 64 external. The oldest is 243 days (NOSAI-Federation/agent-governance-vocabulary#6) — a substantive vocabulary discussion, correctly left alone.

Every one of our 36 items was younger than 30 days, so the stale policy had nothing to close. Two mechanical actions did apply: `UIBC/uibc-core#843` was superseded by `#859` (same proof file, newer OTS), and `UIBC/uibc-bench#29` was clean and merged.