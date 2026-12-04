"""Rule B: the dehydration column, then the MEG column, each fed with CHEPTA's outlet of the unit before."""
import json
from pathlib import Path
import model as M

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.3"


def outlet(rid, sid, bid="IN"):
    s = json.loads((OUT / f"{rid}.output.json").read_text())["value"]["streams"][sid]
    return M.feed(bid, {k: v for k, v in s["flow_kmol_h"].items() if v > 1e-9}, T_K=s["T_K"], P_kPa=s["P_kPa"])


def column(feed_blk, cid, spec, ports):
    blocks = [feed_blk, {"id": cid, "type": "column", "spec": spec}] + [M.prod(f"P{i}") for i in range(len(ports))]
    streams = [M.st("feed", f"{feed_blk['id']}.out", f"{cid}.in")] + [M.st(p, f"{cid}.{p}", f"P{i}.in") for i, p in enumerate(ports)]
    return M.req(M.doc(blocks, streams))


RUNS = []
# Dehydration tower: 15 sieve trays (Table 1) -> 17 stages with condenser and reboiler; 15 / 20 kPa (Table 1, Fig. 5);
# CHEPTA's column has one pressure: 20 kPa first (the bottoms, MEG Column FEED, are printed at 149 C, 20 kPa).
# Specifications from the outlets: bottoms water 0.0022 mol/mol (the maintainer, 2026-11-27: Table 3's water belongs to
# the MEG column feed), MEG in the distillate 0.33 kmol/h (derived by difference, STREAM_AUDIT).
def deh(P, fs, specs, extra=None, rid_in="b05-eva3-ds"):
    sp = {"mode": "rigorous", "stages": 17, "feed_stage": fs, "P_kPa": P, "condenser": "total", "specifications": specs}
    sp.update(extra or {})
    return lambda: column(outlet(rid_in, "liq"), "DEH", sp, ["distillate", "bottoms"])


SPEC_DEH = [{"kind": "purity", "product": "bottoms", "component": "water", "value": 0.0022},
            {"kind": "component_flow", "product": "distillate", "component": "ethylene-glycol", "flow_kmol_h": 0.33}]
for fs in (9, 5, 13):
    RUNS.append((f"c01-deh-P20-fs{fs}", deh(20.0, fs, SPEC_DEH), f"dehydration tower, 17 stages, feed stage {fs}, 20 kPa; bottoms water 0.0022, distillate MEG 0.33 kmol/h"))

# c02: the engine's own specifications (no outer loop): reflux ratio 0.32 (derived: the condenser's 107.4 MW, Table 8,
# over a distillate of about 6800 kmol/h at about 43 kJ/mol, (1+R) 81 MW) and the bottoms flow of the feed's glycols
# plus 0.0022 water (derived from CHEPTA's EVA_3 liquid, run b05-eva3-ds)
def bottoms_target(rid="b05-eva3-ds"):
    s = json.loads((OUT / f"{rid}.output.json").read_text())["value"]["streams"]["liq"]["flow_kmol_h"]
    gly = sum(v for k, v in s.items() if k not in ("water", "ethylene-oxide"))
    return round(gly / (1 - 0.0022), 3)

for fs in (9, 5, 13):
    RUNS.append((f"c02-deh-P20-fs{fs}-R0.32-B", lambda fs=fs: deh(20.0, fs, [], {"reflux_ratio": 0.32, "bottoms_kmol_h": bottoms_target()})(),
                 f"dehydration tower, 17 stages, feed stage {fs}, 20 kPa; reflux ratio 0.32 and bottoms flow (glycols / (1 - 0.0022))"))

# MEG column (Purification Tower): 26 sieve trays (Table 1) -> 28 stages; 12.5 / 13 kPa -> one pressure, 13 kPa; MEG as a
# liquid side draw (text p.8; the maintainer 2026-11-27, b). Distillate: a small purge that takes the feed's water (5
# kmol/h, assumed); bottoms DEG+TEG; side draw = feed - distillate - bottoms; condenser 21,513.56 kW (Table 8).
def megcol(fs, side_stage, D, B, extra=None, rid_in="c02-deh-P20-fs9-R0.32-B", P=13.0):
    def build():
        F = outlet(rid_in, "bottoms")
        Ftot = sum(F["spec"]["flow_kmol_h"].values())
        sp = {"mode": "rigorous", "stages": 28, "feed_stage": fs, "P_kPa": P, "condenser": "total",
              "distillate_kmol_h": D, "side_draws": [{"stage": side_stage, "phase": "liquid", "flow_kmol_h": round(Ftot - D - B, 4)}]}
        sp.update(extra or {"condenser_duty_kW": 21513.56})
        return column(F, "MEGCOL", sp, ["distillate", "side", "bottoms"])
    return build

def heavy_bottoms(rid="c02-deh-P20-fs9-R0.32-B"):
    s = json.loads((OUT / f"{rid}.output.json").read_text())["value"]["streams"]["bottoms"]["flow_kmol_h"]
    return round((s["diethylene-glycol"] + s["user:triethylene-glycol"]) / (1 - 0.0231 - 0.0023), 3)   # DEG+TEG's MEG 0.0231, water 0.0023 (Table 3)

for fs, ss in ((20, 3), (15, 3), (24, 3)):
    RUNS.append((f"c03-meg-fs{fs}-side{ss}", lambda fs=fs, ss=ss: megcol(fs, ss, 5.0, heavy_bottoms())(),
                 f"MEG column, 28 stages, 13 kPa, feed stage {fs}, liquid side draw stage {ss}; distillate 5 kmol/h, bottoms (DEG+TEG)/(1-0.0254), condenser 21,513.56 kW"))

# specifications that follow a changing feed in the closed loop
RUNS.append(("c04-deh-R0.32-xw0.0022", deh(20.0, 9, [{"kind": "purity", "product": "bottoms", "component": "water", "value": 0.0022}], {"reflux_ratio": 0.32}),
             "dehydration tower, reflux 0.32 and bottoms water 0.0022 (outer loop on the bottoms flow)"))

def megcol_free(fs=20, ss=3, D=5.0, rid_in="c02-deh-P20-fs9-R0.32-B"):
    def build():
        F = outlet(rid_in, "bottoms")
        sp = {"mode": "rigorous", "stages": 28, "feed_stage": fs, "P_kPa": 13.0, "condenser": "total", "distillate_kmol_h": D,
              "condenser_duty_kW": 21513.56, "side_draws": [{"stage": ss, "phase": "liquid"}],
              "specifications": [{"kind": "component_flow", "product": "bottoms", "component": "ethylene-glycol", "flow_kmol_h": 0.47}]}
        return column(F, "MEGCOL", sp, ["distillate", "side", "bottoms"])
    return build

RUNS.append(("c05-meg-side-free-MEGbot0.47", megcol_free(), "MEG column, side draw rate free; specs: distillate 5 kmol/h, condenser 21,513.56 kW, MEG in the bottoms 0.47 kmol/h (DEG+TEG, Table 3)"))
