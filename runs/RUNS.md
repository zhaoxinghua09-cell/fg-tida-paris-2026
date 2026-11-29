# RUNS — our run versus an AI run, kept apart and described apart

> Two classes of data in two directories: `runs/self/` and `runs/ai/`. **They must not be merged, and neither may stand in for the other.**
> In one line: self-run is "we executed it"; ai-run is what an external model **read and reported**. It is not independent verification, and it did not run the suites for us.

## 1 self-run (we executed)

| File | What it is | Command | Result | Date |
|---|---|---|---|---|
| `self/pack_run_report.json` | per-suite results for 14 suites | `python demos/run_paris_pack.py --fetch ./_work` | **PASS 14 / FAIL 0 / SKIP 0**, exit 0 | 2026-11-29 |
| `self/uc30_report_23.json` | per-field results, 23 cases × 12 fields | `python uc30/check_uc30.py --report` | 43 records / 516 field slots | 2026-11-29 |

**Proves**: these commands, on this machine and this Python, produced these outputs.
**Does not prove**: that the conclusions are right, or that another machine would agree — that needs a second receipt in `runs/`.

## 2 ai-run (an external model read the material; it did not execute)

| File | What it is | Model / channel | Date |
|---|---|---|---|
| `ai/S6_external_ai.json` | adversarial read of the four Word contributions (item-by-item OVERCLAIM findings) | `deepseek-ai/DeepSeek-V3` (SiliconFlow, temperature 0) | 2026-11-28 |
| `ai/S6_local_model_20261128.json` | same task by a local model (internal reference only, **not counted as external**) | local model | 2026-11-28 |
| `ai/S6_ext_read_20261129.json` | second reading pass by the external model | as S6 | 2026-11-29 |
| `ai/external_ITU-WG0-004.json` and three siblings | per-item finding lists | as S6 | 2026-11-28 |
| `ai/external_BLIND-PACK-20261129.json`, `ai/external_CROSSWALK-DOC-20261129.json` | read of the blind pack and the crosswalk | as S6 | 2026-11-29 |

**Proves**: a model outside our seat read the material and produced objections with quoted sentences (for example "claims twelve gates but gives neither the criteria nor the exemption list").
**Does not prove**: that it "ran" the suites (it has no execution environment), nor that it substitutes for independent human review (G1/G5 remain 0).

## 3 Three kinds of "run" (must be distinguished in public)

| Phrase | Meaning | Do we have it |
|---|---|---|
| I ran it myself | the author executed it; result lands in `runs/self/` | **yes** |
| External AI read | an external model read the material and commented; no execution | **yes** (S6) |
| Unrelated third-party re-run | a stranger executed it by hand and signed a receipt | **one** (Konrad Gruszka, blind pack 10/12, blindness limited) |

The first two must never be written as the third. The 14/14 in `RUNBOOK.md` is the first kind.

## 4 How to add a new one

1. run `python demos/run_paris_pack.py --fetch ./_work`;
2. put `demos/run_report.json` into `runs/self/`, naming it with your handle and the date (e.g. `pack_run_report_<handle>_20261201.json`);
3. add a line to `runs/SHA256SUMS.txt`;
4. open an issue with the output and your environment (OS / Python / node present or not).

That one is worth more than ten of ours: it turns "the author ran it" into "someone else has run it".

> Receipts in runs/ai/ are kept verbatim, in the language in which they were produced; they are raw evidence, not reader-facing narrative, and are not translated.
