"""Step P: the whole plant with its water recycle (at most 3 attempts, the coordinator's stop condition; a fourth, p04, by the coordinator's decision of 2026-12-08).
Settings are those found unit by unit (steps a-h; README adjustment table). The water loop (the maintainer,
2026-11-27: fix a recycle flow, let the make-up follow): stream 13 goes to a splitter that sends a fixed 9870 kmol/h
(Table 3 stream 11) back as 11 and the rest to a purge; a design spec varies the make-up water so the purge is 1 kmol/h
(a small positive bleed, because the loop's water must have an exit that depends on its inventory; Table 3 has none).
E-105 is kept open (its cold side a heater to 41.12 C, its hot side a cooler to 34.65 C), its duties compared."""
import copy
from model import *
from steps_e import SET as EV

# Direct column specifications (no inner design-spec search inside the loop), from the matched unit runs:
# DEH as run g02 (bottoms 1133 kmol/h, the paper's condenser duty 107,392.75 kW; water in bottoms then 0.0020);
# MEG column as run h07 (side draw stage 4 at its found rate 1107.99 kmol/h, distillate 5 kmol/h, condenser 21,513.56 kW).
DEH = {"mode": "rigorous", "stages": 17, "feed_stage": 5, "P_kPa": 20.0, "condenser": "total", "bottoms_kmol_h": 1133.0,
       "condenser_duty_kW": 107392.75}
MEG_SPEC = {"mode": "rigorous", "stages": 28, "feed_stage": 14, "P_kPa": 13.0, "condenser": "total", "distillate_kmol_h": 5.0,
            "condenser_duty_kW": 21513.56, "side_draws": [{"stage": 4, "phase": "liquid", "flow_kmol_h": 1107.99}]}


def plant(meg_spec, guess11=None, purge=1.0, solver=None):
    b = [feed("MK", {"water": 1135.0}, T_K=K(30.0), P_kPa=3500.0),
         feed("EO", flows("Ethylene Oxid"), T_K=K(149.5), P_kPa=3534.0),
         {"id": "MIX102", "type": "mixer", "spec": {"P_kPa": 3500.0}},
         {"id": "MIX100", "type": "mixer", "spec": {"P_kPa": 3500.0}},
         {"id": "E105C", "type": "heater", "spec": {"T_K": K(41.12), "P_kPa": 3450.0}},
         {"id": "E100", "type": "heater", "spec": {"T_K": T_CAP_K, "P_kPa": 3450.0}},
         reactor_block(stream3()["ethylene-oxide"], T_K=T_CAP_K, P_kPa=3450.0),
         {"id": "VLV100", "type": "valve", "spec": {"P_kPa": EV["P_eva1"]}},
         {"id": "EVA1", "type": "flash", "spec": {"P_kPa": EV["P_eva1"], "T_K": T_CAP_K}},
         {"id": "E102", "type": "heater", "spec": {"T_K": K(156.5), "P_kPa": EV["P_eva1"] - 105.0}},
         {"id": "VLV101", "type": "valve", "spec": {"P_kPa": 804.5}},
         {"id": "EVA2", "type": "flash", "spec": {"P_kPa": 804.5, "T_K": K(174.43)}},
         {"id": "E104", "type": "heater", "spec": {"T_K": K(143.5), "P_kPa": 804.5}},
         {"id": "VLV102", "type": "valve", "spec": {"P_kPa": 400.0}},
         {"id": "EVA3", "type": "flash", "spec": {"P_kPa": 400.0, "T_K": K(148.71)}},
         {"id": "E103", "type": "heater", "spec": {"T_K": K(125.8), "P_kPa": 395.0}},
         {"id": "VLV103", "type": "valve", "spec": {"P_kPa": 20.0}},
         {"id": "DEH", "type": "column", "spec": copy.deepcopy(DEH)},
         {"id": "VLV104", "type": "valve", "spec": {"P_kPa": 13.0}},
         {"id": "MEGCOL", "type": "column", "spec": copy.deepcopy(meg_spec)},
         {"id": "P101", "type": "pump", "spec": {"P_kPa": 1900.0}},
         {"id": "E105H", "type": "heater", "spec": {"T_K": K(34.65), "P_kPa": 1850.0}},
         {"id": "MIX101", "type": "mixer", "spec": {"P_kPa": 15.0}},
         {"id": "E101", "type": "heater", "spec": {"T_K": K(0.7706), "P_kPa": 10.0}},
         {"id": "P100", "type": "pump", "spec": {"P_kPa": 3500.0}},
         {"id": "SPL", "type": "splitter", "spec": {"flow_kmol_h": [9870.0, "rest"]}},
         prod("PURGE"), prod("HEAVY"), prod("MEGSTORE")]
    t11 = {"tear": True}
    if guess11:
        t11["guess"] = guess11
    s = [st("WATER-MKUP", "MK.out", "MIX102.in"), st("11", "SPL.out", "MIX102.in", **t11), st("purge", "SPL.out", "PURGE.in"),
         st("Water-FEED", "MIX102.out", "MIX100.in"), st("Ethylene-Oxid", "EO.out", "MIX100.in"),
         st("2", "MIX100.out", "E105C.in"), st("22", "E105C.out", "E100.in"), st("3", "E100.out", "RX.in"),
         st("4", "RX.out", "VLV100.in"), st("15", "VLV100.out", "EVA1.in"), st("7", "EVA1.vapour", "E102.in"),
         st("17", "E102.out", "MIX101.in"), st("5", "EVA1.liquid", "VLV101.in"), st("v2", "VLV101.out", "EVA2.in"),
         st("16", "EVA2.vapour", "E104.in"), st("20", "E104.out", "MIX101.in"), st("6", "EVA2.liquid", "VLV102.in"),
         st("v3", "VLV102.out", "EVA3.in"), st("18", "EVA3.vapour", "E103.in"), st("19", "E103.out", "MIX101.in"),
         st("1", "EVA3.liquid", "VLV103.in"), st("1v", "VLV103.out", "DEH.in"),
         st("Water-Rec-5", "DEH.distillate", "MIX101.in"), st("MEG-Column-FEED", "DEH.bottoms", "VLV104.in"),
         st("fv", "VLV104.out", "MEGCOL.in"), st("MEGCOL-top", "MEGCOL.distillate", "MIX101.in"),
         st("DEG+TEG", "MEGCOL.bottoms", "HEAVY.in"), st("WATER-REC", "MIX101.out", "E101.in"),
         st("12", "E101.out", "P100.in"), st("13", "P100.out", "SPL.in")]
    if "side_draws" in meg_spec:
        s += [st("MEG", "MEGCOL.side", "P101.in")]
    else:
        # MEG as distillate: the column top goes to the pump, not to the water mixer
        s = [x for x in s if x["id"] != "MEGCOL-top"] + [st("MEG", "MEGCOL.distillate", "P101.in")]
    s += [st("21", "P101.out", "E105H.in"), st("MEG-To-Storage", "E105H.out", "MEGSTORE.in")]
    ds = [{"id": "DS-EVA1", "vary": {"block": "EVA1", "key": "P_kPa", "min": 1300.0, "max": 1600.0, "guess": EV["P_eva1"]},
           "target": {"stream": "7", "quantity": "flow_kmol_h", "value": 810.0}},
          {"id": "DS-EVA2", "vary": {"block": "EVA2", "key": "T_K", "min": K(165.0), "max": K(180.0), "guess": K(174.43)},
           "target": {"stream": "16", "quantity": "flow_kmol_h", "value": 1203.0}},
          {"id": "DS-EVA3", "vary": {"block": "EVA3", "key": "T_K", "min": K(140.0), "max": K(155.0), "guess": K(148.71)},
           "target": {"stream": "18", "quantity": "flow_kmol_h", "value": 1052.0}},
          {"id": "DS-makeup", "vary": {"block": "MK", "key": "flow_kmol_h", "component": "water", "min": 1100.0, "max": 1200.0, "guess": 1135.0},
           "target": {"stream": "purge", "quantity": "flow_kmol_h", "value": purge}}]
    return req(doc(b, s, reactions=reactions(), solver=solver, design_specs=ds))


def guess11():
    return {"T_K": K(1.13), "P_kPa": 3500.0, "flow_kmol_h": flows("11")}


RUNS = [("p01-plant-closed-broyden", lambda: plant(MEG_SPEC, guess11=guess11(), solver={"timeLimit_s": 3000}),
         "whole plant, attempt 1: water loop closed (11 tear, guess = Table 3 stream 11), splitter 9870, make-up by design spec (purge 1 kmol/h), Broyden (default)")]
RUNS.append(("p02-plant-closed-direct", lambda: plant(MEG_SPEC, guess11=guess11(), solver={"timeLimit_s": 3000, "method": "direct", "maxIterations": 60}),
             "whole plant, attempt 2: as p01 with direct substitution (p01: DEH failed on Broyden's accelerated guess at iteration 3; the loop was contracting about 8x per pass)"))

# Attempt 3 (p01 and p02 failed identically at loop iteration 3 in DEH, so Broyden's guess was not the cause; the
# loop's net change per pass was MEG +3.36, water -3.34 kmol/h: with the bottoms of DEH and the MEG side draw both
# fixed, MEG made (about 1111.6 kmol/h net) has fixed exits (about 1108) and accumulates). Product rates freed:
DEH3 = {"mode": "rigorous", "stages": 17, "feed_stage": 5, "P_kPa": 20.0, "condenser": "total", "reflux_ratio": 0.3304,
        "specifications": [{"kind": "purity", "product": "bottoms", "component": "water", "value": 0.0020}]}
MEG3 = {"mode": "rigorous", "stages": 28, "feed_stage": 14, "P_kPa": 13.0, "condenser": "total", "distillate_kmol_h": 5.0,
        "condenser_duty_kW": 21513.56, "side_draws": [{"stage": 4, "phase": "liquid"}],
        "specifications": [{"kind": "component_flow", "product": "bottoms", "component": "ethylene-glycol", "flow_kmol_h": 0.4719}]}


def plant3():
    r = plant(MEG3, guess11=guess11(), solver={"timeLimit_s": 3200})
    fs = r["input"]["flowsheet"]
    for b in fs["blocks"]:
        if b["id"] == "DEH":
            b["spec"] = copy.deepcopy(DEH3)
    for d in fs["designSpecs"]:
        if d["id"] == "DS-EVA1":
            d["vary"]["guess"] = 1452.61
        if d["id"] == "DS-makeup":
            d["vary"]["guess"] = 1132.5
    return r


RUNS.append(("p03-plant-closed-free-rates", plant3,
             "whole plant, attempt 3 (last): DEH by reflux 0.3304 + water 0.0020 in bottoms (g02), MEG column side rate free (h07 specs); Broyden"))

# Attempt 4 (the coordinator's decision, 2026-12-08: exactly one further attempt, no tuning around it). Justification:
# p01/p02 failed on a specification error now understood (MEG with fixed-rate exits only) and p03 on a characterised
# engine limit (R3); this formulation avoids both, so it answers what the saved evidence cannot: does the Table 3
# baseline close as a plant? Tower as p03 (reflux 0.3304 + water 0.0020 in bottoms: bottoms rate free); MEG column
# as p01 (side draw fixed 1107.99, distillate 5, condenser 21,513.56 kW: heavy product rate free).


def plant4():
    r = plant(MEG_SPEC, guess11=guess11(), solver={"timeLimit_s": 3200})
    fs = r["input"]["flowsheet"]
    for b in fs["blocks"]:
        if b["id"] == "DEH":
            b["spec"] = copy.deepcopy(DEH3)
    for d in fs["designSpecs"]:
        if d["id"] == "DS-EVA1":
            d["vary"]["guess"] = 1452.61
        if d["id"] == "DS-makeup":
            d["vary"]["guess"] = 1132.5
    return r


RUNS.append(("p04-plant-closed-deh-free-meg-side-fixed", plant4,
             "whole plant, attempt 4 (coordinator's decision): DEH bottoms free (p03), MEG side draw fixed and heavy free (p01); Broyden"))
