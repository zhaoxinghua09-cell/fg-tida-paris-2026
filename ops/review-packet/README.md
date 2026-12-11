# One-file review packet

A reviewer should not have to open twelve files, click six links and trust that nothing changed. `make-review-packet.mjs` turns a review package into **one self-contained HTML file**:

- the verdict and every gate with its evidence detail;
- every recorded link and its status;
- the full text of every evidence file, collapsed by default;
- a sha256 for each file, so the packet can prove it was not edited;
- the visual, inlined (no external assets, no network).

    node tools/make-review-packet.mjs --dir work/<submission-id> --out packet.html

Sample included: `sample/packet-nti-correction.html` (124 KB, 13 files, 20 gates — 10 PASS, 10 WARN).

The packet is a **transport**, not a substitute for the gates: it shows what the checker found, including the failures.