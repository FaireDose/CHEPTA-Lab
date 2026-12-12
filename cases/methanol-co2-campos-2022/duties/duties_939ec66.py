"""Reader for the duty investigation (Lab Turn 5, 2026-12-12): reads plant-pr-B4581 and the diagnostics d01-d08 in
../results-chepta-939ec66/ and ../streams.json, ../equipment.json, and prints the tables of
../results-chepta-939ec66/DUTIES.md. Enthalpy differences only (CHEPTA's reference differs from Aspen's).
  python3 duties/duties_939ec66.py"""
import json
from pathlib import Path

C = Path(__file__).resolve().parent.parent
R = C / "results-chepta-939ec66"
paper = {s["stream"]: s for s in json.loads((C / "streams.json").read_text())["streams"]}
val = lambda r: json.loads((R / f"{r}.output.json").read_text())["value"]
plant = val("plant-pr-B4581")
ps, pb = plant["streams"], plant["blocks"]
d01 = val("d01-paper-states-pr")["streams"]
d08 = val("d08-feed-composition-and-dew")["streams"]
key = lambda s: "S" + s.replace("-", "")
H01 = lambda s: d01[key(s)]["H_kW"] / 1000.0                       # MW, CHEPTA-PR on the paper's state
HP = lambda s: paper[s]["H_MJ_kmol"] * paper[s]["molar_kmol_h"] / 3600.0   # MW, the paper's printed enthalpy flow
HPL = lambda s: ps[s]["H_kW"] / 1000.0
pct = lambda a, b: f"{100 * (a - b) / abs(b):+.1f} %"
S14 = {"HE1": 13.6, "HE2": 11.1, "HE5": 103.3, "reboiler": 53.7, "condenser": 143.6}

print("## Table A. The paper's duties from its own stream states\n")
print("| Duty (MW) | Table S14 | From printed enthalpies (Table S9) | CHEPTA-PR on the printed states (d01) | d01 vs S14 | Plant B4581 | Plant vs S14 |")
print("|---|---:|---:|---:|---:|---:|---:|")
col_out = ["30-WATER", "31-MEOH", "32"]
rows = [("HE1 (3 to 4)", "HE1", HP("3") - HP("4"), H01("3") - H01("4"), HPL("3") - HPL("4")),
        ("HE2 hot (6 to 7)", "HE2", HP("6") - HP("7"), H01("6") - H01("7"), HPL("6") - HPL("7")),
        ("HE2 cold (35 to 36-REC)", "HE2", HP("36-REC") - HP("35"), H01("36-REC") - H01("35"), HPL("36-REC") - HPL("35")),
        ("HE5 cold (28 to 29)", "HE5", HP("29") - HP("28"), H01("29") - H01("28"), HPL("29") - HPL("28")),
        ("Column net, products - feed (= reboiler - condenser)", None, sum(HP(s) for s in col_out) - HP("29"),
         sum(H01(s) for s in col_out) - H01("29"), sum(HPL(s) for s in col_out) - HPL("29"))]
for lab, k, a, b, c in rows:
    ref = S14[k] if k else S14["reboiler"] - S14["condenser"]
    print(f"| {lab} | {ref:.1f} | {a:.2f} | {b:.2f} | {pct(b, ref)} | {c:.2f} | {pct(c, ref)} |")
st = pb["COLUMN"]["state"]
print(f"| Column reboiler | 53.7 | not printed | not a state difference | | {st['reboiler_kW']/1000:.2f} | {pct(st['reboiler_kW']/1000, 53.7)} |")
print(f"| Column condenser | 143.6 | not printed | not a state difference | | {st['condenser_kW']/1000:.2f} | {pct(st['condenser_kW']/1000, 143.6)} |")

print("\n## Table B. Vapour fractions (CHEPTA-PR; the paper prints none)\n")
print("| Stream | Paper's state (d01) | Plant B4581 |")
print("|---|---:|---:|")
for s in ["3", "4", "6", "7", "28", "29", "31-MEOH", "32"]:
    print(f"| {s} | {d01[key(s)]['VF']:.4f} at {paper[s]['T_C']} C | {ps[s]['VF']:.4f} at {ps[s]['T_K']-273.15:.2f} C |")

print("\n## Table C. HE1 split at the dew point (d08: dew points at 412 kPa)\n")
h3, h4, hdew = d01["S3"]["h_J_mol"], d01["S4"]["h_J_mol"], d08["S3DEW"]["h_J_mol"]
F3p, F3c = paper["3"]["molar_kmol_h"], ps["3"]["F_kmol_h"]
vap, cond = (h3 - hdew) * F3p / 3.6e6, (hdew - h4) * F3p / 3.6e6
print(f"Paper's stream 3 ({F3p:.0f} kmol/h): dew point {d08['S3DEW']['T_K']-273.15:.2f} C; vapour cooling 155.3 C to the dew point "
      f"{vap:.2f} MW; dew point to 30 C (VF {d01['S4']['VF']:.4f}, {F3p*(1-d01['S4']['VF']):.0f} kmol/h condensed) {cond:.2f} MW.")
print(f"Plant's stream 3 ({F3c:.0f} kmol/h, {ps['3']['T_K']-273.15:.1f} C): dew point {d08['SPL3DEW']['T_K']-273.15:.2f} C, "
      f"below HE1's 30 C, so HE1 only cools vapour: {(HPL('3') - HPL('4')):.2f} MW.")
dT_p = paper["3"]["T_C"] - (d08["S3DEW"]["T_K"] - 273.15)
dT_c = ps["3"]["T_K"] - ps["4"]["T_K"]
flow_part = vap * (1 - F3c / F3p)
range_part = vap * F3c / F3p * (dT_c / dT_p - 1)
print(f"Steps from the paper's {vap+cond:.2f} MW (CHEPTA-PR): smaller flow on the vapour part -{flow_part:.2f}; no condensation "
      f"-{cond:.2f}; longer vapour range ({dT_c:.1f} K against {dT_p:.1f} K) +{range_part:.2f}; leaves "
      f"{vap+cond-flow_part-cond+range_part:.2f} MW against the plant's {HPL('3')-HPL('4'):.2f}.")
d07 = val("d07-cp1-paper2")
print(f"CP1 alone on the paper's stream 2 (d07, efficiency 0.75): outlet {d07['streams']['3']['T_K']-273.15:.1f} C, "
      f"{d07['blocks']['CP1']['duty_kW']/1000:.2f} MW, against the paper's 155.3 C and {HP('3')-HP('2'):.2f} MW (printed enthalpies).")

print("\n## Table D. HE2 per mole\n")
for lab, h, F in (("paper (printed)", HP("6") - HP("7"), paper["6"]["molar_kmol_h"]),
                  ("paper (CHEPTA-PR, d01)", H01("6") - H01("7"), paper["6"]["molar_kmol_h"]),
                  ("plant", HPL("6") - HPL("7"), ps["6"]["F_kmol_h"])):
    print(f"- {lab}: {h:.2f} MW over {F:.0f} kmol/h = {h*3600/F:.3f} MJ/kmol")
print(f"- flow ratio plant/paper {ps['6']['F_kmol_h']/paper['6']['molar_kmol_h']:.3f}; duty ratio {(HPL('6')-HPL('7'))/(HP('6')-HP('7')):.3f}")

print("\n## Table E. Heat added to the column feed per mole, 28 to 29 (MJ/kmol)\n")
dh = lambda t: (d08[f"S{t}829C"]["h_J_mol"] - d08[f"S{t}30C"]["h_J_mol"]) / 1000
steps = [("Paper, printed (Aspen, NRTL2)", (paper["29"]["H_MJ_kmol"] - paper["28"]["H_MJ_kmol"])),
         ("CHEPTA-PR, paper's composition, 30 to 82.9 C (d08 PA)", dh("PA")),
         ("CHEPTA-PR, paper's composition with CO2 at the plant's 0.24 % (d08 PAlowCO2)", dh("PAlowCO2")),
         ("CHEPTA-PR, plant's composition, 30 to 82.9 C (d08 PL)", dh("PL")),
         ("Plant B4581 (HE5, 30 to 82.76 C)", (ps["29"]["h_J_mol"] - ps["28"]["h_J_mol"]) / 1000)]
F = ps["29"]["F_kmol_h"]
print("| Step | MJ/kmol | Change | MW at the plant's 9,170 kmol/h |")
print("|---|---:|---:|---:|")
prev = None
for lab, v in steps:
    ch = "" if prev is None else f"{v - prev:+.3f}"
    mw = "" if prev is None else f"{(v - prev) * F / 3600:+.2f}"
    print(f"| {lab} | {v:.3f} | {ch} | {mw} |")
    prev = v
print(f"\nVF at 82.9 C (CHEPTA-PR): paper's composition {d08['SPA829C']['VF']:.4f}, with CO2 lowered {d08['SPAlowCO2829C']['VF']:.4f}, "
      f"plant's composition {d08['SPL829C']['VF']:.4f}; plant's 29 at 82.76 C {ps['29']['VF']:.4f}.")
print("Stream 28 methanol and CO2 (kmol/h): paper " + f"{paper['28']['molar_kmol_h']*paper['28']['mol_pct']['CH3OH']/100:.1f}, "
      f"{paper['28']['molar_kmol_h']*paper['28']['mol_pct']['CO2']/100:.1f}; plant {ps['28']['flow_kmol_h']['methanol']:.1f}, "
      f"{ps['28']['flow_kmol_h']['carbon-dioxide']:.1f}. Vapour distillate 32 (kmol/h total, methanol, CO2): paper "
      f"{paper['32']['molar_kmol_h']:.0f}, {paper['32']['molar_kmol_h']*paper['32']['mol_pct']['CH3OH']/100:.1f}, "
      f"{paper['32']['molar_kmol_h']*paper['32']['mol_pct']['CO2']/100:.1f}; plant {ps['32']['F_kmol_h']:.1f}, "
      f"{ps['32']['flow_kmol_h']['methanol']:.1f}, {ps['32']['flow_kmol_h']['carbon-dioxide']:.1f}.")

print("\n## Table F. The column alone (diagnostics; the column specification is the plant's)\n")
print("| Run | Feed | Feed VF | Feed h, J/mol | Reboiler MW | vs 53.7 | Condenser MW | vs 143.6 | Net (reb - cond) MW | Vapour distillate kmol/h |")
print("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
for r, lab in (("plant-pr-B4581", "the plant (compared run)"), ("d03-column-plant29", "plant's 29 (P, h)"),
               ("d04-column-plant29-paper-preheat", "plant's 29 composition, h28 + the paper's 39.52 MJ/kmol"),
               ("d05-column-paper29-pr", "paper's 29 (flow, composition, 82.9 C, 1 bar)")):
    v = val(r)
    s = v["blocks"]["COLUMN"]["state"]
    f = v["streams"]["29"]
    print(f"| {r} | {lab} | {f['VF']:.4f} | {f['h_J_mol']:.1f} | {s['reboiler_kW']/1000:.2f} | {pct(s['reboiler_kW']/1000, 53.7)} | "
          f"{s['condenser_kW']/1000:.2f} | {pct(s['condenser_kW']/1000, 143.6)} | {(s['reboiler_kW']-s['condenser_kW'])/1000:.2f} | "
          f"{s['D_vapour_kmol_h']:.1f} |")
for r in ("d02-paper-states-nrtl", "d06-column-paper29-nrtl"):
    m = json.loads((R / "run-manifest.json").read_text())
    rec = next(x for x in m["runs"] if x["id"] == r)
    print(f"\n{r}: {rec['exit_meaning']} ({rec['error_message'][:160]}...)")

print("\n## Table G. The column's own method (methanol + water, or CO2 + methanol + water; diagnostics)\n")
print("| Run | Components, condenser | Column method | Feed | Feed VF (PR) | Reboiler MW | vs 53.7 | Condenser MW | vs 143.6 | Bottoms T, C |")
print("|---|---|---|---|---:|---:|---:|---:|---:|---:|")
G = [("d11-column-paper29-3comp-pr", "CO2, MeOH, H2O; plant's (V+L at 53 C)", "PR", "paper's 29 at 82.9 C"),
     ("d15-column-paper29-meoh-water-total-pr", "MeOH, H2O; total", "PR", "paper's 29 at 82.9 C"),
     ("d14-column-paper29-meoh-water-total-nrtl", "MeOH, H2O; total", "NRTL", "paper's 29 at 82.9 C"),
     ("d17-column-meoh-water-paper-preheat-total-pr", "MeOH, H2O; total", "PR", "30 C + the paper's 39.52 MJ/kmol"),
     ("d16-column-meoh-water-paper-preheat-total-nrtl", "MeOH, H2O; total", "NRTL", "30 C + the paper's 39.52 MJ/kmol")]
for r, comp, m, feed in G:
    v = val(r)
    s = v["blocks"]["COLUMN"]["state"]
    print(f"| {r} | {comp} | {m} | {feed} | {v['streams']['29']['VF']:.4f} | {s['reboiler_kW']/1000:.2f} | {pct(s['reboiler_kW']/1000, 53.7)} | "
          f"{s['condenser_kW']/1000:.2f} | {pct(s['condenser_kW']/1000, 143.6)} | {s['T_bottoms_K']-273.15:.2f} |")
m = json.loads((R / "run-manifest.json").read_text())
print("\nRefused (kept): " + "; ".join(f"{x['id']}: {x['exit_meaning']}, {x['error_message'][:110]}..." for x in m["runs"]
                                       if x["id"].startswith("d") and x["exit_meaning"] != "ok"))
