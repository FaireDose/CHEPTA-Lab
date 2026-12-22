"""Markdown tables for COMPARISON.md: Turn 7 beside the Turn 5 verdict run and the ideal separator.
python3 -B tables.py"""
from cmp7 import c5, load, quantities, benzene, H, OLD
SETS = [("conv", "c04-conv-A-90-125", "p01-conv-SEP", "s05-conv-R0.5-spec"),
        ("mem5", "m01-mem5-A", "p12-mem5-SEP-ch4", "m06-mem5-R0.5-start"),
        ("mem10", "m03-mem10-A-g140", "p22-mem10-SEP-ch4", "m05-mem10-R0.5-start")]
fmt = lambda x: f"{x:.6g}"
m = lambda s: s.replace("-", "−")
for t, a, p, n in SETS:
    A, P, N = (c5.compare(t, quantities(load(r, b))) for r, b in ((a, OLD), (p, OLD), (n, H)))
    print(f"\n| Quantity | Paper | Tolerance | **With Lab's column** `{n}` | Deviation | Within | Turn 5 verdict run `{a.split('-')[0]}` | Ideal separator `{p.split('-')[0]}` |\n|---|---|---|---|---|---|---|---|")
    for x, y, z in zip(A, P, N):
        w = {None: "reported", True: "yes", False: "**no**"}[z["within"]]
        print(f"| {z['quantity']} | {fmt(z['paper'])} | {z['tolerance']} | {fmt(z['ours'])} | {m(z['deviation'])} | {w} | {m(x['deviation'])}{' (miss)' if x['within'] is False else ''} | {m(y['deviation'])}{' (miss)' if y['within'] is False else ''} |")
print("\n| | " + " | ".join(n for *_, n in SETS) + " |\n|---|---|---|---|")
B = [benzene(load(n)) for *_, n in SETS]; Q = [quantities(load(n)) for *_, n in SETS]
for k in B[0]:
    print(f"| {k} | " + " | ".join(f"{b[k]:.3g}" if 0 < abs(b[k]) < 1e-3 else f"{b[k]:.4f}" + (f" ({100*b[k]/b['made']:.3f} %)" if k in ('column_top_or_drum','purge_or_retentate','second_flash_gas','fuel_gas','product') else "") for b in B) + " |")
for k in ("stab_condenser_kW", "stab_reboiler_kW", "fresh_ch4"): print(f"| {k} | " + " | ".join(f"{q[k]:.2f}" for q in Q) + " |")
# methane balance of the membrane cases: fresh + made = fuel gas + product
for *_, n in SETS:
    s = load(n)["value"]["streams"]; f = lambda k: s[k]["flow_kmol_h"].get("methane", 0) if k in s else 0
    print(n, "CH4 fresh %.4f made %.4f retentate %.4f second flash %.4f column top %.4f fuel gas %.4f" % (f("3"), f("9") - f("rin"), f("29"), f("17"), f("stv"), f("16")))
