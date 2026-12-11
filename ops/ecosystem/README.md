# Regression → issue

The missing half of the transmission belt that `AITB + uibc + orb` presets started. A bench run that finds a regression currently ends in a red exit code that only the person who ran it ever sees. This carries the decision to where work is tracked.

    python tools/gh-file-regressions.py --run <runs/2026...>              # print the body
    python tools/gh-file-regressions.py --run <...> --apply --repo owner/name

## What it files, and what it refuses to file

`uibc-bench` already decides what a regression is: `baseline_diff.json` separates `regress` (PASS → FAIL) from `changed`, `added` and `missing`. Only `regress` is filed. A run that added ninety cases or lost twenty is not a regression and does not open an issue.

Three deliberate behaviours, each with a self-test:

| path | behaviour | exit |
|---|---|---|
| regressions present | prints the issue body (or files it with `--apply`) | 0 |
| no regression | says so and files nothing — a task that fires every run gets muted | 0 |
| unreadable run | one line naming the path and the reason, no traceback | 2 |

It reads JSON as `utf-8-sig`: a file written by Windows PowerShell's `Set-Content -Encoding UTF8` carries a BOM, and a plain `utf-8` read fails on it. That was found by the self-test, not by reasoning.

It never closes an issue. Closing requires a later run that no longer regresses, and that adjudication should be a person's.

## What it does not claim

The issue text says so itself: it is not a verdict about the subject's quality, only about those two readings; it has not been reproduced on a second platform (baselines are platform-specific); and the run's `report.html` / `results.junit.xml` stay on the machine that produced them.

## Current output

Against the 2026-12-11 run of `uibc-core` at `7b56489e61` (166 PASS / 10 FAIL / 5 BLOCKED), the body it produces names exactly two regressions:

| case | was | now |
|---|---|---|
| `C4 空证据包 → INCONCLUSIVE(exit1)` | PASS | **FAIL** |
| `G6 50MB 证据包校验` | PASS | **FAIL** |

Not filed: which repository and which labels should receive it is a policy decision, not a technical one.
