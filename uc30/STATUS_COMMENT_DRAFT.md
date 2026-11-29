# Status comment for use case 30 — drafted, not posted

Posting this is external publication on a public issue. It waits for Steven's word; nothing here has been posted.

---

## Draft

> **UC30 status, 2026-11-29 — the reviewable structure the case never had**
>
> Filed 2026-10-15. Four comments so far, all from me, zero replies. Rather than ask again in prose, this
> folder now carries the structure: **ten synthetic records, twelve field checks, nine reason codes**, and one
> page showing which column of which record breaks.
>
> Run it without an account, a clone, or a network:
>
> ```
> cd uc30 && python check_uc30.py --self-test    # -> self-test 35/35 as expected
> python check_uc30.py --report                  # -> 120 field slots, ok / fail / ne per field
> ```
>
> Three things I am not claiming: that any manufacturer's artefacts pass; that a stranger has run it (nobody
> has); that the record format maps onto MDR or 510(k) slots — `R4_SLOTS_DRAFT.md` is a draft that stops at
> three questions for a regulatory reader. R1–R3 are evidenced at fixture scope; R5 is produced per field by
> `--report`, still over synthetic records.
>
> Two asks:
> 1. A working-group label, so this sits in a group's ledger rather than the register table alone — that is the
>    chair's call, not mine.
> 2. One person unconnected to me to run the two commands and send back the output unedited. `ASK_RUN.txt` is
>    the message I would send; I would rather the group picked the person.
>
> Repository: `zhaoxinghua09-cell/fg-tida-paris-2026`, folder `uc30/`. Sealed by our own bench, strict 7/7;
> that seal says the bytes did not change, not that the case is met.

## Before posting

- Re-read the issue: if someone has replied since 2026-11-26, the second paragraph changes.
- Check the repository tip still resolves and `uc30/README.md` is the current one.
- Confirm the seal is the newest receipt; if a later seal exists, quote that root instead.
- The label request is the chair's decision; asking is allowed, assuming is not.

## What not to add

No "first in the field", no comparison that ranks us above UC9/12/21, no claim of regulatory mapping, no
statement that anyone outside has reviewed it. Each of those would be true only after someone else acts.
