"""Print a kept run's streams, block duties, notes and extrapolations (reader only)."""
import json, sys
from pathlib import Path
AB = {"water": "W", "ethylene-oxide": "EO", "ethylene-glycol": "MEG", "diethylene-glycol": "DEG", "triethylene-glycol": "TEG"}
R = Path(__file__).resolve().parent / "results"
for rid in sys.argv[1:]:
    d = json.loads((R / f"{rid}.output.json").read_text())
    print("==", rid, d.get("outcome"), (d.get("error") or {}).get("code"), ((d.get("error") or {}).get("message") or "")[:300])
    v = d.get("value") or {}
    for sid, s in (v.get("streams") or {}).items():
        fl = {AB[k]: round(x, 2) for k, x in s["flow_kmol_h"].items()}
        print(f"  {sid:18s} F={s['F_kmol_h']:10.2f} T={s['T_K']-273.15:8.2f}C P={s['P_kPa']:8.2f} VF={s.get('VF')} {fl}")
    for bid, b in (v.get("blocks") or {}).items():
        if b.get("duty_kW") or b.get("notes"):
            print(f"  [{bid}] duty={b.get('duty_kW')} notes={[n[:200] for n in b.get('notes', [])]}")
            for k in ("condenser_duty_kW", "reboiler_duty_kW", "reflux_ratio", "boilup_ratio"):
                if k in (b.get("result") or {}): print("     ", k, b["result"][k])
    for e in v.get("extrapolations") or []:
        if e["kind"] != "estimatedPair": print("  extrap:", e["short"], e.get("where"))
    for w in (d.get("qualifications") or {}).get("warnings") or []: print("  warn:", str(w)[:300])
