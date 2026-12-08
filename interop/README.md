# interop/

Recomputing something somebody else described, and saying exactly where we had to choose.

| file | what it does |
|---|---|
| `nti_s5_root.py` | `merkle_root` for NTI's `nti.receipt.pq/4`, from the four-input description given on the public-agentprotocol list (2026-12-08 23:33 +0800) |

The description stops at "combined using `nti-s5-node-v1:` for tree nodes". Four details are
not in it: the hash function, where the prefix bytes sit, whether leaf input is canonical
bytes or hex, and how four leaves reduce. Each is fixed in the file as **A1–A4** and printed
in `--vector`. A matching root proves our reading matches theirs; a different root points at
one of A1–A4, which is a question, not an error.

```bash
python3 interop/nti_s5_root.py --selftest     # 5 checks: determinism, decision, issued_at, key order, format
python3 interop/nti_s5_root.py --vector       # a receipt and its root, in a shape you can send back
```

`--selftest` runs in CI. It does not prove we agree with NTI; only their number can.
