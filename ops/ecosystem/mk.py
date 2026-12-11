import json
import subprocess
import sys

REPO = "zhaoxinghua09-cell/fg-tida-paris-2026"

BODY = """Adds `ops/ecosystem/frozen-bytes.md`: what happened when the same one-line portability fix was tried against three gates in two repositories.

**The bug, once.** `subprocess.run(..., text=True)` decodes a child's UTF-8 output with the console code page. On a cp936 box the decode throws in the reader thread and the captured output arrives as `None` — surfacing as `AttributeError: 'NoneType' has no attribute 'strip'` (twice, in two different tools) and as `UnicodeDecodeError: 'gbk' …` in a third repository. Three symptoms, one cause.

**What each gate did.** A snapshot that names its ruler by digest must not survive a change to that ruler. A published record that names bytes must not survive a change to those bytes. Both gates fired, both correctly. Unblocking either needs HTTPS or a maintainer token, which this machine does not have.

**Two dead ends, recorded so they are not retried.** Narrowing to the un-pinned files does not help: the test that runs the reverted tool as a subprocess hits the same decode bug and returns `None`, so the reachable states are "red because the bug is present" and "red because the measurement is stale".

**The conclusion is not "the gates are too strict".** It is that this ecosystem's closure has a price: every cross-cutting change has to drag its re-measurements with it, and an outside person cannot know that before trying. The artefact worth adding is a line in each CONTRIBUTING saying so.

State left behind, with what each pull request still needs:
- `UIBC/uibc-core#875` — closed, branch keeps the patch and the re-sealed receipt (`OUTSIDER OK tree=b08a9189743d`);
- `SynomosAI/open-review-bench#61` — open, full round measured green here (19 steps, 16 writers, exit 0), only the unfrozen core asset red;
- `AITB-Bench/aitb-bench#11` — merged.
"""

payload = {"title": "docs: what a portability fix costs three repositories",
           "head": "ops-frozen-bytes", "base": "main", "body": BODY}
p = subprocess.run(["gh", "api", "-X", "POST", "repos/%s/pulls" % REPO, "--input", "-"],
                   input=json.dumps(payload), capture_output=True, text=True, encoding="utf-8")
print("create rc=", p.returncode)
if p.returncode != 0:
    print((p.stdout or "")[:400]); print((p.stderr or "")[:400]); sys.exit(1)
d = json.loads(p.stdout)
num = d["number"]
print("PR", num, d.get("html_url"))

m = json.dumps({"merge_method": "squash", "commit_title": "docs: frozen bytes across three gates",
                "commit_message": "Records the shared cause and the two dead ends so the next attempt starts informed."})
r = subprocess.run(["gh", "api", "-X", "PUT", "repos/%s/pulls/%d/merge" % (REPO, num), "--input", "-"],
                   input=m, capture_output=True, text=True, encoding="utf-8")
print("merge:", (r.stdout or r.stderr)[:160])
