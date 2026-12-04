#!/usr/bin/env python3
"""Short summaries of kept chepta 0.6.4 results: python3 summarize.py <run id> [...] [--streams] [--warn]."""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.4"
AB = {"1-butanol": "BuOH", "acetic-acid": "AA", "n-butyl-acetate": "BuAc", "water": "W", "bdo": "BDO"}


def fl(d):
    return " ".join(f"{AB.get(k, k)} {v:.3f}" for k, v in d.items() if abs(v) > 5e-4)


def stream_line(sid, s):
    ph = "+".join(p["type"][0] for p in s.get("phases", []))
    return f"  {sid:>16}: {s['T_K'] or 0:.2f} K {s['P_kPa'] or 0:.1f} kPa VF {(s.get('VF') or 0):.4f} [{ph}] F {(s.get('F_kmol_h') or 0):.3f} | {fl(s['flow_kmol_h'])} | H {(s.get('H_kW') or 0):.0f} kW"


def summary(rid, streams=True, warn=False):
    d = json.loads((OUT / f"{rid}.output.json").read_text() or "{}")
    print(f"== {rid}: {d.get('outcome')} {(d.get('error') or {}).get('code', '')} {((d.get('error') or {}).get('message') or '')[:600]} [{(d.get('run') or {}).get('elapsed_ms')} ms]")
    v = d.get("value") or {}
    if streams:
        for sid, s in (v.get("streams") or {}).items():
            print(stream_line(sid, s))
    for bid, b in (v.get("blocks") or {}).items():
        if b.get("type") in ("feed", "product"):
            continue
        st = b.get("state") or {}
        extra = {k: st[k] for k in ("T_K", "VF", "reflux_ratio", "boilup_ratio", "D_kmol_h", "B_kmol_h", "condenser_kW", "reboiler_kW") if k in st}
        print(f"  [{bid}] {b.get('type')} duty {b.get('duty_kW')} {extra} bal {b.get('balance')}")
        if warn:
            for w in b.get("warnings") or []:
                print("     W:", (w.get("message") if isinstance(w, dict) else w)[:300])
    for lp in v.get("loops") or []:
        print("  loop:", json.dumps(lp)[:400])
    if warn:
        for e in v.get("extrapolations") or []:
            print("  X:", e.get("short") or e.get("message", "")[:200])
    return d


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for rid in args:
        summary(rid, streams="--nostreams" not in sys.argv, warn="--warn" in sys.argv)
