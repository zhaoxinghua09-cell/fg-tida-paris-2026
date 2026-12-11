# FG-TIDA input document — act-content binding (v1.0)

This repository contains the source of an input document for the first meeting
of the ITU-T Focus Group on Trust and Identity for Humans and Agentic AI
(FG-TIDA), Paris, 30 November – 1 December 2026.

- **Document**: *Act-content binding in the decision record — a testable gap,
  and three candidate coordination terms*
- **Author**: Xinghua Zhao, independent expert (China)
- **Status**: draft v1.0 for filing (2026-11-10).
  Nothing here is adopted, agreed or endorsed.
- **Built with**: the FG-TIDA specification template
  ([FG-TIDA/spec-template](https://github.com/FG-TIDA/spec-template)).

## What is in this repository

| Path | What it is |
|---|---|
| `src/doc/index.rst` | Front matter (title, abstract, history, authors, keywords, foreword) |
| `src/doc/chapters/` | The document chapters and annexes |
| `src/doc/images/act-content-binding.png` | Figure 1/2 used in the document |
| `act_content_check.py` | The minimal check described in Chapter 6 and Annex A (single file, standard library only) |
| `record.json` | Sample decision record used in Annex A |
| `expected-output.txt` | Captured output reproduced verbatim in Annex A |

## Reproduce the check

```shell
python act_content_check.py record.json      # expected: exit=0 act-content binding satisfied
python act_content_check.py --selftest       # expected: SELFTEST OK (7 vectors)
```

Exit codes: 0 satisfied; 1 no binding object or an assignable UUID only;
2 substitution detected; 3 value not canonicalizable (float); 4 invalid JSON.

## Build

The site and the PDF are built by the template's GitHub Actions workflow on
every push to `main` (Settings → Pages → Source: GitHub Actions). No local
build is required.

## Licence and attribution

- Text: © 2026 Xinghua Zhao (ORCID 0009-0001-0512-1237). All rights reserved.
- Code (`act_content_check.py`): Apache-2.0.

This document is an individual contribution. It does not represent any
organisation, and it is not a working-group output.

