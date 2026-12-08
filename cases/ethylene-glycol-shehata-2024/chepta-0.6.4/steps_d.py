"""Step D: scans of each effect's free setting around the paper's value to match the paper's vapour (by difference,
810 / 1203 / 1052 kmol/h), each on its Table 3 inlet. EVA_1 at the cap 195 C: P scanned (paper 1600 kPa at 202.8 C).
EVA_2 at 804.5 kPa: T scanned (paper 175 C; its P+VF flash is refused, run b04)."""
from steps_b import effect
from model import K

RUNS = [(f"d01-eva1-T195C-P{P}", (lambda P=P: effect("EVA1", T_K=468.15, P_kPa=float(P))), f"EVA_1 195 C, P {P} kPa (scan)")
        for P in (1500, 1450, 1400, 1350)]
RUNS += [(f"d02-eva2-T{T}C", (lambda T=T: effect("EVA2", T_K=K(T))), f"EVA_2 804.5 kPa, T {T} C (scan)")
         for T in (174.0, 173.0, 172.0, 170.0)]
