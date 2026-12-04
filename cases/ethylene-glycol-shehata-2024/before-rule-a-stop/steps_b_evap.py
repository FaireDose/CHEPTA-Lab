"""Rule B: the evaporator train, one effect at a time, each fed with CHEPTA's own outlet of the unit before."""
import json
from pathlib import Path
import model as M

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.3"


def outlet(rid, sid):
    s = json.loads((OUT / f"{rid}.output.json").read_text())["value"]["streams"][sid]
    return M.feed("IN", {k: v for k, v in s["flow_kmol_h"].items() if v > 0}, T_K=s["T_K"], P_kPa=s["P_kPa"])


RUNS = []
S4 = outlet("a06-reactor-195C", "out-out")
# EVA_1: paper 1600 kPa, 202.8 C (above EO's 468.92 K); liquid 5 = 10190 kmol/h, so VF about 810/11000
VF1 = round(1 - 10190.0 / 11000.0, 5)
for P in (1600, 1450, 1400, 1350, 1300):
    blocks = [S4, {"id": "VLV100", "type": "valve", "spec": {"P_kPa": P}}, {"id": "EVA1", "type": "flash", "spec": {"P_kPa": P, "VF": VF1}},
              M.prod("V"), M.prod("L")]
    streams = [M.st("s4", "IN.out", "VLV100.in"), M.st("s15", "VLV100.out", "EVA1.in"), M.st("s7", "EVA1.vapour", "V.in"), M.st("s5", "EVA1.liquid", "L.in")]
    RUNS.append((f"b01-eva1-P{P}", M.req(M.doc(blocks, streams)), f"VLV-100 + EVA_1 at {P} kPa, VF {VF1} (liquid 5 = 10190 kmol/h, Table 3); paper 1600 kPa, Q1 8879.99 kW"))

# workaround for b01 (P-VF flash brackets T up to 775 K, above TEG's Tc, where CHEPTA refuses TEG's vapour pressure):
# EVA_1 by T and P. T = 468.15 K (195 C, below EO's 468.92 K); P scanned for liquid 5 = 10190 kmol/h
for P in (1250, 1300, 1325, 1350, 1375, 1400, 1425, 1435, 1440, 1450):
    blocks = [S4, {"id": "VLV100", "type": "valve", "spec": {"P_kPa": P}}, {"id": "EVA1", "type": "flash", "spec": {"P_kPa": P, "T_K": 468.15}},
              M.prod("V"), M.prod("L")]
    streams = [M.st("s4", "IN.out", "VLV100.in"), M.st("s15", "VLV100.out", "EVA1.in"), M.st("s7", "EVA1.vapour", "V.in"), M.st("s5", "EVA1.liquid", "L.in")]
    RUNS.append((f"b02-eva1-T195C-P{P}", M.req(M.doc(blocks, streams)), f"VLV-100 + EVA_1 by T 195 C and P {P} kPa (workaround for b01); target liquid 5 = 10190 kmol/h"))

# EVA_2 and EVA_3, each fed with CHEPTA's liquid of the effect before (EVA_1 at 1450 kPa, 195 C: run b02-eva1-T195C-P1450)
def effect(rid_prev, port_prev, name, valve, P, T_C):
    S = outlet(rid_prev, port_prev)
    blocks = [S, {"id": valve, "type": "valve", "spec": {"P_kPa": P}}, {"id": name, "type": "flash", "spec": {"P_kPa": P, "T_K": M.K(T_C)}}, M.prod("V"), M.prod("L")]
    streams = [M.st("sin", "IN.out", f"{valve}.in"), M.st("sv", f"{valve}.out", f"{name}.in"), M.st("vap", f"{name}.vapour", "V.in"), M.st("liq", f"{name}.liquid", "L.in")]
    return M.req(M.doc(blocks, streams))

for T_C in (175.0, 174.0, 176.0):
    RUNS.append((f"b03-eva2-T{T_C:g}C", effect("b02-eva1-T195C-P1450", "s5", "EVA2", "VLV101", 804.5, T_C), f"VLV-101 + EVA_2 at 804.5 kPa, {T_C:g} C (paper 175 C; liquid 6 = 8987 kmol/h, Q2 3839.25 kW)"))

# with a design spec: vary the effect's temperature for the paper's liquid water flow (streams 6 and 1, Table 3)
def effect_ds(rid_prev, port_prev, name, valve, P, T_guess, water, lo, hi):
    r = effect(rid_prev, port_prev, name, valve, P, T_guess)
    r["input"]["flowsheet"]["designSpecs"] = [{"id": f"DS-{name}", "vary": {"block": name, "key": "T_K", "min": M.K(lo), "max": M.K(hi), "guess": M.K(T_guess)},
                                                "target": {"stream": "liq", "quantity": "component_flow_kmol_h", "component": "water", "value": water}}]
    return r

W6 = round(8987.0 * 0.8706, 3)   # water of stream 6, Table 3 (derived)
W1 = round(7935.0 * 0.8567, 3)   # water of stream 1, Table 3 (derived)
RUNS.append(("b04-eva2-ds", effect_ds("b02-eva1-T195C-P1450", "s5", "EVA2", "VLV101", 804.5, 174.5, W6, 172.0, 178.0),
             f"EVA_2 at 804.5 kPa, T varied for the liquid water of stream 6 ({W6} kmol/h)"))
RUNS.append(("b05-eva3-ds", lambda: effect_ds("b04-eva2-ds", "liq", "EVA3", "VLV102", 400.0, 150.0, W1, 145.0, 155.0), f"EVA_3 at 400 kPa, T varied for the liquid water of stream 1 ({W1} kmol/h); fed with b04's liquid"))
