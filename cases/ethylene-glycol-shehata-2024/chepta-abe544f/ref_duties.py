"""Reference duties from the paper's own mass balance (the maintainer's ruling 1 and 3, 2026-12-09): enthalpy
differences between Table 3 / Fig. 5 states computed by CHEPTA (run x02, a property calculation, no unit model), set
beside Table 8 and the plant runs w01-r2 and w03-r2. The reactor adds the heat of reaction at Table 3's extents
(1131.39, 19.8, 8.8 kmol/h; ../balance-results.json) with CHEPTA's heats of reaction from formation data (run u01,
blocks.RX.reaction.heats: -97,756, -101,570, -126,070 J/mol). Reader only. Prints a Markdown table.
  python3 ref_duties.py"""
import json
import os
from pathlib import Path

R = Path(__file__).resolve().parent / os.environ.get("EG_RESULTS", "results")
x = json.loads((R / "x02-paper-states.output.json").read_text())["value"]["streams"]
heats = json.loads((R / "u01-reactor-200to199C.output.json").read_text())["value"]["blocks"]["RX"]["reaction"]["heats"]
EXT = {"R1": 1131.39, "R2": 19.8, "R3": 8.8}
q_rxn = sum(EXT[r] * heats[r]["dH_J_mol"] / 3600.0 for r in EXT)   # kmol/h x J/mol / 3600 = kW
H = {k: v["H_kW"] for k, v in x.items()}
ref = {"E-100": H["S3"] - H["S22"], "Reactor (Q-100)": H["S4"] - H["S3"] + q_rxn,
       "E-101 chiller (Q-104)": H["S12"] - H["SWREC"], "E-102 (First Effect)": H["S17"] - H["S7"]}
ref["E-100 + reactor"] = ref["E-100"] + ref["Reactor (Q-100)"]
T8 = {"E-100": 44462.57, "Reactor (Q-100)": -32917.29, "E-101 chiller (Q-104)": -16645.27, "E-102 (First Effect)": -8348.11}
T8["E-100 + reactor"] = T8["E-100"] + T8["Reactor (Q-100)"]
BLK = {"E-100": ["E100"], "Reactor (Q-100)": ["RX"], "E-101 chiller (Q-104)": ["E101"], "E-102 (First Effect)": ["E102"],
       "E-100 + reactor": ["E100", "RX"]}
runs = {r: json.loads((R / f"{r}.output.json").read_text())["value"]["blocks"] for r in
        ("w01-plant-p03-nocap-r2", "w03-plant-meg-distillate-makeup-guess-r2") if (R / f"{r}.output.json").exists()}
# the replay on 939ec66 re-ran w01-r2 only (w03-r2 was not asked): its columns are then left out
pct = lambda a, b: f"{100 * (a - b) / abs(b):+.1f} %"
print(f"Heat of reaction at Table 3's extents (CHEPTA's formation data): {q_rxn:,.1f} kW\n")
print("| Duty (kW; + heat in, - heat out) | Table 8 printed | From Table 3's states (CHEPTA, x02) | vs Table 8 | Plant w01-r2 | vs Table 8 | Plant w03-r2 | vs Table 8 |")
print("|---|---:|---:|---:|---:|---:|---:|---:|")
for k in ref:
    w = [sum(runs[r][b]["duty_kW"] for b in BLK[k]) for r in runs]
    cells = "".join(f" {x:,.0f} | {pct(x, T8[k])} |" for x in w) + (" not replayed | |" if len(w) < 2 else "")
    print(f"| {k} | {T8[k]:,.0f} | {ref[k]:,.0f} | {pct(ref[k], T8[k])} |{cells}")
print()
for k, lab in (("S3", "stream 3, 200 C, 3480 kPa"), ("S4", "stream 4, 199 C, 3480 kPa"), ("SWREC", "WATER REC, 48.17 C, 15 kPa"),
               ("S12", "stream 12, 0.7706 C, 10 kPa"), ("S7", "stream 7, 202.8 C, 1600 kPa"), ("S17", "stream 17, 156.5 C, 1495 kPa")):
    s = x[k]
    v = [p for p in s["phases"] if p["type"] == "vapour"]
    vf = ", ".join(f"{c} {f:.1f}" for c, f in v[0]["flow_kmol_h"].items() if f > 0.05) if v else "-"
    print(f"- {lab}: VF {s['VF']:.4f} (vapour kmol/h: {vf})")
