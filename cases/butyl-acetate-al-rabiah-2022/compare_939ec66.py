#!/usr/bin/env python3
"""Judge a whole-plant result on CHEPTA 939ec66 against the approved pass criteria
(reports/lab-turn3/PASS_CRITERIA.md: section 1, criterion 1 read from CHEPTA's own fields; the butyl acetate row of
section 2 for the compared quantities and tolerances). Paper values: Table 7 p.14 (streams.json); duties derived from
Table 7 in this case's audit (README, "What the audit found"; the paper prints none).
  python3 compare_939ec66.py results-chepta-939ec66/<run>.output.json [--md]"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
MW = {"1-butanol": 74.1216, "acetic-acid": 60.052, "n-butyl-acetate": 116.158, "water": 18.0153, "bdo": 90.121}
paper = {s["id"]: s for s in json.loads((H / "streams.json").read_text())["streams"]}


def frac(fl, c, mass=False):
    w = {k: v * (MW[k] if mass else 1) for k, v in fl.items()}
    t = sum(w.values())
    return w[c] / t if t else float("nan")


def main(path, md=False):
    r = json.loads(Path(path).read_text())
    out = {"run": Path(path).name, "criterion_1": {}, "compared": []}
    c1 = out["criterion_1"]
    # criterion 1 from CHEPTA's own summary (chepta request --summary), as the pass criteria say
    sm = json.loads(Path(str(path).replace(".output.json", ".summary.json")).read_text())
    c1["engine"] = sm["which"]["engine"]
    c1["input_hash"], c1["databank_hash"] = sm["which"].get("input_hash"), sm["which"].get("databank_hash")
    c1["outcome"], c1["status"] = sm.get("outcome"), sm.get("status")
    if sm.get("outcome") != "ok":
        c1["error"] = (sm.get("error") or {}).get("code") if isinstance(sm.get("error"), dict) else sm.get("error")
        c1["closed"] = False
        print(json.dumps(out, indent=1))
        return out
    bal = sm.get("balance") or {}
    c1["balance"] = {k: bal.get(k) for k in ("material_kmol_h", "balance_tolerance", "balance_limit_kmol_h")}
    c1["balance_BALANCE_warnings"] = [w for w in (bal.get("warnings") or []) if isinstance(w, dict) and w.get("code") == "BALANCE"]
    c1["loops"] = [{"tears": l.get("tears"), "iterations": l.get("iterations"), "last_change": l.get("last_change"),
                    "tolerance": l.get("tolerance"), "ok": (l.get("last_change") is not None and l.get("tolerance") is not None and l["last_change"] <= l["tolerance"])}
                   for l in (sm.get("loops") or [])]
    c1["columns"] = {k: {"converged": c.get("converged"), "specs_met": [x.get("met") for x in (c.get("specifications") or [])]} for k, c in (sm.get("columns") or {}).items()}
    c1["design_specs"] = [d.get("met") for d in (sm.get("design_specs") or [])]
    r = json.loads(Path(path).read_text())
    v = r["value"]
    c1["stand_in"] = any(b.get("type") == "separator" for b in v.get("blocks", {}).values())
    c1["closed"] = (c1["status"] == "done" and not c1["balance_BALANCE_warnings"] and all(l["ok"] for l in c1["loops"])
                    and all(c["converged"] and all(c["specs_met"]) for c in c1["columns"].values())
                    and all(c1["design_specs"]) and not c1["stand_in"])
    st, bl = v["streams"], v["blocks"]

    def add(q, paper_v, sim, tol, kind, note=""):
        dev = sim - paper_v
        if kind == "rel":
            ok = abs(dev) <= tol * abs(paper_v)
            dtxt = f"{100 * dev / paper_v:+.2f} %"
            ttxt = f"±{tol * 100:g} %"
        elif kind == "abs":
            ok = abs(dev) <= tol
            dtxt = f"{dev:+.4f}"
            ttxt = f"±{tol:g}"
        else:
            ok, dtxt, ttxt = None, f"{dev:+.4f}", "reported (no tolerance set)"
        out["compared"].append({"quantity": q, "paper": paper_v, "chepta": sim, "deviation": dtxt, "tolerance": ttxt,
                                "within": ok, "note": note})

    p7 = paper["7"]["kmol_h"]
    s7 = st["7"]["flow_kmol_h"]
    add("product stream 6/7 flow, kmol/h (Table 7)", sum(p7.values()), sum(s7.values()), 0.02, "rel")
    add("product ester purity, mol % (Table 7 stream 7)", 100 * frac(p7, "n-butyl-acetate"), 100 * frac(s7, "n-butyl-acetate"), 0.10, "abs")
    add("acid in product, wt % (Table 7 stream 7)", 100 * frac(p7, "acetic-acid", True), 100 * frac(s7, "acetic-acid", True), None, "none")
    p10, s10 = paper["10"]["kmol_h"], st["10"]["flow_kmol_h"]
    add("wastewater 10 water, mole fraction (Table 7)", frac(p10, "water"), frac(s10, "water"), 0.005, "abs")
    p12, s12 = paper["12"]["kmol_h"], st["12"]["flow_kmol_h"]
    add("recycle 12 total, kmol/h (Table 7)", sum(p12.values()), sum(s12.values()), 0.05, "rel")
    for c in ("1-butanol", "acetic-acid"):
        add(f"recycle 12 {c}, kmol/h (Table 7)", p12[c], s12[c], 0.05, "rel", "component of the recycle (shown; the criterion is the stream)")
    duties = [("E-101 duty, kW (derived from Table 7)", -998, bl["E101"]["duty_kW"]),
              ("E-102 duty, kW (derived from Table 7)", -6143, bl["E102"]["duty_kW"]),
              ("T-101 net duty, kW (derived from Table 7)", 2692, bl["T101"]["duty_kW"]),
              ("T-102 net duty, kW (derived, cooled solvent)", 2897, bl["T102"]["duty_kW"]),
              ("T-103 net duty, kW (derived from Table 7)", 1245, bl["T103"]["duty_kW"])]
    for q, pv, sv in duties:
        add(q, pv, sv, 0.10, "rel")
    out["t101_state"] = {k: bl["T101"]["state"].get(k) for k in ("reflux_ratio", "boilup_ratio", "condenser_kW", "reboiler_kW", "T_bottoms_K")}
    out["streams"] = {k: {"flow_kmol_h": {a: round(b, 4) for a, b in st[k]["flow_kmol_h"].items()}, "T_K": round(st[k]["T_K"], 2)} for k in ("4", "5", "6", "7", "10", "12", "14")}
    print(json.dumps(out, indent=1))
    if md:
        print("\n| Quantity | Paper | CHEPTA | Deviation | Tolerance | Within |\n|---|---:|---:|---:|---|---|")
        for q in out["compared"]:
            print(f"| {q['quantity']} | {q['paper']:.4g} | {q['chepta']:.4g} | {q['deviation']} | {q['tolerance']} | {'yes' if q['within'] else ('n/a' if q['within'] is None else '**no**')} |")
    return out


if __name__ == "__main__":
    main(sys.argv[1], "--md" in sys.argv)
