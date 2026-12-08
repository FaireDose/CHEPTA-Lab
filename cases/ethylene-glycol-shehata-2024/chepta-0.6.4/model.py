"""Requests for chepta 0.6.4 (branch-pinned, stacked on PR #43) built from the transcriptions of Shehata, Nady, Gad et
al. 2024 (../streams.json: Table 3 and Fig. 5, p.10; ../equipment.json: Table 1, Fig. 5, pp.6-8).
Units of the requests: K, kPa, kmol/h, kW.

Method (rule E; the maintainer, 2026-12-01): Wilson for the whole plant, ideal-gas vapour, CHEPTA's own pairs only.
Triethylene glycol is CHEPTA's released component `triethylene-glycol` (0.6.4); no user data (RULE_A.md).
Written fresh for this task; the quarantined scripts in ../before-rule-a-stop/ were only read for their layout.
"""
import copy
import json
from pathlib import Path

H = Path(__file__).resolve().parent
CASE = H.parent
STREAMS = {s["stream"]: s for s in json.loads((CASE / "streams.json").read_text())["streams"]}

COMP = {"water": "water", "ethylene_oxide": "ethylene-oxide", "MEG": "ethylene-glycol", "DEG": "diethylene-glycol",
        "TEG": "triethylene-glycol"}
COMPONENTS = list(COMP.values())
THERMO = {"model": "WILSON"}
T_EO_CRIT_K = 468.92      # chepta 0.6.4 components.json, ethylene-oxide Tc_K (CoolProp 8.0.0, Thol et al. 2015)
T_CAP_K = 468.15          # 195 C: the maintainer's cap (2026-12-01) for units the paper runs at 199-203 C


def K(c):
    return round(c + 273.15, 4)


def flows(sid, scale=1.0, override=None):
    """Component flows of a Table 3 stream (kmol/h x mole fraction, derived). override: {paper component: fraction}."""
    s = STREAMS[sid]
    x = dict(s["mole_fraction"])
    if override:
        x.update(override)
    return {COMP[k]: round(s["molar_kmol_h"] * v * scale, 6) for k, v in x.items() if k in COMP and v > 0}


def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = round(out.get(k, 0) + v, 6)
    return out


def feed(bid, fl, **spec):
    s = {"flow_kmol_h": fl}
    s.update(spec)
    return {"id": bid, "type": "feed", "spec": s}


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
    return {"capability": "solve_flowsheet", "input": {"flowsheet": d}}


def chain(feeds, units, products):
    """feeds: [(feed block, 'UNIT.port')]; units: [block]; products: [('UNIT.port', stream id)]. Internal streams are
    given by the caller through units' 'links': list of (stream id, from, to)."""
    blocks = [f for f, _ in feeds] + [u for u in units if "links" not in u] + [prod(f"P-{sid}") for _, sid in products]
    links = [u for u in units if "links" in u]
    streams = [st(f"in-{f['id']}", f"{f['id']}.out", to) for f, to in feeds]
    for l in links:
        streams += [st(*x) for x in l["links"]]
    streams += [st(sid, frm, f"P-{sid}.in") for frm, sid in products]
    return req(doc(blocks, streams, reactions=reactions()))


# ---------------------------------------------------------------------------------------------------------------
# Reactions (Eqs. 5-7, p.6; Eq. 7 balanced by Lab as DEG + EO -> TEG, C6H14O4). Extents from Table 3
# (../STREAM_AUDIT.md, ../balance-results.json "extents_kmol_h": 1131.39, 19.8, 8.8 kmol/h), imposed as conversions
# of EO in series (R2 needs the MEG R1 makes). Heats of reaction: CHEPTA's own, from the components' heats of
# formation (ChemSep v8.3 records in chepta 0.6.4).
EXT = (1131.39, 19.8, 8.8)


def reactions():
    return [
        {"id": "R1", "name": "EO hydration to MEG (Eq. 5)", "stoichiometry": {"ethylene-oxide": -1, "water": -1, "ethylene-glycol": 1}, "phase": "liquid"},
        {"id": "R2", "name": "MEG + EO to DEG (Eq. 6)", "stoichiometry": {"ethylene-oxide": -1, "ethylene-glycol": -1, "diethylene-glycol": 1}, "phase": "liquid"},
        {"id": "R3", "name": "DEG + EO to TEG (Eq. 7)", "stoichiometry": {"ethylene-oxide": -1, "diethylene-glycol": -1, "triethylene-glycol": 1}, "phase": "liquid"},
    ]


def conversions(eo_in):
    x1 = EXT[0] / eo_in
    x2 = EXT[1] / (eo_in - EXT[0])
    x3 = EXT[2] / (eo_in - EXT[0] - EXT[1])
    return round(x1, 8), round(x2, 8), round(x3, 8)


def reactor_block(eo_in, T_K=T_CAP_K, P_kPa=3480.0, bid="RX"):
    x1, x2, x3 = conversions(eo_in)
    return {"id": bid, "type": "conversion-reactor",
            "spec": {"reactions": [{"reaction": "R1", "key": "ethylene-oxide", "conversion": x1},
                                   {"reaction": "R2", "key": "ethylene-oxide", "conversion": x2},
                                   {"reaction": "R3", "key": "ethylene-oxide", "conversion": x3}],
                     "order": "series", "T_K": T_K, "P_kPa": P_kPa}}


def stream3():
    """Stream 3 (not in Table 3): Ethylene Oxid + WATER MKUP + 11 (derived; mixers and exchangers change no flow)."""
    return add(flows("Ethylene Oxid"), flows("WATER MKUP"), flows("11"))


def meg_column_feed_flows():
    """MEG Column FEED with the maintainer's reading (2026-11-27): Table 3's 0.0023 water belongs to this feed
    (printed 0.0; its fractions then sum to about 1). Water 0.0023 x 1133 = 2.606 kmol/h (derived)."""
    return flows("MEG Column FEED", override={"water": 0.0023})
