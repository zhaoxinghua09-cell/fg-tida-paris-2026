# UC30 full-chain traceability (2026-11-29)

> Two dimensions at once: **lifecycle** (a 12-record chain, a subset of the 20-stage model; each record links to its predecessor by digest) and **ecosystem** (each record names its stakeholders and the evidence they contributed).

## 1. The chain

`uc30/chains/full/` contains one record per stage, in order:

`concept → design → risk → vv → clinical → supplier → production → registration → postmarket → capa → fsca → retirement`

Each record carries:

| Field | What it links |
|---|---|
| `lifecycle.stage` | the stage it belongs to |
| `lifecycle.predecessor` | the previous record's path (`chains/full/<stage>.json`) |
| `lifecycle.predecessor_digest` | `sha256:` over the previous record's canonical JSON |
| `lifecycle.stakeholders` | the parties in that stage (manufacturer, metrology_lab, CRO, hospital, distributor, regulator, patient, …) |
| `lifecycle.stakeholder_evidence` | which evidence item each party contributed |

## 2. Verification

```bash
python uc30/build_chain.py              # rebuild 12 records + chain.json
python uc30/verify_chain.py --self-test # 12/12 linked + tamper control
```

Output:

- every stage present exactly once;
- each `predecessor_digest` equals the previous record's digest;
- chain root `sha256:6a80ec837f2e…` (same as `chain.json`);
- tamper control: changing one artefact hash in `vv` is rejected at `clinical` ("predecessor digest does not match vv").

## 3. What this proves — and what it does not

**Proves**: a reader can walk the whole lifecycle and the whole party set, and any break in the chain is a hard failure, not a missing sentence. The chain root is a single value that changes if any record changes.

**Does not prove**:
- that the records are true (they are synthetic);
- that an external anchor exists — the SCITT / in-toto carrier is drafted (`CROSSWALK-IN-TOTO.md`), not adopted;
- that a regulator accepts the chain format.

## 4. Ecosystem coverage in the chain

| Stage | Stakeholders named |
|---|---|
| vv | manufacturer, metrology_lab |
| clinical | sponsor, cro, patient |
| supplier | supplier |
| production | manufacturer, contract_manufacturer |
| registration | manufacturer, notified_body |
| postmarket | hospital, distributor |
| fsca | logistics, hospital, regulator |
| other stages | manufacturer |

This is the **full-chain** claim: stage trace + party evidence in one artifact, verifiable with one command.
