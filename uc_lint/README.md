# Register field audit — the checker, not the verdict

One file answers: *given a use-case body, which of the template's fields are actually answered, and which are still scaffolding?*

```
python lint_uc_template.py --dir bodies --json lint_20261129.json   # all fifty
python lint_uc_template.py --file bodies/30.json                     # one case
python lint_uc_template.py --self-test                               # five pinned answers
```

**What "filled" means.** Text behind the field's label, with the template's own bracketed instructions and any `<…>` placeholders removed, still has at least the field's minimum length (60 characters for prose fields, 4–12 for identity fields). If only instruction and placeholders remain, the field is counted as *scaffolding*. No label found is counted as *no label*.

**Thirteen fields are scored; seven are not.** The selection-type fields — mandates, cross-border, embodied, agent action type, organisational boundary, risk level, theme relevance — appear as ticked lines and two-column tables, where a literal matcher cannot separate an author's tick from the template's own box. Their counts moved by twenty cases between two versions of the same matcher, which is why they are named on the page and left off the chart rather than published as numbers.

**The decision sentence is counted separately.** It is one question, so length is the wrong test; the page reports whether the question is asked at all (45 of 50).

**Why it exists, and what it cost.** The first version only asked whether the label was present and counted the template's own prompts as answers; it said #30 had no decision sentence. #30 has one, at character 2,134, wrapped inside the template's bracketed instruction — and #49 asks it too. The second version fixed the logic but wrote its labels with escaped asterisks, which tripped the pack's own rule against path-shaped strings, so labels now match after bold markers are stripped. The self-test pins all five known answers, so each of those mistakes fails loudly instead of quietly.

**Files**
- `lint_uc_template.py` — matcher, no dependencies.
- `bodies/` — the fifty bodies as read on 2026-11-29 (public API; cached locally, not redistributed).
- `lint_20261129.json` — per-case verdicts and character counts behind the page; any third-party address captured inside angle brackets is replaced with `<contact-email>` before publication.
- `REGISTER_FIELD_AUDIT.pdf` / `.html` — the one page.
- `gen_field_audit.py` — page generator (uses this machine's Chrome path, hence not shipped).

Read on 2026-11-29. Nothing here is a group decision, and no author's case is described as incomplete.
