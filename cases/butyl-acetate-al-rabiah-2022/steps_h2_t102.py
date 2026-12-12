"""T-102 alone (localise before the loop, solving-simulations skill) on the paper's stream 5 (Table 7) and the paper's
solvent 440.3 kmol/h at 303.2 K (as b20 on 0.6.4), with c03a's settings (40 stages, solvent on 4, feed on 30, reflux
0.3, VLL, 142 kPa), on CHEPTA 939ec66. k01: c03a's bottoms 524.82 kmol/h. k02/k03: water recovery to the distillate
0.999 / 0.9999 in place of the bottoms flow (paper stream 10 water 99.9 of stream 5's 99.9, Table 7)."""
import copy
import json
from pathlib import Path

H = Path(__file__).resolve().parent
BASE = json.loads((H / "results-chepta-0.6.4" / "b20-t102-paper5-N40-fs30-R0.3-D100.9.request.json").read_text())


def t102(B=None, wrec=None):
    r = copy.deepcopy(BASE)
    for b in r["input"]["flowsheet"]["blocks"]:
        if b["id"] == "T102":
            b["spec"].pop("distillate_kmol_h", None)
            if B is not None:
                b["spec"]["bottoms_kmol_h"] = B
            if wrec is not None:
                b["spec"]["specifications"] = [{"kind": "recovery", "product": "distillate", "component": "water", "value": wrec}]
    return r


RUNS = [("k01-t102-paper5-B524.82", t102(B=524.82), "T-102 alone, c03a's bottoms flow"),
        ("k02-t102-paper5-wrec0.999", t102(wrec=0.999), "T-102 alone, water recovery to distillate 0.999"),
        ("k03-t102-paper5-wrec0.9999", t102(wrec=0.9999), "T-102 alone, water recovery to distillate 0.9999")]


def report(rid):
    p = H / "results-chepta-939ec66" / f"{rid}.output.json"
    if not p.exists():
        return
    r = json.loads(p.read_text())
    if r.get("outcome") != "ok":
        return
    st = r["value"]["streams"]
    for sid in ("10", "11"):
        fl = st[sid]["flow_kmol_h"]
        print(f"   {sid}: " + " ".join(f"{k[:6]} {v:.3f}" for k, v in fl.items()), flush=True)
