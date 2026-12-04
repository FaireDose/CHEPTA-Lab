"""Requests for chepta 0.6.3 built from the transcriptions of Shehata, Nady, Gad et al. 2024 (streams.json: Table 3 and
Fig. 5, p.10; equipment.json: Table 1, Fig. 5, pp.6-8). Units of the requests: K, kPa, kmol/h, kW.

Method (rule E, one method for the whole plant): Wilson, ideal-gas vapour, with CHEPTA's pairs and the user data of
property-data/plant-user-data.json (TEG from ChemSep v8.3; Lab's Wilson fits for water + TEG and EO + MEG). Why: see
property-data/README.md (EO + water: CHEPTA's ChemSep Wilson set reproduces the measured bubble points, AAD 1.8 K,
against 6.8 K for the NRTL estimate; EO and water are miscible, so a one-liquid model loses nothing).
"""
import copy
import json
from pathlib import Path

H = Path(__file__).resolve().parent
STREAMS = {s["stream"]: s for s in json.loads((H / "streams.json").read_text())["streams"]}
USER_DATA = json.loads((H / "property-data" / "plant-user-data.json").read_text())

COMP = {"water": "water", "ethylene_oxide": "ethylene-oxide", "MEG": "ethylene-glycol", "DEG": "diethylene-glycol",
        "TEG": "user:triethylene-glycol"}
COMPONENTS = list(COMP.values())
THERMO = {"model": "WILSON"}
T_EO_CRIT_K = 468.92   # CHEPTA 0.6.3, ethylene-oxide Tc_K (CoolProp, Thol et al. 2015)


def K(c):
    return round(c + 273.15, 4)


def flows(sid, scale=1.0, water_extra=0.0):
    s = STREAMS[sid]
    f = {COMP[k]: round(s["molar_kmol_h"] * v * scale, 6) for k, v in s["mole_fraction"].items() if k in COMP and v > 0}
    if water_extra:
        f["water"] = round(f.get("water", 0) + water_extra, 6)
    return f


def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = round(out.get(k, 0) + v, 6)
    return out


def feed(bid, fl, T_K=None, P_kPa=None, **kw):
    spec = {"flow_kmol_h": fl}
    if T_K is not None:
        spec["T_K"] = T_K
    if P_kPa is not None:
        spec["P_kPa"] = P_kPa
    spec.update(kw)
    return {"id": bid, "type": "feed", "spec": spec}


def paper_feed(bid, sid, **over):
    s = STREAMS[sid]
    kw = {"T_K": K(s["T_C"]), "P_kPa": s["P_kPa"]}
    kw.update(over)
    return feed(bid, flows(sid), **kw)


def prod(bid):
    return {"id": bid, "type": "product"}


def st(sid, a, b, **kw):
    s = {"id": sid, "from": a, "to": b}
    s.update(kw)
    return s


def doc(blocks, streams, reactions=None, solver=None, design_specs=None):
    d = {"components": COMPONENTS, "thermo": copy.deepcopy(THERMO), "blocks": blocks, "streams": streams}
    if reactions:
        d["reactions"] = reactions
    if solver:
        d["solver"] = solver
    if design_specs:
        d["designSpecs"] = design_specs
    return d


def req(d):
    return {"capability": "solve_flowsheet", "input": {"flowsheet": d, "user_data": USER_DATA}}


def single(block, inlets, outports, reactions=None):
    """block: dict without ports; inlets: [(feed block dict, port)]; outports: [port]."""
    blocks = [f for f, _ in inlets] + [block] + [prod(f"P{i}") for i in range(len(outports))]
    streams = [st(f"in{i}", f"{f['id']}.out", f"{block['id']}.{port}") for i, (f, port) in enumerate(inlets)]
    streams += [st(f"out-{port}", f"{block['id']}.{port}", f"P{i}.in") for i, port in enumerate(outports)]
    return req(doc(blocks, streams, reactions=reactions))


# ---------------------------------------------------------------------------------------------------------------
# Reactions (Eqs. 5-7, p.6; Eq. 7 printed with C4H10O4 / C6H14O5, Lab's balanced forms): extents from Table 3 (STREAM_AUDIT:
# 1131.39, 19.8, 8.8 kmol/h), given as conversions of EO in series (R2 needs the MEG R1 makes).
EO_IN_PAPER = 1160.0 + 9870.0 * 0.0173          # Ethylene Oxid + stream 11 (derived) = 1330.751 kmol/h
EXT = (1131.39, 19.8, 8.8)
X1 = EXT[0] / EO_IN_PAPER
X2 = EXT[1] / (EO_IN_PAPER - EXT[0])
X3 = EXT[2] / (EO_IN_PAPER - EXT[0] - EXT[1])
DH_R3_IG_J_MOL = (-725.1e3) - (-546.4e3) - (-52.63e3)   # ChemSep v8.3 IG HeatOfFormation of TEG, DEG, EO (derived)


def reactions():
    return [
        {"id": "R1", "name": "EO hydration to MEG (Eq. 5)", "stoichiometry": {"ethylene-oxide": -1, "water": -1, "ethylene-glycol": 1}, "phase": "liquid"},
        {"id": "R2", "name": "MEG + EO to DEG (Eq. 6)", "stoichiometry": {"ethylene-oxide": -1, "ethylene-glycol": -1, "diethylene-glycol": 1}, "phase": "liquid"},
        {"id": "R3", "name": "DEG + EO to TEG (Eq. 7)", "stoichiometry": {"ethylene-oxide": -1, "diethylene-glycol": -1, "user:triethylene-glycol": 1}, "phase": "vapour",
         "heatOfReaction": {"dH_J_mol": DH_R3_IG_J_MOL, "source": "derived from ChemSep v8.3 ideal-gas heats of formation (HeatOfFormation): TEG -725.1, DEG -546.4, EO -52.63 kJ/mol; ideal-gas standard state"}},
    ]


def reactor_spec(T_K, P_kPa=3480.0):
    return {"reactions": [{"reaction": "R1", "key": "ethylene-oxide", "conversion": round(X1, 8)},
                          {"reaction": "R2", "key": "ethylene-oxide", "conversion": round(X2, 8)},
                          {"reaction": "R3", "key": "ethylene-oxide", "conversion": round(X3, 8)}],
            "order": "series", "T_K": T_K, "P_kPa": P_kPa}


def reactor_inlet():
    """Stream 3 (not in Table 3): Ethylene Oxid + WATER MKUP + 11 (derived)."""
    return add(flows("Ethylene Oxid"), flows("WATER MKUP"), flows("11"))


# ---------------------------------------------------------------------------------------------------------------
# The plant (Fig. 5) with the settings found unit by unit (results-chepta-0.6.3, README adjustment table).
SET = {
    "T_eo_feed_K": 422.65,      # 149.5 C: CHEPTA's EO saturation temperature at 3534 kPa is 149.54 C (derived); the VF 0 feed is refused (run a01)
    "T_hot_K": 468.15,          # 195 C: E-100 outlet, reactor, EVA_1 (paper 200, 199, 202.8 C; EO's Tc 468.92 K)
    "P_eva1": 1450.0,           # paper 1600 kPa (runs b02)
    "T_eva2_K": 447.69,         # 174.54 C, run b04-eva2-ds (paper 175 C)
    "T_eva3_K": 421.91,         # 148.76 C, run b05-eva3-ds (paper 150 C)
    "deh": {"stages": 17, "feed_stage": 9, "P_kPa": 20.0, "reflux_ratio": 0.32, "x_water_bottoms": 0.0022},
    "meg": {"stages": 28, "feed_stage": 20, "side_stage": 3, "P_kPa": 13.0, "D": 5.0, "condenser_kW": 21513.56, "MEG_bottoms": 0.47},
}


def plant(closed_water=False, closed_e105=False, guesses=None, solver=None, makeup_spec=True, deh_bottoms=None, meg_side=None,
          recycle_fixed=None, makeup=None, purge_target=None, bleed=None, rcy_target=None):
    g = guesses or {}
    T = SET
    b = []
    b.append(feed("MK", {"water": makeup} if makeup else flows("WATER MKUP"), T_K=K(30.0), P_kPa=3500.0))
    b.append(feed("EO", flows("Ethylene Oxid"), T_K=T["T_eo_feed_K"], P_kPa=3534.0))
    if not closed_water:
        b.append(paper_feed("F11", "11"))
    b.append({"id": "MIX102", "type": "mixer", "spec": {"P_kPa": 3500.0}})
    b.append({"id": "MIX100", "type": "mixer", "spec": {"P_kPa": 3500.0}})
    if closed_e105:
        b.append({"id": "E105", "type": "hx", "spec": {"T_hot_out_K": K(34.65), "dP_hot_kPa": 50.0, "dP_cold_kPa": 50.0}})
    else:
        b.append({"id": "E105C", "type": "heater", "spec": {"T_K": K(41.12), "P_kPa": 3450.0}})
    b.append({"id": "E100", "type": "heater", "spec": {"T_K": T["T_hot_K"], "P_kPa": 3480.0}})
    b.append({"id": "RX", "type": "conversion-reactor", "spec": reactor_spec(T["T_hot_K"])})
    b.append({"id": "VLV100", "type": "valve", "spec": {"P_kPa": T["P_eva1"]}})
    b.append({"id": "EVA1", "type": "flash", "spec": {"P_kPa": T["P_eva1"], "T_K": T["T_hot_K"]}})
    b.append({"id": "E102", "type": "heater", "spec": {"T_K": K(156.5), "P_kPa": T["P_eva1"] - 105.0}})
    b.append({"id": "VLV101", "type": "valve", "spec": {"P_kPa": 804.5}})
    b.append({"id": "EVA2", "type": "flash", "spec": {"P_kPa": 804.5, "T_K": T["T_eva2_K"]}})
    b.append({"id": "E104", "type": "heater", "spec": {"T_K": K(143.5), "P_kPa": 804.5}})
    b.append({"id": "VLV102", "type": "valve", "spec": {"P_kPa": 400.0}})
    b.append({"id": "EVA3", "type": "flash", "spec": {"P_kPa": 400.0, "T_K": T["T_eva3_K"]}})
    b.append({"id": "E103", "type": "heater", "spec": {"T_K": K(125.8), "P_kPa": 395.0}})
    d = T["deh"]
    dspec = {"mode": "rigorous", "stages": d["stages"], "feed_stage": d["feed_stage"], "P_kPa": d["P_kPa"], "condenser": "total", "reflux_ratio": d["reflux_ratio"]}
    if deh_bottoms:
        dspec["bottoms_kmol_h"] = deh_bottoms
    else:
        dspec["specifications"] = [{"kind": "purity", "product": "bottoms", "component": "water", "value": d["x_water_bottoms"]}]
    b.append({"id": "DEH", "type": "column", "spec": dspec})
    m = T["meg"]
    mspec = {"mode": "rigorous", "stages": m["stages"], "feed_stage": m["feed_stage"], "P_kPa": m["P_kPa"],
             "condenser": "total", "distillate_kmol_h": m["D"], "condenser_duty_kW": m["condenser_kW"]}
    if meg_side:
        # the side draw at a fixed rate (workaround: a free rate is refused on the column's restart, run d02-e105-closed-r2)
        mspec["side_draws"] = [{"stage": m["side_stage"], "phase": "liquid", "flow_kmol_h": meg_side}]
    else:
        mspec["side_draws"] = [{"stage": m["side_stage"], "phase": "liquid"}]
        mspec["specifications"] = [{"kind": "component_flow", "product": "bottoms", "component": "ethylene-glycol", "flow_kmol_h": m["MEG_bottoms"]}]
    b.append({"id": "MEGCOL", "type": "column", "spec": mspec})
    b.append({"id": "P101", "type": "pump", "spec": {"P_kPa": 1900.0}})
    b.append({"id": "MIX101", "type": "mixer", "spec": {"P_kPa": 15.0}})
    b.append({"id": "E101", "type": "heater", "spec": {"T_K": K(0.7706), "P_kPa": 10.0}})
    b.append({"id": "P100", "type": "pump", "spec": {"P_kPa": 3500.0}})
    if bleed:
        # a fractional bleed of the recycle (component separator; the splitter refuses a user component, run d07): every
        # component bleed : 1 - bleed to the purge. Not in the paper; makes the loop's water inventory determinate
        b.append({"id": "BLEED", "type": "separator", "spec": {"fractions": {c: [round(1 - bleed, 9), "rest"] for c in COMPONENTS}}})
    if recycle_fixed:
        # rule d: the recycle 11 fixed at recycle_fixed kmol/h (Table 3: 9870); what the loop does not need leaves as a purge
        b.append({"id": "SPL", "type": "splitter", "spec": {"flow_kmol_h": [recycle_fixed, "rest"]}})
    if recycle_fixed or bleed:
        b.append(prod("PPURGE"))
    for p in ("PHEAVY",) + (() if closed_water else ("P11",)) + (("PMEG",) if closed_e105 else ("P21",)):
        b.append(prod(p))
    s = []
    s.append(st("WATER-MKUP", "MK.out", "MIX102.in"))
    if closed_water and bleed:
        s.append(st("13", "P100.out", "BLEED.in"))
        s.append(st("11", "BLEED.out", "MIX102.in", **({"tear": True, "guess": g["11"]} if "11" in g else {"tear": True})))
        s.append(st("purge", "BLEED.out", "PPURGE.in"))
    elif closed_water and recycle_fixed:
        s.append(st("13", "P100.out", "SPL.in"))
        s.append(st("11", "SPL.out", "MIX102.in", **({"tear": True, "guess": g["11"]} if "11" in g else {"tear": True})))
        s.append(st("purge", "SPL.out", "PPURGE.in"))
    elif closed_water:
        s.append(st("11", "P100.out", "MIX102.in", **({"tear": True, "guess": g["11"]} if "11" in g else {"tear": True})))
    else:
        s.append(st("11", "F11.out", "MIX102.in"))
    if not closed_water:
        s.append(st("13", "P100.out", "P11.in"))
    s.append(st("Water-FEED", "MIX102.out", "MIX100.in"))
    s.append(st("Ethylene-Oxid", "EO.out", "MIX100.in"))
    if closed_e105:
        s.append(st("2", "MIX100.out", "E105.cold"))
        s.append(st("22", "E105.cold", "E100.in", **({"tear": True, "guess": g["22"]} if "22" in g else {"tear": True})))
        s.append(st("21", "P101.out", "E105.hot"))
        s.append(st("MEG-To-Storage", "E105.hot", "PMEG.in"))
    else:
        s.append(st("2", "MIX100.out", "E105C.in"))
        s.append(st("22", "E105C.out", "E100.in"))
        s.append(st("21", "P101.out", "P21.in"))
    s += [st("3", "E100.out", "RX.in"), st("4", "RX.out", "VLV100.in"), st("15", "VLV100.out", "EVA1.in"),
          st("7", "EVA1.vapour", "E102.in"), st("17", "E102.out", "MIX101.in"), st("5", "EVA1.liquid", "VLV101.in"),
          st("v2", "VLV101.out", "EVA2.in"), st("16", "EVA2.vapour", "E104.in"), st("20", "E104.out", "MIX101.in"),
          st("6", "EVA2.liquid", "VLV102.in"), st("v3", "VLV102.out", "EVA3.in"), st("18", "EVA3.vapour", "E103.in"),
          st("19", "E103.out", "MIX101.in"), st("1", "EVA3.liquid", "DEH.in"), st("Water-Rec-5", "DEH.distillate", "MIX101.in"),
          st("MEG-Column-FEED", "DEH.bottoms", "MEGCOL.in"), st("MEGCOL-distillate", "MEGCOL.distillate", "MIX101.in"),
          st("MEG", "MEGCOL.side", "P101.in"), st("DEG+TEG", "MEGCOL.bottoms", "PHEAVY.in"),
          st("WATER-REC", "MIX101.out", "E101.in"), st("12", "E101.out", "P100.in")]
    ds = None
    if closed_water and bleed and rcy_target is not None:
        # rule d (the maintainer, 2026-11-27): the recycle 11 fixed (Table 3: 9870 kmol/h), the make-up follows
        ds = [{"id": "DS-makeup", "vary": {"block": "MK", "key": "flow_kmol_h", "component": "water", "min": 1050.0, "max": 1300.0, "guess": makeup or 1142.0},
               "target": {"stream": "11", "quantity": "flow_kmol_h", "value": rcy_target}}]
    elif closed_water and recycle_fixed and purge_target is not None:
        ds = [{"id": "DS-makeup", "vary": {"block": "MK", "key": "flow_kmol_h", "component": "water", "min": 1100.0, "max": 1200.0, "guess": makeup or 1135.0},
               "target": {"stream": "purge", "quantity": "flow_kmol_h", "value": purge_target}}]
    elif closed_water and makeup_spec and not recycle_fixed and not bleed:
        # rule d (the maintainer, 2026-11-27): one flow in the water loop fixed, the make-up follows: the water into the reactor
        # train, Water FEED, = 1130 + 9684.44 = 10814.44 kmol/h (Table 3: WATER MKUP and 11, derived)
        ds = [{"id": "DS-makeup", "vary": {"block": "MK", "key": "flow_kmol_h", "component": "water", "min": 500.0, "max": 2500.0, "guess": 1130.0},
               "target": {"stream": "Water-FEED", "quantity": "component_flow_kmol_h", "component": "water", "value": 10814.44}}]
    return req(doc(b, s, reactions=reactions(), solver=solver, design_specs=ds))
