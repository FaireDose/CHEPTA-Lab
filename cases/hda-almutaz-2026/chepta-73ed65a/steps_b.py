"""Bridge: the two Turn 5 verdict requests, read from ../chepta-939ec66/results and replayed unchanged."""
import json
from pathlib import Path
OLD = Path(__file__).resolve().parent.parent / "chepta-939ec66" / "results"
RUNS = [(f"b-{r}", (lambda r=r: json.loads((OLD / f"{r}.request.json").read_text())), f"BRIDGE: {r} of 939ec66 replayed unchanged")
        for r in ("c04-conv-A-90-125", "m01-mem5-A")]
