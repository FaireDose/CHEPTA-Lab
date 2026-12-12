"""Membrane cases (Fig. 5). Verdict run: stabiliser A, 5 bar, ratio from the conventional verdict run c04 (5.604327).
Secondary: 10 bar. Post-hoc (labelled, never the verdict): stabiliser as a separator (ratio from p01, 5.282792),
fresh CH4 held at 15.0, 100 cells."""
from model import conventional, request
RA, RSEP = 5.604326648032778, 5.282791587697647
A = dict(stabiliser="A", st_max_C=125.0, st_guess_C=118.0)
RUNS = [
 ("m01-mem5-A", lambda: request(conventional(membrane={"P_kPa": 500.0}, ratio=RA, **A)), "membrane 5 bar, stabiliser A, ratio of c04"),
 ("m02-mem10-A", lambda: request(conventional(membrane={"P_kPa": 1000.0}, ratio=RA, **A)), "SECONDARY membrane 10 bar, stabiliser A, ratio of c04"),
 ("p11-mem5-SEP", lambda: request(conventional("SEP", membrane={"P_kPa": 500.0}, ratio=RSEP)), "POST-HOC membrane 5 bar, stabiliser separator, ratio of p01"),
 ("p12-mem5-SEP-ch4", lambda: request(conventional("SEP", membrane={"P_kPa": 500.0}, ratio=RSEP, fresh_ch4=15.0)), "POST-HOC membrane 5 bar, separator, fresh CH4 held 15.0"),
 ("p13-mem5-SEP-100c", lambda: request(conventional("SEP", membrane={"P_kPa": 500.0}, ratio=RSEP, cells=100)), "POST-HOC membrane 5 bar, separator, 100 cells"),
 ("p14-mem5-SEP-ch4-100c", lambda: request(conventional("SEP", membrane={"P_kPa": 500.0}, ratio=RSEP, fresh_ch4=15.0, cells=100)), "POST-HOC membrane 5 bar, separator, fresh CH4 15.0, 100 cells"),
 ("p21-mem10-SEP", lambda: request(conventional("SEP", membrane={"P_kPa": 1000.0}, ratio=RSEP)), "POST-HOC secondary 10 bar, separator"),
 ("p15-mem5-A-ch4", lambda: request(conventional(membrane={"P_kPa": 500.0}, ratio=RA, fresh_ch4=15.0, **A)), "POST-HOC membrane 5 bar, stabiliser A, fresh CH4 15.0"),
 ("p16-mem5-A-100c", lambda: request(conventional(membrane={"P_kPa": 500.0}, ratio=RA, cells=100, **A)), "POST-HOC membrane 5 bar, stabiliser A, 100 cells"),
]
RUNS += [("m03-mem10-A-g140", lambda: request(conventional(membrane={"P_kPa": 1000.0}, ratio=RA, f3_guess=140.0, f3_min=100.0, **A)),
          "SECONDARY 10 bar, stabiliser A; design-spec start 140 kmol/h fresh gas, bounds 100-400 (solver start only; m02 failed on an accelerated step)")]
RUNS += [("p22-mem10-SEP-ch4", lambda: request(conventional("SEP", membrane={"P_kPa": 1000.0}, ratio=RSEP, fresh_ch4=15.0, f3_guess=130.0)), "POST-HOC secondary 10 bar, separator, fresh CH4 15.0")]
