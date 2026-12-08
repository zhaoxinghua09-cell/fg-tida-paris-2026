#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scan_register.py — recount the FG-TIDA/use-cases register, so the numbers age visibly.

Why this exists
    register/REGISTER_SCAN.pdf is a snapshot: 50 issues, 16 with no comment, 3 truncated
    titles, 2 placed with a working group, read on 2026-11-29. A snapshot cannot stay true.
    This script re-reads the same fields from the public API so that "still 50" or "now 59"
    is a command, not a memory.

What it counts (same four fields the PDF page names)
    issues            issues, excluding pull requests
    closed            closed issues
    no_comment        issues with comments == 0
    template_title    titles still shaped like template text
    wg_label          issues carrying a wg*/group* label
    filed_by_us       issues whose author is one of the owner accounts

Usage
    python register/scan_register.py                    # human-readable
    python register/scan_register.py --json out.json    # also write the raw counts
    GITHUB_TOKEN=... python register/scan_register.py   # avoids the 60/h anonymous limit

Exit code 0 when the API answered, 4 when it did not. It never edits any file by itself.
"""
import argparse
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))

REPO = "FG-TIDA/use-cases"
OWNERS = ("zhaoxinghua09-cell", "LGD-Eval", "stevenzhao07")
TEMPLATE = re.compile(r"<[^>]*>|template|placeholder", re.I)


def get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "scan_register/1.0",
    })
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", "token " + tok)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch_all():
    out, page = [], 1
    while True:
        chunk = get("https://api.github.com/repos/%s/issues?state=all&per_page=100&page=%d"
                    % (REPO, page))
        if not isinstance(chunk, list) or not chunk:
            break
        out += chunk
        if len(chunk) < 100:
            break
        page += 1
    return [x for x in out if "pull_request" not in x]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    a = ap.parse_args()
    try:
        issues = fetch_all()
    except Exception as exc:                                  # noqa: BLE001
        print("API 没答上来：%s" % exc)
        print("（匿名每小时 60 次；给 GITHUB_TOKEN 可绕开）")
        return 4

    no_comment = [x["number"] for x in issues if x["comments"] == 0]
    tpl = [x["number"] for x in issues if TEMPLATE.search(x["title"] or "")]
    wg = [x["number"] for x in issues
          if any(re.match(r"^(wg|group)", (l or {}).get("name", ""), re.I) for l in x["labels"])]
    us = [x["number"] for x in issues if (x.get("user") or {}).get("login") in OWNERS]
    counts = {
        "repo": REPO,
        "issues": len(issues),
        "closed": sum(1 for x in issues if x["state"] == "closed"),
        "no_comment": len(no_comment),
        "no_comment_ids": sorted(no_comment),
        "template_title": len(tpl),
        "template_title_ids": sorted(tpl),
        "wg_label": len(wg),
        "wg_label_ids": sorted(wg),
        "filed_by_us": len(us),
        "filed_by_us_ids": sorted(us),
    }
    print("issues %d（closed %d）｜无评论 %d｜模板标题 %d %s｜带组标签 %d %s｜我方 %d"
          % (counts["issues"], counts["closed"], counts["no_comment"],
             counts["template_title"], counts["template_title_ids"],
             counts["wg_label"], counts["wg_label_ids"], counts["filed_by_us"]))
    if a.json:
        out = os.path.realpath(a.json)
        if not out.startswith(os.path.realpath(HERE) + os.sep):
            print("refused: --json 必须落在本仓目录内（%s）" % a.json, file=sys.stderr)
            return 2
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(counts, fh, ensure_ascii=False, indent=1)
        print("写到 %s" % a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
