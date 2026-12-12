#!/usr/bin/env python3
"""Compare the saved 0.6.4 run plant-pr-B4581 and its replay on CHEPTA main 939ec66 with the paper
(PASS_CRITERIA, methanol row). Reads results-chepta-0.6.4/plant-pr-B4581.* and results-chepta-939ec66/plant-pr-B4581.*;
paper values from streams.json (Supplement Tables S9-S10) and equipment.json (Table S14); duties derived from printed
stream enthalpies are labelled "derived" (compare.py's DUTY_STREAMS). Writes results-chepta-939ec66/comparison-939ec66.json
and prints the markdown tables.

  python3 cases/methanol-co2-campos-2022/compare_939ec66.py
"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
OLD = H / "results-chepta-0.6.4"
NEW = H / "results-chepta-939ec66"
PAPER = {s["stream"]: s for s in json.loads((H / "streams.json").read_text())["streams"]}
EQUIP = {e["id"]: e for e in json.loads((H / "equipment.json").read_text())["equipment"]}
COMP = {"carbon-dioxide": "CO2", "hydrogen": "H2", "carbon-monoxide": "CO", "methanol": "CH3OH", "water": "H2O", "nitrogen": "N2"}
EXCUSED = {"39-REC", "CP1", "CP2", "CP3", "HE4", "HE5", "HE6", "HE7"}  # PASS_CRITERIA: explained, not tolerance-tested
HE5_NOTE = "HE5 is imposed (2 K minimum approach)"


def load(d):
    out = json.loads((d / "plant-pr-B4581.output.json").read_text())
    summ = json.loads((d / "plant-pr-B4581.summary.json").read_text())
    return out, summ


def mol_pct(s, c):
    return 100 * s["flow_kmol_h"].get(c, 0) / s["F_kmol_h"]


def paper_h(ids):
    return sum(PAPER[i]["molar_kmol_h"] * PAPER[i]["H_MJ_kmol"] for i in ids) / 3600


DERIVED = {  # paper block -> (inlet streams, outlet streams); duty = H_out - H_in from the printed enthalpies
    "CP1": (["2"], ["3"]), "CP2": (["5"], ["6"]), "CP3": (["8"], ["9"]), "CPH2": (["11-H2"], ["12"]),
    "CPREC": (["34"], ["35"]), "REACTOR1": (["54W"], ["55W"]), "REACTOR2": (["56W"], ["57W"]),
}
TABLE_S14 = {k: EQUIP[k]["specification"]["duty_MW"]["value"] for k in ("HE1", "HE2", "HE3", "HE4", "HE5", "HE6", "HE7")}


def paper_duty(b):
    if b in TABLE_S14:
        return TABLE_S14[b], "Table S14"
    if b in DERIVED:
        i, o = DERIVED[b]
        d = paper_h(o) - paper_h(i)
        return d, "derived from printed enthalpies (coolant heat gain 54W to 55W)"
    sp = EQUIP["COLUMN"]["specification"]
    if b == "COLUMN-condenser":
        return sp["condenser_duty_MW"]["value"], "equipment.json COLUMN"
    if b == "COLUMN-reboiler":
        return sp["reboiler_duty_MW"]["value"], "equipment.json COLUMN"


def chepta_duty(v, b):
    bl = v["blocks"]
    if b == "COLUMN-condenser":
        return bl["COLUMN"]["state"]["condenser_kW"] / 1000
    if b == "COLUMN-reboiler":
        return bl["COLUMN"]["state"]["reboiler_kW"] / 1000
    key = {"CP1": "CP1", "CP2": "CP2", "CP3": "CP3", "CPREC": "CPREC", "CPH2": "CPH2"}.get(b, b)
    x = bl[key]
    if x["type"] == "hx":
        return x["state"]["duty_kW"] / 1000  # heat exchanged (positive: heat to the cold side)
    d = x["duty_kW"] / 1000
    # sign convention of the paper: heaters/coolers as positive magnitude; reactors as heat removed (positive)
    return abs(d) if x["type"] in ("heater", "pfr") else d


def pct(a, b):
    return None if not b else 100 * (a - b) / abs(b)


def main():
    (o_old, s_old), (o_new, s_new) = load(OLD), load(NEW)
    v_old, v_new = o_old["value"], o_new["value"]
    R = {"engine_old": s_old["which"]["engine"], "engine_new": s_new["which"]["engine"], "outcome": [s_old["outcome"], s_new["outcome"]],
         "hashes": {"old": [s_old["which"]["input_hash"], s_old["which"]["databank_hash"]],
                    "new": [s_new["which"]["input_hash"], s_new["which"]["databank_hash"]]},
         "loops": [s_old["loops"], s_new["loops"]], "balance": [s_old["balance"], s_new["balance"]],
         "columns": [s_old["columns"], s_new["columns"]], "rangeMode": [v_old["rangeMode"], v_new["rangeMode"]],
         "extrapolations": [len(v_old["extrapolations"]), len(v_new["extrapolations"])],
         "timing_s": [s_old["timing"]["total_s"], s_new["timing"]["total_s"]], "streams": [], "duties": []}
    # streams
    for sid, label, kind in [("31-MEOH", "31-MEOH", "product"), ("30-WATER", "30-WATER", "bottoms")]:
        p, a, b = PAPER[sid], v_old["streams"][sid], v_new["streams"][sid]
        main_c = "methanol" if sid == "31-MEOH" else "water"
        pp = p["mol_pct"]["CH3OH" if sid == "31-MEOH" else "H2O"]
        R["streams"].append({"item": f"{sid} flow (kmol/h)", "paper": p["molar_kmol_h"], "old": a["F_kmol_h"], "new": b["F_kmol_h"], "tol": "±2 %" if sid == "31-MEOH" else "imposed",
                             "dev_old_pct": pct(a["F_kmol_h"], p["molar_kmol_h"]), "dev_new_pct": pct(b["F_kmol_h"], p["molar_kmol_h"])})
        R["streams"].append({"item": f"{sid} purity (mol % {main_c})", "paper": pp, "old": mol_pct(a, main_c), "new": mol_pct(b, main_c), "tol": "±0.10 points",
                             "dev_old_pts": mol_pct(a, main_c) - pp, "dev_new_pts": mol_pct(b, main_c) - pp})
    for sid in ("16", "18"):
        p, a, b = PAPER[sid], v_old["streams"][sid], v_new["streams"][sid]
        R["streams"].append({"item": f"reactor outlet {sid} total (kmol/h)", "paper": p["molar_kmol_h"], "old": a["F_kmol_h"], "new": b["F_kmol_h"], "tol": "±5 %",
                             "dev_old_pct": pct(a["F_kmol_h"], p["molar_kmol_h"]), "dev_new_pct": pct(b["F_kmol_h"], p["molar_kmol_h"])})
        for c, k in COMP.items():
            pf = p["molar_kmol_h"] * p["mol_pct"][k] / 100
            fa, fb = a["flow_kmol_h"].get(c, 0), b["flow_kmol_h"].get(c, 0)
            R["streams"].append({"item": f"reactor outlet {sid} {k} (kmol/h)", "paper": pf, "old": fa, "new": fb, "tol": "±5 %",
                                 "dev_old_pct": pct(fa, pf), "dev_new_pct": pct(fb, pf)})
        R["streams"].append({"item": f"reactor outlet {sid} T (°C)", "paper": p["T_C"], "old": a["T_K"] - 273.15, "new": b["T_K"] - 273.15, "tol": "±3 K",
                             "dev_old_pts": a["T_K"] - 273.15 - p["T_C"], "dev_new_pts": b["T_K"] - 273.15 - p["T_C"]})
    p, a, b = PAPER["39-REC"], v_old["streams"]["39-REC"], v_new["streams"]["39-REC"]
    R["streams"].append({"item": "39-REC total (kmol/h) [excused]", "paper": p["molar_kmol_h"], "old": a["F_kmol_h"], "new": b["F_kmol_h"], "tol": "explained",
                         "dev_old_pct": pct(a["F_kmol_h"], p["molar_kmol_h"]), "dev_new_pct": pct(b["F_kmol_h"], p["molar_kmol_h"])})
    # duties
    for blk in ["REACTOR1", "REACTOR2", "COLUMN-reboiler", "COLUMN-condenser", "HE1", "HE2", "HE3", "CPH2", "CPREC", "CP1", "CP2", "CP3", "HE4", "HE5", "HE6", "HE7"]:
        pd, loc = paper_duty(blk)
        a, b = chepta_duty(v_old, blk), chepta_duty(v_new, blk)
        R["duties"].append({"item": blk, "paper_MW": pd, "paper_source": loc, "old_MW": a, "new_MW": b, "dev_old_pct": pct(a, pd), "dev_new_pct": pct(b, pd),
                            "change_pct": pct(b, a), "excused": blk in EXCUSED})
    # change in 31-MEOH CO2 etc.
    R["meoh_impurities_mol_pct"] = {"old": {k: mol_pct(v_old["streams"]["31-MEOH"], c) for c, k in COMP.items()},
                                    "new": {k: mol_pct(v_new["streams"]["31-MEOH"], c) for c, k in COMP.items()}}
    R["co2_in_flash3_liquid_mol_pct"] = {"old": mol_pct(v_old["streams"]["24"], "carbon-dioxide"), "new": mol_pct(v_new["streams"]["24"], "carbon-dioxide")}
    R["warnings_new"] = {"qualifications_warnings": o_new["qualifications"]["warnings"], "balance_warnings": s_new["balance"]["warnings"]}
    (NEW / "comparison-939ec66.json").write_text(json.dumps(R, indent=1) + "\n")

    def f(x, n=2):
        return "" if x is None else f"{x:.{n}f}"
    print("| Item | Paper | 0.6.4 | 939ec66 | Dev. 0.6.4 | Dev. 939ec66 | Change | Tolerance |\n|---|---:|---:|---:|---:|---:|---:|---|")
    for r in R["streams"]:
        if "dev_old_pct" in r:
            d0, d1, ch = f"{f(r['dev_old_pct'])} %", f"{f(r['dev_new_pct'])} %", f"{f(pct(r['new'], r['old']), 3)} %"
        else:
            d0, d1, ch = f"{f(r['dev_old_pts'], 3)}", f"{f(r['dev_new_pts'], 3)}", f"{f(r['new'] - r['old'], 4)}"
        print(f"| {r['item']} | {f(r['paper'], 3)} | {f(r['old'], 3)} | {f(r['new'], 3)} | {d0} | {d1} | {ch} | {r['tol']} |")
    print("\n| Duty (MW) | Paper | 0.6.4 | 939ec66 | Dev. 0.6.4 | Dev. 939ec66 | Change | Paper source |\n|---|---:|---:|---:|---:|---:|---:|---|")
    for r in R["duties"]:
        print(f"| {r['item']}{' [excused]' if r['excused'] else ''} | {f(r['paper_MW'])} | {f(r['old_MW'], 3)} | {f(r['new_MW'], 3)} | {f(r['dev_old_pct'], 1)} % | {f(r['dev_new_pct'], 1)} % | {f(r['change_pct'], 3)} % | {r['paper_source']} |")
    print(json.dumps({k: R[k] for k in ("outcome", "hashes", "loops", "balance", "columns", "rangeMode", "extrapolations", "timing_s", "co2_in_flash3_liquid_mol_pct", "meoh_impurities_mol_pct")}, indent=1))


if __name__ == "__main__":
    main()
