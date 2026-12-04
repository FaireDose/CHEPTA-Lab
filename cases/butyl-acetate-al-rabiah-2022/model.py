"""Requests for chepta 0.6.4 built from the transcription of Al-Rabiah et al. 2022 (streams.json: Table 7, p.14;
equipment.json: Figure 11, Table 6, pp.11-12). Units of the requests: K, kPa, kmol/h, kW.

Method (rule E, one method for the whole plant): NRTL, ideal-gas vapour with CHEPTA's acetic acid dimerization (the
default `association: true`); 1-butanol + water from the set `fitted-lladosa2008` (fitted to the measured two-liquid
point and the azeotrope; CHEPTA's quality warning AAD 1.64 K); every other pair CHEPTA's default set; the three pairs
with no stored set (acetic acid + 1-butanol, acetic acid + bdo, n-butyl acetate + bdo) estimated by CHEPTA from
Modified UNIFAC 2.0 (decision c of the maintainer, 2026-12-01). The reasons are in results-chepta-0.6.4/RULE_A_E.md.
"""
import copy
import json
from pathlib import Path

H = Path(__file__).resolve().parent
STREAMS = {s["id"]: s for s in json.loads((H / "streams.json").read_text())["streams"]}
COMPONENTS = ["1-butanol", "acetic-acid", "n-butyl-acetate", "water", "bdo"]
THERMO = {"model": "NRTL", "sets": {"1-butanol+water": "fitted-lladosa2008"}}
THERMO_UNIQUAC = {"model": "UNIQUAC"}

# R-101: imposed conversion of n-butanol (decision d): Table 7, (143.1 - 43.2) / 143.1 = 0.698113 (p.11: 69.8 %)
X_BUOH = round((143.1 - 43.2) / 143.1, 6)


def flows(sid, scale=1.0):
    return {k: round(v * scale, 6) for k, v in STREAMS[sid]["kmol_h"].items() if v > 0}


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
    kw = {"T_K": s["T_K"], "P_kPa": s["P_kPa"]}
    kw.update(over)
    return feed(bid, flows(sid), **kw)


def prod(bid):
    return {"id": bid, "type": "product"}


def st(sid, a, b, **kw):
    s = {"id": sid, "from": a, "to": b}
    s.update(kw)
    return s


def doc(blocks, streams, reactions=None, solver=None, design_specs=None, thermo=None):
    d = {"components": COMPONENTS, "thermo": copy.deepcopy(thermo or THERMO), "blocks": blocks, "streams": streams}
    if reactions:
        d["reactions"] = reactions
    if solver:
        d["solver"] = solver
    if design_specs:
        d["designSpecs"] = design_specs
    return d


def req(d):
    return {"capability": "solve_flowsheet", "input": {"flowsheet": d}}


def single(block, inlets, outports, reactions=None, thermo=None):
    """block: dict; inlets: [(feed block dict, port)]; outports: [port]."""
    blocks = [f for f, _ in inlets] + [block] + [prod(f"P{i}") for i in range(len(outports))]
    streams = [st(f"in{i}", f"{f['id']}.out", f"{block['id']}.{port}") for i, (f, port) in enumerate(inlets)]
    streams += [st(f"out-{port}", f"{block['id']}.{port}", f"P{i}.in") for i, port in enumerate(outports)]
    return req(doc(blocks, streams, reactions=reactions, thermo=thermo))


def reactions():
    # Eq. 1, p.2: CH3COOH + C4H9OH <-> CH3COOC4H9 + H2O; heat of reaction from CHEPTA's formation data (the paper's
    # -29.312 kJ/mol, Eq. 1, is not imposed)
    return [{"id": "est", "name": "esterification of 1-butanol (Eq. 1)",
             "stoichiometry": {"acetic-acid": -1, "1-butanol": -1, "n-butyl-acetate": 1, "water": 1}, "phase": "liquid"}]


def reactor(T_K=363.0, P_kPa=284.0, X=X_BUOH):
    return {"id": "R101", "type": "conversion-reactor",
            "spec": {"reactions": [{"reaction": "est", "key": "1-butanol", "conversion": X}], "T_K": T_K, "P_kPa": P_kPa}}


def outlet_feed(out_json, sid, bid="IN", **over):
    s = out_json["value"]["streams"][sid]
    kw = {"T_K": s["T_K"], "P_kPa": s["P_kPa"]}
    kw.update(over)
    return feed(bid, {k: v for k, v in s["flow_kmol_h"].items() if v > 1e-12}, **kw)


# Diagnostic only (never the base case; decision c runs the estimate): the acetic acid + 1-butanol pair taken as ideal
# (NRTL b = 0) through CHEPTA's user data, to see whether the Modified UNIFAC 2.0 estimate alone makes T-101 pinch.
UD_AA_BUOH_IDEAL = {"pairs": {"acetic-acid+1-butanol": {"NRTL": {"b_ij": 0.0, "b_ji": 0.0, "alpha": 0.3},
                    "source": {"name": "CHEPTA-Lab diagnostic: the pair taken as ideal (no data); not a property claim"}}}}


def with_user_data(r, ud):
    r = copy.deepcopy(r)
    r["input"]["user_data"] = ud
    return r
