"""Step U (Turn 3, abe544f): the units the paper runs at 199-203 C, now at the paper's temperatures (the 195 C cap is
lifted by proposal 0033, accepted 2026-12-09). Only the units the cap changed are rebuilt: E-100 (run a03 in steps_a),
the reactor, EVA_1 and so the evaporator section from stream 4. The dehydration tower and the MEG column were run on
Table 3's own inlets (streams 1 and MEG Column FEED), which the cap did not touch: their 0.6.4 requests are replayed
unchanged (v01, v02) to show the engine change does not move them.
Paper settings: Fig. 5 (p.10) stream 3 200 C, reactor 199 C, 3480 kPa; EVA_1 1600 kPa, 202.8 C (../streams.json,
../equipment.json)."""
import json
from pathlib import Path
from model import *
from steps_a import S3, EO_IN
from steps_e import section

OLD = Path(__file__).resolve().parent.parent / "chepta-0.6.4" / "results"
T_RX_IN = K(200.0)   # stream 3, Fig. 5
T_RX = K(199.0)      # reactor, p.8 / Fig. 5
T_EVA1 = K(202.8)    # stream 5 / EVA_1, Fig. 5
VAP1 = 810.0         # by difference, ../STREAM_AUDIT.md


def reactor_paper():
    return chain([(feed("F3", S3, T_K=T_RX_IN, P_kPa=3480.0), "RX.in")], [reactor_block(EO_IN, T_K=T_RX, P_kPa=3480.0)],
                 [("RX.out", "4")])


def eva1(spec):
    return chain([(feed("F", flows("4"), T_K=T_RX, P_kPa=3480.0), "VLV.in")],
                 [{"id": "VLV", "type": "valve", "spec": {"P_kPa": 1600.0}}, {"id": "EVA1", "type": "flash", "spec": spec},
                  {"links": [("v", "VLV.out", "EVA1.in")]}],
                 [("EVA1.vapour", "V"), ("EVA1.liquid", "L")])


def section_paper():
    """The three effects from stream 4 at 199 C, each by its paper pressure and a design spec on its vapour flow
    varying its temperature (EVA_1 too, now that its paper temperature is allowed)."""
    r = section(eva3_T_K=K(148.71))
    d = r["input"]["flowsheet"]
    for b in d["blocks"]:
        if b["id"] == "F4":
            b["spec"]["T_K"] = T_RX
        if b["id"] in ("VLV100",):
            b["spec"]["P_kPa"] = 1600.0
        if b["id"] == "EVA1":
            b["spec"] = {"P_kPa": 1600.0, "T_K": T_EVA1}
        if b["id"] == "E102":
            b["spec"]["P_kPa"] = 1600.0 - 105.0
        if b["id"] == "EVA2":
            b["spec"]["T_K"] = K(174.43)
    d["designSpecs"] = [
        {"id": "DS-EVA1", "vary": {"block": "EVA1", "key": "T_K", "min": K(195.0), "max": K(210.0), "guess": T_EVA1},
         "target": {"stream": "7", "quantity": "flow_kmol_h", "value": VAP1}},
        {"id": "DS-EVA2", "vary": {"block": "EVA2", "key": "T_K", "min": K(165.0), "max": K(180.0), "guess": K(174.43)},
         "target": {"stream": "16", "quantity": "flow_kmol_h", "value": 1203.0}},
        {"id": "DS-EVA3", "vary": {"block": "EVA3", "key": "T_K", "min": K(140.0), "max": K(155.0), "guess": K(148.71)},
         "target": {"stream": "18", "quantity": "flow_kmol_h", "value": 1052.0}}]
    return r


def replay(name):
    return lambda: json.loads((OLD / f"{name}.request.json").read_text())


RUNS = [
    ("u01-reactor-200to199C", reactor_paper, "reactor at the paper's settings: stream 3 at 200 C, outlet 199 C, 3480 kPa, Table 3 extents imposed"),
    ("u02-eva1-T202.8C-P1600", lambda: eva1({"P_kPa": 1600.0, "T_K": T_EVA1}), "EVA_1 at the paper's 202.8 C and 1600 kPa on stream 4 at 199 C"),
    ("u03-eva1-VF-P1600", lambda: eva1({"P_kPa": 1600.0, "VF": round(VAP1 / STREAMS["4"]["molar_kmol_h"], 6)}),
     "EVA_1 at 1600 kPa, VF = 810/11000 (paper's vapour): outlet T found (b02 was refused on 0.6.4, R1)"),
    ("u04-evap-section-ds-paper-P", section_paper,
     "three effects from stream 4 at 199 C at the paper's pressures (1600, 804.5, 400 kPa), each T by a design spec on its vapour (810, 1203, 1052)"),
    ("v01-replay-g02-deh", replay("g02-deh-P20-fs5-sat-feed-Qc-paper"), "replay of 0.6.4 run g02 (dehydration tower, paper's condenser duty), unchanged request"),
    ("v02-replay-h07-megcol", replay("h07-meg-side4-D5-Qc-fs14"), "replay of 0.6.4 run h07 (MEG column, side draw free), unchanged request"),
]

# Diagnosis of the E-100 and reactor duties (not paper settings): is the gap the EO-rich vapour CHEPTA forms in stream
# 3 at 200 C (VF 0.12 in a03/u01), which the paper's liquid stream 3 does not have? A liquid stream 3 at 200 C holds
# x_EO 0.109, above proposal 0033's 0.05 bound, so this is expected to be refused; the 195 C liquid limit is u06.
from steps_a import heater
RUNS += [
    ("u05-e100-200C-8000kPa-liquid-test", lambda: heater(S3, K(41.12), 8000.0, K(200.0), 8000.0),
     "diagnosis: E-100 to 200 C at 8000 kPa (stream 3 all liquid?), outside 0033's bound expected"),
    ("u06-e100-190C-3450", lambda: heater(S3, K(41.12), 3450.0, K(190.0), 3450.0),
     "diagnosis: E-100 to 190 C at 3450 kPa (vapour fraction and duty slope below the cap)"),
]
