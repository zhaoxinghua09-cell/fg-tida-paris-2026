# UC30 — status row, written 2026-11-29 (by us, not a group decision)

Read from the public issue and this folder; every number below can be checked.

| | |
|---|---|
| Case | FG-TIDA use case 30 — agent-team delivery of regulated medical-device compliance work |
| Filed | 2026-10-15, by us (`zhaoxinghua09-cell`) — the case is ours to maintain |
| Comments on the issue | 4 — all ours; **0 replies from anyone else** |
| Labels | `use-case` only; no working-group label, so it sits in the register table, not in a group's ledger |
| Last thing we did there | 2026-11-26, five candidate D1 terms |
| Where it lives now | public showcase repository, folder `uc30/`, one root-page row; sealed by AITB on 2026-11-29 at strict 7/7, runnable there without a clone |
| Comparable thread (UC21) | 71 comments, 8 participants, `wg1-cdra:secondary` + `wg2-ibea:primary` |

## Done

- Case text, filed; three follow-up comments carrying runnable links (2026-10-27), a register-entry formulation (11-05), per-item inclusion proofs (11-24), five D1 terms (11-26).
- 2026-11-29, this folder: seven-gate table (one page); **43** synthetic fixtures, each broken in exactly one place; a field-by-field discriminator with seventeen checks and ten reason codes; expected answers fixed before the first run; self-test **11/11**; the matrix page (`UC30_field_matrix.pdf`); the case's own metric implemented (`--metric`: 11 decided, 0 cannot determine, histogram by reason code); `REQUIREMENTS_MAP.md` mapping R1–R5 to what we actually hold; two written rules; a blank human run record.
- 2026-11-29, `schema/`: a JSON Schema (draft 2020-12) for the record's shape, a validator a reader can point at
  any record, and the division table — the schema rejects two of eleven fixtures, the checker ten, and the
  schema's first negative control exposed a hole in our own checker (an integer `state_version` used to pass);
  the checker now returns `STATE_VERSION_MALFORMED`.

## Not done

- **R4 is a draft, not evidence.** `R4_SLOTS_DRAFT.md` maps six field groups onto Annex II §3/§4/§6 and
  21 CFR 807.87/807.92 and stops at three questions for a regulatory reader; R1–R3 are evidenced at fixture
  scope only; R5 is per-field on synthetic records, whole-record on a real one.
- The claim map exists for the fixtures, not for the live case (Q1 partial).
- No admissibility check applied to a real option set (Q3 partial; rule written, not exercised).
- No veto/expiry at the composition layer (Q5 partial).
- **No outsider has ever answered (Q2 none).** This is the gate no artifact in this folder can fill.
- No working-group label; the label request is external posting and waits for Steven.

## Who moves it, and which part is not ours

Ours: the register entry, the evidence, the answers, the maintenance. Not ours: placement in a working group —
that is the chair's call. We can ask for a label; we cannot put ourselves on an agenda, and the Paris session
is in-person only.

## Next three moves

1. Ask one person outside the team to run `python check_uc30.py --self-test` and send back eleven lines + machine. Turns Q2 from none to partial.
2. Post a single status comment on the issue (links to this folder, the eleven answers, the gate table and the matrix page) and request a working-group label. Needs Steven's word; not posted by us.
3. Close R4 with a named regulatory reader, or record that it stays empty — but do not draft it alone.

## Wording discipline

"Driving the case" here means: gates answerable, fixtures runnable, one outsider's answer recorded. It does
not mean the case is met, endorsed or adopted. Nothing in this folder is agreed text. Passing a frozen set
would be evidence of case consistency only — that caveat is use case 12's, and it applies here.

## Added 2026-11-29 09:5x, after reading six neighbours

- **`UC30_vs_neighbours.pdf`** — seven cases on one page (#30, #14, #25 ours; #42, #44, #49, #77 others), with
  requirement rows and character counts read off the bodies. Three of them are ahead on one count each: #42 ships
  anchor code in four repositories, #44 tables twelve requirements, #77 links the in-toto predicate a receiver
  would already hold.
- **The gap this comparison claimed, and the correction** — the first page said #42, #44 and #77 ask the decision as
  one question and our posted body does not. A line-wrapped read disproved it: #30 asks it at character 2,134, inside
  the template's bracketed instruction, and #49 asks it too. The column was removed (all seven ask it, so it
  distinguished nothing), the correction is printed on the page, `BODY_PATCH_decision.md` now holds the withdrawal
  instead of a patch, and the new lint pins the assertion in its self-test.
- No requirement row was added or reworded, no fixture touched, no claim of superiority on the page.

## Added 2026-12-09, after the register was re-scanned by a script

- The counts in the paragraph above came from a one-off read. `uc30/neighbours/scan.py` now derives them from the
  API and `uc30/neighbours/check_competitors.py --check` refuses a `COMPETITORS.md` whose table disagrees with the
  JSON. Re-scanning found five numbers wrong, one of them material: **#77 has five requirement rows, not fourteen**
  (its `## 5. Requirements` section holds R1–R5). "Thirteen" above is corrected to twelve for the same reason —
  the old count included the table's header row. The register itself is 59 issues, not 77.
- What survives: #44 still has more requirement rows than we do (12 vs 5); #42 still ships anchor code in four
  repositories; #77 still links the in-toto predicate. Nothing here gets fixed by recounting — the recount only
  removes a claim we could not support.
