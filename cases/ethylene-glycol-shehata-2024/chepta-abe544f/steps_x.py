"""Step X (the maintainer's rulings of 2026-12-09, relayed by the Lab coordinator): reference duties from the paper's
own mass balance. CHEPTA is used only as a property calculator: feed blocks at the paper's T and P with the paper's
flows, each straight to a product, so each stream's enthalpy H_kW (sensible + phase, without formation enthalpy) and
vapour fraction are CHEPTA's at the printed state. No unit model.
States (flows from Table 3, p.10, ../streams.json; T and P from Fig. 5 or Table 3):
  22 and 3: stream 3's flows (Ethylene Oxid + WATER MKUP + 11; stream 3 is not in Table 3, derived as in model.stream3)
     at 41.12 C / 3450 kPa (Fig. 5 '22') and 200 C / 3480 kPa (Fig. 5 '*200 C', '*3480 kPa');
  4: Table 3 stream 4 at 199 C / 3480 kPa;
  WATER REC: Table 3 at 48.17 C / 15 kPa; 12: the same flows at 0.7706 C / 10 kPa (Fig. 5 '12');
  7 and 17: stream 4 minus stream 5 (Table 3; EVA_1's vapour by difference) at 202.8 C / 1600 kPa (Fig. 5 '7') and
     156.5 C / 1495 kPa (Fig. 5 '17')."""
from model import *
from steps_a import S3

STATES = [("S22", S3, 41.12, 3450.0), ("S3", S3, 200.0, 3480.0), ("S4", flows("4"), 199.0, 3480.0),
          ("SWREC", flows("WATER REC"), 48.17, 15.0), ("S12", flows("WATER REC"), 0.7706, 10.0)]
# By difference DEG and TEG come out -0.209 and -0.371 kmol/h (rounding of the printed fractions; x01 refused them):
# set to 0 (Lab's choice; 0.6 kmol/h of 810).
S7 = {k: max(0.0, round(v - flows("5").get(k, 0.0), 6)) for k, v in flows("4").items()}
S7 = {k: v for k, v in S7.items() if v > 0}
STATES += [("S7", S7, 202.8, 1600.0), ("S17", S7, 156.5, 1495.0)]


def states():
    blocks, streams = [], []
    for sid, fl, T, P in STATES:
        blocks += [feed(f"F{sid}", fl, T_K=K(T), P_kPa=P), prod(f"P{sid}")]
        streams += [st(sid, f"F{sid}.out", f"P{sid}.in")]
    return req(doc(blocks, streams))


RUNS = [("x02-paper-states", states, "as x01, with stream 7's negative by-difference DEG and TEG set to 0"),
        ("x01-paper-states", states, "property calculator: enthalpy and vapour fraction of Table 3 / Fig. 5 states (streams 22, 3, 4, WATER REC, 12, 7, 17) at the paper's T and P")]
