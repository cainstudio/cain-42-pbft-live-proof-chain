#!/usr/bin/env python3
"""Ask the live CAIN-42 PBFT clusters how they are doing, right now. Standard library only.
    python3 check_live_clusters.py
HEALTHY means all four replicas answered with the same height, state and view (quorum 3 of 4, f = 1)."""
import json, urllib.request
for c in ("cain-mr-01", "cain-mr-03"):
    with urllib.request.urlopen(f"https://cainstudio.online/api/v1/live-cluster/health?cluster={c}", timeout=30) as r:
        d = json.loads(r.read())
    print(f"{c}: {d['verdict']:<9} replicas reachable {d['replicas_reachable']}/4, quorum {d['quorum']}, height {d['height']:,}, measured {d['measured_at']}, stale={d['stale']}")
