#!/usr/bin/env python3
"""Read every kept run and write results-chepta-73ed65a/run-manifest.json and results.json (single-column runs), and, when a
closed plant converged, closed-vs-base.json. Fails if any finished run is not on the pin."""
import hashlib, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parent / "results-chepta-73ed65a"
BASE = R.parent.parent / "results-chepta-73ed65a" / "new-plant-dsinit-dist260.output.json"
PIN = "73ed65a2c46416a53b86f3cba59f10456d488d5a"
MW = {"ethanol": 46.06844, "water": 18.01528, "ethyl-acetate": 88.10512, "acetic-acid": 60.052}  # only for mass shares
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def kg(s):
    return {k: v * MW[k] for k, v in s["flow_kmol_h"].items()}


def pct(s):
    k = kg(s); t = sum(k.values())
    return {a: 100 * b / t for a, b in k.items()}


def finishing(o):
    """What the finishing column did, for either design."""
    st, bl = o["value"]["streams"], o["value"]["blocks"]
    f = bl["FIN"]["state"]
    r = {"product_kg_h": sum(kg(st["SPROD"]).values()), "product_mass_pct": pct(st["SPROD"]), "product_kg_h_by_component": kg(st["SPROD"]),
         "water_layer_kg_h": kg(st["SWL"]), "reboiler_kW": f["reboiler_kW"], "boilup_ratio": f.get("boilup_ratio")}
    if "DEC" in bl:
        r |= {"condenser_kW": -bl["COND"]["duty_kW"], "cooler_kW": -bl["COOL"]["duty_kW"], "decanter_duty_kW": bl["DEC"]["duty_kW"],
              "decanter_T_K": bl["DEC"]["state"]["T_K"], "decanter_sets": bl["DEC"]["state"]["sets"],
              "ester_layer_kmol_h": st["SEL"]["F_kmol_h"], "ester_layer_x": dict(zip(MW, st["SEL"]["z"])), "water_layer_x": dict(zip(MW, st["SWL"]["z"])),
              "top_vapour_x": dict(zip(MW, st["SV"]["z"]))}
        assert r["water_layer_x"]["water"] > 0.9 > 0.5 > r["ester_layer_x"]["water"], "decanter outlets swapped"
    else:
        d = bl["FIN"]["profile"][0]
        r |= {"condenser_kW": f["condenser_kW"], "condensate_T_K": d["T_K"], "layers": d["liquids"],
              "condensate_one_liquid_x": None if d["liquids"] else d["x"]}
    r["warning_codes"] = {b: [w.get("code") for w in v["warnings"]] for b, v in bl.items() if v.get("warnings")}
    return r


wall = {l.split()[0]: int(l.split("wall_s=")[1]) for l in (R / "run-log.txt").read_text().splitlines()}
man, res, cmp = [], {}, {}
for q in sorted(R.glob("*.request.json")):
    i = q.name[:-len(".request.json")]
    if i not in wall:
        print(i, "NOT FINISHED"); continue
    o = json.loads((R / f"{i}.output.json").read_text()); s = json.loads((R / f"{i}.summary.json").read_text())
    e = s["which"]["engine"]
    assert e["commit"] == PIN and e["local_changes"] is False, i
    man.append({"id": i, "commit": e["commit"], "local_changes": e["local_changes"], "outcome": o["outcome"], "status": o["run"]["status"],
                "error_code": (o.get("error") or {}).get("code"), "error_message": (o.get("error") or {}).get("message"),
                "elapsed_ms": o["run"]["elapsed_ms"], "wall_s": wall[i], "input_hash": s["which"]["input_hash"], "databank_hash": s["which"]["databank_hash"],
                "loops": s.get("loops"), "balance_warnings": (s.get("balance") or {}).get("warnings"), "request_sha256": sha(q), "output_sha256": sha(R / f"{i}.output.json")})
    b = (o.get("value") or {}).get("blocks")
    if not isinstance(b, dict) or "FIN" not in b:
        continue
    res[i] = finishing(o)
    if i.startswith("closed"):
        a = json.loads(BASE.read_text())["value"]; v = o["value"]; c = {"streams": {}, "duties_kW": {}}
        for n in a["streams"]:
            x, y = a["streams"][n], v["streams"][n]; t0, t1 = sum(kg(x).values()), sum(kg(y).values())
            c["streams"][n] = {"base_kg_h": t0, "now_kg_h": t1, "change_pct": 100 * (t1 / t0 - 1), "base_by_component": kg(x), "now_by_component": kg(y)}
        for n in ("KREA4", "SCDS11", "SCDS15"):
            for k in (["reboiler_kW", "condenser_kW"] if n != "KREA4" else ["duty"]):
                f = lambda z: z["blocks"][n]["duty_kW"] if k == "duty" else z["blocks"][n]["state"][k]
                c["duties_kW"][f"{n} {k}"] = {"base": f(a), "now": f(v), "change_pct": 100 * (f(v) / f(a) - 1)}
        cmp[i] = c
node = subprocess.run(["node", "-v"], capture_output=True, text=True).stdout.strip()
(R / "run-manifest.json").write_text(json.dumps({"engine": "CHEPTA built from source (git clone, npm ci, npm run build)", "node": node,
    "command": "node bin/chepta.mjs request --time-ms 3600000 --summary --out X.output.json X.request.json > X.summary.json",
    "timing_note": "up to 4 runs shared 4 cores", "runs": man}, indent=1) + "\n")
(R / "results.json").write_text(json.dumps(res, indent=1) + "\n")
if cmp:
    (R / "closed-vs-base.json").write_text(json.dumps(cmp, indent=1) + "\n")
for i, r in res.items():
    print(f"{i:36s} {r['product_kg_h']:9.1f} ester {r['product_mass_pct']['ethyl-acetate']:.4f} water {r['product_mass_pct']['water']:.4f} EtOH {r['product_mass_pct'].get('ethanol', 0):.4f} reb {r['reboiler_kW']:.0f} cond {r['condenser_kW']:.0f} cool {r.get('cooler_kW', 0):.0f}", r["warning_codes"])
for i, c in cmp.items():
    for n, x in {**c["streams"], **c["duties_kW"]}.items():
        print(i, n, *(round(x[k], 2) for k in x if not isinstance(x[k], dict)))
print(len(man), "finished runs")
