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
