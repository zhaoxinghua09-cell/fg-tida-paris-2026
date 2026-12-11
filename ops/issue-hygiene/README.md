# Issue / PR hygiene policy

A reproducible answer to "should this be closed?", instead of deciding case by case.

**Three rules**

1. Never auto-close a contributor's pull request. The second most common reason a PR is abandoned is that maintainers never reviewed it (22.6% in a 10-project study) — that delay is ours, not the author's.
2. Zero replies is not death. Outreach ("cross-link suggestion") may be cleaned; a `[Proposal]`, `[Use Case]` or `Contribution:` with no reply is a technical position still standing.
3. Chase once, then close — and say plainly that it closed for inactivity, not rejection, and can be reopened.

**Thresholds**: outbound PR idle ≥30d with red CI or conflicts → close; idle ≥30d but clean → leave (nudge only with `--nudges`); outreach issue 0 replies ≥30d → silent close; substantive issue with 0 replies → hold.

**Run**

    python tools/gh_hygiene.py --plan <triage plan.json>            # dry run
    python tools/gh_hygiene.py --plan <triage plan.json> --apply    # execute

Every action is written to `hygiene-ledger.json` with its reason, so it can be reviewed or reverted.

**Basis**: Apache Flink/Beam stale-PR discussions, SSW's "chase once, then close", ag2's `resolution:*` triage policy, the ACM study on contributor-abandoned PRs, and gstack's rule that a close must cite a checkable reason.