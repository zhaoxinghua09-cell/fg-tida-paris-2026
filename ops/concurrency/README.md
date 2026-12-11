# Concurrency: an advisory lock per shared artefact

Two sessions were editing this workspace at the same time. Nothing was lost — pushes use `base_tree` — but both sides believed their edit was live:

| evidence | detail |
|---|---|
| same file, two writers | `tools/pre-release-check.mjs` edited 17 seconds apart by two sessions |
| remote moved between read and write | my merge was `24a9d234`; the next push read head `5cdb0609` |
| PR numbers skipped | #137 then #141; #138–#140 belonged to the other session |

`ws_lock.py` makes the second writer visible **before** they start: one JSON file per resource under `.state/locks/`, keyed by file or file family.

    python tools/ws_lock.py check   --key tools/pre-release-check.mjs   # 0 free/mine, 3 held
    python tools/ws_lock.py acquire --key tools/pre-release-check.mjs --why "P21 fix"
    python tools/ws_lock.py release --key tools/pre-release-check.mjs
    python tools/ws_lock.py status

- holder = first 8 chars of `DSH_SESSION_ID` + ASCII hostname;
- TTL 120 minutes: a stale lock is taken over automatically with a printed warning, so a crashed session does not block the workspace;
- `--steal "<reason>"` only when the other session is confirmed gone.

It is advisory by design: it does not prevent an edit, it only makes the collision visible. Real protection comes from `base_tree` pushes (never overwrite), the TTL (never deadlock), and this protocol (never forget).

Verified 2026-12-11: free/mine/held/refused/takeover all behave as stated (see `docs/CONCURRENCY-PROTOCOL.md` §六).