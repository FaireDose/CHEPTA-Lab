"""Variants after the base (labelled; decisions b and d of the maintainer, 2026-12-01).

d. The kinetic plug-flow reactor with the paper's Eqs. 13-15 (p.10): r = kF C_AA C_BuOH - kB C_BuAc C_W,
   kF = exp(11.472 - 6986.3/T), kB = exp(12.482 - 7937.7/T). The paper prints no units (equipment.json, kinetics).
   ASSUMED basis (Lab's, stated): concentrations in kmol/m3 and the rate in kmol/(m3 s) per reactor volume; CHEPTA
   takes mol/m3 and mol/(m3 s), so the expression divides by 1000. A second basis (mol/L and mol/(L min)) is run too: if
   both reach the same outlet, the outlet is set by the kinetics' own equilibrium (kF/kB = 5.0 at 363 K), not by the
   unknown units. Reactor: 41 m3 (Table 6) as one tube 2.5 m long (p.11: "~2.5 m"), D = sqrt(4 x 41 / (pi x 2.5)) =
   4.570 m; isothermal 363 K; inlet = CHEPTA's stream 3 after P-101 (run b01). Not tuned towards 69.8 %.
b. The hot solvent: stream 9 as printed (507.0 K; E-102 only takes the solvent from 511.85 to 507 K), the solvent loop
   of c01 otherwise unchanged.
"""
import json
import math
from pathlib import Path
import model as M
import steps_c_loops as C

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.4"
R_GAS = 8.314462618
KF = {"k0": round(math.exp(11.472), 6), "Ea_J_mol": round(6986.3 * R_GAS, 4)}
KB = {"k0": round(math.exp(12.482), 6), "Ea_J_mol": round(7937.7 * R_GAS, 4)}
D_M = round(math.sqrt(4 * 41.0 / (math.pi * 2.5)), 4)


def load(rid):
    return json.loads((OUT / f"{rid}.output.json").read_text())


def kinetic_reactions(scale):
    # scale converts the paper's rate (in its assumed basis) to mol/(m3 s) with C in mol/m3
    rate = f"({scale}) * (kf * C['acetic-acid'] * C['1-butanol'] - kr * C['n-butyl-acetate'] * C['water'])"
    return [{"id": "est", "name": "esterification of 1-butanol (Eqs. 13-15)",
             "stoichiometry": {"acetic-acid": -1, "1-butanol": -1, "n-butyl-acetate": 1, "water": 1}, "phase": "liquid", "reversible": True,
             "rate": {"form": "expression", "rate": rate, "constants": {"kf": KF, "kr": KB}, "per": "volume", "basis": "concentration",
                      "source": "Al-Rabiah et al. 2022, Eqs. 13-15, p.10 (units not printed; basis assumed by CHEPTA-Lab)"}}]


def pfr_run(scale, rid_in="b01-reactor-section"):
    def build():
        F = M.outlet_feed(load(rid_in), "3p", "F3")
        blk = {"id": "R101", "type": "pfr", "spec": {"reactions": ["est"], "L_m": 2.5, "D_m": D_M, "tubes": 1, "T_K": 363.0}}
        return M.single(blk, [(F, "in")], ["out"], reactions=kinetic_reactions(scale))
    return build


# basis 1: C kmol/m3, r kmol/(m3 s): r[mol/m3/s] = 1000 kf (C/1000)(C/1000) = kf C C / 1000
# basis 2: C mol/L, r mol/(L min): r[mol/m3/s] = 1000/60 kf (C/1000)(C/1000) = kf C C / 60000
RUNS = [("d01-kinetic-pfr-kmolm3-s", pfr_run("1/1000"), "VARIANT d: kinetic PFR, 41 m3 (2.5 m x 4.570 m), 363 K, Eqs. 13-15, basis kmol/m3 and kmol/(m3 s) (assumed)"),
        ("d01-kinetic-pfr-molL-min", pfr_run("1/60000"), "VARIANT d: kinetic PFR, as d01 with basis mol/L and mol/(L min) (assumed)")]


def hot_loop():
    C.T103_B = 439.95
    try:
        return C.solvent_loop({"14": C.guess_from("c01d-solvent-loop-B439.95", "14")}, T_solv=507.0, makeup=0.07,
                              solver={"method": "direct", "tolerance": 1e-5, "maxIterations": 80})
    finally:
        C.T103_B = None


RUNS.append(("d02-hot-solvent-loop", hot_loop,
             "VARIANT b: the solvent loop of c01d with the solvent at 507.0 K (E-102 to 507 K; stream 9 as printed), guess from c01d"))

# d03: T-102 alone with the hot solvent (507 K) on the paper's stream 5, to find a setting before the loop (d02 failed)
import steps_b_build as B
for R, D in ((0.3, 100.9), (1.0, 100.9), (2.0, 100.9)):
    RUNS.append((f"d03-t102-hot-R{R}", B.t102(N=40, fs_feed=30, fs_solv=4, T_solv=507.0, extra={"reflux_ratio": R, "distillate_kmol_h": D, "phases": "VLL"}),
                 f"VARIANT b: T-102 alone, solvent 440.3 at 507 K, 40 stages, solvent 4, feed 30, reflux {R}, D {D}, VLL"))
