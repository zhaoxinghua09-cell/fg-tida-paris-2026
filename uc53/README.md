# Use case 53 — evidence-gated release and lifecycle control

Filed by Steven Zhao (independent expert) in the FG-TIDA use-case register; as of 2026-11-29 the
issue carries no comments, no working-group label, and the title is still the template's
`[Use Case] Evidence-gated release and lifecycle control fo…`. This folder is the material that
would make it reviewable. **Nothing here has been posted to #53.**

## What the case asks

A hospital lets a patient-facing agent act. Later someone asks: on what record was that release
allowed, and when it stopped, was the stop real? The case is not about how to trust an agent; it is
about whether the estate can produce, at review time, an evidence chain per stage and a terminal
stop that nothing follows.

## The shape

| stage | the gate it must carry | scope token | who may enter it |
|---|---|---|---|
| candidate | `intake-record` | `verify` | any enrolled member |
| verified | `verification-report` | `verify` | any enrolled member |
| released | `release-decision` | `release` | the accountable human, not an agent |
| monitored | `monitoring-log` | `monitor` | any enrolled member |
| withdrawn | stop is terminal | `release` | the accountable human |

Every stage also needs a `state_version` that strictly advances, evidence whose digest is a leaf of
the committed batch, an enrolled producer, and a grant that is live at the moment of entry.

## What was moved from use case 30, and what was not

Moved: the instrument shape — one synthetic record per defect, expected verdicts fixed in
`fixtures/EXPECTED.json` **before** the first run, a verdict per field, a named reason code instead
of prose, a case metric of "decided / cannot determine" rather than a composite score.

Not moved: the subject. Case 30 decides one batch of three acts; this case decides a sequence of
stages and a stop. Reusing case 30's twelve fields here would have been copying, not testing.

## Run it

```
python build_fixtures_uc53.py          # nine records designed from the case + EXPECTED.json
python redteam_uc53.py                 # two probes aimed at our own checker
python check_uc53.py --self-test       # 11/11 as expected
python check_uc53.py --metric          # artefacts 11 | decided 9 | cannot determine 2
python check_uc53.py --fields          # eleven-field matrix, TSV
```

One page for reading: `UC53_lifecycle.pdf` (stages on top, eleven records below, and what the red
team broke). A second page, `UC53_vs_neighbours.pdf`, puts the case against three neighbours from
the same register and says, row by row, where each of them is ahead — one requirement from #71 was
copied into the checker the same day, two are named as gaps that stay open.

Every fixture is synthetic; organisation, people and device names are placeholders; there is no
patient data.

## Who drives this

Same three lines as case 30: we can build the instrument and the page (done); only Steven can post
to #53 or ask a group to take it; any response from a group is theirs, not ours to solicit in their
name.
