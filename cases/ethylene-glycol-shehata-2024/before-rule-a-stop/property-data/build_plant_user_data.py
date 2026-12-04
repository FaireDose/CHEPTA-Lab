#!/usr/bin/env python3
"""Merge the TEG component (teg-user-data.json) and Lab's two fitted Wilson pairs (fitted-wilson-pairs.json) into the
user data every plant request carries: plant-user-data.json.   python3 -I build_plant_user_data.py"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
ud = json.loads((H / "teg-user-data.json").read_text())
fits = json.loads((H / "fitted-wilson-pairs.json").read_text())["fits"]
ud["pairs"] = {}
for f in fits:
    ud["pairs"][f["pair"]] = {
        "WILSON": {"a_ij": f["a_ij"], "a_ji": f["a_ji"], "b_ij": f["b_ij"], "b_ji": f["b_ji"]},
        "source": {"name": f"Lab's Wilson fit (derived), fit_pairs.mjs on chepta {json.loads((H / 'fitted-wilson-pairs.json').read_text())['chepta']}",
                   "data": f["data"], "fit": f"{f['n_points']} points, rms {f['rms']:.3g}, max {f['max_abs']:.3g} (K for bubble T, relative for bubble P)",
                   "convention": "Lambda_ij = exp(a_ij + b_ij/T), i,j in the pair's order; a_ij = ln(V_j/V_i) at 298.15 K"}}
(H / "plant-user-data.json").write_text(json.dumps(ud, indent=1) + "\n")
print(list(ud["pairs"]))
