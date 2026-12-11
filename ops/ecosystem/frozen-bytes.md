# A portability fix costs three repositories (2026-12-11)

Three attempts to land the same one-line fix — `encoding="utf-8", errors="replace"` on `subprocess` calls that decode text — and all three stopped at the same kind of gate. Written down because the next person will hit it too, and because "the gates are too strict" and "the fix is too broad" are both wrong readings of what happened.

## The bug, once

`subprocess.run(..., text=True)` decodes a child's UTF-8 output with the console code page. On a cp936 Windows box the decode throws inside the reader thread, and the captured output arrives as `None`. What the caller sees is:

```
AttributeError: 'NoneType' object has no attribute 'strip'    tools/admit_package.py:326
AttributeError: 'NoneType' object has no attribute 'split'    tools/competitor_gate_parity.py:824
UnicodeDecodeError: 'gbk' codec can't decode byte 0x82         converge.py, ip stage
```

Two `AttributeError`s and one `UnicodeDecodeError` in two different repositories, one cause each and the same cause.

## What each repository then did

| repository | what broke after the patch | what unblocking needs |
|---|---|---|
| `UIBC/uibc-core` | ten+ measurement snapshots name a ruler by digest; the runner's digest moved | `competitor_gate_parity.py --refresh` and `conformance_regen_report.py --twice` — both fetch over HTTPS |
| `SynomosAI/open-review-bench` | `acceptance.py` is a core asset in the published record; the record holds `cbf9a2b29b38`, the tree holds `a0aeffd30b44` | `publish_parity.py --freeze` — documented as *maintainer only*, needs a token and network |
| `UIBC/uibc-core` (second gate) | `assert_reseal` demands the outsider receipt arrive with the tree change | we did re-seal and re-stamp it: `OUTSIDER OK tree=b08a9189743d`, 4 steps passed |

In each case the gate was right. A snapshot that names a ruler by digest must not survive a change to that ruler. A published record that names bytes must not survive a change to those bytes. The failure was ours for treating a portability fix as local.

## The two dead ends, recorded so they are not tried again

**Narrowing does not work.** Reverting the four pinned tools and keeping the other 63 files leaves `tests/test_competitor_parity.py` running the reverted tool as a subprocess — which hits the same decode bug and returns `None`. The two reachable states are "red because the bug is present" and "red because the measurement is stale". There is no third state without network.

**This machine cannot fetch what the gates need.** `curl` returns `000` for every host; `git` and `ssh` reach GitHub, plain HTTPS does not. A `--refresh` produced `IncompleteRead(360448 bytes read)`, then `tar: ReadError('empty file')`.

## What this says about the ecosystem

The measurement loop closes — that part holds, and it held under every one of these gates. What the three failures show is the **price of that closure**: every cross-cutting change must be accompanied by the re-measurement of everything it touched, and those re-measurements increasingly require a token or a second machine.

That is a defensible design. It is also why this ecosystem's contributions have a floor on how fast an outside person can land anything: a stranger with the same one-line fix would be stopped at the same three doors, and would have no way to know before trying that the doors existed.

The useful artefact is not another gate. It is a line in each repository's CONTRIBUTING that says: *if you touch a tool named in `docs/*.json` as a `ruler`, or a file listed as a core asset, budget for a re-freeze that needs network — and if you cannot, say so in the pull request rather than closing it silently.*

## State left behind

- `UIBC/uibc-core#875` — closed with the reasoning; branch `fix/subprocess-encoding` keeps both commits (the patch and the re-sealed receipt). On a machine with HTTPS: refresh, regen, re-seal, reopen.
- `SynomosAI/open-review-bench#61` — open. The patch is 55 insertions / 55 deletions over 31 files; the only red check is the unfrozen core asset, which is the maintainer's step. The full round was measured green here: 19 steps, 16 writers, exit 0.
- `AITB-Bench/aitb-bench#11` — merged. Unrelated to the bug, but it is the transmission belt that made the ORB round observable from AITB in the first place.
