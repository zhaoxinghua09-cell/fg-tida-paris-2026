# Ownership: who edits what

Two sessions share this workspace. Within one day they duplicated the same reconciliation on `docs/PRE-RELEASE-REVIEW.md` and `tools/render-pre-release-matrix.mjs`, and — because both run as agent `lead` — the lock could not tell them apart.

`docs/OWNERSHIP.md` splits the workspace by **who consumes each artefact**, not by directory, and marks shared files (the gate machinery, `AGENTS.md`, the published mirror) with three rules: append rather than restructure, take the lock before editing, re-read the remote head before publishing.

## Fix shipped with it

`ws_lock.py` now qualifies a hand-supplied holder with the session id: `--holder lead` is stored as `lead#4739a381`. Before this, both sessions wrote the same holder string and each believed it held the lock.

## Status of the split

The division is a **proposal** — the other session has not confirmed it. What is already enforced is the mechanical part: distinguishable holders, TTL takeover, and `base_tree` pushes that never overwrite.