"""Step H: the MEG (purification) column on MEG Column FEED (Table 3, 1133 kmol/h, with the maintainer's reading:
0.0023 water in this feed), at 149 C, 20 kPa through a valve. Table 1: 26 sieve trays, 12.5/13 kPa; one pressure
in CHEPTA: 13 kPa (bottom; the reboiler). 28 stages = condenser + 26 trays + reboiler. Feed stage not printed.
Specifications from the separation: MEG in the heavy product 0.0231 x 20.43 = 0.472 kmol/h (Table 3, derived) and
the heavy product 20.43 kmol/h. MEG as distillate (as drawn on Fig. 5) and as a liquid side draw (the text p.8;
the maintainer's decision 2026-11-27), with a small distillate carrying the water."""
from model import *

MEG_B = round(0.0231 * 20.43, 4)   # 0.4719 kmol/h


def megcol(fs=14, side=None, D=None, P=13.0, extra=None):
    s = {"mode": "rigorous", "stages": 28, "feed_stage": fs, "P_kPa": P, "condenser": "total", "bottoms_kmol_h": 20.43,
         "specifications": [{"kind": "component_flow", "product": "bottoms", "component": "ethylene-glycol", "flow_kmol_h": MEG_B}]}
    outs = [("MEGCOL.distillate", "MEG-top"), ("MEGCOL.bottoms", "DEG+TEG")]
    if side:
        s["side_draws"] = [{"stage": side, "phase": "liquid"}]
        s["distillate_kmol_h"] = D
        outs.append(("MEGCOL.side", "MEG"))
    if extra:
        s.update(extra)
    return chain([(feed("FM", meg_column_feed_flows(), T_K=K(149.0), P_kPa=20.0), "VLV.in")],
                 [{"id": "VLV", "type": "valve", "spec": {"P_kPa": P}}, {"id": "MEGCOL", "type": "column", "spec": s},
                  {"links": [("fv", "VLV.out", "MEGCOL.in")]}], outs)


RUNS = [("h01-meg-distillate-fs14", lambda: megcol(), "MEG as distillate (Fig. 5 as drawn), feed stage 14"),
        ("h02-meg-side4-D5-fs14", lambda: megcol(side=4, D=5.0), "MEG as a side draw on stage 4, distillate 5 kmol/h, feed stage 14"),
        ("h03-meg-side4-D5-fs20", lambda: megcol(fs=20, side=4, D=5.0), "same, feed stage 20")]


def megcol_side(fs, D=5.0, side_stage=4):
    """Side draw at a fixed flow (feed less D less 20.43), D fixed, MEG in the heavy product specified."""
    r = megcol(fs=fs)
    s = r["input"]["flowsheet"]["blocks"][2]["spec"] if r["input"]["flowsheet"]["blocks"][2]["id"] == "MEGCOL" else None
    for b in r["input"]["flowsheet"]["blocks"]:
        if b["id"] == "MEGCOL":
            s = b["spec"]
    F = sum(meg_column_feed_flows().values())
    s.pop("bottoms_kmol_h")
    s["distillate_kmol_h"] = D
    s["side_draws"] = [{"stage": side_stage, "phase": "liquid", "flow_kmol_h": round(F - D - 20.43, 4)}]
    r["input"]["flowsheet"]["blocks"].append(prod("P-MEG"))
    r["input"]["flowsheet"]["streams"].append(st("MEG", "MEGCOL.side", "P-MEG.in"))
    return r


RUNS += [("h04-meg-distillate-fs6", lambda: megcol(fs=6), "MEG as distillate, feed stage 6 (more stripping stages; h01 could not reach 0.472 kmol/h MEG in the heavy product at stage 14)"),
         ("h05-meg-side4-D5-fs6", lambda: megcol_side(6), "MEG side draw stage 4 at a fixed flow (feed - 5 - 20.43), distillate 5, MEG in heavy product 0.472, feed stage 6")]


def megcol_duty(fs=14, side=None, D=5.0):
    """Heavy product rate free (h01/h04: 20.43 with 0.472 MEG is infeasible by mass balance, the feed's DEG + TEG
    being 19.94 kmol/h); the paper's condenser duty 21,513.56 kW (Table 8, MEG CON Q) and MEG in the heavy product."""
    r = megcol(fs=fs)
    for b in r["input"]["flowsheet"]["blocks"]:
        if b["id"] == "MEGCOL":
            s = b["spec"]
    s.pop("bottoms_kmol_h")
    s["condenser_duty_kW"] = 21513.56
    if side:
        s["side_draws"] = [{"stage": side, "phase": "liquid"}]
        s["distillate_kmol_h"] = D
        r["input"]["flowsheet"]["blocks"].append(prod("P-MEG"))
        r["input"]["flowsheet"]["streams"].append(st("MEG", "MEGCOL.side", "P-MEG.in"))
    return r


RUNS += [("h06-meg-distillate-Qc-fs14", lambda: megcol_duty(), "MEG as distillate; condenser 21,513.56 kW (Table 8) and MEG 0.472 kmol/h in the heavy product; heavy rate free"),
         ("h07-meg-side4-D5-Qc-fs14", lambda: megcol_duty(side=4), "MEG side draw stage 4 (rate free), distillate 5 kmol/h, condenser 21,513.56 kW, MEG 0.472 in heavy")]
