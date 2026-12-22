"""Reactor-inlet H2/toluene ratio of a saved run (the target of the membrane cases' H2RATIO)."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent / "results"


def ratio_of(rid):
    f = json.loads((R / f"{rid}.output.json").read_text())["value"]["streams"]["rin"]["flow_kmol_h"]
    return f["hydrogen"] / f["toluene"]
