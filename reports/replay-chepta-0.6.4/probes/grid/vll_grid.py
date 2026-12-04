#!/usr/bin/env python3
"""The L1 feed (water 40, n-hexane 40, nitrogen 20 kmol/h) flashed on SRK and PR over the reviewer's grid
(dataset/reviews/replay-064-review.md, finding 1): T 336-342 K x P 190-210 kPa, 96 points per method. Each point is
one `chepta request` (chepta from Lab's pin, node_modules). Writes grid.json (outcome, code, message head, phase
names and fractions per point) next to this file. Run from the repository root."""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
CH = str(H.parents[3] / "node_modules" / ".bin" / "chepta")
TS = [336, 337, 338, 338.5, 339, 339.5, 339.9, 339.95, 340, 340.05, 340.1, 340.2, 340.5, 341, 341.5, 342]
PS = [190, 198, 200, 202, 205, 210]
out = {"chepta": subprocess.run([CH, "--version"], capture_output=True, text=True).stdout.strip(),
       "feed_kmol_h": {"water": 40, "n-hexane": 40, "nitrogen": 20}, "points": []}
for model in ("SRK", "PR"):
    for T in TS:
        for P in PS:
            rq = {"capability": "solve_flowsheet", "input": {"flowsheet": {"components": ["water", "n-hexane", "nitrogen"], "thermo": {"model": model},
                  "blocks": [{"id": "F1", "type": "feed", "spec": {"flow_kmol_h": out["feed_kmol_h"], "T_K": T, "P_kPa": P}},
                             {"id": "FL", "type": "flash", "spec": {"T_K": T, "P_kPa": P}}, {"id": "P1", "type": "product"}, {"id": "P2", "type": "product"}],
                  "streams": [{"id": "S1", "from": "F1.out", "to": "FL.in"}, {"id": "V", "from": "FL.vapour", "to": "P1.in"}, {"id": "L", "from": "FL.liquid", "to": "P2.in"}]}}}
            p = subprocess.run([CH, "request", "-", "--compact"], input=json.dumps(rq), capture_output=True, text=True)
            r = json.loads(p.stdout)
            s = ((r.get("value") or {}).get("streams") or {}).get("S1")
            out["points"].append({"model": model, "T_K": T, "P_kPa": P, "outcome": r.get("outcome"), "code": (r.get("error") or {}).get("code"),
                                  "message": ((r.get("error") or {}).get("message") or "")[:160],
                                  "phases": [[ph.get("name"), round(ph["fraction"], 5)] for ph in s["phases"]] if s else None})
(H / "grid.json").write_text(json.dumps(out, indent=1) + "\n")
for m in ("SRK", "PR"):
    pts = [x for x in out["points"] if x["model"] == m]
    print(m, "failed", sum(x["outcome"] != "ok" for x in pts), "of", len(pts))
