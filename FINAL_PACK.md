# Final pack — FG-TIDA Paris 2026, use case 30 and the eleven contributions

One page. What to open, in what order, and how to check it. Everything below is generated from files in this repository; nothing here is a group decision.

## For the WG0 chairs — 30 seconds

Use case 30 (contribution `FG-TIDA-WG0-056`) was selected for the 30 November session at 7.5 minutes. The session is in-person only; the author cannot attend in person, so the deck and the timed speaker notes are published here for use in the room:

| Open this | File | Hash (SHA-256, first 16) |
|---|---|---|
| Deck, 7.5 min | [`submitted/UC30-deck-7.5min.pdf`](submitted/UC30-deck-7.5min.pdf) | `73DE2BBD65E86F47` |
| Speaker notes, timed | [`submitted/UC30-speaker-notes-7.5min.md`](submitted/UC30-speaker-notes-7.5min.md) | `4DE5847D1902FFCA` |
| One page | [`submitted/UC30-onepager-EN.pdf`](submitted/UC30-onepager-EN.pdf) | `C2ED831FD0FBE74E` |
| Filed contribution v0.2 | [`submitted/UC30-contribution-v0.2.pdf`](submitted/UC30-contribution-v0.2.pdf) | `B3D57D47066307A5` |

Selection for presentation is not adoption. No third party has re-run the package yet.

## For everyone else — four entry points

| Need | Open | Size |
|---|---|---|
| The whole thing in one page | [`pages/pack-map.html`](pages/pack-map.html) | 1 screen |
| All eleven contributions, five pages | [`pages/overview.pdf`](pages/overview.pdf) | 5 pages |
| One page per working group | [`pages/wg-sheet-wg0.pdf`](pages/wg-sheet-wg0.pdf) · [WG1](pages/wg-sheet-wg1.pdf) · [WG2](pages/wg-sheet-wg2.pdf) | 1 page each |
| What we cannot yet show | [`pages/our-gaps.pdf`](pages/our-gaps.pdf) | 1 page |

## Run it

```bash
python demos/run_paris_pack.py --clone ./_work   # clones four repos at pinned commits, then runs
python demos/run_paris_pack.py --from  ./_work   # if already cloned
```

Eleven suites: d4 conformance `11/11`, chain head `4/4`, order `14/14`, corpus `14/14`, wire `8/8` in Python and `8/8` in Node; a22 lifecycle `10/10`; a18 audit (five findings); c45 metrics (three scored); and the local `uc30/check_uc30.py --self-test` `10/10`, which needs no clone and no network.

`SKIP` means a repository was not found. It is not a pass. The runner exits 0 only if every line matched.

## What this pack does not claim

- **Not adopted.** Submitted is not adopted; selection is not endorsement.
- **Not independently validated.** Every run cited here was run by the author; the receipts say so in their own fields.
- **Not a wire format.** This pack's lane is the ITU side — use cases, requirements for ToR §4.1, coordination terms, and re-runnable evidence.

## Integrity

- `SITE_MANIFEST.json` — SHA-256 of every published file, with byte sizes.
- `records/aitb_receipt_*.json` — the newest receipt seals the files as they stand; compare its `manifest_root` with the manifest.
- `submitted/SHA256SUMS.txt` — the four submitted documents.

## License and provenance

Content: CC BY 4.0. Code: MIT. See [`LICENSE`](LICENSE) and [`LICENSE-CODE`](LICENSE-CODE).

Author: Xinghua Zhao (Steven Zhao), individual expert, no organisation represented. ORCID 0009-0001-0512-1237.
