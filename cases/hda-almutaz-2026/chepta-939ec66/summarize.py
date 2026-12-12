"""Write results/comparison.json: criterion 1 and every compared quantity for the verdict, secondary and post-hoc runs."""
import json
from pathlib import Path
from compare import load, quantities, compare, criterion1
RUNS = [("conv", "c04-conv-A-90-125", "verdict"), ("conv", "p01-conv-SEP", "post-hoc"),
        ("mem5", "m01-mem5-A", "verdict"), ("mem10", "m03-mem10-A-g140", "secondary"),
        ("mem5", "p11-mem5-SEP", "post-hoc"), ("mem5", "p12-mem5-SEP-ch4", "post-hoc"), ("mem5", "p13-mem5-SEP-100c", "post-hoc"),
        ("mem5", "p14-mem5-SEP-ch4-100c", "post-hoc"), ("mem5", "p15-mem5-A-ch4", "post-hoc"), ("mem5", "p16-mem5-A-100c", "post-hoc"),
        ("mem10", "p21-mem10-SEP", "post-hoc"), ("mem10", "p22-mem10-SEP-ch4", "post-hoc")]
out = []
for table, rid, role in RUNS:
    d = load(rid); q = quantities(d)
    out.append({"run": rid, "table": table, "role": role, "criterion1": criterion1(rid), "rows": compare(table, q),
                "extra": {k: v for k, v in q.items()}})
Path(__file__).resolve().parent.joinpath("results", "comparison.json").write_text(json.dumps(out, indent=1) + "\n")
for r in out:
    miss = [x["quantity"] + " " + x["deviation"] for x in r["rows"] if x["within"] is False]
    print(r["run"], r["role"], "misses:", miss)
