"""The maintainer's Q1 (2026-12-08): at most TWO whole-plant attempts with the labelled Table 7 stand-in for T-101,
from the last valid solvent-loop guesses (c01d). chepta 0.6.4, branch-pinned (main moves to 0.6.4 when PR #43 merges).

Before the attempts (not counted as whole-plant attempts):
- e01-e03: the failed outlet flash of c02e, alone. CHEPTA's component separator puts its outlets at the inlet's T and P
  unless `outlets` gives their conditions (chepta 0.6.4 src/units/units.js, "separator"); c02e's T101SPLIT therefore
  flashed both cut streams at the reactor outlet's 363 K, and the water-rich cut failed its liquid-liquid split
  ("near a plait point?"). A failed loop returns no streams, so the inlet is RECONSTRUCTED: the reactor section on its
  pass-1 inlet (recycle 12 = c01d's) and with recycle 12's water raised by the c02e drift (+0.82 kmol/h a pass for 23
  passes, about +19 kmol/h; c02e error.details.netChange_kmol_h). Labelled reconstructed, not captured.
- e04, e05: ONE pass of the whole plant with both tears OPENED (12 and 14 fed at c01d's values, their recomputed
  values sent to products), to read each component's net change per pass (CHEPTA 0.6.4 reports only the last pass's
  net change of a failed loop, not a pass-by-pass inventory). e04: c02e's specifications (T-102 distillate fixed
  100.9 kmol/h); e05: T-102 bottoms fixed at c01d's 524.82 kmol/h instead, so that the distillate takes the water the
  reaction makes. A balance check, not a loop attempt.

The attempts (counted, at most two):
- c03a: separator outlets at the printed states of 5 (411.1 K, 284 kPa) and 6 (444.9 K, 324 kPa), no heaters after the
  separator; T-102 bottoms 524.82 kmol/h; fresh butanol 100.931 (Q3); direct substitution, tolerance 1e-5, 400 passes;
  guesses 12, 14 from c01d.
- c03b: only if c03a's result can still change the disposition (decided after c03a; see COMPARISON.md section 4).
"""
import copy
import json
from pathlib import Path

import model as M
import steps_c_loops as C

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.4"
G = "c01d-solvent-loop-B439.95"
PRINTED = [{"T_K": 411.1, "P_kPa": 284.0}, {"T_K": 444.9, "P_kPa": 324.0}]   # Table 7, streams 5 and 6
T102_B = 524.82    # c01d's T-102 bottoms (stream 11), kmol/h
DRIFT_W = 19.0     # reconstructed: c02e's +0.817 kmol/h water a pass, 23 accepted passes


def blk(r, bid):
    return next(b for b in r["input"]["flowsheet"]["blocks"] if b["id"] == bid)


def strm(r, sid):
    return next(s for s in r["input"]["flowsheet"]["streams"] if s["id"] == sid)


def printed_outlets(r):
    """The stand-in's cut streams at the printed states (separator `outlets`); the two heaters after it removed."""
    fs = r["input"]["flowsheet"]
    blk(r, "T101SPLIT")["spec"]["outlets"] = copy.deepcopy(PRINTED)
    fs["blocks"] = [b for b in fs["blocks"] if b["id"] not in ("T101TOP", "T101BOT")]
    fs["streams"] = [s for s in fs["streams"] if s["id"] not in ("5s", "6s", "5", "6")]
    fs["streams"] += [M.st("5", "T101SPLIT.out", "VLV5.in"), M.st("6", "T101SPLIT.out", "VLV6.in")]
    return r


def t102_bottoms(r, B=T102_B):
    sp = blk(r, "T102")["spec"]
    sp.pop("distillate_kmol_h", None)
    sp["bottoms_kmol_h"] = B
    return r


def base_plant(solver):
    """c02e's plant (stand-in, fresh butanol 100.931, T-103 bottoms 439.95, make-up 0.07), guesses from c01d."""
    C.T103_B = 439.95
    try:
        return C.plant({"14": C.guess_from(G, "14"), "12": C.guess_from(G, "12")}, makeup=0.07, buoh_fresh=100.931, solver=solver)
    finally:
        C.T103_B = None


def open_tears(r):
    """Both tears opened: 12 and 14 enter as feeds at their c01d guesses; T103.distillate and E102.out go to products."""
    fs = r["input"]["flowsheet"]
    fs.pop("solver", None)
    for sid, src, dst in (("12", "T103.distillate", "V101.in"), ("14", "E102.out", "M101.in")):
        s = strm(r, sid)
        g = s["guess"]
        fs["blocks"] += [M.feed(f"F{sid}in", g["flow_kmol_h"], T_K=g["T_K"], P_kPa=g["P_kPa"]), M.prod(f"P{sid}out")]
        fs["streams"].remove(s)
        fs["streams"] += [M.st(f"{sid}in", f"F{sid}in.out", dst), M.st(f"{sid}out", src, f"P{sid}out.in")]
    return r


def split_section(water_add=0.0, printed=False):
    """V-101, P-101, R-101, P-102 and the stand-in separator alone, recycle 12 as a fixed feed (c01d's, water raised)."""
    g = C.guess_from(G, "12")
    f12 = dict(g["flow_kmol_h"])
    f12["water"] = round(f12.get("water", 0.0) + water_add, 6)
    sp = {"fractions": dict({c: [f, "rest"] for c, f in C.SPLIT5.items()}, bdo=[0.0, "rest"])}
    if printed:
        sp["outlets"] = copy.deepcopy(PRINTED)
    b = [M.paper_feed("F1", "1"), M.feed("F2", {"1-butanol": 100.931}, T_K=298.2, P_kPa=111.0),
         M.feed("F12", f12, T_K=g["T_K"], P_kPa=g["P_kPa"]),
         {"id": "V101", "type": "flash", "spec": {"T_K": 298.2, "P_kPa": 111.0}},
         {"id": "P101", "type": "pump", "spec": {"P_kPa": 284.0}}, M.reactor(),
         {"id": "P102", "type": "pump", "spec": {"P_kPa": 304.0}},
         {"id": "T101SPLIT", "type": "separator", "spec": sp}, M.prod("PV"), M.prod("P5"), M.prod("P6")]
    s = [M.st("1", "F1.out", "V101.in"), M.st("2", "F2.out", "V101.in"), M.st("12", "F12.out", "V101.in"),
         M.st("V101-vap", "V101.vapour", "PV.in"), M.st("3", "V101.liquid", "P101.in"), M.st("3p", "P101.out", "R101.in"),
         M.st("4r", "R101.out", "P102.in"), M.st("4", "P102.out", "T101SPLIT.in"),
         M.st("5", "T101SPLIT.out", "P5.in"), M.st("6", "T101SPLIT.out", "P6.in")]
    return M.req(M.doc(b, s, reactions=M.reactions()))


DIRECT = {"method": "direct", "tolerance": 1e-5, "maxIterations": 400}

RUNS = [
    ("e01-standin-split-pass1", lambda: split_section(0.0),
     "reactor section + stand-in separator alone, outlets at the inlet state (as c02e), recycle 12 = c01d's (pass-1 inlet)"),
    ("e02-standin-split-w+19", lambda: split_section(DRIFT_W),
     "as e01 with recycle 12's water raised by 19 kmol/h (RECONSTRUCTED c02e pass-24 inlet: +0.817 kmol/h a pass x 23)"),
    ("e03-standin-split-w+19-printed", lambda: split_section(DRIFT_W, printed=True),
     "as e02 with the separator's outlets at the printed states of 5 (411.1 K, 284 kPa) and 6 (444.9 K, 324 kPa)"),
    ("e04-openpass-D100.9", lambda: open_tears(printed_outlets(base_plant(None))),
     "ONE pass, tears 12 and 14 opened at c01d's values; c02e's specifications (T-102 distillate 100.9) with printed outlet states"),
    ("e05-openpass-B524.82", lambda: open_tears(t102_bottoms(printed_outlets(base_plant(None)))),
     "ONE pass, tears opened as e04; T-102 bottoms 524.82 kmol/h instead of the distillate"),
    ("c03a-plant-standin-printed-B524.82", lambda: t102_bottoms(printed_outlets(base_plant(DIRECT))),
     "WHOLE-PLANT ATTEMPT 1 of 2 (Q1): T-101 STAND-IN (Table 7 splits, not a reproduction), outlets at the printed states, "
     "T-102 bottoms 524.82, T-103 bottoms 439.95, make-up 0.07, fresh butanol 100.931, direct, tol 1e-5, 400 passes, guesses c01d"),
]
LABEL = "chepta 0.6.4, branch-pinned (main moves to 0.6.4 when PR #43 merges)"
RUNS = [(rid, rq, f"{note} | {LABEL}") for rid, rq, note in RUNS]

# e02 did not reproduce c02e's failure on the reconstructed inlet: a short scan of the reconstructed water drift
# (the true pass-24 inlet is not recoverable: a failed loop returns no streams)
for _w in (5.0, 10.0, 14.0, 24.0, 30.0, 40.0):
    RUNS.append((f"e02-standin-split-w+{_w:g}", (lambda w=_w: split_section(w)),
                 f"as e01 with recycle 12's water raised by {_w:g} kmol/h (reconstructed drift scan, not a captured inlet) | {LABEL}"))
