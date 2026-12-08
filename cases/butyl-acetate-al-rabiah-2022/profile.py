#!/usr/bin/env python3
"""Stage profile of a column in a kept result: python3 profile.py <run id> <block id>."""
import json, sys
from pathlib import Path
d = json.loads((Path(__file__).resolve().parent / "results-chepta-0.6.4" / f"{sys.argv[1]}.output.json").read_text())
comps = d["value"]["components"]
print("stage T_K L V |", " ".join(c[:6] for c in comps), "| y")
for s in d["value"]["blocks"][sys.argv[2]]["profile"]:
    x, y = s["x"] or {c: 0 for c in comps}, s["y"] or {c: 0 for c in comps}
    x = [x[c] for c in comps] if isinstance(x, dict) else x
    y = [y[c] for c in comps] if isinstance(y, dict) else y
    print(s["stage"], round(s["T_K"], 2), round(s["L_kmol_h"], 1), round(s["V_kmol_h"], 1), "|", " ".join(f"{v:.4f}" for v in x), "|", " ".join(f"{v:.4f}" for v in y))
