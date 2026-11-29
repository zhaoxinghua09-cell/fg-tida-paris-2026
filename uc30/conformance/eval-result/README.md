# eval-result vectors (ours, not the official corpus)

This directory is a **runnable vector set for our own reader**, in the shape of the
measurement-capsule kit published by the Council of AI: a `vectors.json`, a
`check_vectors.py`, and a corpus digest that pins the set.

## What it is

- 10 vectors, each a complete in-toto Statement v1 plus the verdict a conforming reader
  must return: **7 decide `UNCHECKABLE` or `INVALID` in a specific order, 3 are deliberate
  structural failures**, and one is the valid shape our emitter produces.
- `python check_vectors.py` prints one line per vector and `kit vectors 10/10`; exit 0 only
  when every vector returns its expected verdict.
- `python check_vectors.py --digest` prints the corpus digest — SHA-256 over the canonical
  JSON of the vector list — so the set itself can be pinned.

## What it is not

- **It is not the official 33-vector corpus** (9 `VALID` / 17 `INVALID` / 7 `UNCHECKABLE`,
  corpus digest `047d269396f684b0…`). That corpus is not publicly hosted as of 2026-11-29,
  so passing these vectors **does not make the emitter conformant**. O17 stays `Partial`.
- It does not test signatures. No key material is handled; the statements here are unsigned,
  which is exactly the gap recorded as O19.

## Why the vectors look like this

The rule that matters is the one a two-state verifier gets wrong: **`UNCHECKABLE` is decided
before anything else**, and a truncated pin is `UNCHECKABLE`, never `INVALID`. "I could not
check this" and "this is forged" are different facts. Two of the ten vectors exist only to
hold that line.
