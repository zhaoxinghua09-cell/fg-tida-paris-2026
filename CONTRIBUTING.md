# CONTRIBUTING

This repository holds submitted contributions and the evidence behind them. It is maintained by one individual expert; there is no organisation behind it.

## What is welcome

- **A re-run receipt.** Run `python demos/run_paris_pack.py --fetch ./_work` and open an issue with the output. This is the single most useful thing anyone can contribute, because it is the one number we cannot produce ourselves.
- **A factual correction.** If a number, a link, or a quotation is wrong, say which line and what it should be; a source helps.
- **A failing case.** If you can make a fixture return the wrong verdict, that is a defect in the checker, not in your run — please say which fixture and what you expected.

## What is out of scope

- Requests to adopt, endorse, or certify anything. The repository states no group decision and no certification.
- Commercial offers, pricing, or product promotion.
- Changes to the four submitted documents. Those bytes are fixed as submitted; corrections go to a new version, not an edit.

## How to send a correction

1. Open an issue with: the file path, the line or section, the current text, the proposed text, and the source.
2. If it is a number, include the command that produced it.
3. If it is a link, include the status you observed and from which network.

## Ground rules

- No credentials, tokens, or personal data in issues or pull requests.
- Be specific: "this is wrong because …" beats "this seems off".
- Assume good faith; a disagreement about a named code is better than a disagreement about tone.
