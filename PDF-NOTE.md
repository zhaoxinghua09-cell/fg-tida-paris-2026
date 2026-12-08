# Five PDFs predate the 2026-12-08 footer correction

`pages/mapping.pdf`, `pages/overview.pdf`, `pages/wg-sheet-wg0.pdf`, `pages/wg-sheet-wg1.pdf`,
`pages/wg-sheet-wg2.pdf` are dated **2026-11-28** and their footer still reads
*"… and is reproducible with the command shown."*

That sentence was false: the HTML pages carry no command block at all
(`grep -c '<pre' pages/overview.html` = 0). The HTML footer was corrected to point at
`README.md` § *Run it yourself* in #96, and `uc30/check_page_commands.py` asserts it.

**The PDFs were not re-cut, on purpose.** Attempts on 2026-12-08, all measured:

| Attempt | Result |
|---|---|
| Same HTML, Chrome 157 headless, A4, 12 mm margins | **6 pages** |
| Footer shortened to `is reproducible from README.md.` | 6 pages |
| `@media print { section { break-inside: avoid } }` | 6 pages |
| `@media print { body { zoom: 0.95 } }` | 6 pages |

The sixth page holds only the footer block of the last section — an orphan. The five-page
version was produced by HeadlessChrome **158.0.0.0**; this machine has **157.0.8103.80**.
The page-break rule is `.page{page-break-after:always}`, one section per sheet, so the
difference is a few lines of overflow at the end of section 5, and no text change fixes it.

Regenerating here would trade a correct sentence for a visibly worse handout
(an extra sheet containing one footer line, on a page titled *"Eleven contributions, one page"*).
So the five stay as they are, dated 11-28, and are listed as known-stale:

- `uc30/check_page_commands.py` prints them on every CI run;
- any **new** PDF found carrying the old sentence fails the build;
- re-cutting them needs HeadlessChrome 158 (or the machine that made them), not this one.

Nothing else in the repository points at those PDFs as if they were current; where they
are listed, the date is printed next to them.
