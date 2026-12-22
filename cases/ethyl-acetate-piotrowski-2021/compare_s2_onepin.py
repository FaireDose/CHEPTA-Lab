#!/usr/bin/env python3
"""One-pin comparison of plant S2 (Piotrowski & Kubica 2021) against the paper, for the PASS_CRITERIA ethyl acetate row.

Takes the SAME request run on two engines (saved results folders), computes every compared quantity from each saved
output, and writes results-chepta-939ec66/comparison-onepin.json. No CHEPTA call. Differences are CHEPTA minus paper.
Mass fractions from CHEPTA's component flows and molar masses from results-chepta-0.6.2/info-*.output.json (the same
molar masses for both engines, so the table shows only the solver difference; CHEPTA's component list in each output
is checked to be the same).
Tolerances (reports/lab-turn3/PASS_CRITERIA.md, ethyl acetate row): product 16 flow +-2 %, purity +-0.10 points (mass %),
plant streams +-5 %, column and reactor duties +-10 %.
  python3 cases/ethyl-acetate-piotrowski-2021/compare_s2_onepin.py
"""
import json
from pathlib import Path

import compare_s2 as C1
import compare_s2_062 as C2

H = Path(__file__).resolve().parent
RUN = "new-plant-dsinit-dist260"
PINS = {"0.6.4": H / "results-chepta-0.6.4", "939ec66": H / "results-chepta-939ec66"}
MW = C2.mw()
IDS = C1.IDS
TOL = {"p16_flow": 0.02, "p16_purity_points": 0.10, "stream": 0.05, "duty": 0.10}
BIG = {"KREA 4", "SCDS 11 condenser", "SCDS 11 reboiler", "SCDS 15 condenser", "SCDS 15 reboiler"}


def load(pin):
    R = PINS[pin]
    res = json.loads((R / f"{RUN}.output.json").read_text())
    req = json.loads((R / f"{RUN}.request.json").read_text())
    summ = json.loads((R / f"{RUN}.summary.json").read_text())
    return res, req, summ


def main():
    out = {"run": RUN, "tolerances": TOL, "pins": {}}
    runs = {}
    for pin in PINS:
        res, req, summ = load(pin)
        runs[pin] = C2.compare_run(res, req, MW)
        out["pins"][pin] = {"outcome": res["outcome"], "which": summ.get("which"), "balance_warnings": (summ.get("balance") or {}).get("warnings"),
                            "loops": summ.get("loops"), "components": res["value"]["components"],
                            "range_warnings": len(summ.get("range_warnings") or []), "extrapolations": len(res["value"].get("extrapolations", []))}
    st = {pin: {r["stream"]: r for r in runs[pin]["streams"]} for pin in runs}
    du = {pin: {d["block"]: d for d in runs[pin]["duties"]} for pin in runs}
    rows = []
    for n in sorted(st["0.6.4"]):
        a, b = st["0.6.4"][n], st["939ec66"][n]
        rows.append({"stream": n, "paper_kg_h": a["paper"]["kg_h"], "kg_h_064": a["chepta"]["kg_h"], "rel_064": a["rel_kg_h"],
                     "kg_h_939": b["chepta"]["kg_h"], "rel_939": b["rel_kg_h"], "within_064": abs(a["rel_kg_h"]) <= (TOL["p16_flow"] if n == 16 else TOL["stream"]),
                     "within_939": abs(b["rel_kg_h"]) <= (TOL["p16_flow"] if n == 16 else TOL["stream"]),
                     "mass_pct_064": a["chepta"]["mass_pct"], "mass_pct_939": b["chepta"]["mass_pct"], "mass_pct_paper": a["paper"]["mass_pct"]})
    drows = []
    for k in du["0.6.4"]:
        a, b = du["0.6.4"][k], du["939ec66"][k]
        drows.append({"block": k, "paper_kW": a["paper_kW"], "kW_064": a["chepta_kW"], "rel_064": a["rel"], "kW_939": b["chepta_kW"], "rel_939": b["rel"],
                      "tolerance_applies": k in BIG, "within_064": None if a["rel"] is None else abs(a["rel"]) <= TOL["duty"], "within_939": None if b["rel"] is None else abs(b["rel"]) <= TOL["duty"]})
    out["streams"], out["duties"] = rows, drows
    (PINS["939ec66"] / "comparison-onepin.json").write_text(json.dumps(out, indent=1) + "\n")
    for pin in PINS:
        print(pin, json.dumps(out["pins"][pin]["which"]), out["pins"][pin]["outcome"], "bal", out["pins"][pin]["balance_warnings"], "loops", [(l.get("id"), l.get("last_change"), l.get("tolerance")) for l in (out["pins"][pin]["loops"] or [])])
    print("streams: S  paper kg/h | 0.6.4 kg/h rel ok | 939 kg/h rel ok")
    for r in rows:
        print(f"S{r['stream']:<3d}{r['paper_kg_h']:9.0f} | {r['kg_h_064']:9.0f} {100*r['rel_064']:+6.2f}% {'Y' if r['within_064'] else 'N'} | {r['kg_h_939']:9.0f} {100*r['rel_939']:+6.2f}% {'Y' if r['within_939'] else 'N'}")
    print("product 16 mass %  paper / 0.6.4 / 939")
    for c in IDS:
        print(f"  {c:14s} {rows[[r['stream'] for r in rows].index(16)]['mass_pct_paper'][c]:7.3f} {st['0.6.4'][16]['chepta']['mass_pct'][c]:8.4f} {st['939ec66'][16]['chepta']['mass_pct'][c]:8.4f}")
    print("duties")
    for d in drows:
        print(f"  {d['block']:20s}{d['paper_kW']:9.1f} | {d['kW_064']:9.1f} {100*(d['rel_064'] or 0):+6.1f}% | {d['kW_939']:9.1f} {100*(d['rel_939'] or 0):+6.1f}% {'(tol)' if d['tolerance_applies'] else ''}")


if __name__ == "__main__":
    main()
