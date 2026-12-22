"""Membrane cases with Lab's column at the chosen reflux ratio 0.5: fresh CH4 15.0 kmol/h, only H2 varied, the
reactor-inlet H2/toluene ratio of the conventional run with the same column (s05; s02 for the R 1 check)."""
from model import with_column, by_spec, request
from ratio import ratio_of
S = lambda **k: request(by_spec(with_column(0.5, ratio=ratio_of("s05-conv-R0.5-spec"), **k)))
RUNS = [("m01-mem5-R0.5", lambda: S(membrane_kPa=500.0), "with Lab's column, membrane 5 bar, R 0.5, fresh CH4 15.0"),
        ("m02-mem10-R0.5", lambda: S(membrane_kPa=1000.0), "SECONDARY with Lab's column, membrane 10 bar, R 0.5, fresh CH4 15.0"),
        ("m03-mem5-R1-check", lambda: request(with_column(1, membrane_kPa=500.0, ratio=ratio_of("s02-conv-R1"))),
         "CHECK of the solver route: 5 bar, R 1, the column's own condenser temperature"),
        ("n01-mem5-R0.5-100c", lambda: S(membrane_kPa=500.0, cells=100), "SENSITIVITY 5 bar, 100 membrane cells"),
        ("n02-mem10-R0.5-100c", lambda: S(membrane_kPa=1000.0, cells=100), "SENSITIVITY 10 bar, 100 membrane cells")]
import json
from ratio import R as RES
from model import start_from
LD = lambda rid: json.loads((RES / f"{rid}.output.json").read_text())
RUNS += [("m04-mem10-R1-check", lambda: request(with_column(1, membrane_kPa=1000.0, ratio=ratio_of("s02-conv-R1"))),
          "SECONDARY / start: 10 bar, R 1, the column's own condenser temperature"),
         ("m05-mem10-R0.5-start", lambda: request(start_from(by_spec(with_column(0.5, membrane_kPa=1000.0, ratio=ratio_of("s05-conv-R0.5-spec"))), LD("m04-mem10-R1-check"))),
          "SECONDARY 10 bar, R 0.5, solver start from m04 (m02 failed at its start values)"),
         ("n03-mem10-R0.5-100c-start", lambda: request(start_from(by_spec(with_column(0.5, membrane_kPa=1000.0, cells=100, ratio=ratio_of("s05-conv-R0.5-spec"))), LD("m04-mem10-R1-check"))),
          "SENSITIVITY 10 bar, 100 cells, solver start from m04 (n02 failed at its start values)"),
         ("m06-mem5-R0.5-start", lambda: request(start_from(by_spec(with_column(0.5, membrane_kPa=500.0, ratio=ratio_of("s05-conv-R0.5-spec"))), LD("m03-mem5-R1-check"))),
          "5 bar, R 0.5, solver start from m03"),
         ("n04-mem5-R0.5-100c-start", lambda: request(start_from(by_spec(with_column(0.5, membrane_kPa=500.0, cells=100, ratio=ratio_of("s05-conv-R0.5-spec"))), LD("m03-mem5-R1-check"))),
          "SENSITIVITY 5 bar, 100 cells, solver start from m03")]
RUNS += [("n05-mem5-R1-100c", lambda: request(with_column(1, membrane_kPa=500.0, cells=100, ratio=ratio_of("s02-conv-R1"))),
          "SENSITIVITY / start: 5 bar, R 1, 100 cells"),
         ("n06-mem5-R0.5-100c-start", lambda: request(start_from(by_spec(with_column(0.5, membrane_kPa=500.0, cells=100, ratio=ratio_of("s05-conv-R0.5-spec"))), LD("n05-mem5-R1-100c"))),
          "SENSITIVITY 5 bar, R 0.5, 100 cells, solver start from n05 (n01, n04 failed)")]
