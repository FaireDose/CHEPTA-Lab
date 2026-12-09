"""Step W (Turn 3, abe544f): the whole plant, at most three attempts (the coordinator's brief, 2026-12-09).
Start: 0.6.4 attempt p03 (../chepta-0.6.4/steps_p.py, plant3): free product rates (dehydration tower by reflux 0.3304
+ water 0.0020 in the bottoms; MEG column with its side-draw rate free, distillate 5 kmol/h, the paper's condenser
duty 21,513.56 kW and MEG 0.4719 kmol/h in the bottoms), the water loop as before (tear 11, splitter fixing 11 at
9870 kmol/h, make-up by a design spec so the purge is 1 kmol/h: a model addition, needed because the loop's water must
have an exit that depends on its inventory; with no purge the recycle flow is undetermined).
Changed for abe544f: no 195 C cap (proposal 0033): E-100 to the paper's 200 C, the reactor at 199 C, EVA_1 at the
paper's 1600 kPa with its temperature found by the design spec on vapour 7 (as run u04; guess 199.63 C)."""
import copy
from model import *
from steps_p import plant, MEG3, DEH3, guess11


def plant_w(time_s=3200, solver_extra=None):
    sol = {"timeLimit_s": time_s}
    sol.update(solver_extra or {})
    r = plant(MEG3, guess11=guess11(), solver=sol)
    fs = r["input"]["flowsheet"]
    for b in fs["blocks"]:
        if b["id"] == "DEH":
            b["spec"] = copy.deepcopy(DEH3)
        if b["id"] == "E100":
            b["spec"]["T_K"] = K(200.0)
        if b["id"] == "RX":
            b["spec"]["T_K"] = K(199.0)
        if b["id"] == "VLV100":
            b["spec"]["P_kPa"] = 1600.0
        if b["id"] == "EVA1":
            b["spec"] = {"P_kPa": 1600.0, "T_K": K(199.63)}
        if b["id"] == "E102":
            b["spec"]["P_kPa"] = 1600.0 - 105.0
        if b["id"] == "EVA2":
            b["spec"]["T_K"] = K(174.40)
        if b["id"] == "EVA3":
            b["spec"]["T_K"] = K(148.70)
    for d in fs["designSpecs"]:
        if d["id"] == "DS-EVA1":
            d["vary"] = {"block": "EVA1", "key": "T_K", "min": K(195.0), "max": K(210.0), "guess": K(199.63)}
        if d["id"] == "DS-EVA2":
            d["vary"]["guess"] = K(174.40)
        if d["id"] == "DS-EVA3":
            d["vary"]["guess"] = K(148.70)
        if d["id"] == "DS-makeup":
            d["vary"]["guess"] = 1132.5
    return r


RUNS = [("w01-plant-p03-nocap", plant_w,
         "whole plant, attempt 1 of 3 on abe544f: p03 (free rates, MEG side draw free) without the 195 C cap; EVA_1 at 1600 kPa, T by design spec; purge 1 kmol/h; Broyden")]
