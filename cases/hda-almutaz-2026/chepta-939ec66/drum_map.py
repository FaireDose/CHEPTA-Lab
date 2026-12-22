"""Drum map: the conventional plant with the drum after the second flash at a fixed temperature (runs c10-c23) and at
the 0.01 kmol/h methane target (c04), read from the saved outputs. Prints one table row per run; writes nothing.
python3 -B drum_map.py"""
from compare import load, quantities, compare

RUNS = ["c10-conv-A-fixed60C", "c11-conv-A-fixed90C", "c12-conv-A-fixed110C", "c13-conv-A-fixed115C",
        "c14-conv-A-fixed118C", "c20-conv-A-fixed120C", "c21-conv-A-fixed122C", "c04-conv-A-90-125",
        "c22-conv-A-fixed124C", "c23-conv-A-fixed126C"]
print("| Run | Drum, °C | Methane left in the column feed, kmol/h | Benzene in the drum vapour, kmol/h | ... as a share of the benzene made "
      "| Benzene product | within ±2 % | Purity | within ±0.10 points |")
print("|---|---|---|---|---|---|---|---|---|")
for rid in RUNS:
    d = load(rid)
    if d.get("outcome") != "ok":
        print(f"| `{rid.split('-')[0]}` | {rid.split('fixed')[-1][:-1]} | no plant: `{d['outcome']}` | | | | | | |")
        continue
    s = d["value"]["streams"]
    bz = lambda k: s[k]["flow_kmol_h"]["benzene"]
    rows = {r["key"]: r for r in compare("conv", quantities(d))}
    f, p = rows["bz_flow"], rows["bz_purity"]
    yes = lambda r: "yes" if r["within"] else "**no**"
    print(f"| `{rid.split('-')[0]}` | {s['10']['T_K'] - 273.15:.1f} | {s['10']['flow_kmol_h']['methane']:.4f} | {bz('stv'):.2f} "
          f"| {100 * bz('stv') / (bz('9') - bz('rin')):.2f} % | {f['deviation']} | {yes(f)} | {p['deviation']} | {yes(p)} |")
