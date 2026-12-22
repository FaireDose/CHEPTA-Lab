"""Write the diagnostic requests of the duty investigation (Lab Turn 5, 2026-12-12) into ../results-chepta-939ec66/.
DIAGNOSTICS, not the compared run: plant-pr-B4581 is not changed or tuned. Run them on CHEPTA main 939ec66 with
  python3 scripts/replay_chepta.py --case cases/methanol-co2-campos-2022 --engine-dir <clone> \
      --engine-commit 939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0 results-chepta-939ec66/d01-paper-states-pr ...

d01 / d02  the paper's printed stream states (Tables S9-S10, ../streams.json: flow, composition, T, P) as feeds, each to
           a product: CHEPTA is a property calculator only (enthalpy, vapour fraction). d01 Peng-Robinson (the plant's
           method), d02 NRTL (the paper's method outside the reactors is Aspen's NRTL2; CHEPTA's NRTL is its own
           parameter set, so this is a second CHEPTA model, not the paper's).
d03        the column alone on the plant's own stream 29 (P and h_J_mol read from plant-pr-B4581): it must give the
           plant's reboiler; a check that the column alone is the same calculation.
d04        the column alone, same composition and flow as the plant's 29, with the feed's enthalpy raised so that the
           heat added per mole from stream 28 equals the paper's (H29 - H28 = 39.52 MJ/kmol, Table S9).
d05        the column alone on the paper's stream 29 (flow, composition, 82.9 C, 1 bar), Peng-Robinson.
d06        as d05 with the column's own method NRTL.
d07        CP1 alone on the paper's stream 2 (412 kPa, CHEPTA's default efficiency as in the plant): its outlet T
           against the paper's 155.3 C.
Column specification in d03-d06: the plant's, copied from plant-pr-B4581 (30 stages, feed 24, 100 kPa, vapour + liquid
condenser at 326.15 K, reflux ratio 2, bottoms 4581 kmol/h)."""
import json
from pathlib import Path

C = Path(__file__).resolve().parent.parent
OUT = C / "results-chepta-939ec66"
MAP = {"CO2": "carbon-dioxide", "H2": "hydrogen", "CO": "carbon-monoxide", "CH3OH": "methanol", "H2O": "water",
       "N2": "nitrogen"}
COMPS = ["carbon-dioxide", "hydrogen", "carbon-monoxide", "methanol", "water", "nitrogen"]
paper = {s["stream"]: s for s in json.loads((C / "streams.json").read_text())["streams"]}
plant_req = json.loads((OUT / "plant-pr-B4581.request.json").read_text())
plant = json.loads((OUT / "plant-pr-B4581.output.json").read_text())["value"]["streams"]
COLUMN = next(b for b in plant_req["input"]["flowsheet"]["blocks"] if b["id"] == "COLUMN")
CP1 = next(b for b in plant_req["input"]["flowsheet"]["blocks"] if b["id"] == "CP1")


def paper_flow(s):
    p = paper[s]
    tot = sum(p["mol_pct"][k] for k in MAP)
    return {MAP[k]: round(p["molar_kmol_h"] * p["mol_pct"][k] / tot, 6) for k in MAP if p["mol_pct"][k] > 0}


def paper_feed(s):
    p = paper[s]
    return {"flow_kmol_h": paper_flow(s), "T_K": round(p["T_C"] + 273.15, 3), "P_kPa": round(p["P_bar"] * 100, 3)}


def req(blocks, streams, thermo):
    return {"capability": "solve_flowsheet",
            "input": {"flowsheet": {"components": COMPS, "thermo": thermo, "blocks": blocks, "streams": streams}}}


def states(names, thermo):
    blocks, streams = [], []
    for s in names:
        t = s.replace("-", "")
        blocks += [{"id": f"F{t}", "type": "feed", "spec": paper_feed(s)}, {"id": f"P{t}", "type": "product"}]
        streams.append({"id": f"S{t}", "from": f"F{t}.out", "to": f"P{t}.in"})
    return req(blocks, streams, thermo)


def column_alone(feed_spec, method=None):
    col = json.loads(json.dumps(COLUMN))
    if method:
        col["spec"]["method"] = method
    blocks = [{"id": "F29", "type": "feed", "spec": feed_spec}, col,
              {"id": "P30", "type": "product"}, {"id": "P31", "type": "product"}, {"id": "P32", "type": "product"}]
    streams = [{"id": "29", "from": "F29.out", "to": "COLUMN.in"},
               {"id": "30-WATER", "from": "COLUMN.bottoms", "to": "P30.in"},
               {"id": "31-MEOH", "from": "COLUMN.distillate", "to": "P31.in"},
               {"id": "32", "from": "COLUMN.vapour_distillate", "to": "P32.in"}]
    return req(blocks, streams, {"model": "PR"})


STATES = ["2", "3", "4", "5", "40", "6", "7", "8", "42", "35", "36-REC", "26", "27", "28", "29", "30-WATER", "31-MEOH",
          "32", "37"]
pl29, pl28 = plant["29"], plant["28"]
pl_flow = {k: v for k, v in pl29["flow_kmol_h"].items() if v > 0}
DH_PAPER = (paper["29"]["H_MJ_kmol"] - paper["28"]["H_MJ_kmol"]) * 1000.0   # J/mol
runs = {
    "d01-paper-states-pr": states(STATES, {"model": "PR"}),
    "d02-paper-states-nrtl": states(STATES, {"model": "NRTL"}),
    "d03-column-plant29": column_alone({"flow_kmol_h": pl_flow, "P_kPa": pl29["P_kPa"], "h_J_mol": pl29["h_J_mol"]}),
    "d04-column-plant29-paper-preheat": column_alone({"flow_kmol_h": pl_flow, "P_kPa": pl29["P_kPa"],
                                                      "h_J_mol": round(pl28["h_J_mol"] + DH_PAPER, 3)}),
    "d05-column-paper29-pr": column_alone(paper_feed("29")),
    "d06-column-paper29-nrtl": column_alone(paper_feed("29"), {"model": "NRTL"}),
    "d07-cp1-paper2": req([{"id": "F2", "type": "feed", "spec": paper_feed("2")}, CP1, {"id": "P3", "type": "product"}],
                          [{"id": "2", "from": "F2.out", "to": "CP1.in"}, {"id": "3", "from": "CP1.out", "to": "P3.in"}],
                          {"model": "PR"}),
}
for k, r in runs.items():
    f = OUT / f"{k}.request.json"
    if (OUT / f"{k}.output.json").exists():
        print("kept (already run):", f.name)
        continue
    f.write_text(json.dumps(r, indent=1) + "\n")
    print("wrote", f.name)

# d08 (added after d01-d07 were read): which part of stream 28's composition makes CHEPTA's feed 29 less vaporised
# at 82.9 C than the paper's, and the dew point of the paper's stream 3 (to split the paper's HE1 into vapour cooling
# and condensation). Feeds only; flows 9170 kmol/h for the stream-28 compositions (the plant's flow), so the duties
# per mole can be read directly.
def comp_flows(z, F):
    s = sum(z.values())
    return {k: round(F * v / s, 6) for k, v in z.items() if v > 0}


pz = {MAP[k]: paper["28"]["mol_pct"][k] for k in MAP}
cz = {k: v for k, v in pl28["flow_kmol_h"].items()}
cz_sum = sum(cz.values())
cz = {k: 100 * v / cz_sum for k, v in cz.items()}
co2_p, co2_c = pz["carbon-dioxide"], cz["carbon-dioxide"]
variants = {
    "PL": cz,                                                                       # the plant's 28
    "PA": pz,                                                                       # the paper's 28
    "PAlowCO2": {**{k: v * (100 - co2_c) / (100 - co2_p) for k, v in pz.items()}, "carbon-dioxide": co2_c},
    "PLhighCO2": {**{k: v * (100 - co2_p) / (100 - co2_c) for k, v in cz.items()}, "carbon-dioxide": co2_p},
}
blocks, streams = [], []
for tag, z in variants.items():
    for T, lab in ((303.15, "30C"), (356.05, "829C")):
        i = f"{tag}{lab}"
        blocks += [{"id": f"F{i}", "type": "feed", "spec": {"flow_kmol_h": comp_flows(z, 9170.0), "T_K": T, "P_kPa": 100}},
                   {"id": f"P{i}", "type": "product"}]
        streams.append({"id": f"S{i}", "from": f"F{i}.out", "to": f"P{i}.in"})
blocks += [{"id": "F3DEW", "type": "feed", "spec": {"flow_kmol_h": paper_flow("3"), "VF": 1, "P_kPa": 412}},
           {"id": "P3DEW", "type": "product"},
           {"id": "FPL3DEW", "type": "feed", "spec": {"flow_kmol_h": {k: v for k, v in plant["3"]["flow_kmol_h"].items() if v > 0},
                                                       "VF": 1, "P_kPa": 412}},
           {"id": "PPL3DEW", "type": "product"}]
streams += [{"id": "S3DEW", "from": "F3DEW.out", "to": "P3DEW.in"}, {"id": "SPL3DEW", "from": "FPL3DEW.out", "to": "PPL3DEW.in"}]
k = "d08-feed-composition-and-dew"
if not (OUT / f"{k}.output.json").exists():
    (OUT / f"{k}.request.json").write_text(json.dumps(req(blocks, streams, {"model": "PR"}), indent=1) + "\n")
    print("wrote", f"{k}.request.json")

# d09-d11 (added after d01-d08 were read): the column on an activity model. CHEPTA's NRTL refuses the light gases
# (d02, d06), which are traces in stream 29 (H2, CO, N2 together 0.005 kmol/h in the plant, 0.4 in the paper), so these
# runs keep only CO2, methanol and water. d09 the plant's 29 at its T and P, column method NRTL (pairs CHEPTA lacks are
# estimated by Modified UNIFAC 2.0 where it can, with CHEPTA's warning); d10 the paper's 29 at 82.9 C, NRTL; d11 the
# paper's 29 on Peng-Robinson with the same three components (the like-for-like reference for d10).
THREE = ["carbon-dioxide", "methanol", "water"]


def column3(feed_spec, method=None):
    r = column_alone(feed_spec, method)
    r["input"]["flowsheet"]["components"] = THREE
    return r


pl3 = {k: v for k, v in pl29["flow_kmol_h"].items() if k in THREE}
pa3 = {k: v for k, v in paper_flow("29").items() if k in THREE}
more = {
    "d09-column-plant29-3comp-nrtl": column3({"flow_kmol_h": pl3, "T_K": round(pl29["T_K"], 4), "P_kPa": 100}, {"model": "NRTL"}),
    "d10-column-paper29-3comp-nrtl": column3({"flow_kmol_h": pa3, "T_K": 356.05, "P_kPa": 100}, {"model": "NRTL"}),
    "d11-column-paper29-3comp-pr": column3({"flow_kmol_h": pa3, "T_K": 356.05, "P_kPa": 100}),
}
for k, r in more.items():
    if not (OUT / f"{k}.output.json").exists():
        (OUT / f"{k}.request.json").write_text(json.dumps(r, indent=1) + "\n")
        print("wrote", f"{k}.request.json")

# d12-d13 (added after d09-d10 were refused for the CO2 pairs): the model effect on the column alone with methanol and
# water only (the paper's 29 without its 1.28 % CO2 and the gas traces; flows of methanol and water as printed, 82.9 C,
# 1 bar). d12 column method NRTL (CHEPTA's databank pair), d13 Peng-Robinson. Same column specification; the
# condenser at 53 C then condenses everything but a little methanol vapour.
TWO = ["methanol", "water"]
pa2 = {k: v for k, v in paper_flow("29").items() if k in TWO}
for k, m in (("d12-column-paper29-meoh-water-nrtl", {"model": "NRTL"}), ("d13-column-paper29-meoh-water-pr", None)):
    r = column_alone({"flow_kmol_h": pa2, "T_K": 356.05, "P_kPa": 100}, m)
    r["input"]["flowsheet"]["components"] = TWO
    if not (OUT / f"{k}.output.json").exists():
        (OUT / f"{k}.request.json").write_text(json.dumps(r, indent=1) + "\n")
        print("wrote", f"{k}.request.json")

# d14-d15 (after d12-d13 were refused: without CO2 a vapour + liquid condenser at 53 C has no vapour distillate):
# the same methanol + water feed with a total condenser (reflux ratio 2, bottoms 4581 kmol/h), NRTL and PR. A column
# specification that differs from the plant's, used only to compare the two models like for like.
for k, m in (("d14-column-paper29-meoh-water-total-nrtl", {"model": "NRTL"}), ("d15-column-paper29-meoh-water-total-pr", None)):
    r = column_alone({"flow_kmol_h": pa2, "T_K": 356.05, "P_kPa": 100}, m)
    r["input"]["flowsheet"]["components"] = TWO
    col = next(b for b in r["input"]["flowsheet"]["blocks"] if b["id"] == "COLUMN")
    col["spec"]["condenser"] = "total"
    col["spec"].pop("condenser_T_K")
    r["input"]["flowsheet"]["blocks"] = [b for b in r["input"]["flowsheet"]["blocks"] if b["id"] != "P32"]
    r["input"]["flowsheet"]["streams"] = [s for s in r["input"]["flowsheet"]["streams"] if s["id"] != "32"]
    if not (OUT / f"{k}.output.json").exists():
        (OUT / f"{k}.request.json").write_text(json.dumps(r, indent=1) + "\n")
        print("wrote", f"{k}.request.json")

# d16-d17 (after d14-d15): the same methanol + water column (total condenser), fed from 30 C through a heater that adds
# the paper's own heat per mole (H29 - H28 = 39.52 MJ/kmol, Table S9), so the feed carries the paper's preheat and only
# the column's method differs: d16 NRTL, d17 PR.
F2 = sum(pa2.values())
for k, m in (("d16-column-meoh-water-paper-preheat-total-nrtl", {"model": "NRTL"}),
             ("d17-column-meoh-water-paper-preheat-total-pr", None)):
    r = column_alone({"flow_kmol_h": pa2, "T_K": 303.15, "P_kPa": 100}, m)
    fs = r["input"]["flowsheet"]
    fs["components"] = TWO
    col = next(b for b in fs["blocks"] if b["id"] == "COLUMN")
    col["spec"]["condenser"] = "total"
    col["spec"].pop("condenser_T_K")
    fs["blocks"] = [b for b in fs["blocks"] if b["id"] != "P32"] + [
        {"id": "HE5", "type": "heater", "spec": {"duty_kW": round(DH_PAPER * F2 / 3600.0, 3), "P_kPa": 100}}]
    fs["streams"] = [s for s in fs["streams"] if s["id"] not in ("32", "29")] + [
        {"id": "28", "from": "F29.out", "to": "HE5.in"}, {"id": "29", "from": "HE5.out", "to": "COLUMN.in"}]
    if not (OUT / f"{k}.output.json").exists():
        (OUT / f"{k}.request.json").write_text(json.dumps(r, indent=1) + "\n")
        print("wrote", f"{k}.request.json")
