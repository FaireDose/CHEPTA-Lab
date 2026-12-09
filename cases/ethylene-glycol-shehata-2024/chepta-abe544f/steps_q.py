"""Step Q: the public reduced requests of ../CHEPTA_REQUESTS_0.6.4.md (R1, R2, R3), unchanged, on abe544f.
The request files are read from ../chepta-0.6.4/reduced/ (kept there; copied into results/ by run.py)."""
import json
from pathlib import Path

RED = Path(__file__).resolve().parent.parent / "chepta-0.6.4" / "reduced"


def load(name):
    return lambda: json.loads((RED / f"{name}.request.json").read_text())


RUNS = [("q01-r1-eo-teg-bubble", load("r1-eo-teg-bubble"), "R1 reduced request, unchanged; expected ok, 422.686 K"),
        ("q02-r1-control-eo-only", load("r1-control-eo-only"), "R1 control (EO only), unchanged"),
        ("q03-r2-eo-water-200C", load("r2-eo-water-200C"), "R2 reduced request, unchanged; expected ok, VF 0.104, x_EO 0.0452, 0033 warning"),
        ("q04-r3-side-draw-free-in-loop", load("r3-side-draw-free-in-loop"), "R3 reduced request, unchanged; expected ok in 24-32 s, side 1,113.02, EG in bottoms 0.4719, bottoms 20.09")]
