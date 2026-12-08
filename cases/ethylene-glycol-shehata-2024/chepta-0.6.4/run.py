#!/usr/bin/env python3
"""Run requests of the ethylene glycol plant on chepta 0.6.4 (branch-pinned, stacked on PR #43) through its command line (`chepta request`), keeping
every output (failures included) and CHEPTA's run timing (rule G). Each run is a file pair in results-chepta-0.6.3/ and
a row in results-chepta-0.6.3/runs.json. Never overwrites a kept run: a rerun gets a suffix.

  python3 cases/ethylene-glycol-shehata-2024/chepta-0.6.4/run.py <steps module> [run ids ...]
The steps module (steps_*.py next to this file) defines RUNS: [(run_id, request, note)].
"""
import datetime
import hashlib
import importlib
import json
import os
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
VERSION = "0.6.4"
OUT = H / "results"
CHEPTA = [str(H.parent.parent.parent / "node_modules" / ".bin" / "chepta")]
TIME_MS = os.environ.get("EG_TIME_MS", "600000")
WALL_S = int(os.environ.get("EG_WALL_S", "900"))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def run(run_id, request, note=""):
    OUT.mkdir(exist_ok=True)
    k, rid = 2, run_id
    while (OUT / f"{rid}.output.json").exists():
        rid = f"{run_id}-r{k}"
        k += 1
    f = OUT / f"{rid}.request.json"
    f.write_text(json.dumps(request, indent=1) + "\n")
    t0 = datetime.datetime.now(datetime.timezone.utc)
    try:
        p = subprocess.run(CHEPTA + ["request", "--time-ms", TIME_MS, str(f)], capture_output=True, text=True, timeout=WALL_S)
    except subprocess.TimeoutExpired:
        p = subprocess.CompletedProcess([], returncode=-9, stdout="", stderr=f"stopped by Lab's runner after {WALL_S} s\n")
    (OUT / f"{rid}.output.json").write_text(p.stdout)
    if p.stderr.strip():
        (OUT / f"{rid}.stderr.txt").write_text(p.stderr)
    try:
        res = json.loads(p.stdout) if p.stdout.strip() else {}
    except json.JSONDecodeError:
        res = {}
    err = res.get("error") or {}
    runinfo = res.get("run") or {}
    row = {"id": rid, "engine": "chepta 0.6.4, branch-pinned (stacked on PR #43)", "note": note, "started_at": t0.isoformat(timespec="seconds"), "exit_code": p.returncode,
           "outcome": res.get("outcome"), "error_code": err.get("code"), "error_message": (err.get("message") or "")[:1500],
           "elapsed_ms": runinfo.get("elapsed_ms"), "timing": runinfo.get("timing") or res.get("timing"),
           "request_file": f.name, "output_file": f"{rid}.output.json",
           "request_sha256": sha(f.read_bytes()), "output_sha256": sha(p.stdout.encode())}
    man = OUT / "runs.json"
    rows = json.loads(man.read_text()) if man.exists() else []
    rows.append(row)
    man.write_text(json.dumps(rows, indent=1) + "\n")
    print(f"{rid}: exit {p.returncode} {res.get('outcome')} {err.get('code') or ''} {(err.get('message') or '')[:400]} [{runinfo.get('elapsed_ms')} ms]", flush=True)
    return rid, res


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for rid, rq, note in mod.RUNS:
        if not only or rid in only:
            run(rid, rq() if callable(rq) else rq, note)
