"""Step B: the three effects (valve + flash), each on its Table 3 inlet, chepta 0.6.4.
Inlet temperatures: stream 4 at 195 C (cap; paper 199 C); stream 5 at 195 C (cap; paper 202.8 C); stream 6 at the
paper's 175 C. Flash specified by P and T (the paper's setting) or by P and VF (the paper's vapour by difference,
../STREAM_AUDIT.md: 810, 1203, 1052 kmol/h)."""
from model import *

INLET = {"EVA1": ("4", T_CAP_K, 3480.0, 1600.0), "EVA2": ("5", T_CAP_K, 1600.0, 804.5), "EVA3": ("6", K(175.0), 804.5, 400.0)}
VAP = {"EVA1": 810.0, "EVA2": 1203.0, "EVA3": 1052.0}   # by difference from Table 3 totals (STREAM_AUDIT.md)


def effect(eva, T_K=None, VF=None, P_kPa=None):
    sid, Tin, Pin, P = INLET[eva]
    P = P_kPa or P
    spec = {"P_kPa": P}
    if VF is not None:
        spec["VF"] = VF
    else:
        spec["T_K"] = T_K
    return chain([(feed("F", flows(sid), T_K=Tin, P_kPa=Pin), "VLV.in")],
                 [{"id": "VLV", "type": "valve", "spec": {"P_kPa": P}}, {"id": eva, "type": "flash", "spec": spec},
                  {"links": [("v", "VLV.out", f"{eva}.in")]}],
                 [(f"{eva}.vapour", "V"), (f"{eva}.liquid", "L")])


def vf(eva):
    sid = INLET[eva][0]
    return round(VAP[eva] / STREAMS[sid]["molar_kmol_h"], 6)


RUNS = [
    ("b01-eva1-T195C-P1600", lambda: effect("EVA1", T_K=T_CAP_K), "EVA_1 at the cap 195 C (paper 202.8 C), 1600 kPa"),
    ("b02-eva1-VF-P1600", lambda: effect("EVA1", VF=vf("EVA1")), "EVA_1 at 1600 kPa, VF = 810/11000 (paper's vapour): outlet T found (expected above EO's Tc)"),
    ("b03-eva2-T175C", lambda: effect("EVA2", T_K=K(175.0)), "EVA_2 at the paper's 175 C, 804.5 kPa"),
    ("b04-eva2-VF", lambda: effect("EVA2", VF=vf("EVA2")), "EVA_2 at 804.5 kPa, VF = 1203/10190"),
    ("b05-eva3-T150C", lambda: effect("EVA3", T_K=K(150.0)), "EVA_3 at the paper's 150 C, 400 kPa"),
    ("b06-eva3-VF", lambda: effect("EVA3", VF=vf("EVA3")), "EVA_3 at 400 kPa, VF = 1052/8987"),
]
