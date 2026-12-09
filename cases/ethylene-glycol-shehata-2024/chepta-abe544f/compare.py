"""Compare kept abe544f runs with Table 3 (../streams.json) and Table 8 (../equipment.json); prints Markdown
tables for ../COMPARISON.md. Reader only: runs nothing. Signed deviation = CHEPTA - paper; percent of the paper's value.
  python3 cases/ethylene-glycol-shehata-2024/chepta-0.6.4/compare.py <run id> [<run id> ...]"""
import json
import sys
from pathlib import Path

import sys; sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "chepta-0.6.4"))
from model import STREAMS, COMP, flows, meg_column_feed_flows

H = Path(__file__).resolve().parent
R = H / "results"
AB = {"water": "W", "ethylene-oxide": "EO", "ethylene-glycol": "MEG", "diethylene-glycol": "DEG", "triethylene-glycol": "TEG"}
# our stream id -> Table 3 stream
MAP = {"4": "4", "5": "5", "6": "6", "1": "1", "Water-Rec-5": None, "MEG-Column-FEED": "MEG Column FEED", "MEG": "MEG",
       "DEG+TEG": "DEG+TEG", "11": "11", "WATER-REC": "WATER REC", "WATER-MKUP": "WATER MKUP", "21": "21",
       "MEG-To-Storage": "MEG To Storage"}
BYDIFF = {"7": {"F": 810.0}, "16": {"F": 1203.0}, "18": {"F": 1052.0}, "Water-Rec-5": {"F": 6802.0}}


def paper(sid):
    if sid == "MEG Column FEED":
        return meg_column_feed_flows()
    return flows(sid)


def pct(a, b):
    return "" if not b else f"{100 * (a - b) / b:+.2f} %"


def table(rid):
    d = json.loads((R / f"{rid}.output.json").read_text())
    if d.get("outcome") != "ok":
        print(f"\n**{rid}**: {d.get('outcome')} {(d.get('error') or {}).get('code')}\n")
        return
    v = d["value"]
    print(f"\n**{rid}** (chepta main abe544f (reports 0.6.4); CHEPTA run {d['run'].get('elapsed_ms', 0) / 1000:.1f} s)\n")
    print("| Stream | Quantity | CHEPTA | Paper | Signed deviation |")
    print("|---|---|---|---|---|")
    for sid, s in v["streams"].items():
        p = MAP.get(sid)
        if p and p in STREAMS and STREAMS[p].get("molar_kmol_h"):
            pf = paper(p)
            Fp = sum(pf.values())
            print(f"| {sid} | total kmol/h | {s['F_kmol_h']:.2f} | {Fp:.2f} | {s['F_kmol_h'] - Fp:+.2f} ({pct(s['F_kmol_h'], Fp)}) |")
            for c, x in s["flow_kmol_h"].items():
                xp = pf.get(c, 0.0)
                if x > 1e-3 or xp > 0:
                    print(f"| {sid} | {AB[c]} kmol/h | {x:.3f} | {xp:.3f} | {x - xp:+.3f} |")
            if STREAMS[p].get("T_C") is not None:
                print(f"| {sid} | T C | {s['T_K'] - 273.15:.2f} | {STREAMS[p]['T_C']} | {s['T_K'] - 273.15 - STREAMS[p]['T_C']:+.2f} K |")
        elif sid in BYDIFF:
            Fp = BYDIFF[sid]["F"]
            print(f"| {sid} | total kmol/h (paper by difference) | {s['F_kmol_h']:.2f} | {Fp:.2f} | {s['F_kmol_h'] - Fp:+.2f} |")
    for bid, b in v["blocks"].items():
        st = b.get("state") or {}
        if "condenser_kW" in st:
            print(f"| {bid} | condenser / reboiler kW | {st['condenser_kW']:.0f} / {st['reboiler_kW']:.0f} | | reflux {st['reflux_ratio']:.4f} |")
        elif b.get("duty_kW"):
            print(f"| {bid} | duty kW | {b['duty_kW']:.0f} | | |")


if __name__ == "__main__":
    for rid in sys.argv[1:]:
        table(rid)
