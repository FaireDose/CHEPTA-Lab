"""Step F: the dehydration tower on Table 3 stream 1 (150 C, 400 kPa, through a valve to the column pressure).
Fig. 5 / Table 1: 15 sieve trays, 15 kPa top, 20 kPa bottom; a CHEPTA column has one pressure (no pressure drop), so
the bottom pressure 20 kPa is used (the bottoms temperature, 149 C on Fig. 5, is compared), with 15 kPa as a check.
17 stages = condenser + 15 trays + reboiler (equilibrium stages, Lab's reading; no efficiency printed). Feed stage not
printed: scanned. Specifications (separation, not settings): bottoms 1133 kmol/h (MEG Column FEED) and water in the
bottoms 0.0023 mol (the maintainer's reading, 2026-11-27)."""
from model import *


def deh(feed_stage, P=20.0, spec=None):
    s = {"mode": "rigorous", "stages": 17, "feed_stage": feed_stage, "P_kPa": P, "condenser": "total",
         "bottoms_kmol_h": 1133.0,
         "specifications": [{"kind": "purity", "product": "bottoms", "component": "water", "value": 0.0023}]}
    if spec:
        s.update(spec)
    return chain([(feed("F1", flows("1"), T_K=K(150.0), P_kPa=400.0), "VLV.in")],
                 [{"id": "VLV", "type": "valve", "spec": {"P_kPa": P}}, {"id": "DEH", "type": "column", "spec": s},
                  {"links": [("1v", "VLV.out", "DEH.in")]}],
                 [("DEH.distillate", "Water-Rec-5"), ("DEH.bottoms", "MEG-Column-FEED")])


RUNS = [(f"f01-deh-P20-fs{fs}", (lambda fs=fs: deh(fs)), f"dehydration tower, 20 kPa, feed stage {fs}") for fs in (5, 9, 13)]
RUNS += [("f02-deh-P15-fs9", lambda: deh(9, P=15.0), "dehydration tower at the top pressure 15 kPa, feed stage 9")]


def deh_sat(spec=None, fs=5, P=20.0):
    """Stream 1 given as a saturated liquid at 400 kPa (P, VF 0), as it leaves EVA_3 in the paper."""
    r = deh(fs, P=P, spec=spec)
    f = r["input"]["flowsheet"]["blocks"][0]["spec"]
    f.pop("T_K")
    f["VF"] = 0.0
    return r


RUNS += [("g01-deh-P20-fs5-sat-feed", lambda: deh_sat(), "distinguishing test: stream 1 as a saturated liquid at 400 kPa (CHEPTA's bubble point)"),
         ("g02-deh-P20-fs5-sat-feed-Qc-paper", lambda: deh_sat(spec={"specifications": [], "condenser_duty_kW": 107392.75}),
          "same with the paper's condenser duty 107,392.75 kW (Table 8) and bottoms 1133: does the reboiler then give 94,108 kW?")]
