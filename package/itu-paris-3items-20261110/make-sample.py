#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""make-sample.py — build the Annex A sample record and capture the exact check output."""
import json
import subprocess
import sys

sys.path.insert(0, ".")
from act_content_check import digest, canonical  # noqa: E402

act = {
    "action": "release-model",
    "resource": "model:fraud-v3",
    "parameters": {"region": "eu", "threshold": "0.82"},
    "principal": "org-a/agent-01",
    "audience": "org-b",
}
normalized = dict(act)
record = {
    "record_id": "DEC-2026-1110-001",
    "decided_at": "2026-11-10T10:00:00Z",
    "outcome": "permit",
    "consulted": {"policy": "pol-42", "version": "3"},
    "act": act,
    "act_binding": {"algorithm": "sha256", "digest": digest(normalized)},
}

open("record.json", "w", encoding="utf-8").write(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
print("DIGEST", record["act_binding"]["digest"])
print("CANONICAL", canonical(normalized).decode("utf-8"))

r = subprocess.run([sys.executable, "act_content_check.py", "record.json"], capture_output=True, text=True)
out = r.stdout.strip()
print("CHECK_EXIT", r.returncode)
print("CHECK_OUT", out)

r2 = subprocess.run([sys.executable, "act_content_check.py", "--selftest"], capture_output=True, text=True)
open("expected-output.txt", "w", encoding="utf-8").write(
    "$ python act_content_check.py record.json\n" + out + "\n\n"
    "$ python act_content_check.py --selftest\n" + r2.stdout.strip() + "\n"
)
print("WROTE record.json expected-output.txt")

