#!/usr/bin/env python3
"""Read every kept run and write results-chepta-73ed65a/run-manifest.json and results.json. Fails if any run is not on the pin."""
import hashlib, json
from pathlib import Path
R = Path(__file__).resolve().parent / "results-chepta-73ed65a"
PIN = "73ed65a2c46416a53b86f3cba59f10456d488d5a"
MW = {"ethanol": 46.06844, "water": 18.01528, "ethyl-acetate": 88.10512, "acetic-acid": 60.052}  # only for mass shares
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
wall = {l.split()[0]: int(l.split("wall_s=")[1]) for l in (R / "run-log.txt").read_text().splitlines()}
man, res = [], {}
for q in sorted(R.glob("*.request.json")):
    i = q.name[:-len(".request.json")]
    o = json.loads((R / f"{i}.output.json").read_text()); s = json.loads((R / f"{i}.summary.json").read_text())
    e = s["which"]["engine"]
    assert e["commit"] == PIN and e["local_changes"] is False, i
    man.append({"id": i, "commit": e["commit"], "local_changes": e["local_changes"], "outcome": o["outcome"], "status": o["run"]["status"],
                "error_code": (o.get("error") or {}).get("code"), "error_message": (o.get("error") or {}).get("message"),
                "elapsed_ms": o["run"]["elapsed_ms"], "wall_s": wall[i], "input_hash": s["which"]["input_hash"],
                "databank_hash": s["which"]["databank_hash"], "request_sha256": sha(q), "output_sha256": sha(R / f"{i}.output.json")})
    fin = (o.get("value") or {}).get("blocks")
    if not isinstance(fin, dict) or "FIN" not in fin:
        continue
    st, c = o["value"]["streams"], fin["FIN"]; d = c["profile"][0]
    kg = {n: {k: v * MW[k] for k, v in st[n]["flow_kmol_h"].items()} for n in ("SPROD", "SWL")}
    res[i] = {"product_kg_h": st["SPROD"]["mass_kg_h"], "product_mass_pct": {k: 100 * v / st["SPROD"]["mass_kg_h"] for k, v in kg["SPROD"].items()},
              "distillate_kg_h": kg["SWL"], "condenser_kW": c["state"]["condenser_kW"], "reboiler_kW": c["state"]["reboiler_kW"],
              "two_liquid_stages": c["state"]["two_liquid_stages"], "condensate_T_K": d["T_K"],
              "condensate_one_liquid_x": None if d["liquids"] else d["x"], "decanter_layers": d["liquids"],
              "balance_warnings": s["balance"]["warnings"], "range_warnings": s["range_warnings"]["flowsheet"]}
(R / "run-manifest.json").write_text(json.dumps({"engine": "CHEPTA built from source (git clone, npm ci, npm run build)", "node": __import__("subprocess").run(["node", "-v"], capture_output=True, text=True).stdout.strip(),
    "command": "node bin/chepta.mjs request --time-ms 3600000 --summary --out X.output.json X.request.json > X.summary.json", "timing_note": "up to 4 runs shared 4 cores", "runs": man}, indent=1) + "\n")
(R / "results.json").write_text(json.dumps(res, indent=1) + "\n")
for i, r in res.items():
    x = r["condensate_one_liquid_x"]
    print(i, round(r["product_kg_h"], 1), {k: round(v, 4) for k, v in r["product_mass_pct"].items()}, round(r["condenser_kW"], 1), round(r["reboiler_kW"], 1), "one-liquid x_w=%.4f" % x["water"] if x else "two liquids x_w light=%.4f" % r["decanter_layers"]["light"]["x"]["water"], round(r["condensate_T_K"] - 273.15, 2), r["balance_warnings"])
print(len(man), "runs")
