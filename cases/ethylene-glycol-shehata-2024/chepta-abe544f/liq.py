"""Reader: per stream, VF, liquid mole fraction of EO, and any proposal-0033 warning (runs nothing).
  python3 liq.py <run id> ..."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent / "results"
for rid in sys.argv[1:]:
    d = json.loads((R / f"{rid}.output.json").read_text())
    print("==", rid, d.get("outcome"), ((d.get("error") or {}).get("message") or "")[:300], "elapsed", (d.get("run") or {}).get("elapsed_ms"))
    for sid, s in ((d.get("value") or {}).get("streams") or {}).items():
        liq = [p for p in s.get("phases", []) if p["type"] == "liquid"]
        xeo = None
        if liq and "ethylene-oxide" in s["components"]:
            xeo = liq[0]["composition"][s["components"].index("ethylene-oxide")]
        w33 = [w for w in s.get("warnings", []) if "0033" in w]
        print(f"  {sid}: T={s['T_K']-273.15:.2f} C P={s['P_kPa']} VF={s.get('VF')} x_EO(liq)={xeo} 0033={'yes' if w33 else 'no'}")
        for w in w33: print("     ", w[:500])
    for bid, b in ((d.get("value") or {}).get("blocks") or {}).items():
        if b.get("duty_kW"): print(f"  [{bid}] duty_kW={b['duty_kW']:.1f}")
