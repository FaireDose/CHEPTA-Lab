"""Rule B.4: close the solvent loop (c01), then the reactant loop (c02), on chepta 0.6.4.

Settings found unit by unit (steps_b_build.py; README adjustment table):
- R-101: conversion of n-butanol 0.698113 imposed (decision d), 363 K, 284 kPa; V-101 a vessel at 298.2 K, 111 kPa.
- T-101: CHEPTA's rigorous column cannot make the paper's split at any nearby setting (runs b02-b07). In c02 it is
  replaced by a STAND-IN: a component separator with Table 7's split fractions (stream 5 / (5 + 6)), followed by
  heaters that put 5 and 6 at their printed states. This is NOT a reproduction of T-101 (AGENTS.md); it only lets the
  rest of the plant close its loops on CHEPTA's units.
- T-102: 40 stages, solvent on stage 4, stream 5 on 30, 142 kPa, total condenser, reflux 0.3, distillate 100.9 kmol/h,
  phases VLL (run b20-t102-paper5-N40-fs30-R0.3-D100.9).
- T-103: 20 stages, feed 8, 142 kPa, total condenser, reflux 2, distillate 84.824 kmol/h (run b22: the flow that gives
  bottoms bdo 0.9999 on the T-102 bottoms of b20).
- E-102: 303.2 K (decision b: cooled as drawn). The solvent loop is kept at 142 kPa (no pumps or valves: CHEPTA's
  columns have one pressure; the paper's 121-132 kPa in M-101, E-102 and stream 14 are not imposed).
- Make-up 8: varied (design specification) so that stream 9 carries 440.3 kmol/h bdo (Table 7).
"""
import json
from pathlib import Path
import model as M

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.4"
P2 = 142.0
SPLIT5 = {c: round(M.STREAMS["5"]["kmol_h"][c] / (M.STREAMS["5"]["kmol_h"][c] + M.STREAMS["6"]["kmol_h"][c]), 9)
          for c in ("1-butanol", "acetic-acid", "n-butyl-acetate", "water")}


# the tear 14's default guess: Table 7's stream 14 at the loop's pressure (c01 without a guess failed at T-102: no solvent)
PAPER14 = {"flow_kmol_h": {"bdo": 439.9}, "T_K": 303.2, "P_kPa": P2}


def load(rid):
    return json.loads((OUT / f"{rid}.output.json").read_text())


def guess_from(rid, sid):
    s = load(rid)["value"]["streams"][sid]
    return {"flow_kmol_h": {k: v for k, v in s["flow_kmol_h"].items() if v > 1e-9}, "T_K": s["T_K"], "P_kPa": s["P_kPa"]}


def t102_block(R=0.3, D=100.9, N=40, fs_solv=4, fs_feed=30):
    return {"id": "T102", "type": "column", "spec": {"mode": "rigorous", "stages": N, "feed_stage": [fs_solv, fs_feed], "P_kPa": P2,
                                                     "condenser": "total", "reflux_ratio": R, "distillate_kmol_h": D, "phases": "VLL"}}


T103_B = None   # when set (kmol/h), T-103's bottoms flow replaces its distillate flow (self-regulating loop)


def t103_block(R=2.0, D=84.824, N=20, fs=8):
    flow = {"bottoms_kmol_h": T103_B} if T103_B else {"distillate_kmol_h": D}
    return {"id": "T103", "type": "column", "spec": dict({"mode": "rigorous", "stages": N, "feed_stage": fs, "P_kPa": P2,
                                                          "condenser": "total", "reflux_ratio": R}, **flow)}


def solvent_section(b, s, g, T_solv=303.2, makeup_guess=0.5):
    """M-101, T-102, T-103, E-102 with the solvent loop closed (tear 14). Stream 5 must already arrive at VLV5.in."""
    b += [M.feed("F8", {"bdo": makeup_guess}, T_K=298.2, P_kPa=P2),
          {"id": "M101", "type": "mixer", "spec": {"P_kPa": P2}},
          {"id": "VLV5", "type": "valve", "spec": {"P_kPa": P2}},
          t102_block(), t103_block(),
          {"id": "E102", "type": "heater", "spec": {"T_K": T_solv, "P_kPa": P2}},
          M.prod("P10")]
    # the solvent (9) is the column's first inlet, stream 5 its second (feed_stage [4, 30])
    s += [M.st("8", "F8.out", "M101.in"),
          M.st("14", "E102.out", "M101.in", tear=True, guess=g.get("14", PAPER14)),
          M.st("9", "M101.out", "T102.in"),
          M.st("5v", "VLV5.out", "T102.in"),
          M.st("10", "T102.distillate", "P10.in"), M.st("11", "T102.bottoms", "T103.in"),
          M.st("13", "T103.bottoms", "E102.in")]
    ds = [{"id": "DS-makeup", "vary": {"block": "F8", "key": "flow_kmol_h", "component": "bdo", "min": 0.0, "max": 5.0, "guess": makeup_guess},
           "target": {"stream": "9", "quantity": "component_flow_kmol_h", "component": "bdo", "value": 440.3}}]
    return ds


def solvent_loop(g=None, T_solv=303.2, makeup=None, solver=None):
    """makeup: a fixed make-up (kmol/h bdo) instead of the design specification on stream 9."""
    g = g or {}
    b, s = [M.paper_feed("F5", "5")], [M.st("5", "F5.out", "VLV5.in")]
    ds = solvent_section(b, s, g, T_solv=T_solv, makeup_guess=makeup if makeup is not None else 0.5)
    b.append(M.prod("P12"))
    s.append(M.st("12", "T103.distillate", "P12.in"))
    return M.req(M.doc(b, s, design_specs=None if makeup is not None else ds, solver=solver))


def plant(g=None, T_solv=303.2, makeup=None, solver=None, buoh_fresh=None):
    """The whole plant with both loops closed (tears 12 and 14) and the T-101 STAND-IN (Table 7 splits)."""
    g = g or {}
    f2 = M.paper_feed("F2", "2") if buoh_fresh is None else M.feed("F2", {"1-butanol": buoh_fresh}, T_K=298.2, P_kPa=111.0)
    b = [M.paper_feed("F1", "1"), f2,
         {"id": "V101", "type": "flash", "spec": {"T_K": 298.2, "P_kPa": 111.0}},
         {"id": "P101", "type": "pump", "spec": {"P_kPa": 284.0}},
         M.reactor(), {"id": "P102", "type": "pump", "spec": {"P_kPa": 304.0}},
         {"id": "T101SPLIT", "type": "separator", "spec": {"fractions": dict({c: [f, "rest"] for c, f in SPLIT5.items()}, bdo=[0.0, "rest"])}},
         {"id": "T101TOP", "type": "heater", "spec": {"T_K": 411.1, "P_kPa": 284.0}},
         {"id": "T101BOT", "type": "heater", "spec": {"T_K": 444.9, "P_kPa": 324.0}},
         {"id": "VLV6", "type": "valve", "spec": {"P_kPa": 132.0}},
         {"id": "E101", "type": "heater", "spec": {"T_K": 308.2, "P_kPa": 132.0}},
         M.prod("PV"), M.prod("P7")]
    s = [M.st("1", "F1.out", "V101.in"), M.st("2", "F2.out", "V101.in"),
         M.st("12", "T103.distillate", "V101.in", tear=True, **({"guess": g["12"]} if "12" in g else {})),
         M.st("V101-vap", "V101.vapour", "PV.in"), M.st("3", "V101.liquid", "P101.in"), M.st("3p", "P101.out", "R101.in"),
         M.st("4r", "R101.out", "P102.in"), M.st("4", "P102.out", "T101SPLIT.in"),
         M.st("5s", "T101SPLIT.out", "T101TOP.in"), M.st("6s", "T101SPLIT.out", "T101BOT.in"),
         M.st("5", "T101TOP.out", "VLV5.in"), M.st("6", "T101BOT.out", "VLV6.in"), M.st("6v", "VLV6.out", "E101.in"),
         M.st("7", "E101.out", "P7.in")]
    ds = solvent_section(b, s, g, T_solv=T_solv, makeup_guess=makeup if makeup is not None else 0.5)
    return M.req(M.doc(b, s, reactions=M.reactions(), design_specs=None if makeup is not None else ds, solver=solver))


RUNS = [("c01-solvent-loop", solvent_loop(), "solvent loop closed (tear 14, no guess), paper's stream 5 fixed, make-up varied to 440.3 kmol/h bdo in 9")]
RUNS.append(("c01-solvent-loop-g14", solvent_loop(), "solvent loop closed (tear 14), paper's stream 5 fixed, make-up varied to 440.3 kmol/h bdo in 9; tear 14 guessed from Table 7"))
RUNS.append(("c02-plant-standin", lambda: plant({"14": guess_from("c01-solvent-loop-g14", "14"), "12": guess_from("c01-solvent-loop-g14", "12")}),
             "whole plant, both loops closed (tears 12, 14), T-101 STAND-IN with Table 7 splits (not a reproduction); guesses from c01"))

# c01b: direct substitution, make-up fixed at 0.07 kmol/h (the bdo that left with 10 and 12 in runs b20 and b22), no
# design specification: the circulation then follows from the loop (checked against 440.3 after)
RUNS.append(("c01b-solvent-loop-direct-mk0.07", solvent_loop(makeup=0.07, solver={"method": "direct", "tolerance": 1e-4, "maxIterations": 60}),
             "solvent loop, direct substitution, tol 1e-4, make-up fixed 0.07 kmol/h, tear 14 guessed from Table 7"))
RUNS.append(("c01c-solvent-loop-broyden-mk0.07", solvent_loop(makeup=0.07, solver={"tolerance": 1e-4}),
             "solvent loop, Broyden (default), tol 1e-4, make-up fixed 0.07 kmol/h, tear 14 guessed from Table 7"))


# c01d: T-103's bottoms fixed at 439.95 kmol/h (the circulation; the distillate then takes all acid and any surplus bdo:
# c01b accumulated acid with the distillate fixed), make-up fixed 0.07, direct substitution, tol 1e-5, from c01b
def _c01d():
    global T103_B
    T103_B = 439.95
    try:
        return solvent_loop({"14": guess_from("c01b-solvent-loop-direct-mk0.07", "14")}, makeup=0.07,
                            solver={"method": "direct", "tolerance": 1e-5, "maxIterations": 80})
    finally:
        T103_B = None
RUNS.append(("c01d-solvent-loop-B439.95", _c01d, "solvent loop, T-103 bottoms 439.95 kmol/h (not the distillate), make-up 0.07, direct substitution, tol 1e-5, guess from c01b"))


# c02b: the whole plant with the c01d settings (T-103 bottoms 439.95, make-up 0.07, direct substitution, tol 1e-5),
# tears 12 and 14 guessed from c01d; T-101 STAND-IN (Table 7 splits; bdo to the bottoms)
def _c02b(T_solv=303.2, rid_g="c01d-solvent-loop-B439.95", solver=None, buoh_fresh=None):
    global T103_B
    T103_B = 439.95
    try:
        return plant({"14": guess_from(rid_g, "14"), "12": guess_from(rid_g, "12")}, T_solv=T_solv, makeup=0.07, buoh_fresh=buoh_fresh,
                     solver=solver or {"method": "direct", "tolerance": 1e-5, "maxIterations": 80})
    finally:
        T103_B = None
RUNS.append(("c02b-plant-standin", _c02b, "WHOLE PLANT, both loops closed (tears 12, 14), T-101 STAND-IN (Table 7 splits, not a reproduction), T-103 bottoms 439.95, make-up 0.07, direct, tol 1e-5, guesses from c01d"))
RUNS.append(("c02c-plant-standin-broyden", lambda: _c02b(solver={"tolerance": 1e-5, "maxIterations": 100}),
             "as c02b with Broyden (CHEPTA's default) and 100 iterations: c02b's direct substitution converged linearly, 1.2e-3 after 80"))
RUNS.append(("c02c-plant-standin-wegstein", lambda: _c02b(solver={"method": "wegstein", "tolerance": 1e-5, "maxIterations": 150}),
             "as c02b with Wegstein and 150 iterations"))
RUNS.append(("c02d-plant-standin-direct400", lambda: _c02b(solver={"method": "direct", "tolerance": 1e-5, "maxIterations": 400}),
             "as c02b with 400 passes of direct substitution (c02b converged linearly, factor about 0.975 per pass)"))

# c02e: fresh butanol raised by CHEPTA's extra butanol loss in the wastewater (0.931 against the paper's 0.1, run c01d):
# 100.1 + 0.831 = 100.931 kmol/h. c02d accumulated acid (+0.96 kmol/h per pass at pass 271): with the fresh feeds fixed
# and more butanol lost, less acid reacts, and the stand-in lets only 1/42.8 of the loop's acid out.
RUNS.append(("c02e-plant-standin-buoh100.931", lambda: _c02b(buoh_fresh=100.931, solver={"method": "direct", "tolerance": 1e-5, "maxIterations": 400}),
             "WHOLE PLANT with the T-101 stand-in, fresh butanol 100.931 kmol/h (paper 100.1 + CHEPTA's extra wastewater loss), direct, tol 1e-5, 400 passes, guesses from c01d"))
