#!/usr/bin/env python3
"""Run requests of the butyl acetate plant on chepta 0.6.4 through its command line (`chepta request`), keeping every
output (failures included), CHEPTA's version and commit, and CHEPTA's run timing (rule H). Each run is a file pair in
results-chepta-0.6.4/ and a row in results-chepta-0.6.4/runs.json. Never overwrites a kept run: a rerun gets a suffix.

  python3 cases/butyl-acetate-al-rabiah-2022/run_chepta_0.6.4.py <steps module> [run ids ...]
The steps module (steps_*.py next to this file) defines RUNS: [(run_id, request or callable, note)].
CHEPTA: chepta@0.6.4 from npm (`npm install chepta@0.6.4` outside the repository; CHEPTA_BIN names its `chepta`).
A result header's `commit` field is the caller's repository HEAD, not CHEPTA's: CHEPTA's commit is recorded here.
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
CHEPTA_COMMIT = "53769a545f3960a5b9a390d2559c931db3257468"   # tag v0.6.4; npm package src/ identical to the tag (checked 2026-12-04)
OUT = H / f"results-chepta-{VERSION}"
CHEPTA = [os.environ.get("CHEPTA_BIN", "/home/user/chepta-064/node_modules/.bin/chepta")]
TIME_MS = os.environ.get("BA_TIME_MS", "600000")
WALL_S = int(os.environ.get("BA_WALL_S", "900"))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(rid):
    return json.loads((OUT / f"{rid}.output.json").read_text())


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
    wall = (datetime.datetime.now(datetime.timezone.utc) - t0).total_seconds()
    (OUT / f"{rid}.output.json").write_text(p.stdout)
    if p.stderr.strip():
        (OUT / f"{rid}.stderr.txt").write_text(p.stderr)
    try:
        res = json.loads(p.stdout) if p.stdout.strip() else {}
    except json.JSONDecodeError:
        res = {}
    err = res.get("error") or {}
    runinfo = res.get("run") or {}
    row = {"id": rid, "note": note, "started_at": t0.isoformat(timespec="seconds"), "exit_code": p.returncode,
           "outcome": res.get("outcome"), "error_code": err.get("code"), "error_message": (err.get("message") or "")[:1500],
           "chepta_version": VERSION, "chepta_commit": CHEPTA_COMMIT,
           "elapsed_ms": runinfo.get("elapsed_ms"), "timing": runinfo.get("timing") or res.get("timing"), "wall_s": round(wall, 2),
           "request_file": f.name, "output_file": f"{rid}.output.json",
           "request_sha256": sha(f.read_bytes()), "output_sha256": sha(p.stdout.encode())}
    man = OUT / "runs.json"
    rows = json.loads(man.read_text()) if man.exists() else []
    rows.append(row)
    man.write_text(json.dumps(rows, indent=1) + "\n")
    print(f"{rid}: exit {p.returncode} {res.get('outcome')} {err.get('code') or ''} {(err.get('message') or '')[:400]} [{runinfo.get('elapsed_ms')} ms, wall {wall:.1f} s]", flush=True)
    return rid, res


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for rid, rq, note in mod.RUNS:
        if not only or rid in only:
            run(rid, rq() if callable(rq) else rq, note)
