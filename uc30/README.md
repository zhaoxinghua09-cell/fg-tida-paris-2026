# UC30 — the parts that were missing

Published in the public showcase repository (`zhaoxinghua09-cell/fg-tida-paris-2026`, folder `uc30/`), sealed by the Assurance Instrument Test Bench on 2026-11-29, and runnable there without a clone.

What this folder is: the structure use case 30 never had. The case text exists and has been filed since
2026-10-15; what sat empty was the reviewable scaffolding around it. Everything here is synthetic.

| File | What it answers |
|---|---|
| `UC30_field_matrix.pdf` / `uc30_matrix.html` | 101 records × 21 checks, one page — the column that broke, not an argument about the verdict |
| `UC30_format_lane.pdf` / `uc30_format_lane.html` | Ten receipt drafts read from their own text against five questions — a printed sentence with its section under every marked cell |
| `UC30_CHAIR_QA.pdf` / `uc30_chair_qa.html` | Eight questions a chair asks first, each answered by a file that exists — the last one is answered &ldquo;nobody yet&rdquo; |
| `UC30_seven_gates.pdf` / `.html` | Which of seven gates we can already answer, which are partial, which are blank |
| `UC30_vs_peers.pdf` / `uc30_peers.html` | Four use cases side by side: what each one actually hands a reviewer |
| `uc30_report.json` | 101 records × 19 fields each with `ok` / `fail` / `ne` per field — the per-field not-evaluated marker, produced not inferred |
| `REQUIREMENTS_MAP.md` | Each of the case's five requirements (R1–R5): what would evidence it, what we hold, what is missing |
| `R4_SLOTS_DRAFT.md` | A draft slot map from record fields to EU MDR Annex II §3/§4/§6 and 21 CFR 807.87/807.92 — unread by any regulatory reader, counted as no evidence |
| `check_uc30.py` | A field-by-field discriminator returning PASS / FAIL / NOT EVALUABLE plus a reason code |
| `fixtures/*.json` | 101 records: 26 pass, 19 fail, 7 not-evaluable (composition is whatever `fixtures/EXPECTED.json` says, not a hand-kept tally) |
| `fixtures/EXPECTED.json` | 35 answers, fixed before anybody runs it |
| `RUN_RECORD.md` | A blank form for a person who runs it — blank fields are pending inputs, not facts |
| `RULES_UC30.md` | Two sentences the case was missing: a stopping rule and a four-condition admissibility test |
| `build_fixtures.py` | Rebuilds the 23 record fixtures; the 12 stage fixtures come from build_lifecycle_fixtures.py |
| `schema/evidence_record.schema.json` | The record's shape as a draft 2020-12 schema — adoptable without reading our code |
| `schema/validate_record.py` | Validates any record against it; `--all` writes the 35 verdicts to JSON |
| `schema/division.py` | Which layer catches what: the schema rejects 2 of 11, the checker 10, plus three shape-only controls |
| `schema/SCHEMA_DIVISION.pdf` | That division on one page, including the defect the schema found in our own checker |

## One command

```
python check_uc30.py --self-test
```

Observed on 2026-11-29:

```
PASS           fx_authorized                 -                     all 12 fields hold
FAIL           fx_tampered_evidence          INCLUSION_MISMATCH
NOT EVALUABLE  fx_unauthorized_same_shape    AUTHORITY_NOT_CURRENT
FAIL           fx_unclaimed_item             CLAIM_UNMAPPED
FAIL           fx_unversioned_item           STATE_VERSION_MISSING
FAIL           fx_scope_not_covering         SCOPE_NOT_COVERING
FAIL           fx_order_violation            ORDER
FAIL           fx_duplicate_item             DUPLICATE_ITEM
FAIL           fx_registry_drift             REGISTRY_ROOT_MISMATCH
NOT EVALUABLE  fx_unenrolled_producer        PRODUCER_NOT_ENROLLED
FAIL           fx_version_wrong_type         STATE_VERSION_MALFORMED
self-test 101/101 as expected
```

Four modes: `--self-test` (35 answers, including the 12 lifecycle stages), `--report` (2121 field slots to JSON, the per-field marker), `--metric` (the case's own counting rule: decided vs cannot-determine,
plus a reason-code histogram, never a composite score), `--fields` (the 15-column grid as TSV, which is
what `UC30_field_matrix.pdf` draws). Lifecycle stages and their boundaries: `LIFECYCLE.md`.

Negative control, observed: change one character of one digest in the authorised record and the same command
returns `FAIL / INCLUSION_MISMATCH`. A discriminator that cannot fail is a rubber stamp.

## Where the shape came from

Not invented here. A record set of identical shape against one grant, each negative broken in exactly one place, extends
the design use case 9 uses; the caveat that passing a frozen set is *evidence of case consistency only*, not of
general validity, is use case 12's wording. The record a reader is most likely to wave through — authority
absent, shape identical — is line three, and it is `NOT EVALUABLE`, not a pass.

## Who drives this

We do, because we filed it: the case is ours, `zhaoxinghua09-cell`, 2026-10-15. Nobody else is going to
maintain a use case they did not write, and four comments with zero replies is what "not driven" looks like.

What driving means, precisely:

1. **Ours to maintain** — the register entry, the evidence, and the answers to anyone who asks are our work.
   That is what this folder is for.
2. **Not ours to decide** — placement in a working group is the chair's call, not the author's. We can ask for
   a label; we cannot assign ourselves to an agenda. The Paris session is in-person only, so the ask has to
   travel by written route or through a colleague who is there.
3. **The cost of not driving is visible** — an unfiled author's case does not get reviewed, and a case that is
   not reviewed does not become text.

So the sequence is: post one status comment (needs Steven's word), hand a stranger the eleven-line run, ask the
chair for a label. Until the first step happens, everything here is preparation, however complete.

## What this is not

Not conformance, not an implementation of the case, not agreed text, and not a substitute for the case body.
The fixtures are synthetic — placeholder organisations, placeholder people, digests over placeholder text.
No production, customer or device data is here.

## What is still missing

- **R4 (MDR/FDA slot mapping): a draft, not evidence.** `R4_SLOTS_DRAFT.md` maps six field groups onto
  Annex II §3/§4/§6 and 21 CFR 807.87/807.92, and ends with the three questions only a regulatory reader can
  answer. Until they answer, it counts as nothing.
- **R5 (per-field "not evaluated"): fixture scope only.** The matrix shows a per-field verdict on synthetic
  records; on a real record the reader still gets a whole-record verdict.
- **One gate is genuinely blank:** nobody outside this team has answered this case. No command in this folder
  can fill that.

- PCCP-Bench ↔ UC30 crosswalk, with the boundary: [uc30/PCCP-CROSSWALK.md](uc30/PCCP-CROSSWALK.md).
## Product manual

Full manual: [`PRODUCT-MANUAL.md`](PRODUCT-MANUAL.md); 28-stage requirement table: [`STAGE-MATRIX.md`](STAGE-MATRIX.md).
