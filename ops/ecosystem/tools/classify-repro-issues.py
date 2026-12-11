#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Classify issue bodies: does this issue carry an external reproduction record?

The three-layer accounting in the plan separates
  (1) somebody reproduced our result on their own machine,
  (2) somebody wrote an independent implementation,
  (3) somebody contributed code.
Layer 1 is the only one with real examples today, and until now it was found by reading.

A reproduction record, as the one example in Open Review Bench does it, contains at least:
  * a commit reference (7-40 hex) for the thing being reproduced,
  * a digest of the artifact it ran (sha256 or a shorter hex digest),
  * the command it ran,
  * a stated result (a count, a verdict, or an exit code).
Anything else is classified as `other` and never counted as evidence.

    python tools/classify-repro-issues.py --repo SynomosAI/open-review-bench [--include-closed]

This is a filter, not a verdict: it says "this issue is worth reading as layer-1 evidence",
not "this evidence is sufficient". The distinction matters and is printed with the result.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

COMMIT = re.compile(r"\b[0-9a-f]{7,40}\b")
DIGEST = re.compile(r"\b[0-9a-f]{32,64}\b")
CMD = re.compile(r"```|`[^`\n]{3,}`|\bpython3? [\w./-]+|\bnpm (?:i|install|run)\b|\bcargo \w+")
RESULT = re.compile(r"\b(?:exit(?:ed)?(?: code)?[ =:]\s*\d+|pass(?:ed)?\b|\d+\s*/\s*\d+\b|"
                    r"58/58|FAIL|INCONCLUSIVE|PASS)\b", re.I)
CLAIM = re.compile(r"\b(?:claim|reproduc|rerun|re-run|outside|independent|evidence|result)\b", re.I)

OURS = {"zhaoxinghua09-cell", "LGD-Eval", "stevenzhao07"}


def gh(*args):
    p = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    return p.stdout if p.returncode == 0 else ""


def classify(body):
    body = body or ""
    hits = {
        "commit": bool(COMMIT.search(body)),
        "digest": bool(DIGEST.search(body)),
        "command": bool(CMD.search(body)),
        "result": bool(RESULT.search(body)),
        "claim": bool(CLAIM.search(body)),
    }
    critical = hits["commit"] and hits["digest"] and hits["command"] and hits["result"]
    return ("reproduction" if critical else "other"), hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--include-closed", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()

    state = "all" if a.include_closed else "open"
    issues = json.loads(gh("api", "repos/%s/issues?state=%s&per_page=100" % (a.repo, state)) or "[]")
    rows = []
    for it in issues:
        if "pull_request" in it:
            continue
        layer, hits = classify(it.get("body"))
        rows.append({
            "number": it["number"], "author": it["user"]["login"],
            "state": it["state"], "layer": layer, "hits": hits,
            "title": it["title"][:80],
        })

    repro = [r for r in rows if r["layer"] == "reproduction"]
    ext = [r for r in repro if r["author"] not in OURS]
    own = [r for r in repro if r["author"] in OURS]
    print("%s  issues=%d  reproduction-like=%d (external=%d, ours=%d)  other=%d"
          % (a.repo, len(rows), len(repro), len(ext), len(own), len(rows) - len(repro)))
    for r in ext:
        h = r["hits"]
        print("  EXTERNAL #%-4d %-20s %s" % (r["number"], r["author"], r["title"]))
        print("        commit=%s digest=%s command=%s result=%s" %
              (h["commit"], h["digest"], h["command"], h["result"]))
    for r in own:
        print("  ours     #%-4d %s" % (r["number"], r["title"]))
    print("note: a match means 'worth reading as layer-1 evidence', not 'sufficient evidence'.")
    if a.json:
        json.dump(rows, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("OUT=" + a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
