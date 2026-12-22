"""Request builders for the HDA case (Almutaz & Al-Rabiah 2026) on CHEPTA 939ec66, as PREDECLARED.md amended by
PREDECLARED_T5_ADDENDUM.md. Every number carries its locator in ../streams.json / ../equipment.json; the choices
are in ../README.md (model choices) and ../COMPARISON.md (adjustment table).

Stream ids follow the paper's numbers (Fig. 1, Fig. 5) where the paper numbers the stream; Lab's own streams are
lower-case names."""
import copy, math

C = 273.15
COMPS = ["hydrogen", "methane", "benzene", "toluene"]

# Table S1 "Compressor model": polytropic efficiency 0.90. PREDECLARED item 2: converted to an isentropic
# efficiency per compressor by the ideal-gas relation, k = 1.40 (CHEPTA's stream result reports no cp/cv).
ETA_P, K_GAS = 0.90, 1.40


def eta_s(r, k=K_GAS, eta_p=ETA_P):
    a = (k - 1) / k
    return (r ** a - 1) / (r ** (a / eta_p) - 1)


def fs_base():
    return {"components": COMPS, "thermo": {"model": "SRK"}, "blocks": [], "streams": [],
            "reactions": [{"id": "hda", "name": "C7H8 + H2 -> C6H6 + CH4 (Eq. 1)",
                           "stoichiometry": {"toluene": -1, "hydrogen": -1, "benzene": 1, "methane": 1}, "phase": "vapour"}]}


def B(fs, id, type, spec=None):
    fs["blocks"].append({"id": id, "type": type, "spec": spec or {}})


def S(fs, id, a, b, **kw):
    fs["streams"].append(dict({"id": id, "from": a, "to": b}, **kw))


def guess(flows, T_C, P_bar):
    return {"flow_kmol_h": dict(zip(COMPS, flows)), "T_K": T_C + C, "P_kPa": P_bar * 100}


def conventional(stabiliser="A", st_fixed_C=None, st_max_C=200.0, st_guess_C=80.0, col_P=250, col_dP=30, fresh_ch4=None, purge=True, membrane=None, ratio=None,
                 sep_split=None, cells=50, tear_guess=True, f3_guess=115.0, f3_min=20.0):
    """stabiliser: "A" flash + design spec (CH4 in column feed 0.01 kmol/h); "B" no vessel; "B2" no vessel, partial
    condenser + product cooler 38 C, 230 kPa + flash, gas to fuel gas; "SEP" component separator (post-hoc only).
    membrane: None (conventional) or {"P_kPa": permeate pressure}: the Fig. 5 retrofit."""
    fs = fs_base()
    # feeds: Table S2 streams 1 and 3; PREDECLARED item 7
    B(fs, "F1", "feed", {"flow_kmol_h": {"toluene": 108.7}, "T_K": 25.0 + C, "P_kPa": 190.0})
    B(fs, "F3", "feed", {"flow_kmol_h": {"hydrogen": 286.0, "methane": 15.0}, "T_K": 25.0 + C, "P_kPa": 2550.0})
    B(fs, "MIX1", "mixer"); B(fs, "PUMP", "pump", {"P_kPa": 2580.0})            # stream 2: 25.8 bar
    B(fs, "MIXH", "mixer"); B(fs, "MIX2", "mixer")
    B(fs, "HTR", "heater", {"T_K": 225.0 + C, "P_kPa": 2520.0})                     # stream 4: 225 C, 25.2 bar
    B(fs, "FURN", "heater", {"T_K": 600.0 + C, "P_kPa": 2500.0})                    # stream 6: 600 C, 25.0 bar
    B(fs, "MIXR", "mixer")                                                          # reactor inlet = 6 + 7 (Fig. 1)
    B(fs, "REAC", "conversion-reactor", {"reactions": [{"reaction": "hda", "key": "toluene", "conversion": 0.75}],
                                         "duty_kW": 0.0, "P_kPa": 2400.0})          # Table S1: adiabatic, 24 bar, 75 %
    B(fs, "COOL", "heater", {"T_K": 38.0 + C, "P_kPa": 2390.0})                     # stream 8: 38 C, 23.9 bar
    B(fs, "V1", "flash", {"T_K": 38.0 + C, "P_kPa": 2390.0})
    r1 = 2550.0 / 2390.0
    B(fs, "MIXF", "mixer", {"P_kPa": 250.0})                                        # stream 16: 2.5 bar
    B(fs, "FUEL", "product")
    if membrane is None:
        B(fs, "SP1", "splitter", {"fractions": [801.5 / 1101.0, "rest"]})           # item 8: (5+7)/8
        B(fs, "K1", "compressor", {"P_kPa": 2550.0, "efficiency": eta_s(r1)})       # streams 5, 7: 25.5 bar
        B(fs, "VPRG", "valve", {"P_kPa": 250.0})
    else:
        Pp = membrane["P_kPa"]
        sep = sep_split or {"hydrogen": [1, "rest"], "methane": [1, "rest"], "benzene": [0, "rest"], "toluene": [0, "rest"]}
        B(fs, "PRET", "separator", {"fractions": sep})                              # item 4: conditioned feed
        B(fs, "MEM", "membrane", {"permeances": {"hydrogen": 700.0, "methane": 5.38, "benzene": 0.0, "toluene": 0.0},
                                  "permeance_unit": "GPU", "permeate_P_kPa": Pp, "flow": "counter-current",
                                  "cells": cells, "A_m2": 4000.0})                  # Table 1, Table S3
        B(fs, "K2", "compressor", {"P_kPa": 2390.0, "efficiency": eta_s(2390.0 / Pp)})  # S3: to the existing suction
        B(fs, "K1", "compressor", {"P_kPa": 2550.0, "efficiency": eta_s(r1)})
        B(fs, "VRET", "valve", {"P_kPa": 250.0})
        B(fs, "MIXC", "mixer")                                                       # 10 + 28 to the column (Fig. 5)
    B(fs, "SP2", "splitter", {"fractions": [42.6 / 801.5, "rest"]})                 # item 8: 7/(5+7)
    B(fs, "VL1", "valve", {"P_kPa": 280.0})                                         # streams 17, 18: 2.8 bar
    B(fs, "V2", "flash", {"duty_kW": 0.0, "P_kPa": 280.0})
    B(fs, "V17", "valve", {"P_kPa": 250.0})
    B(fs, "COL", "column", {"mode": "shortcut", "light_key": "benzene", "heavy_key": "toluene",
                            "recovery_light_key_in_distillate": 0.99, "recovery_heavy_key_in_bottoms": 1 - 0.011428,
                            "reflux_over_minimum": 1.3, "condenser": "partial" if stabiliser == "B2" else "total",
                            "P_kPa": float(col_P), **({"dP_kPa": float(col_dP)} if col_dP else {})})
    B(fs, "PCOOL", "heater", {"T_K": 38.0 + C, "P_kPa": 230.0})                     # stream 15: 38 C, 2.3 bar
    B(fs, "BENZ", "product")

    S(fs, "1", "F1.out", "MIX1.in"); S(fs, "2a", "MIX1.out", "PUMP.in"); S(fs, "2", "PUMP.out", "MIX2.in")
    S(fs, "3", "F3.out", "MIXH.in"); S(fs, "h", "MIXH.out", "MIX2.in"); S(fs, "4a", "MIX2.out", "HTR.in")
    S(fs, "4", "HTR.out", "FURN.in"); S(fs, "6", "FURN.out", "MIXR.in"); S(fs, "rin", "MIXR.out", "REAC.in")
    S(fs, "9", "REAC.out", "COOL.in"); S(fs, "9c", "COOL.out", "V1.in")

    kw8 = {}
    # tear on stream 12 (compressor outlet, superheated) rather than 8: a guess of 8 from Table S2 is 0.013 % liquid
    # in CHEPTA's SRK and the compressor refuses it (run c01-conv-A)
    k12 = 801.5 / 1101.0 if membrane is None else 1.0
    g12 = guess([652.1 * k12, 438.1 * k12, 9.8 * k12, 1.1 * k12], 43.9, 25.5) if membrane is None else guess([650.0, 45.0, 0, 0], 43.9, 25.5)
    kw12 = {"tear": True, "guess": g12} if tear_guess else {}
    if membrane is None:
        S(fs, "8", "V1.vapour", "SP1.in", **kw8)
        S(fs, "rc", "SP1.out", "K1.in"); S(fs, "prg", "SP1.out", "VPRG.in"); S(fs, "prgv", "VPRG.out", "MIXF.in")
        S(fs, "12", "K1.out", "SP2.in", **kw12)
    else:
        S(fs, "8", "V1.vapour", "PRET.in", **kw8)
        S(fs, "32", "PRET.out", "MEM.in"); S(fs, "28", "PRET.out", "MIXC.in")
        S(fs, "30", "MEM.permeate", "K2.in"); S(fs, "29", "MEM.retentate", "VRET.in"); S(fs, "29v", "VRET.out", "MIXF.in")
        S(fs, "14", "K2.out", "K1.in"); S(fs, "12", "K1.out", "SP2.in", **kw12)
    S(fs, "7", "SP2.out", "MIXR.in"); S(fs, "5", "SP2.out", "MIXH.in")
    S(fs, "liq1", "V1.liquid", "VL1.in"); S(fs, "liq1v", "VL1.out", "V2.in")
    S(fs, "17", "V2.vapour", "V17.in"); S(fs, "17v", "V17.out", "MIXF.in")
    colin = "MIXC.in" if membrane is not None else "COL.in"
    if membrane is not None:
        S(fs, "colf", "MIXC.out", "COL.in")
    if stabiliser == "A":
        B(fs, "HTR18", "heater", {"T_K": 80.0 + C, "P_kPa": 280.0})
        B(fs, "V3", "flash", {"duty_kW": 0.0, "P_kPa": 280.0})
        B(fs, "VST", "valve", {"P_kPa": 250.0})
        S(fs, "18", "V2.liquid", "HTR18.in"); S(fs, "18h", "HTR18.out", "V3.in")
        S(fs, "stv", "V3.vapour", "VST.in"); S(fs, "stvv", "VST.out", "MIXF.in"); S(fs, "10", "V3.liquid", colin)
        fs["designSpecs"] = [{"id": "STAB", "vary": {"block": "HTR18", "key": "T_K", "min": 38.0 + C, "max": st_max_C + C, "guess": st_guess_C + C},
                              "target": {"stream": "10", "quantity": "component_flow_kmol_h", "component": "methane", "value": 0.01}}]
        if st_fixed_C is not None:   # a forward solve at a fixed vessel temperature (to map the design spec's target)
            del fs["designSpecs"]
            next(b for b in fs["blocks"] if b["id"] == "HTR18")["spec"]["T_K"] = st_fixed_C + C
    elif stabiliser in ("B", "B2"):
        B(fs, "HTR18", "heater", {"T_K": 80.0 + C, "P_kPa": 280.0})   # the 18-heater kept; outlet T is Lab's (paper: not given)
        S(fs, "18", "V2.liquid", "HTR18.in"); S(fs, "10", "HTR18.out", colin)
    elif stabiliser == "SEP":
        B(fs, "HTR18", "heater", {"T_K": 80.0 + C, "P_kPa": 280.0})
        B(fs, "STSEP", "separator", {"fractions": {"hydrogen": [1, "rest"], "methane": [1, "rest"], "benzene": [0, "rest"], "toluene": [0, "rest"]}})
        B(fs, "VST", "valve", {"P_kPa": 250.0})
        S(fs, "18", "V2.liquid", "HTR18.in"); S(fs, "18h", "HTR18.out", "STSEP.in")
        S(fs, "stv", "STSEP.out", "VST.in"); S(fs, "stvv", "VST.out", "MIXF.in"); S(fs, "10", "STSEP.out", colin)
    if stabiliser == "B2":
        B(fs, "V4", "flash", {"T_K": 38.0 + C, "P_kPa": 230.0})
        B(fs, "VD", "valve", {"P_kPa": 250.0})  # placeholder, replaced below
        fs["blocks"] = [b for b in fs["blocks"] if b["id"] != "VD"]
        S(fs, "dist", "COL.distillate", "PCOOL.in"); S(fs, "dc", "PCOOL.out", "V4.in")
        S(fs, "15", "V4.liquid", "BENZ.in"); S(fs, "dgas", "V4.vapour", "MIXF.in")
    else:
        S(fs, "dist", "COL.distillate", "PCOOL.in"); S(fs, "15", "PCOOL.out", "BENZ.in")
    kw11 = {"tear": True, "guess": guess([0, 0, 1.1, 34.5], 149.3, 2.8)} if tear_guess else {}
    S(fs, "11", "COL.bottoms", "MIX1.in", **kw11)
    S(fs, "16", "MIXF.out", "FUEL.in")

    if membrane is not None:
        # item 8: fresh gas by a design spec holding the reactor-inlet H2/toluene ratio at the conventional run's
        ds = {"id": "H2RATIO", "vary": {"block": "F3", "key": "flow_kmol_h", "min": f3_min, "max": 400.0, "guess": f3_guess},
              "target": {"stream": "rin", "quantity": "component_flow_kmol_h", "component": "hydrogen", "value": ratio,
                         "ratio_of": {"stream": "rin", "quantity": "component_flow_kmol_h", "component": "toluene"}}}
        F3 = next(b for b in fs["blocks"] if b["id"] == "F3")
        if fresh_ch4 is not None:   # post-hoc: fresh CH4 held, only H2 varied
            F3["spec"]["flow_kmol_h"] = {"hydrogen": 110.0, "methane": fresh_ch4}
            ds["vary"].update({"component": "hydrogen", "guess": 110.0})
        else:
            F3["spec"]["flow_kmol_h"] = {"hydrogen": f3_guess * 286 / 301, "methane": f3_guess * 15 / 301}
        fs.setdefault("designSpecs", []).append(ds)
    return fs


def request(fs):
    return {"capability": "solve_flowsheet", "input": {"flowsheet": copy.deepcopy(fs)}}
