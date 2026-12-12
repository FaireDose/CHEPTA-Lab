"""T-101 alone on the paper's inlet (stream 4, Table 7 p.14, as in the 0.6.4 runs b02-b07), CHEPTA 939ec66, NRTL with
the default acetic acid + 1-butanol set (fitted-grob2004), acid vapour dimer on (CHEPTA's default), the case's
1-butanol + water set. g01: the paper's specifications (bottoms purity 0.989109 and recovery 0.991071 of the ester,
from Table 7 streams 4 and 6). g02-g04: scan around them with reflux and bottoms flow (bottoms 101.0 kmol/h = Table 7
stream 6). Paper stream 6: butanol 0.1, acid 1.0, ester 99.9 kmol/h, 444.9 K, 324 kPa."""
import copy
import json
from pathlib import Path

H = Path(__file__).resolve().parent
BASE = json.loads((H / "results-chepta-0.6.4" / "b02-t101-N20-fs10-P324.request.json").read_text())
PAPER_SPECS = [s for b in BASE["input"]["flowsheet"]["blocks"] if b["id"] == "T101" for s in b["spec"]["specifications"]]


def t101(N, fs, P=324.0, R=None, B=None, specs=None, phases=None, sets=None):
    r = copy.deepcopy(BASE)
    if sets is not None:
        r["input"]["flowsheet"]["thermo"]["sets"].update(sets)
    for b in r["input"]["flowsheet"]["blocks"]:
        if b["id"] == "T101":
            sp = {"mode": "rigorous", "stages": N, "feed_stage": fs, "P_kPa": P, "condenser": "partial",
                  "specifications": specs or []}
            if R is not None:
                sp["reflux_ratio"] = R
            if B is not None:
                sp["bottoms_kmol_h"] = B
            if phases:
                sp["phases"] = phases
            b["spec"] = sp
    return r


RUNS = []
# 1. the paper's specifications
for N, fs in [(20, 10), (40, 20), (60, 30)]:
    RUNS.append((f"g01-t101-paperspecs-N{N}-fs{fs}", t101(N, fs, specs=PAPER_SPECS), "paper's purity + recovery"))
# 2. reflux / bottoms scan (bottoms = paper's stream 6 flow)
for N, fs in [(20, 10), (40, 20), (60, 30)]:
    for R in [0.3, 1.0, 2.0, 3.0, 6.0]:
        RUNS.append((f"g02-t101-N{N}-fs{fs}-R{R}-B101", t101(N, fs, R=R, B=101.0), "reflux + bottoms 101.0"))


def report(rid):
    p = H / "results-chepta-939ec66" / f"{rid}.output.json"
    if not p.exists():
        return
    r = json.loads(p.read_text())
    if r.get("outcome") != "ok":
        return
    st = r["value"]["streams"]
    for sid in ("out-bottoms", "out-distillate"):
        f = st[sid]["flow_kmol_h"]
        print(f"   {sid}: BuOH {f['1-butanol']:.2f} AA {f['acetic-acid']:.2f} BuAc {f['n-butyl-acetate']:.2f} W {f['water']:.2f}  T {st[sid]['T_K']:.1f} K")
    print(f"   T101 duty {r['value']['blocks']['T101']['duty_kW']:.0f} kW")

# 3. beyond the paper's neighbourhood: more stages and reflux (is it a pinch or a finite separation?)
for N, fs, R in [(80, 20, 6.0), (80, 40, 6.0), (80, 40, 10.0), (120, 60, 10.0)]:
    RUNS.append((f"g03-t101-N{N}-fs{fs}-R{R}-B101", t101(N, fs, R=R, B=101.0), "more stages / reflux, bottoms 101.0"))
# 4. pressure (paper 284/324 kPa; one column pressure in CHEPTA)
for P in [203.0, 405.0, 506.0]:
    RUNS.append((f"g04-t101-N60-fs30-R6.0-B101-P{P:.0f}", t101(60, 30, P=P, R=6.0, B=101.0), "pressure scan"))

# 5. diagnostic (T101_DIAGNOSIS 5a approach): which pair still holds acid and butanol in the bottom. Pairs set ideal
#    through user_data; NOT property claims and not results of the paper's case. Base = x00 of 0.6.4 (80/20/R6/B101).
IDEAL = {"NRTL": {"b_ij": 0.0, "b_ji": 0.0, "alpha": 0.3},
         "source": {"name": "CHEPTA-Lab diagnostic: the pair taken as ideal; not a property claim"}}


def diag(pairs):
    r = t101(80, 20, R=6.0, B=101.0)
    if pairs:
        r["input"]["user_data"] = {"pairs": {p: copy.deepcopy(IDEAL) for p in pairs}}
    return r


for rid, pairs in [("g05-diag-ideal-acid+buac", ["acetic-acid+n-butyl-acetate"]),
                   ("g05-diag-ideal-buac+water", ["n-butyl-acetate+water"]),
                   ("g05-diag-ideal-acid+buoh", ["acetic-acid+1-butanol"]),
                   ("g05-diag-ideal-acid+buac-buac+water", ["acetic-acid+n-butyl-acetate", "n-butyl-acetate+water"])]:
    RUNS.append((rid, diag(pairs), "diagnostic: pairs ideal " + ", ".join(pairs)))

# 6. the paper's specifications again, at the column size g03 shows can separate (added after g03-N80-fs40-R10)
for N, fs in [(80, 40), (100, 50), (120, 60)]:
    RUNS.append((f"g06-t101-paperspecs-N{N}-fs{fs}", t101(N, fs, specs=PAPER_SPECS), "paper's purity + recovery, larger column"))
for R in [8.0, 12.0, 15.0]:
    RUNS.append((f"g06-t101-N80-fs40-R{R}-B101", t101(80, 40, R=R, B=101.0), "reflux scan at 80/40, bottoms 101.0"))

# 7. T-101 set by ratios only (reflux and boil-up from g06-t101-paperspecs-N80-fs40), so that in the plant the product's
#    purity and flow are predicted, not imposed (pass criteria, item 3)
G07 = t101(80, 40)
for _b in G07["input"]["flowsheet"]["blocks"]:
    if _b["id"] == "T101":
        _b["spec"]["reflux_ratio"] = 13.780458459471042
        _b["spec"]["boilup_ratio"] = 29.34245288713444
RUNS.append(("g07-t101-N80-fs40-R13.78-BR29.34", G07, "reflux + boil-up ratio from g06 (not paper values)"))
