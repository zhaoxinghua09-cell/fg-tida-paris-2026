# Ecosystem run report (2026-12-11)

Every number in `ecosystem-flywheel-20261211.md` comes from a run on this machine against fresh clones, with the commit recorded per component:

| component | commit | result |
|---|---|---|
| aitb-bench | `a37d327613` | selftest PASS (3 expected-red), demo 3/3 |
| uibc-core | `7b56489e61` | 4130 passed / 53 failed / 23 errors |
| uibc-bench | `81dc433539` | PASS=166 FAIL=10 BLOCKED=5, **2 regressions vs baseline** |
| vectors | `84f37fad52` | matrix 8/8, adversarial 9/9, frozen 45/45 |
| open-review-bench | `b51c710c54` | 71/71 stations, selftest 16/16 |
| skillgate | `7aed5e654` | 5/5 groups |
| lgd-gate | `d3d88b49b` | L1 pending / L2 met / L3 pending |

**Verdict:** the measurement loop closes (each layer can refute the one below, and did today). The feedback loop is manual. The external loop is absent.

The report also lists the four things that would actually create the flywheel, in order of leverage.