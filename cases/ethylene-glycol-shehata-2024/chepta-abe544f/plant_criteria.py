"""Compare a kept whole-plant run with the draft pass criteria for ethylene glycol (reports/lab-turn3/PASS_CRITERIA.md
on branch claude/lab-turn3-start, PR #48, draft): compared quantities against Table 3 (p.10), Table 8 (p.14) and Fig. 5
(../streams.json, ../equipment.json). Reader only: runs nothing. Prints a Markdown table.
  python3 plant_criteria.py <run id>"""
import json
import os
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
CASE = H.parent
RESULTS = os.environ.get("EG_RESULTS", "results")  # results-chepta-939ec66 for the replay
ST = {s["stream"]: s for s in json.loads((CASE / "streams.json").read_text())["streams"]}


def row(name, ours, paper, tol, kind="pct", note=""):
    if kind == "pct":
        dev = 100 * (ours - paper) / paper
        ok = abs(dev) <= tol
        d = f"{dev:+.2f} %"
    elif kind == "pts":
        dev = 100 * (ours - paper)
        ok = abs(dev) <= tol
        d = f"{dev:+.3f} points"
    else:
        dev = ours - paper
        ok = abs(dev) <= tol
        d = f"{dev:+.2f} K"
    t = f"±{tol} {'%' if kind == 'pct' else ('points' if kind == 'pts' else 'K')}"
    print(f"| {name} | {ours:,.4f} | {paper:,.4f} | {d} | {t} | {'within' if ok else '**outside**'} | {note} |")


def main(rid):
    d = json.loads((H / RESULTS / f"{rid}.output.json").read_text())
    v = d["value"]
    S, B = v["streams"], v["blocks"]
    st = lambda b: B[b].get("state") or B[b].get("result") or {}
    meg = S["MEG"]
    print(f"\n**{rid}**: outcome {d['outcome']}, CHEPTA run {d['run']['elapsed_ms'] / 1000:.1f} s; tear residual "
          f"{v['loops'][0]['residual']:.1e} (tolerance {v['loops'][0]['tolerance']:.0e}); design specs met: "
          f"{all(x['met'] for x in v['designSpecs'])}; material balance {d['checks']['material_kmol_h']:.1e} kmol/h "
          f"(limit {d['checks']['balance_limit_kmol_h']:.3f})\n")
    print("| Quantity | CHEPTA | Paper | Deviation | Tolerance | Verdict | Paper locator / note |")
    print("|---|---|---|---|---|---|---|")
    row("MEG product flow, kmol/h", meg["F_kmol_h"], ST["MEG"]["molar_kmol_h"], 2, note="Table 3 MEG")
    row("MEG product purity, mol fraction MEG", meg["flow_kmol_h"]["ethylene-glycol"] / meg["F_kmol_h"], ST["MEG"]["mole_fraction"]["MEG"], 0.10, "pts", "Table 3 MEG 0.9977")
    wr = sum(S[s]["flow_kmol_h"]["water"] for s in ("7", "16", "18"))
    row("Water removed by the three effects, kmol/h", wr, 2885.0, 5, note="Table 3 by difference (STREAM_AUDIT.md)")
    row("WATER REC, kmol/h", S["WATER-REC"]["F_kmol_h"], ST["WATER REC"]["molar_kmol_h"], 5, note="Table 3 WATER REC")
    row("Dehydration distillate, kmol/h", S["Water-Rec-5"]["F_kmol_h"], 6802.0, 5, note="Table 3 by difference")
    q = B["EVA1"]["duty_kW"] + B["EVA2"]["duty_kW"] + B["EVA3"]["duty_kW"]
    row("Evaporators Q1+Q2+Q3, kW", q, 17757.0, 10, note="Table 8: 8879.99 + 3839.25 + 5037.75")
    duties = [("E-100 feed heater, kW", B["E100"]["duty_kW"], 44462.57, "Table 8 Feed Heater Duty"),
              ("Reactor Q-100, kW (heat removed)", -B["RX"]["duty_kW"], 32917.29, "Table 8 Q-100 -32917.29"),
              ("Dehydration condenser, kW", -st("DEH")["condenser_kW"] if st("DEH")["condenser_kW"] < 0 else st("DEH")["condenser_kW"], 107392.75, "Table 8 DEH CON Q (reflux 0.3304 derived from it, g02)"),
              ("Dehydration reboiler, kW", st("DEH")["reboiler_kW"], 94108.24, "Table 8 DEH REQ Q"),
              ("MEG column reboiler, kW", st("MEGCOL")["reboiler_kW"], 20870.47, "Table 8 MEG Q (condenser imposed)"),
              ("E-101 chiller Q-104, kW", -B["E101"]["duty_kW"], 16645.27, "Table 8 Q-104"),
              ("P-100 Q-105, kW", B["P100"]["duty_kW"], 231.27, "Table 8 Q-105"),
              ("P-101 Q-101, kW", B["P101"]["duty_kW"], 47.13, "Table 8 Q-101"),
              ("E-102 First Effect cooler, kW", -B["E102"]["duty_kW"], 8348.11, "Table 8 First Effect"),
              ("E-104 Second Effect cooler, kW", -B["E104"]["duty_kW"], 12793.01, "Table 8 Second Effect"),
              ("E-103 Third Effect cooler, kW", -B["E103"]["duty_kW"], 11709.60, "Table 8 Third Effect")]
    for n, o, p, loc in duties:
        row(n, o, p, 10, note=loc)
    for n, sid, p, loc in [("EVA_1 / stream 5 T, C", "5", 202.8, "Fig. 5"), ("EVA_2 / stream 6 T, C", "6", 175.0, "Fig. 5"),
                           ("EVA_3 / stream 1 T, C", "1", 150.0, "Table 3"), ("WATER REC T, C", "WATER-REC", 48.17, "Table 3"),
                           ("MEG Column FEED T, C", "MEG-Column-FEED", 149.0, "Table 3 (20 kPa)"),
                           ("MEG product T, C", "MEG", 136.7, "Table 3 (12.5 kPa; ours 13 kPa)"),
                           ("Heavy product T, C", "DEG+TEG", 190.0, "Table 3 (13 kPa)")]:
        row(n, S[sid]["T_K"] - 273.15, p, 3, "K", loc)
    h = S["DEG+TEG"]
    print(f"\nHeavy product (proposed not physical as printed, compared by balance): {h['F_kmol_h']:.2f} kmol/h, MEG "
          f"{h['flow_kmol_h']['ethylene-glycol']:.4f}, DEG {h['flow_kmol_h']['diethylene-glycol']:.2f}, TEG "
          f"{h['flow_kmol_h']['triethylene-glycol']:.2f} kmol/h; DEG + TEG made in the reactor "
          f"{v['balance']['generation_kmol_h']['diethylene-glycol'] + v['balance']['generation_kmol_h']['triethylene-glycol']:.2f} kmol/h "
          f"(Table 3: 20.43 kmol/h printed; DEG + TEG fed to the column 19.94).")
    wm = 100 * 62.068 * meg["flow_kmol_h"]["ethylene-glycol"] / sum(meg["flow_kmol_h"][c] * m for c, m in
          (("water", 18.015), ("ethylene-glycol", 62.068), ("diethylene-glycol", 106.12), ("triethylene-glycol", 150.17), ("ethylene-oxide", 44.053)))
    print(f"MEG product: {meg['flow_kmol_h']['water']:.3f} kmol/h water, {meg['flow_kmol_h']['diethylene-glycol']:.3f} DEG; MEG {wm:.3f} wt % (Lab's conversion, molar masses rounded).")


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
