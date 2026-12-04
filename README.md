# The Byzantine trust fabric, proven every 30 minutes since September

**CAIN-42 is an AGI–RSI superorganism on a Byzantine trust fabric. It doesn't read prompts; it gates actions.**
Main repo: [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism) · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

"Byzantine trust fabric" is a claim you should check, not believe. Every 30 minutes since 2026-09-26, a real write is committed through CAIN-42's live 4-replica PBFT cluster (N = 3f + 1 = 4, quorum 3, tolerates one faulty or lying replica). Each proof carries the quorum certificate, every replica's state, and the previous proof's hash, all signed with the CAIN-42 evidence-root key. That makes a chain you can walk from the first proof to the last.

```bash
git clone --depth 1 https://github.com/cainstudio/cain-42-pbft-live-proof-chain && cd cain-42-pbft-live-proof-chain
pip install cryptography
python3 check_live_clusters.py                                          # both clusters, right now (2 s)
python3 verify_hourly_proofs.py https://clawx.click/evidence/hourly-proof/   # the whole chain (~2 min)
```

## What we got on 2026-12-04

```text
cain-mr-01: HEALTHY   replicas reachable 4/4, quorum 3, height 144,121
cain-mr-03: HEALTHY   replicas reachable 4/4, quorum 3, height 1,385,640

[VALID] proof-000000.json  2026-09-26T21:56:55Z  OPERATIONAL  seq 862
...
[VALID] proof-003185.json  2026-12-04T03:23:07Z  OPERATIONAL  seq 144121
PROVEN OPERATIONAL (last proof 25 min ago; 2716/3186 proofs operational; chain valid)
```

**3,186 signed proofs, every link and every signature valid.** 2,716 recorded the cluster OPERATIONAL. The other **470 recorded it NOT_OPERATIONAL** — degraded or quarantined periods, written into the chain at the time and never deleted. A chain that only ever said "healthy" would be less believable, not more. Full transcripts: `REFERENCE_CHAIN_CHECK.txt`, `REFERENCE_CLUSTER_CHECK.txt`.

The daily head of this chain is also recorded in Sigstore's public Rekor log: see [cain-42-rekor-anchored-evidence](https://github.com/cainstudio/cain-42-rekor-anchored-evidence).

## Honest status
- The four replicas are **operated by us**, in one administrative domain. PBFT protects against one faulty replica; it does not make us an independent witness of ourselves.
- Past safety incidents are disclosed in the main repo: conflicting quorum certificates on cain-mr-02 (2026-11-15) and cain-mr-03 (2026-11-23), root-caused, fixed and quarantined. They are part of why 470 proofs say NOT_OPERATIONAL.
- Consensus records and orders decisions; it never authorizes an action that policy denied.
