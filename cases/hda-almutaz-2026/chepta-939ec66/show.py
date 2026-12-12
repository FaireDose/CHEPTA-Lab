"""Print a run's main streams and duties: python3 show.py <run id> [stream ...]"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent / "results"


def load(rid):
    return json.loads((R / f"{rid}.output.json").read_text())


def streams(d):
    return d["value"]["streams"]


def comp(st, c):
    return st["flow_kmol_h"].get(c, 0.0)


def duty(d, b):
    blk = d["value"]["blocks"][b]
    return blk.get("duty_kW", blk.get("power_kW"))


if __name__ == "__main__":
    d = load(sys.argv[1])
    if d.get("outcome") != "ok":
        print(d.get("error", {}).get("message")); sys.exit()
    ss = streams(d)
    want = sys.argv[2:] or [s for s in ["1", "3", "4", "5", "6", "7", "8", "9", "11", "12", "14", "15", "16", "17", "18", "10", "stv", "28", "32", "30", "29", "rin", "dist", "dgas"] if s in ss]
    print(f"{'id':>6} {'T_C':>8} {'P_kPa':>8} {'VF':>6} {'F':>9} {'H2':>9} {'CH4':>9} {'Bz':>9} {'Tol':>9}")
    for k in want:
        s = ss[k]
        print(f"{k:>6} {s['T_K']-273.15:8.2f} {s['P_kPa']:8.1f} {s['VF']:6.3f} {s['F_kmol_h']:9.3f} " + " ".join(f"{comp(s,c):9.4f}" for c in ["hydrogen", "methane", "benzene", "toluene"]))
    for b, v in d["value"]["blocks"].items():
        keys = {k: v[k] for k in v if k in ("duty_kW", "power_kW", "work_kW")}
        if keys:
            print(b, v.get("type"), keys)
