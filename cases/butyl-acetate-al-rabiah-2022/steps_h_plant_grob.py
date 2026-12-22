"""Whole plant on CHEPTA 939ec66 with the rigorous T-101 in place of c03a's Table 7 stand-in (Lab Turn 5).
Everything else is c03a as run on 0.6.4 (results-chepta-0.6.4/c03a-plant-standin-printed-B524.82.request.json): the
reactor imposed (conversion 0.698113), fresh butanol 100.931, T-102 40 stages / solvent on 4 / reflux 0.3 / VLL / bottoms
524.82, T-103 20/8/2.0/bottoms 439.95, make-up 0.07, direct substitution 1e-5, the same tear guesses. T-101: the
rigorous column of g06-t101-paperspecs-N80-fs40 (80 stages, feed 40, 324 kPa, partial condenser, the paper's bottoms
purity 0.989109 and ester recovery 0.991071 as specifications). Its vapour distillate goes to VLV5, its bottoms to VLV6,
as the stand-in's cuts did."""
import copy
import json
from pathlib import Path

H = Path(__file__).resolve().parent
BASE = json.loads((H / "results-chepta-0.6.4" / "c03a-plant-standin-printed-B524.82.request.json").read_text())
G06 = json.loads((H / "results-chepta-939ec66" / "g06-t101-paperspecs-N80-fs40.request.json").read_text())
T101SPEC = [b for b in G06["input"]["flowsheet"]["blocks"] if b["id"] == "T101"][0]["spec"]


def plant(t101_spec=None, solver=None):
    r = copy.deepcopy(BASE)
    f = r["input"]["flowsheet"]
    f["blocks"] = [b for b in f["blocks"] if b["id"] != "T101SPLIT"]
    f["blocks"].insert(6, {"id": "T101", "type": "column", "spec": copy.deepcopy(t101_spec or T101SPEC)})
    for s in f["streams"]:
        if s["to"] == "T101SPLIT.in":
            s["to"] = "T101.in"
        if s["id"] == "5":
            s["from"] = "T101.distillate"
        if s["id"] == "6":
            s["from"] = "T101.bottoms"
    if solver:
        f["solver"].update(solver)
    return r


RUNS = [("h01-plant-t101rigorous-N80-fs40-paperspecs", plant(), "whole plant, rigorous T-101 (paper's specs), else c03a")]


def report(rid):
    p = H / "results-chepta-939ec66" / f"{rid}.output.json"
    if not p.exists():
        return
    r = json.loads(p.read_text())
    print("  ", r.get("outcome"), (r.get("value") or {}).get("status") if isinstance(r.get("value"), dict) else None, flush=True)
    if r.get("outcome") != "ok":
        return
    st = r["value"]["streams"]
    for sid in ("7", "10", "12", "5"):
        fl = st[sid]["flow_kmol_h"]
        print(f"   {sid}: " + " ".join(f"{k[:6]} {v:.3f}" for k, v in fl.items()), f"T {st[sid]['T_K']:.1f}", flush=True)


def plant_wrec(wrec=0.999):
    """h02: as h01, with T-102 given the water recovery to the distillate (0.999, k02) in place of c03a's bottoms
    524.82 kmol/h. Why: in h01 the fixed bottoms let water into recycle 12 (k01: 0.61 kmol/h water in T-102's bottoms
    on the paper's stream 5), and the tears drifted, -0.084 kmol/h acid and +0.084 water per pass, for 400 passes."""
    r = plant()
    for b in r["input"]["flowsheet"]["blocks"]:
        if b["id"] == "T102":
            b["spec"].pop("bottoms_kmol_h", None)
            b["spec"]["specifications"] = [{"kind": "recovery", "product": "distillate", "component": "water", "value": wrec}]
    return r


RUNS.append(("h02-plant-t101rigorous-t102wrec0.999", plant_wrec(), "whole plant, rigorous T-101, T-102 water recovery 0.999"))


def plant_ratios(wrec=0.999):
    """h03: as h02, with T-101 set by its reflux ratio 13.78 and boil-up ratio 29.34 (g06/g07, not paper values) in
    place of the paper's purity and recovery, so that the product's purity and flow are predicted (pass criteria,
    item 3: a column specification equal to a paper value is not agreement)."""
    r = plant_wrec(wrec)
    for b in r["input"]["flowsheet"]["blocks"]:
        if b["id"] == "T101":
            b["spec"]["specifications"] = []
            b["spec"]["reflux_ratio"] = 13.780458459471042
            b["spec"]["boilup_ratio"] = 29.34245288713444
    return r


RUNS.append(("h03-plant-t101ratios-t102wrec0.999", plant_ratios(), "whole plant, T-101 by reflux + boil-up ratio, T-102 water recovery 0.999"))
