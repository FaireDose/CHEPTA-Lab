"""Step E: confirm the matched settings on the paper's inlets, then the evaporator section (EVA_1 -> EVA_2 -> EVA_3,
with the vapour coolers E-102, E-104, E-103 at Fig. 5's outlet temperatures) from stream 4."""
from model import *
from steps_b import effect

SET = {"P_eva1": 1453.0, "T_eva1_K": T_CAP_K, "T_eva2_K": K(173.35), "P_eva2": 804.5, "P_eva3": 400.0,
       "VF_eva3": round(1052.0 / 8987.0, 6)}


def section(eva3_T_K=None):
    s = SET
    e3 = {"P_kPa": s["P_eva3"]}
    if eva3_T_K:
        e3["T_K"] = eva3_T_K
    else:
        e3["VF"] = s["VF_eva3"]
    units = [
        {"id": "VLV100", "type": "valve", "spec": {"P_kPa": s["P_eva1"]}},
        {"id": "EVA1", "type": "flash", "spec": {"P_kPa": s["P_eva1"], "T_K": s["T_eva1_K"]}},
        {"id": "E102", "type": "heater", "spec": {"T_K": K(156.5), "P_kPa": s["P_eva1"] - 105.0}},
        {"id": "VLV101", "type": "valve", "spec": {"P_kPa": s["P_eva2"]}},
        {"id": "EVA2", "type": "flash", "spec": {"P_kPa": s["P_eva2"], "T_K": s["T_eva2_K"]}},
        {"id": "E104", "type": "heater", "spec": {"T_K": K(143.5), "P_kPa": s["P_eva2"]}},
        {"id": "VLV102", "type": "valve", "spec": {"P_kPa": s["P_eva3"]}},
        {"id": "EVA3", "type": "flash", "spec": e3},
        {"id": "E103", "type": "heater", "spec": {"T_K": K(125.8), "P_kPa": 395.0}},
        {"links": [("15", "VLV100.out", "EVA1.in"), ("7", "EVA1.vapour", "E102.in"), ("5", "EVA1.liquid", "VLV101.in"),
                   ("v2", "VLV101.out", "EVA2.in"), ("16", "EVA2.vapour", "E104.in"), ("6", "EVA2.liquid", "VLV102.in"),
                   ("v3", "VLV102.out", "EVA3.in"), ("18", "EVA3.vapour", "E103.in")]},
    ]
    return chain([(feed("F4", flows("4"), T_K=T_CAP_K, P_kPa=3480.0), "VLV100.in")], units,
                 [("E102.out", "17"), ("E104.out", "20"), ("EVA3.liquid", "1"), ("E103.out", "19")])


RUNS = [
    ("e01-eva1-T195C-P1453", lambda: effect("EVA1", T_K=T_CAP_K, P_kPa=1453.0), "EVA_1 matched: 195 C, 1453 kPa (interpolated from d01)"),
    ("e02-eva2-T173.35C", lambda: effect("EVA2", T_K=K(173.35)), "EVA_2 matched: 804.5 kPa, 173.35 C (interpolated from d02)"),
    ("e03-evap-section-VF3", lambda: section(), "the three effects chained from stream 4, EVA_3 by VF = 1052/8987, coolers at Fig. 5 T"),
]


def section_ds():
    """The section with each effect's free setting found by a design spec on its vapour flow (the paper's, by
    difference): EVA_1 P (195 C), EVA_2 T (804.5 kPa), EVA_3 T (400 kPa)."""
    r = section(eva3_T_K=K(148.3))
    d = r["input"]["flowsheet"]
    d["designSpecs"] = [
        {"id": "DS-EVA1", "vary": {"block": "EVA1", "key": "P_kPa", "min": 1300.0, "max": 1600.0, "guess": 1453.0},
         "target": {"stream": "7", "quantity": "flow_kmol_h", "value": 810.0}},
        {"id": "DS-EVA2", "vary": {"block": "EVA2", "key": "T_K", "min": K(165.0), "max": K(180.0), "guess": K(173.35)},
         "target": {"stream": "16", "quantity": "flow_kmol_h", "value": 1203.0}},
        {"id": "DS-EVA3", "vary": {"block": "EVA3", "key": "T_K", "min": K(140.0), "max": K(155.0), "guess": K(148.3)},
         "target": {"stream": "18", "quantity": "flow_kmol_h", "value": 1052.0}}]
    return r


RUNS.append(("e04-evap-section-ds", section_ds, "the section with design specs: vapours 7, 16, 18 = 810, 1203, 1052 kmol/h (paper, by difference)"))
