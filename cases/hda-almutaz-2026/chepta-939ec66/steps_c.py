"""Conventional base case, stabiliser run A (predeclared). Scan of the design spec's upper bound only (not a paper setting)."""
from model import conventional, request
RUNS = [("c01-conv-A", lambda: request(conventional("A")), "conventional, stabiliser A, bound 38-200 C"),
        ("c02-conv-A-max130", lambda: request(conventional("A", st_max_C=130.0)), "conventional, stabiliser A, bound 38-130 C"),
        ("c03-conv-A-max120", lambda: request(conventional("A", st_max_C=120.0)), "conventional, stabiliser A, bound 38-120 C")]
RUNS += [(f"c1{i}-conv-A-fixed{t}C", (lambda t=t: request(conventional("A", st_fixed_C=float(t)))), f"map: stabiliser vessel at {t} C, no design spec")
         for i, t in enumerate([60, 90, 110, 115, 118])]
RUNS += [(f"c2{i}-conv-A-fixed{t}C", (lambda t=t: request(conventional("A", st_fixed_C=float(t)))), f"map: stabiliser vessel at {t} C, no design spec")
         for i, t in enumerate([120, 122, 124, 126])]
RUNS += [("c04-conv-A-90-125", lambda: request(conventional("A", st_max_C=125.0, st_guess_C=110.0)), "stabiliser A, design spec bound 38-125 C, guess 110"),
         ("c05-conv-A-90-128", lambda: request(conventional("A", st_max_C=128.0, st_guess_C=118.0)), "stabiliser A, design spec bound 38-128 C, guess 118")]
RUNS += [("c06-conv-B", lambda: request(conventional("B")), "stabiliser B: no vessel, 18-heater (80 C, Lab's) straight to the column, total condenser"),
         ("c07-conv-B2", lambda: request(conventional("B2")), "stabiliser B2 (Lab addition): partial condenser + product cooler 38 C 230 kPa + flash, gas to fuel gas")]
RUNS += [("p01-conv-SEP", lambda: request(conventional("SEP")), "POST-HOC: stabiliser as a component separator (H2, CH4 overhead; aromatics to the column), 18-heater 80 C")]
