#!/usr/bin/env python3
"""Run requests of the ethylene glycol plant on CHEPTA main abe544f (built from source; the library reports 0.6.4)
through its command line (`chepta request`), keeping every output (failures included) and CHEPTA's run timing
(rule H). Each run is a file pair in results/ and a row in results/runs.json. Never overwrites a kept run: a rerun
gets a suffix. Layout copied from ../chepta-0.6.4/run.py; the request builders of 0.6.4 (model.py, steps_*.py) are
imported from ../chepta-0.6.4/ unchanged.

Engine: git clone https://github.com/FaireDose/CHEPTA /tmp/chepta-abe544f; git checkout
abe544f566db0688fee503c587bfe22116044b91; npm ci; npm run build. Override the path with EG_CHEPTA.

  python3 cases/ethylene-glycol-shehata-2024/chepta-abe544f/run.py <steps module> [run ids ...]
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
sys.path.insert(0, str(H.parent / "chepta-0.6.4"))
sys.path.insert(0, str(H))
COMMIT = "abe544f566db0688fee503c587bfe22116044b91"
ENGINE = "chepta main abe544f (reports 0.6.4)"
OUT = H / "results"
CHEPTA = ["node", os.environ.get("EG_CHEPTA", "/tmp/chepta-abe544f/bin/chepta.mjs")]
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
    w0 = datetime.datetime.now().timestamp()
    try:
        p = subprocess.run(CHEPTA + ["request", "--time-ms", TIME_MS, str(f)], capture_output=True, text=True, timeout=WALL_S)
    except subprocess.TimeoutExpired:
        p = subprocess.CompletedProcess([], returncode=-9, stdout="", stderr=f"stopped by Lab's runner after {WALL_S} s\n")
    wall = round(datetime.datetime.now().timestamp() - w0, 1)
    (OUT / f"{rid}.output.json").write_text(p.stdout)
    if p.stderr.strip():
        (OUT / f"{rid}.stderr.txt").write_text(p.stderr)
    try:
        res = json.loads(p.stdout) if p.stdout.strip() else {}
    except json.JSONDecodeError:
        res = {}
    err = res.get("error") or {}
    runinfo = res.get("run") or {}
    row = {"id": rid, "engine": ENGINE, "engine_commit": COMMIT, "note": note, "started_at": t0.isoformat(timespec="seconds"),
           "exit_code": p.returncode, "outcome": res.get("outcome"), "error_code": err.get("code"),
           "error_message": (err.get("message") or "")[:1500], "elapsed_ms": runinfo.get("elapsed_ms"), "wall_s": wall,
           "time_ms_limit": int(TIME_MS), "timing": runinfo.get("timing") or res.get("timing"),
           "request_file": f.name, "output_file": f"{rid}.output.json",
           "request_sha256": sha(f.read_bytes()), "output_sha256": sha(p.stdout.encode())}
    man = OUT / "runs.json"
    rows = json.loads(man.read_text()) if man.exists() else []
    rows.append(row)
    man.write_text(json.dumps(rows, indent=1) + "\n")
    print(f"{rid}: exit {p.returncode} {res.get('outcome')} {err.get('code') or ''} {(err.get('message') or '')[:400]} [{runinfo.get('elapsed_ms')} ms, wall {wall} s]", flush=True)
    return rid, res


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for rid, rq, note in mod.RUNS:
        if not only or rid in only:
            run(rid, rq() if callable(rq) else rq, note)
