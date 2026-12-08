#!/usr/bin/env python3
"""Compare a kept chepta 0.6.4 result with Table 7 (streams.json), stream by stream, and with the tolerances declared
before the runs (record.json comparisons_declared; DATASET_TABLE section 6):
product purity +-0.002 mole fraction; ester flow 1 %; T-101 distillate flows 2 % or 0.5 kmol/h; wastewater purity
+-0.003; recycle 12 within 5 %; bottoms temperatures 5 K; E-101 and E-102 duties 10 % (paper: derived -998, -6143 kW).
Rule G: every stream's total flow against the paper's, flagged at 10x larger or 10x smaller.

  python3 compare.py <run id> [--md]
"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
PAPER = {s["id"]: s for s in json.loads((H / "streams.json").read_text())["streams"]}
AB = {"1-butanol": "BuOH", "acetic-acid": "AA", "n-butyl-acetate": "BuAc", "water": "W", "bdo": "BDO"}
DUTY_PAPER = {"E101": -998.0, "E102": -6143.0}   # derived in STREAM_AUDIT.md (the paper prints none)


def comp(rid):
    d = json.loads((H / "results-chepta-0.6.4" / f"{rid}.output.json").read_text())
    S = d["value"]["streams"]
    rows, checks = [], []
    for sid, p in PAPER.items():
        if sid not in S:
            continue
        s = S[sid]
        Fp = sum(p["kmol_h"].values())
        Fc = s["F_kmol_h"]
        flag = ""
        if Fp > 0 and (Fc > 10 * Fp or Fc < Fp / 10):
            flag = "RULE G"
        cells = []
        for c, ab in AB.items():
            a, b = p["kmol_h"].get(c, 0.0), s["flow_kmol_h"].get(c, 0.0)
            if a > 1e-9 or b > 0.0005:
                cells.append(f"{ab} {a:g} / {b:.3f}")
        rows.append((sid, f"{p['T_K']} / {s['T_K']:.1f}", f"{Fp:.1f} / {Fc:.2f}", "; ".join(cells), flag))

    def x(sid, c, src):
        f = src[sid]["kmol_h"] if src is PAPER else src[sid]["flow_kmol_h"]
        return f.get(c, 0.0) / sum(f.values())

    def chk(name, paper, ours, tol, rel=False):
        diff = ours - paper
        ok = abs(diff) <= (tol * abs(paper) if rel else tol)
        checks.append((name, paper, ours, diff, f"{tol * 100:g} %" if rel else f"{tol:g}", "within" if ok else "OUTSIDE"))

    if "7" in S:
        chk("product 7, ester mole fraction", x("7", "n-butyl-acetate", PAPER), x("7", "n-butyl-acetate", S), 0.002)
        chk("product 7, ester flow kmol/h", 99.9, S["7"]["flow_kmol_h"].get("n-butyl-acetate", 0), 0.01, rel=True)
    if "10" in S:
        chk("wastewater 10, water mole fraction", x("10", "water", PAPER), x("10", "water", S), 0.003)
    if "12" in S:
        chk("recycle 12, total kmol/h", 85.7, S["12"]["F_kmol_h"], 0.05, rel=True)
    for sid in ("6", "11", "13"):
        if sid in S:
            chk(f"bottoms {sid}, T K", PAPER[sid]["T_K"], S[sid]["T_K"], 5.0)
    if "5" in S:
        for c in ("1-butanol", "acetic-acid", "water"):
            p = PAPER["5"]["kmol_h"][c]
            chk(f"T-101 top 5, {AB[c]} kmol/h", p, S["5"]["flow_kmol_h"].get(c, 0), max(0.02 * p, 0.5))
    for bid, pd in DUTY_PAPER.items():
        if bid in d["value"]["blocks"]:
            chk(f"{bid} duty kW (paper derived)", pd, d["value"]["blocks"][bid]["duty_kW"], 0.10, rel=True)
    return d, rows, checks


if __name__ == "__main__":
    rid = sys.argv[1]
    d, rows, checks = comp(rid)
    md = "--md" in sys.argv
    if md:
        print(f"Run `{rid}` (chepta 0.6.4, commit 53769a5; {d['run']['elapsed_ms'] / 1000:.1f} s)\n")
        print("| Stream | T paper / CHEPTA (K) | kmol/h paper / CHEPTA | Components, paper / CHEPTA (kmol/h) | Rule G |")
        print("|---|---|---|---|---|")
        for r in rows:
            print("| " + " | ".join(r) + " |")
        print("\n| Declared comparison | Paper | CHEPTA | Difference | Tolerance | Verdict |")
        print("|---|---:|---:|---:|---|---|")
        for n, p, o, df, t, v in checks:
            print(f"| {n} | {p:.4f} | {o:.4f} | {df:+.4f} | {t} | {v} |")
    else:
        for r in rows:
            print(" | ".join(r))
        for c in checks:
            print(c)
