"""Comparison for Turn 7: ../chepta-939ec66/compare.py's tables and tolerances, applied to this folder's runs. The
stabiliser column's own duties are added to the heating and cooling utility sums (PREDECLARED sums all heaters,
reboilers, coolers and condensers); 'Reboiler duty' stays the benzene column's, as the paper's.
python3 -B cmp7.py                writes results/comparison.json and prints the tables"""
import importlib.util, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
OLD = H.parent / "chepta-939ec66"
sys.path.insert(0, str(OLD))
import compare as c5
GJ_H = 3.6


def load(rid, base=H):
    return json.loads((base / "results" / f"{rid}.output.json").read_text())


def quantities(d):
    q = c5.quantities(d)
    st = d["value"]["blocks"].get("STAB")
    if st:
        q["stab_reboiler_kW"], q["stab_condenser_kW"] = st["state"]["reboiler_kW"], st["state"]["condenser_kW"]
        q["heating"] += q["stab_reboiler_kW"] / 1000 * GJ_H; q["cooling"] += q["stab_condenser_kW"] / 1000 * GJ_H
    return q


def benzene(d):
    s = d["value"]["streams"]; f = lambda k, c="benzene": s[k]["flow_kmol_h"].get(c, 0.0) if k in s else 0.0
    made = f("9") - f("rin")
    out = {"made": made, "column_top_or_drum": f("stv"), "purge_or_retentate": f("prg") + f("29"), "second_flash_gas": f("17"),
           "fuel_gas": f("16"), "product": f("15"), "toluene_in_feed_1": f("1", "toluene"),
           "methane_in_product": f("15", "methane"), "methane_in_column_feed": f("10", "methane"),
           "hydrogen_in_product": f("15", "hydrogen"), "toluene_lost_fuel_gas": f("16", "toluene")}
    out["closure"] = made - out["fuel_gas"] - out["product"]
    return out


def criterion1(rid, base=H):
    s = json.loads((base / "results" / f"{rid}.summary.json").read_text())
    w = (s.get("balance") or {}).get("warnings") or []
    cols = {k: v.get("converged") for k, v in (s.get("columns") or {}).items()} if isinstance(s.get("columns"), dict) else s.get("columns")
    ds, lo = s.get("design_specs") or [], s.get("loops") or []
    e = s["which"]["engine"]
    return {"outcome": s.get("outcome"), "status": s.get("status"), "no_BALANCE": not any(x.get("code") == "BALANCE" for x in w),
            "loops": [(l["tears"], l["last_change"], l["tolerance"]) for l in lo], "loops_ok": all(l["last_change"] <= l["tolerance"] for l in lo),
            "design_specs": [(x["id"], x["varied"]["value"], x["target"]["reached"], x["met"]) for x in ds], "design_specs_met": all(x["met"] for x in ds),
            "columns": cols, "commit": e["commit"], "local_changes": e["local_changes"], "total_s": (s.get("timing") or {}).get("total_s")}


if __name__ == "__main__":
    out = []
    for table, runs in {"conv": ["s05-conv-R0.5-spec", "s02-conv-R1", "s03-conv-R2", "s04-conv-R5", "n11-conv-R0.5-N6", "n12-conv-R0.5-N8", "n13-conv-R0.5-N12", "n14-conv-R0.5-N15"],
                        "mem5": ["m06-mem5-R0.5-start", "m03-mem5-R1-check", "n06-mem5-R0.5-100c-start"], "mem10": ["m05-mem10-R0.5-start", "m04-mem10-R1-check", "n03-mem10-R0.5-100c-start"]}.items():
        for rid in runs:
            if not (H / "results" / f"{rid}.output.json").exists(): continue
            d = load(rid)
            if d.get("outcome") != "ok": print(rid, d["outcome"], d["error"]["message"][:300]); continue
            q = quantities(d); rows = c5.compare(table, q)
            out.append({"run": rid, "table": table, "criterion1": criterion1(rid), "rows": rows, "benzene": benzene(d), "quantities": q})
            r = out[-1]
            print("\n##", rid, json.dumps(r["criterion1"]))
            print("misses:", [(x["quantity"], x["deviation"]) for x in rows if x["within"] is False])
            if "-v" in sys.argv:
                for x in rows: print(f"  {x['quantity'][:46]:46} {x['paper']:>10.6g} {x['ours']:>12.6g} {x['deviation']:>15} {x['within']}")
            print({k: round(v, 6) for k, v in r["benzene"].items()}, "stab duties", q["stab_condenser_kW"], q["stab_reboiler_kW"])
    (H / "results" / "comparison.json").write_text(json.dumps(out, indent=1) + "\n")
