#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild SITE_MANIFEST.json from the tracked files (stdlib only).

    python tools/build_site_manifest.py
"""
import hashlib, json, os, subprocess, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    GIT = r"C:\Users\Administrator\.local\mingit-2.56.0.4\cmd\git.exe"
    if not os.path.exists(GIT):
        GIT = "git"
    out = subprocess.check_output([GIT, "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, text=True).splitlines()
    files = []
    EXCLUDE = ("_work/", "._work/", "runs/", "__pycache__/", ".tmp", "dist/", "build/", ".egg-info")
    for rel in sorted(out):
        rel = rel.strip()
        if not rel or rel == "SITE_MANIFEST.json":
            continue
        if rel.startswith(EXCLUDE) or "/__pycache__/" in rel:
            continue
        p = os.path.join(ROOT, rel.replace("/", os.sep))
        if not os.path.isfile(p):
            continue
        b = open(p, "rb").read()
        files.append({"path": rel, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
    manifest = {"created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime()), "files": files}
    path = os.path.join(ROOT, "SITE_MANIFEST.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("manifest: %d files, %d bytes" % (len(files), os.path.getsize(path)))


if __name__ == "__main__":
    main()
