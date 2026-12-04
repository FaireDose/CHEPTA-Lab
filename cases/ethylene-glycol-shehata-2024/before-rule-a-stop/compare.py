#!/usr/bin/env python3
"""Compare a CHEPTA plant run with the paper (Table 3 streams, Table 8 duties) and the tolerances declared before the
runs (record.json; the maintainer approved them on 2026-11-27: MEG purity +-0.001, flows +-1 %, duties reported).
Also the MEG product against a polyester-grade sales specification (rule D).
  python3 compare.py <run id>   -> prints the tables and writes results-chepta-0.6.3/<run id>.comparison.json"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
OUT = H / "results-chepta-0.6.3"
PAPER = {s["stream"]: s for s in json.loads((H / "streams.json").read_text())["streams"]}
DUTY = {e["block"]: e["value_kW"] for e in json.loads((H / "equipment.json").read_text())["energy_streams"]["streams"]}
COMP = {"water": "water", "ethylene_oxide": "ethylene-oxide", "MEG": "ethylene-glycol", "DEG": "diethylene-glycol", "TEG": "user:triethylene-glycol"}
MW = {"water": 18.015, "ethylene-oxide": 44.053, "ethylene-glycol": 62.068, "diethylene-glycol": 106.121, "user:triethylene-glycol": 150.173}
# CHEPTA stream id -> paper stream (Table 3)
MAP = [("WATER-MKUP", "WATER MKUP"), ("11", "11"), ("Ethylene-Oxid", "Ethylene Oxid"), ("4", "4"), ("5", "5"), ("6", "6"),
       ("1", "1"), ("WATER-REC", "WATER REC"), ("MEG-Column-FEED", "MEG Column FEED"), ("MEG", "MEG"), ("DEG+TEG", "DEG+TEG"),
       ("MEG-To-Storage", "MEG To Storage")]
# CHEPTA block -> Table 8 entry
DUTIES = [("E100", None, "E-100"), ("RX", None, "Hydration Reactor"), ("EVA1", None, "EVA_1"), ("EVA2", None, "EVA_2"), ("EVA3", None, "EVA_3"),
          ("E102", None, "E-102"), ("E104", None, "E-104"), ("E103", None, "E-103"), ("DEH", "condenser_kW", "Dehydration Tower condenser"),
          ("DEH", "reboiler_kW", "Dehydration Tower reboiler"), ("MEGCOL", "condenser_kW", "Purification Tower condenser"),
          ("MEGCOL", "reboiler_kW", "Purification Tower reboiler"), ("E101", None, "E-101"), ("P100", None, "P-100"), ("P101", None, "P-101")]
# MEGlobal, "Sales specifications, Ethylene glycol commercial polyester grade", 1 January 2024 (form 001-00018-IH-0508)
SPEC = {"purity_wt_min": 99.9, "water_wt_max": 0.05, "DEG_wt_max": 0.05}


def main(rid):
    v = json.loads((OUT / f"{rid}.output.json").read_text())["value"]
    rows = []
    print(f"{'stream':16s} {'paper kmol/h':>12s} {'CHEPTA':>10s} {'dev %':>7s} | T paper / CHEPTA C | main component fractions paper / CHEPTA")
    for sid, pid in MAP:
        if sid not in v["streams"]:
            continue
        s, p = v["streams"][sid], PAPER[pid]
        F, Fp = s["F_kmol_h"], p["molar_kmol_h"]
        fr = {k: (p["mole_fraction"].get(pk, 0.0), s["flow_kmol_h"].get(k, 0.0) / F if F else 0) for pk, k in COMP.items()}
        dev = (F / Fp - 1) * 100 if Fp else None
        rows.append({"stream": pid, "chepta_stream": sid, "paper_kmol_h": Fp, "chepta_kmol_h": round(F, 3), "dev_pct": None if dev is None else round(dev, 3),
                     "T_paper_C": p.get("T_C"), "T_chepta_C": round(s["T_K"] - 273.15, 2), "P_paper_kPa": p.get("P_kPa"), "P_chepta_kPa": s["P_kPa"], "VF_chepta": s["VF"],
                     "mole_fractions": {k: {"paper": a, "chepta": round(b, 5)} for k, (a, b) in fr.items()}})
        main_ = " ".join(f"{k.split('-')[0][:5]} {a:.4f}/{b:.4f}" for k, (a, b) in fr.items() if a > 1e-4 or b > 1e-4)
        print(f"{pid:16s} {Fp:12.2f} {F:10.2f} {dev if dev is not None else float('nan'):7.2f} | {p.get('T_C')} / {s['T_K'] - 273.15:.2f} | {main_}")
    print()
    duties = []
    for bid, key, name in DUTIES:
        b = v["blocks"].get(bid)
        if b is None:
            continue
        q = b["state"][key] if key else b.get("duty_kW")
        if name in ("E-102", "E-104", "E-103", "E-101", "Dehydration Tower condenser", "Purification Tower condenser") and q is not None:
            q = abs(q)    # Table 8 prints removed heat as positive (Lab's reading of the signed sum, equipment.json)
        qp = DUTY.get(name)
        duties.append({"block": name, "paper_kW": qp, "chepta_kW": round(q, 1), "dev_pct": round((q / qp - 1) * 100, 1) if qp else None})
        print(f"{name:32s} paper {qp:11.2f}  CHEPTA {q:11.1f}  ({(q / qp - 1) * 100:+.1f} %)")
    meg = v["streams"].get("MEG-To-Storage") or v["streams"]["MEG"]
    m = {k: f * MW[k] for k, f in meg["flow_kmol_h"].items()}
    tot = sum(m.values())
    wt = {k: 100 * x / tot for k, x in m.items()}
    x_meg = meg["flow_kmol_h"]["ethylene-glycol"] / meg["F_kmol_h"]
    verdict = {"MEG_mole_fraction": round(x_meg, 5), "paper": 0.9977, "within_0.001": abs(x_meg - 0.9977) <= 0.001,
               "wt_pct": {k: round(x, 4) for k, x in wt.items()},
               "polyester_grade": {"purity_ok": wt["ethylene-glycol"] >= SPEC["purity_wt_min"], "water_ok": wt.get("water", 0) <= SPEC["water_wt_max"],
                                   "DEG_ok": wt.get("diethylene-glycol", 0) <= SPEC["DEG_wt_max"], "spec": SPEC,
                                   "source": "MEGlobal, Sales specifications: ethylene glycol commercial polyester grade, 01 January 2024, https://www.meglobal.biz/wp-content/uploads/2024/09/MEGlobal_Spec_EGCP_FINAL-2024.pdf"},
               "MEG_flow_kmol_h": round(meg["F_kmol_h"], 2), "paper_flow": 1113.0, "flow_dev_pct": round((meg["F_kmol_h"] / 1113.0 - 1) * 100, 2)}
    print("\nMEG product:", json.dumps(verdict))
    (OUT / f"{rid}.comparison.json").write_text(json.dumps({"run": rid, "streams": rows, "duties": duties, "meg_product": verdict}, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
