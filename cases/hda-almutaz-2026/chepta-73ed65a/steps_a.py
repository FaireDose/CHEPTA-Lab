"""Lab's column alone, on stream 18 of Turn 5's p01-conv-SEP (the plant's own stream 18), 80 C, 280 kPa."""
import json
from pathlib import Path
from model import column_alone, request
P01 = Path(__file__).resolve().parent.parent / "chepta-939ec66" / "results" / "p01-conv-SEP.output.json"
S18 = json.loads(P01.read_text())["value"]["streams"]["18"]["flow_kmol_h"]
RUNS = [(f"a0{i}-column-R{r}", (lambda r=r: request(column_alone(S18, r))), f"column alone on p01's stream 18, reflux ratio {r}")
        for i, r in enumerate([0.5, 1, 2, 5], 1)]


def by_distillate(D, R):
    """Diagnostic: the same column, the distillate flow given instead of the condenser temperature."""
    fs = column_alone(S18, R)
    sp = next(b for b in fs["blocks"] if b["id"] == "STAB")["spec"]
    del sp["condenser_T_K"]; sp["distillate_kmol_h"] = D
    return fs


def by_spec(R, **kw):
    """The same column and the same two specifications (38 C, R), the 38 C reached by a flowsheet design
    specification on the distillate flow instead of the column's own search. A solver route, not another column."""
    fs = by_distillate(0.66, R)
    fs["designSpecs"] = [{"id": "TCOND", "vary": {"block": "STAB", "key": "distillate_kmol_h", "min": 0.62, "max": 1.5, "guess": 0.66},
                          "target": {"stream": "stv", "quantity": "T_K", "value": 311.15}}]
    return fs


RUNS += [("a05-column-R0.5-D0.6516", lambda: request(by_distillate(0.6516, 0.5)), "DIAGNOSTIC column alone, R 0.5, distillate 0.6516 kmol/h given (a01 was refused)"),
         ("a06-column-R0.5-spec", lambda: request(by_spec(0.5)), "column alone, R 0.5, 38 C by a flowsheet design specification on the distillate flow")]
