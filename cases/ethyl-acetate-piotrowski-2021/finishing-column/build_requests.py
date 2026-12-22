#!/usr/bin/env python3
"""Write the request files of Lab's finishing column (PREDECLARED.md). Usage: build_requests.py alone|closed|stages ... (see main)."""
import copy, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "results-chepta-73ed65a"
OUT = HERE / "results-chepta-73ed65a"
BASE_REQ = json.loads((BASE / "new-plant-dsinit-dist260.request.json").read_text())
SCAN = [0.2, 0.3, 0.4, 0.5, 0.7, 1.0]


def base_out():
    return json.loads((BASE / "new-plant-dsinit-dist260.output.json").read_text())


def column(boilup, stages=10):
    return {"mode": "rigorous", "stages": stages, "feed_stage": 2, "condenser": "decanter", "reflux_liquid": "light",
            "P_kPa": 100.0, "phases": "VLL", "boilup_ratio": boilup}


def alone(boilup, stages=10):
    """The column on stream 16 of the base run: its component flows, liquid at its bubble point at 100 kPa."""
    s = base_out()["value"]["streams"]["S16"]
    fs = {"components": BASE_REQ["input"]["flowsheet"]["components"], "thermo": BASE_REQ["input"]["flowsheet"]["thermo"],
          "blocks": [{"id": "F16", "type": "feed", "spec": {"flow_kmol_h": s["flow_kmol_h"], "P_kPa": 100.0, "VF": 0}},
                     {"id": "FIN", "type": "column", "spec": column(boilup, stages)},
                     {"id": "PROD", "type": "product"}, {"id": "WLAYER", "type": "product"}],
          "streams": [{"id": "S16", "from": "F16.out", "to": "FIN.in"},
                      {"id": "SPROD", "from": "FIN.bottoms", "to": "PROD.in"},
                      {"id": "SWL", "from": "FIN.distillate", "to": "WLAYER.in"}]}
    return {"capability": "solve_flowsheet", "input": {"flowsheet": fs}}

SCAN2 = [0.5, 0.7, 1.0, 1.3, 1.6]  # AMENDMENT_1.md


def cooled(boilup, stages=10, T_dec=313.15, dec_sets=None):
    """AMENDMENT_1's design as blocks and streams from S16 to the product SPROD and the water layer SWL.
    FIN: a reboiled stripper; COND: a total condenser (bubble point); COOL: the cooler; HALF + DEC: the decanter. A flash block
    takes no property sets of its own, so DEC is a ONE-stage extraction block fed with the condensate in two equal halves:
    one liquid-liquid equilibrium stage at T_dec, which by default uses the extractor's sets (fitted-lle-roque2018).
    dec_sets gives other sets. The raffinate/extract labels are checked against the density/composition in collect2.py."""
    dec = {"stages": 1, "T_K": T_dec, "P_kPa": 100.0}
    if dec_sets:
        dec["method"] = {"model": "UNIQUAC", "sets": dec_sets}
    blocks = [{"id": "FIN", "type": "column", "spec": {"mode": "rigorous", "configuration": "stripper", "reboiler": "partial",
                 "stages": stages, "feed_stage": [1, 1], "P_kPa": 100.0, "phases": "VLL", "boilup_ratio": boilup}},
              {"id": "COND", "type": "heater", "spec": {"VF": 0, "P_kPa": 100.0}},
              {"id": "COOL", "type": "heater", "spec": {"T_K": T_dec, "P_kPa": 100.0}},
              {"id": "HALF", "type": "splitter", "spec": {"fractions": [0.5, 0.5]}},
              {"id": "DEC", "type": "extraction", "spec": dec}]
    B = 141.2
    V = boilup * B
    guess = {"flow_kmol_h": {"ethanol": 0.003 * V, "water": 0.19 * V, "ethyl-acetate": 0.807 * V, "acetic-acid": 0}, "T_K": T_dec, "P_kPa": 100}
    streams = [{"id": "SV", "from": "FIN.distillate", "to": "COND.in"}, {"id": "SC", "from": "COND.out", "to": "COOL.in"},
               {"id": "SCC", "from": "COOL.out", "to": "HALF.in"},
               {"id": "SH1", "from": "HALF.out", "to": "DEC.feed"}, {"id": "SH2", "from": "HALF.out", "to": "DEC.solvent"},
               {"id": "SEL", "from": "DEC." + ESTER_PORT, "to": "FIN.in", "tear": True, "guess": guess},
               {"id": "SWL", "from": "DEC." + WATER_PORT, "to": None}, {"id": "SPROD", "from": "FIN.bottoms", "to": None}]
    return blocks, streams


ESTER_PORT, WATER_PORT = "raffinate", "extract"


def cooled_alone(boilup, **kw):
    r = alone(boilup)
    fs = r["input"]["flowsheet"]
    b, s = cooled(boilup, **kw)
    s[-2]["to"], s[-1]["to"] = "WLAYER.in", "PROD.in"
    fs["blocks"] = [x for x in fs["blocks"] if x["id"] != "FIN"] + b
    fs["streams"] = [x for x in fs["streams"] if x["id"] == "S16"] + s
    return r



def closed(boilup, integrated=True):
    """The base plant, every setting unchanged, plus FIN on stream 16 (and the mixer MIXWL before HTXR19).
    Starts: the base run's converged tear streams and column profiles (starts only)."""
    out = base_out()
    req = copy.deepcopy(BASE_REQ)
    fs = req["input"]["flowsheet"]
    for s in fs["streams"]:
        if s.get("tear"):
            b = out["value"]["streams"][s["id"]]
            s["guess"] = {"flow_kmol_h": b["flow_kmol_h"], "T_K": b["T_K"], "P_kPa": b["P_kPa"]}
    by = {s["id"]: s for s in fs["streams"]}
    fs["blocks"].append({"id": "FIN", "type": "column", "spec": column(boilup)})
    by["S16"]["to"] = "FIN.in"
    fs["streams"].append({"id": "SPROD", "from": "FIN.bottoms", "to": "P16.in"})
    if integrated:
        fs["blocks"].append({"id": "MIXWL", "type": "mixer"})
        by["S20"]["to"] = "MIXWL.in"
        fs["streams"] += [{"id": "SWL", "from": "FIN.distillate", "to": "MIXWL.in"},
                          {"id": "S20M", "from": "MIXWL.out", "to": "HTXR19.in"}]
    else:
        fs["blocks"].append({"id": "WLAYER", "type": "product"})
        fs["streams"].append({"id": "SWL", "from": "FIN.distillate", "to": "WLAYER.in"})
    req["input"]["column_starts"] = out["run"]["column_starts"]
    return req

LLE = {k: "fitted-lle-roque2018" for k in ("water+ethyl-acetate", "water+acetic-acid", "ethyl-acetate+acetic-acid")}


def output(name):
    return json.loads((OUT / f"{name}.output.json").read_text())


def cooled_closed(boilup, integrated=True, method=None):
    """The base plant, every setting unchanged, with AMENDMENT_1's column on stream 16. Starts only: the base run's
    converged tears and column profiles; the reflux SEL and FIN's profile from the column-alone run."""
    req = closed(boilup, integrated)
    fs = req["input"]["flowsheet"]
    a = output(f"cooled40-n10-bu{boilup}")
    b, s = cooled(boilup)
    s[-2]["to"], s[-1]["to"] = ("MIXWL.in" if integrated else "WLAYER.in"), "P16.in"
    x = a["value"]["streams"]["SEL"]
    next(k for k in s if k["id"] == "SEL")["guess"] = {"flow_kmol_h": x["flow_kmol_h"], "T_K": x["T_K"], "P_kPa": x["P_kPa"]}
    fs["blocks"] = [k for k in fs["blocks"] if k["id"] != "FIN"] + b
    fs["streams"] = [k for k in fs["streams"] if k["id"] not in ("SWL", "SPROD")] + s
    if method:
        fs["solver"]["method"] = method
    req["input"]["column_starts"]["FIN"] = a["run"]["column_starts"]["FIN"]
    return req


def size_cooled(run, T, sets=LLE, orientation="horizontal"):
    """The cooled decanter of a finished run as a flash block for size_drum, with the decanter's own property sets."""
    n = output(run)["value"]["streams"]["SCC"]["flow_kmol_h"]
    th = dict(BASE_REQ["input"]["flowsheet"]["thermo"], sets=sets)
    fs = {"components": BASE_REQ["input"]["flowsheet"]["components"], "thermo": th,
          "blocks": [{"id": "F", "type": "feed", "spec": {"flow_kmol_h": n, "P_kPa": 100.0, "T_K": T}},
                     {"id": "DEC", "type": "flash", "spec": {"T_K": T, "P_kPa": 100.0}},
                     {"id": "PV", "type": "product"}, {"id": "PL", "type": "product"}, {"id": "PH", "type": "product"}],
          "streams": [{"id": "SC", "from": "F.out", "to": "DEC.in"}, {"id": "SV", "from": "DEC.vapour", "to": "PV.in"},
                      {"id": "SL", "from": "DEC.liquid", "to": "PL.in"}, {"id": "SH", "from": "DEC.liquid2", "to": "PH.in"}]}
    return {"capability": "size_drum", "input": {"flowsheet": fs, "block": "DEC", "decanter": {"orientation": orientation}}}



def write(name, req):
    p = OUT / f"{name}.request.json"
    if p.exists():
        raise SystemExit(f"{p.name} exists: requests are never overwritten")
    p.write_text(json.dumps(req, indent=2) + "\n")
    print(p.name)


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "alone":
        for b in SCAN:
            write(f"alone-n10-bu{b}", alone(b))
    elif what == "stages":
        for n in (6, 15, 20):
            write(f"alone-n{n}-bu{sys.argv[2]}", alone(float(sys.argv[2]), n))
    elif what == "closed":
        write(f"closed-bu{sys.argv[2]}", closed(float(sys.argv[2])))
    elif what == "restart":
        # The non-converged scan points again, started from the converged 0.7 column's profile (a start only).
        st = json.loads((OUT / "alone-n10-bu0.7.output.json").read_text())["run"]["column_starts"]
        for b in (0.2, 0.3, 0.4, 0.5):
            r = alone(b); r["input"]["column_starts"] = st
            write(f"alone-n10-bu{b}-r2", r)
    elif what == "diag":
        # Diagnosis, not a design: the same column with a total condenser and almost no distillate (total reflux at the
        # top). Does its condensate hold two liquids? If not, a decanter has nothing to separate at this boil-up.
        for b in SCAN:
            r = alone(b); fs = r["input"]["flowsheet"]
            c = next(x for x in fs["blocks"] if x["id"] == "FIN")["spec"]
            c.pop("reflux_liquid"); c["condenser"] = "total"; c["distillate_kmol_h"] = 0.001
            write(f"diag-total-reflux-bu{b}", r)
    elif what == "size":
        # The decanter of a converged scan point as a flash block, for CHEPTA's size_drum (sizeDecanter): the column's whole
        # condensate (reflux + water layer), 0.01 K below the decanter's temperature so that no vapour is left.
        for b in (0.7, 1.0):
            c = json.loads((OUT / f"alone-n10-bu{b}.output.json").read_text())["value"]["blocks"]["FIN"]["profile"][0]
            n = {k: sum(c["liquids"][l]["L_kmol_h"] * c["liquids"][l]["x"][k] for l in ("light", "heavy")) for k in c["x"]}
            T = c["T_K"] - 0.01
            fs = {"components": BASE_REQ["input"]["flowsheet"]["components"], "thermo": BASE_REQ["input"]["flowsheet"]["thermo"],
                  "blocks": [{"id": "COND", "type": "feed", "spec": {"flow_kmol_h": n, "P_kPa": 100.0, "T_K": T}},
                             {"id": "DEC", "type": "flash", "spec": {"T_K": T, "P_kPa": 100.0}},
                             {"id": "PV", "type": "product"}, {"id": "PL", "type": "product"}, {"id": "PH", "type": "product"}],
                  "streams": [{"id": "SC", "from": "COND.out", "to": "DEC.in"}, {"id": "SV", "from": "DEC.vapour", "to": "PV.in"},
                              {"id": "SL", "from": "DEC.liquid", "to": "PL.in"}, {"id": "SH", "from": "DEC.liquid2", "to": "PH.in"}]}
            for o in ("horizontal", "vertical"):
                write(f"size-decanter-bu{b}-{o}", {"capability": "size_drum", "input": {"flowsheet": fs, "block": "DEC",
                      "decanter": {"orientation": o}}})
    elif what == "solubility":
        # Water + ethyl acetate alone (1:1 mol), split at measured temperatures and at the decanter's, by both property sets.
        sets = {"default": None, "roque2018": {"water+ethyl-acetate": "fitted-lle-roque2018"}}
        for name, st in sets.items():
            for t in (298.15, 313.15, 333.15, 343.0):
                th = dict(BASE_REQ["input"]["flowsheet"]["thermo"])
                if st:
                    th["sets"] = st
                fs = {"components": ["water", "ethyl acetate"], "thermo": th,
                      "blocks": [{"id": "MIXED", "type": "feed", "spec": {"flow_kmol_h": {"water": 50, "ethyl acetate": 50}, "P_kPa": 101.3, "T_K": t}},
                                 {"id": "DEC", "type": "flash", "spec": {"T_K": t, "P_kPa": 101.3}},
                                 {"id": "PV", "type": "product"}, {"id": "PL", "type": "product"}, {"id": "PH", "type": "product"}],
                      "streams": [{"id": "SC", "from": "MIXED.out", "to": "DEC.in"}, {"id": "SV", "from": "DEC.vapour", "to": "PV.in"},
                                  {"id": "SL", "from": "DEC.liquid", "to": "PL.in"}, {"id": "SH", "from": "DEC.liquid2", "to": "PH.in"}]}
                write(f"solubility-{name}-{t}K", {"capability": "solve_flowsheet", "input": {"flowsheet": fs}})
    elif what == "reduced":
        # The engine finding on a two-component feed with round numbers; and the same column with a total condenser.
        for kind in ("decanter", "total"):
            r = alone(0.5); fs = r["input"]["flowsheet"]; fs["components"] = ["water", "ethyl acetate"]
            fs["blocks"][0]["spec"]["flow_kmol_h"] = {"water": 2, "ethyl acetate": 98}
            if kind == "total":
                c = fs["blocks"][1]["spec"]; c.pop("reflux_liquid"); c["condenser"] = "total"; c["distillate_kmol_h"] = 0.001
            write(f"reduced-{kind}-bu0.5", r)
    elif what == "cooled":
        for b in SCAN2:
            write(f"cooled40-n10-bu{b}", cooled_alone(b))
    elif what == "builtin2":
        for b in (1.3, 1.6):
            write(f"alone-n10-bu{b}", alone(b))
    elif what == "cooled-restart":
        # 0.5 again, from the converged 0.7 reflux and column profile (a start only)
        a = output("cooled40-n10-bu0.7"); r = cooled_alone(0.5); x = a["value"]["streams"]["SEL"]
        next(k for k in r["input"]["flowsheet"]["streams"] if k["id"] == "SEL")["guess"] = {"flow_kmol_h": x["flow_kmol_h"], "T_K": x["T_K"], "P_kPa": x["P_kPa"]}
        r["input"]["column_starts"] = a["run"]["column_starts"]
        write("cooled40-n10-bu0.5-r2", r)
    elif what == "sens":
        b = 1.3
        write(f"cooled25-n10-bu{b}", cooled_alone(b, T_dec=298.15))
        write(f"cooled60-n10-bu{b}", cooled_alone(b, T_dec=333.15))
        write(f"cooled40-defaultset-n10-bu{b}", cooled_alone(b, dec_sets={"water+ethyl-acetate": "fitted-grande2005-etal"}))
        for n in (6, 15, 20):
            write(f"cooled40-n{n}-bu{b}", cooled_alone(b, stages=n))
    elif what == "cooled-closed":
        write("closed-cooled40-n10-bu1.3", cooled_closed(1.3))
    elif what == "size-cooled":
        for o in ("horizontal", "vertical"):
            write(f"size-{sys.argv[2]}-{o}", size_cooled(sys.argv[2], 313.15, orientation=o))
    elif what == "cooled60-restart":
        # 60 C again: column profile of the 40 C answer and a wetter reflux guess (starts only)
        a = output("cooled40-n10-bu1.3"); r = cooled_alone(1.3, T_dec=333.15); n = dict(a["value"]["streams"]["SEL"]["flow_kmol_h"])
        n["water"] *= 1.25
        next(k for k in r["input"]["flowsheet"]["streams"] if k["id"] == "SEL")["guess"] = {"flow_kmol_h": n, "T_K": 333.15, "P_kPa": 100}
        r["input"]["column_starts"] = a["run"]["column_starts"]
        write("cooled60-n10-bu1.3-r2", r)
    elif what == "settle":
        # The closed plant again from its own answer, recycle tolerance 1e-6 instead of the base run's 1e-5: has it settled?
        a = output("closed-cooled40-n10-bu1.3"); r = cooled_closed(1.3); fs = r["input"]["flowsheet"]
        for k in fs["streams"]:
            if k.get("tear"):
                x = a["value"]["streams"][k["id"]]; k["guess"] = {"flow_kmol_h": x["flow_kmol_h"], "T_K": x["T_K"], "P_kPa": x["P_kPa"]}
        fs["solver"]["tolerance"] = 1e-6
        r["input"]["column_starts"] = a["run"]["column_starts"]
        write("closed-cooled40-n10-bu1.3-tol1e-6", r)
    elif what == "flash-method":
        r = json.loads((OUT / "solubility-default-313.15K.request.json").read_text())
        next(b for b in r["input"]["flowsheet"]["blocks"] if b["id"] == "DEC")["spec"]["method"] = {"model": "UNIQUAC", "sets": {"water+ethyl-acetate": "fitted-lle-roque2018"}}
        write("reduced-flash-own-method", r)
