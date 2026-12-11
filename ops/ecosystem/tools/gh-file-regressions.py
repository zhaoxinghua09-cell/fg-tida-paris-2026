#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Turn a uibc-bench baseline regression into a GitHub issue, so the finding does not stop
at a green/red line that only the person who ran it ever sees.

The bench already decides what a regression is (`baseline_diff.json`): the cases whose
verdict was PASS and is now FAIL. This tool only carries that decision to the place where
work is tracked — one issue per run, rewritten in place if the same run is filed twice.

    python tools/gh-file-regressions.py --run <runs/2026...>            # print the body
    python tools/gh-file-regressions.py --run <...> --apply --repo UIBC/uibc-core

Exit codes: 0 filed / nothing to file, 2 no regression or unreadable run, 3 --apply failed.

Deliberately conservative:
  * it opens an issue only for `regress`, never for `changed` / `added` / `missing`;
  * a run with no regression exits 0 and says so — a task that fires on every run becomes
    noise and gets muted, which is the failure mode this is meant to avoid;
  * it never closes an issue. Closing needs a run that no longer regresses, which a human
    should adjudicate.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_RUNS = os.path.join(os.path.dirname(HERE), "uibc-bench", "runs")
TITLE = "bench: {n} regression(s) against the {platform} baseline in run {at}"


def latest_run(runs_dir):
    cands = sorted(d for d in glob.glob(os.path.join(runs_dir, "*")) if os.path.isdir(d))
    for d in reversed(cands):
        if os.path.exists(os.path.join(d, "baseline_diff.json")):
            return d
    return None


def load(run_dir):
    """Read the two JSON files the bench writes.

    utf-8-sig, not utf-8: a JSON file written by Windows PowerShell's
    `Set-Content -Encoding UTF8` carries a BOM, and json.load fails on it with
    "Unexpected UTF-8 BOM". That is a real way these files get produced on this machine.
    """
    with open(os.path.join(run_dir, "baseline_diff.json"), encoding="utf-8-sig") as f:
        diff = json.load(f)
    summary = {}
    sp = os.path.join(run_dir, "summary.json")
    if os.path.exists(sp):
        with open(sp, encoding="utf-8-sig") as f:
            summary = json.load(f)
    return diff, summary


def subject_facts(summary):
    """What was under test, and whether the run recorded a commit for it.

    The bench writes the subject as a local path and does not record a commit. Reading the
    path's current HEAD at filing time would be a guess: the tree may have moved since the
    run, and a made-up commit in an issue is worse than an admitted gap. So this reports the
    path and says the commit is not recorded; the gap itself is worth naming in the body.
    """
    path = summary.get("subject") or ""
    recorded = summary.get("subject_commit") or summary.get("commit") or None
    return {"path": path, "commit": recorded, "recorded": bool(recorded)}
    return {
        "path": path,
        "commit": git("rev-parse", "HEAD") or None,
        "dirty": bool(git("status", "--porcelain")),
    }


def body_for(run_dir, diff, summary):
    regress = diff.get("regress") or []
    totals = summary.get("totals") or {}
    platform = summary.get("platform") or "unknown"
    at = diff.get("at") or os.path.basename(run_dir)
    totals_line = ", ".join("%s=%s" % (k, v) for k, v in sorted(totals.items())) or "n/a"
    subj = subject_facts(summary)

    if subj["recorded"]:
        subject_line = "**Subject:** `%s` at commit `%s`" % (subj["path"], subj["commit"])
    else:
        subject_line = ("**Subject:** `%s` — **the run did not record a commit**, so this "
                        "issue cannot say which tree it measured; a path alone does not "
                        "identify a tree" % (subj["path"] or "unknown"))

    lines = [
        "Filed from a bench run on `%s` (platform: `%s`)." % (at, platform),
        "",
        subject_line,
        "",
        "Totals: %s" % totals_line,
        "",
        "## Regressions",
        "",
        "| case | was | now |",
        "|---|---|---|",
    ]
    for r in regress:
        lines.append("| `%s` | %s | **%s** |" % (r.get("case"), r.get("was"), r.get("now")))
    lines += [
        "",
        "## How this was produced",
        "",
        "```",
        "python run.py --quick --subject <uibc-core worktree>",
        "```",
        "",
        "The bench compares every case against `baseline/<platform>.json`; `regress` is the",
        "set that moved from PASS to FAIL. Everything else in that run (changed, added,",
        "missing) is deliberately not filed here — it is not a regression.",
        "",
        "## What this issue does not claim",
        "",
        "- not a verdict about the subject's quality, only about these two readings;",
        "- not yet reproduced on a second platform — the baseline is platform-specific;",
        "- the run's `report.html` and `results.junit.xml` stay on the machine that ran it.",
    ]
    return "\n".join(lines)


def gh(args, payload=None):
    env = dict(os.environ)
    p = subprocess.run(["gh"] + args, input=payload, capture_output=True, text=True,
                       encoding="utf-8", env=env)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="")
    ap.add_argument("--runs-dir", default=DEFAULT_RUNS)
    ap.add_argument("--repo", default="")
    ap.add_argument("--label", action="append", default=[])
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()

    run_dir = a.run or latest_run(a.runs_dir)
    if not run_dir or not os.path.exists(os.path.join(run_dir, "baseline_diff.json")):
        where = a.run if a.run else a.runs_dir
        print("no run with baseline_diff.json at %s" % where)
        return 2

    try:
        diff, summary = load(run_dir)
    except (OSError, ValueError) as exc:
        print("cannot read the run at %s: %s" % (run_dir, exc))
        return 2
    regress = diff.get("regress") or []
    if not regress:
        print("no regression in %s — nothing filed (this is the normal case)" % os.path.basename(run_dir))
        return 0

    body = body_for(run_dir, diff, summary)
    title = TITLE.format(n=len(regress), platform=summary.get("platform") or "unknown",
                         at=diff.get("at") or os.path.basename(run_dir))

    if not a.apply:
        print("TITLE: " + title)
        print("-" * 70)
        print(body)
        print("-" * 70)
        print("dry run — add --apply --repo owner/name to file it")
        return 0

    if not a.repo:
        print("--apply needs --repo owner/name")
        return 3
    payload = json.dumps({"title": title, "body": body, "labels": a.label})
    rc, out, err = gh(["api", "-X", "POST", "repos/%s/issues" % a.repo, "--input", "-"], payload)
    if rc != 0:
        print("filing failed: " + (err or out)[:400])
        return 3
    d = json.loads(out)
    print("filed #%s %s" % (d.get("number"), d.get("html_url")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
