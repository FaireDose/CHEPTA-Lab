"""Compare a run with the paper on PREDECLARED.md's quantities and tolerances (tables 'Compared quantities').
python3 compare.py conv <run id> | mem5 <run id> | mem10 <run id>   (--json for a machine-readable row list)
Paper values: ../streams.json and ../equipment.json carry the locators; repeated here as numbers only."""
import json, sys
from show import load

GJ_H = 3.6  # GJ/h per MW

CONV = [  # (key, label, paper, tol, kind)  kind: rel (fraction), pts (percentage points of a fraction), K
    ("bz_flow", "Benzene product flow (15), benzene kmol/h", 105.079, 0.02, "rel"),
    ("bz_purity", "Benzene product purity (mole fraction)", 0.9962, 0.10, "pts"),
    ("fuel", "Fuel gas (16) kmol/h", 304.219, 0.05, "rel"),
    ("fuel_h2", "H2 in fuel gas kmol/h", 178.010, 0.05, "rel"),
    ("s5", "Stream 5 total kmol/h", 758.9, 0.05, "rel"),
    ("s7", "Stream 7 total kmol/h", 42.6, 0.05, "rel"),
    ("s8", "Stream 8 total kmol/h", 1101.0, 0.05, "rel"),
    ("s9", "Stream 9 total kmol/h", 1246.8, 0.05, "rel"),
    ("s11", "Stream 11 total kmol/h", 35.6, 0.05, "rel"),
    ("s18", "Stream 18 total kmol/h", 142.0, 0.05, "rel"),
    ("T9", "Reactor outlet T (9) C", 653.7, 3.0, "K"),
    ("power", "Compressor power kW", 41.91, 0.10, "rel"),
    ("reboiler", "Reboiler duty kW", 2336.31, 0.10, "rel"),
    ("heating", "Heating utility GJ/h (heaters, furnace, reboiler)", 51.67, 0.10, "rel"),
    ("cooling", "Cooling utility GJ/h (coolers, condenser)", 55.52, 0.10, "rel"),
    ("reflux", "Reflux ratio (computed)", 1.48676, 0.05, "rel"),
]
MEM5 = [
    ("fresh_h2", "Fresh H2 requirement kmol/h", 110.70, 0.05, "rel"),
    ("fuel", "Fuel-gas flow kmol/h", 125.244, 0.05, "rel"),
    ("fuel_h2", "H2 in fuel gas kmol/h", 1.815, 0.05, "rel"),
    ("memfeed", "Membrane feed flow kmol/h", 817.143, 0.05, "rel"),
    ("memfeed_x", "Membrane feed x_H2", 0.7980, 0.5, "pts"),
    ("perm", "Combined permeate flow kmol/h", 694.7504, 0.05, "rel"),
    ("perm_x", "Permeate x_H2", 0.93726, 0.5, "pts"),
    ("ret", "Retentate flow kmol/h", 122.3922, 0.05, "rel"),
    ("ret_x", "Retentate x_H2 (reported)", 0.00795, None, "pts"),
    ("rec", "Membrane H2 recovery", 0.9985, 0.5, "pts"),
    ("power", "Total compressor power kW", 1192.60, 0.10, "rel"),
    ("T9", "Reactor outlet T C", 679.5, 3.0, "K"),
    ("heating", "Heating utility GJ/h", 39.64, 0.10, "rel"),
    ("cooling", "Cooling utility GJ/h", 47.57, 0.10, "rel"),
    ("reboiler", "Reboiler duty kW", 2418.81, 0.10, "rel"),
    ("bz_purity", "Benzene purity", 0.9962, 0.10, "pts"),
]
# secondary, reported with no verdict: Table S3/S4 10-bar column (same tolerances shown for reading only)
MEM10 = [("fresh_h2", "Fresh H2 requirement kmol/h", 133.30, 0.05, "rel"), ("fuel", "Fuel-gas flow kmol/h", 147.851, 0.05, "rel"),
         ("fuel_h2", "H2 in fuel gas kmol/h", 24.421, 0.05, "rel"), ("memfeed", "Membrane feed flow kmol/h", 804.640, 0.05, "rel"),
         ("memfeed_x", "Membrane feed x_H2", 0.8104952, 0.5, "pts"), ("perm", "Permeate flow kmol/h", 659.5333, 0.05, "rel"),
         ("perm_x", "Permeate x_H2", 0.9530762, 0.5, "pts"), ("ret", "Retentate flow kmol/h", 145.1064, 0.05, "rel"),
         ("ret_x", "Retentate x_H2", 0.1624403, 0.5, "pts"), ("rec", "Membrane H2 recovery", 0.9638, 0.5, "pts"),
         ("power", "Total compressor power kW", 579.1, 0.10, "rel"), ("heating", "Heating utility GJ/h", 41.38, 0.10, "rel"),
         ("cooling", "Cooling utility GJ/h", 47.10, 0.10, "rel"), ("reboiler", "Reboiler duty kW", 2418.66, 0.10, "rel"),
         ("bz_purity", "Benzene purity", 0.9962, 0.10, "pts")]
TABLES = {"conv": CONV, "mem5": MEM5, "mem10": MEM10}


def quantities(d):
    v = d["value"]; ss = v["streams"]; bl = v["blocks"]
    f = lambda s, c: ss[s]["flow_kmol_h"].get(c, 0.0)
    col = bl["COL"]["state"]
    heat, cool = 0.0, 0.0
    for b, x in bl.items():
        if x["type"] == "heater":
            (heat := heat + x["duty_kW"]) if x["duty_kW"] > 0 else (cool := cool - x["duty_kW"])
        if x["type"] == "flash" and abs(x["duty_kW"]) > 1e-6:   # B2's cold flash V4 (38 C)
            (heat := heat + x["duty_kW"]) if x["duty_kW"] > 0 else (cool := cool - x["duty_kW"])
    heat += col["reboiler_kW"]; cool += col["condenser_kW"]
    q = {"bz_flow": f("15", "benzene"), "bz_purity": f("15", "benzene") / ss["15"]["F_kmol_h"],
         "bz_total": ss["15"]["F_kmol_h"], "fuel": ss["16"]["F_kmol_h"], "fuel_h2": f("16", "hydrogen"),
         "T9": ss["9"]["T_K"] - 273.15, "reboiler": col["reboiler_kW"], "condenser": col["condenser_kW"], "reflux": col["R"],
         "heating": heat / 1000 * GJ_H, "cooling": cool / 1000 * GJ_H, "heating_kW": heat, "cooling_kW": cool,
         "T11": ss["11"]["T_K"] - 273.15, "fresh_h2": f("3", "hydrogen"), "fresh_ch4": f("3", "methane"),
         "power": sum(x["duty_kW"] for b, x in bl.items() if x["type"] == "compressor"),
         "ratio_rin": f("rin", "hydrogen") / f("rin", "toluene")}
    for s in ["5", "7", "8", "9", "11", "18", "10", "12"]:
        if s in ss:
            q["s" + s] = ss[s]["F_kmol_h"]
    if "32" in ss:
        q.update({"memfeed": ss["32"]["F_kmol_h"], "memfeed_x": f("32", "hydrogen") / ss["32"]["F_kmol_h"],
                  "perm": ss["30"]["F_kmol_h"], "perm_x": f("30", "hydrogen") / ss["30"]["F_kmol_h"],
                  "ret": ss["29"]["F_kmol_h"], "ret_x": f("29", "hydrogen") / ss["29"]["F_kmol_h"],
                  "rec": f("30", "hydrogen") / f("32", "hydrogen"), "mem_duty_kW": bl["MEM"]["duty_kW"],
                  "K1_kW": bl["K1"]["duty_kW"], "K2_kW": bl["K2"]["duty_kW"], "T30_out_C": ss["14"]["T_K"] - 273.15})
    return q


def compare(table, q):
    rows = []
    for key, label, paper, tol, kind in TABLES[table]:
        ours = q[key]
        if kind == "rel":
            dev = (ours - paper) / paper; ok = None if tol is None else abs(dev) <= tol; devs = f"{dev*100:+.2f} %"
        elif kind == "pts":
            dev = (ours - paper) * 100; ok = None if tol is None else abs(dev) <= tol; devs = f"{dev:+.3f} points"
        else:
            dev = ours - paper; ok = abs(dev) <= tol; devs = f"{dev:+.2f} K"
        tols = "reported" if tol is None else (f"±{tol*100:g} %" if kind == "rel" else (f"±{tol:g} points" if kind == "pts" else f"±{tol:g} K"))
        rows.append({"key": key, "quantity": label, "paper": paper, "ours": ours, "deviation": devs, "tolerance": tols,
                     "within": ok})
    return rows


def criterion1(rid):
    from pathlib import Path
    s = json.loads((Path(__file__).resolve().parent / "results" / f"{rid}.summary.json").read_text())
    d = load(rid)
    bal = (s.get("balance") or {}).get("warnings") or []
    loops = s.get("loops") or []
    ds = s.get("design_specs") or []
    return {"outcome": s.get("outcome"), "status": s.get("status"),
            "balance_warning": any(w.get("code") == "BALANCE" for w in bal) if isinstance(bal, list) else bool(bal),
            "loops_ok": all(l["last_change"] <= l["tolerance"] for l in loops),
            "loops": [(l["tears"], l["iterations"], l["last_change"], l["tolerance"]) for l in loops],
            "design_specs_met": all(x.get("met") for x in ds), "design_specs": [(x["id"], x["varied"]["value"], x["target"]["reached"]) for x in ds],
            "engine_commit": s["which"]["engine"]["commit"], "local_changes": s["which"]["engine"]["local_changes"],
            "input_hash": s["which"]["input_hash"], "databank_hash": s["which"]["databank_hash"],
            "range_warnings": (s.get("range_warnings") or {}).get("flowsheet"),
            "other_warnings": s.get("other_warnings")}


if __name__ == "__main__":
    table, rid = sys.argv[1], sys.argv[2]
    d = load(rid)
    if d.get("outcome") != "ok":
        print(rid, d.get("outcome"), (d.get("error") or {}).get("message", "")[:300]); sys.exit()
    q = quantities(d)
    rows = compare(table, q)
    if "--json" in sys.argv:
        print(json.dumps({"run": rid, "criterion1": criterion1(rid), "quantities": q, "rows": rows}, indent=1)); sys.exit()
    c1 = criterion1(rid)
    print(rid, {k: c1[k] for k in ("outcome", "status", "balance_warning", "loops_ok", "design_specs_met", "design_specs", "engine_commit", "local_changes", "input_hash")})
    for r in rows:
        flag = "" if r["within"] is None else ("ok" if r["within"] else "MISS")
        print(f"  {r['quantity'][:50]:50} paper {r['paper']:>10.5g} ours {r['ours']:>10.5g}  {r['deviation']:>15} {r['tolerance']:>12} {flag}")
    print("  extra:", {k: round(v, 4) for k, v in q.items() if k not in [r['key'] for r in rows]})
