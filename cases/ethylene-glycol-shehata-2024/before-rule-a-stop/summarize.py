#!/usr/bin/env python3
"""Print a short summary of kept runs: product streams (flows, T, P, VF), block duties and balances, timing.
  python3 summarize.py <run id> [...]"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.3"
SHORT = {"water": "W", "ethylene-oxide": "EO", "ethylene-glycol": "MEG", "diethylene-glycol": "DEG", "user:triethylene-glycol": "TEG"}


def summary(rid, streams=None):
    d = json.loads((OUT / f"{rid}.output.json").read_text())
    print(f"== {rid}: {d.get('outcome')} {((d.get('run') or {}).get('timing') or {}).get('total_s')} s")
    if d.get("outcome") != "ok":
        print("  ", (d.get("error") or {}).get("message", "")[:600])
        return d
    v = d["value"]
    for sid, s in v["streams"].items():
        if streams and sid not in streams:
            continue
        fl = " ".join(f"{SHORT.get(k, k)} {x:.2f}" for k, x in s["flow_kmol_h"].items() if abs(x) > 1e-6)
        print(f"  {sid:14s} F {s['F_kmol_h']:10.2f}  T {s['T_K'] - 273.15:7.2f} C  P {s['P_kPa']:8.2f}  VF {s['VF']:.4f} | {fl}")
    for bid, b in v["blocks"].items():
        if b.get("type") in ("feed", "product"):
            continue
        bal = b.get("balance", {})
        print(f"  [{bid}] {b['type']} duty {b.get('duty_kW', 0):.1f} kW  material {bal.get('material')}  energy {bal.get('energy_kW')}")
    return d


if __name__ == "__main__":
    for r in sys.argv[1:]:
        summary(r)
