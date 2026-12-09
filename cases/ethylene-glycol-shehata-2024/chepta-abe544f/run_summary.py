#!/usr/bin/env python3
"""Rerun a kept request unchanged with `chepta request --summary --out`, so that the engine pin is read from CHEPTA's
own summary (which.engine.commit, local_changes, input_hash, databank_hash), as the Lab coordinator asked on
2026-12-09 (review of PR #49). The full result is results/<rid>-r2.output.json, the printed summary
results/<rid>-r2.summary.json; a row is added to results/runs.json. The kept run is not touched.
  python3 run_summary.py <run id> [...]"""
import datetime
import json
import shutil
import subprocess
import sys
from run import OUT, CHEPTA, COMMIT, ENGINE, TIME_MS, WALL_S, sha

for src in sys.argv[1:]:
    k, rid = 2, f"{src}-r2"
    while (OUT / f"{rid}.output.json").exists():
        k += 1
        rid = f"{src}-r{k}"
    req = OUT / f"{rid}.request.json"
    shutil.copyfile(OUT / f"{src}.request.json", req)
    clean = subprocess.run(["git", "-C", str(__import__("pathlib").Path(CHEPTA[1]).parent.parent), "status", "--porcelain"],
                           capture_output=True, text=True).stdout.strip() == ""
    t0 = datetime.datetime.now(datetime.timezone.utc)
    p = subprocess.run(CHEPTA + ["request", str(req), "--time-ms", TIME_MS, "--summary", "--out", str(OUT / f"{rid}.output.json")],
                       capture_output=True, text=True, timeout=WALL_S)
    (OUT / f"{rid}.summary.json").write_text(p.stdout)
    s = json.loads(p.stdout)
    w = s.get("which") or {}
    row = {"id": rid, "engine": ENGINE, "engine_commit": COMMIT, "note": f"rerun of {src}, request unchanged, with --summary (pin read from the summary)",
           "started_at": t0.isoformat(timespec="seconds"), "exit_code": p.returncode, "outcome": s.get("outcome"),
           "elapsed_ms": s.get("elapsed_ms"), "time_ms_limit": int(TIME_MS), "engine_clone_clean": clean,
           "summary_which": w, "request_file": req.name, "output_file": f"{rid}.output.json", "summary_file": f"{rid}.summary.json",
           "request_sha256": sha(req.read_bytes()), "output_sha256": sha((OUT / f"{rid}.output.json").read_bytes())}
    man = OUT / "runs.json"
    rows = json.loads(man.read_text())
    rows.append(row)
    man.write_text(json.dumps(rows, indent=1) + "\n")
    print(rid, p.returncode, s.get("outcome"), s.get("status"), s.get("elapsed_ms"), "clean" if clean else "DIRTY", json.dumps(w)[:600], flush=True)
