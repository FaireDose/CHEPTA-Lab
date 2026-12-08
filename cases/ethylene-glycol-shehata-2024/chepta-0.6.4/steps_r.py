"""Step R: reduction of p03's failure (request R3): the MEG column of run h07 (side draw with its rate found among the
MESH equations, a component-flow specification) inside the smallest loop: its 5 kmol/h distillate recycled to its
own feed (tear). Not a whole-plant attempt."""
from model import *
from steps_p import MEG3
import copy


def loop():
    b = [feed("FM", meg_column_feed_flows(), T_K=K(149.0), P_kPa=20.0),
         {"id": "VLV", "type": "valve", "spec": {"P_kPa": 13.0}},
         {"id": "MIX", "type": "mixer", "spec": {"P_kPa": 13.0}},
         {"id": "MEGCOL", "type": "column", "spec": copy.deepcopy(MEG3)},
         prod("P-MEG"), prod("P-HEAVY")]
    s = [st("f", "FM.out", "VLV.in"), st("fv", "VLV.out", "MIX.in"), st("fm", "MIX.out", "MEGCOL.in"),
         st("top", "MEGCOL.distillate", "MIX.in", tear=True,
            guess={"T_K": K(67.13), "P_kPa": 13.0, "flow_kmol_h": {"water": 2.4558, "ethylene-glycol": 2.5442}}),
         st("MEG", "MEGCOL.side", "P-MEG.in"), st("DEG+TEG", "MEGCOL.bottoms", "P-HEAVY.in")]
    return req(doc(b, s))


RUNS = [("r01-megcol-side-free-in-loop", loop, "R3 reduction, first try (Lab's error: feed given at 13 kPa, mostly vapour, unlike h07)"),
        ("r02-megcol-side-free-in-loop-h07-feed", loop, "R3 reduction: h07's feed (149 C, 20 kPa, valve to 13 kPa) and column, its distillate recycled to its feed")]
