#!/usr/bin/env python3
"""Run requests of the butyl acetate plant on CHEPTA at commit 939ec66 (CHEPTA Turn 4 close-out; the library still
reports "0.6.4") through its command line with --summary, keeping every request, full result, summary and stderr
(failures included) in results-chepta-939ec66/ and a row per run in results-chepta-939ec66/runs.json with the engine
commit, local_changes, input_hash and databank_hash read from the result itself. Never overwrites a kept run.

  CHEPTA_DIR=<build of 939ec66> python3 cases/butyl-acetate-al-rabiah-2022/run_chepta_939ec66.py <steps module> [run ids ...]
Build (Lab Turn 5, the maintainer's standing authorization of 2026-12-09):
  git clone https://github.com/FaireDose/CHEPTA chepta && cd chepta && git checkout 939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0 && npm ci && npm run build
"""
import datetime
import fcntl
import hashlib
import importlib
import json
import os
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
PIN = "939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0"
OUT = H / "results-chepta-939ec66"
CHEPTA = ["node", str(Path(os.environ.get("CHEPTA_DIR", "chepta")) / "bin" / "chepta.mjs")]
TIME_MS = os.environ.get("BA_TIME_MS", "600000")
WALL_S = int(os.environ.get("BA_WALL_S", "900"))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(rid):
    return json.loads((OUT / f"{rid}.output.json").read_text())


def run(run_id, request, note=""):
    OUT.mkdir(exist_ok=True)
    k, rid = 2, run_id
    while (OUT / f"{rid}.request.json").exists():
        rid = f"{run_id}-r{k}"
        k += 1
    f = OUT / f"{rid}.request.json"
    o = OUT / f"{rid}.output.json"
    f.write_text(json.dumps(request, indent=1) + "\n")
    t0 = datetime.datetime.now(datetime.timezone.utc)
    try:
        p = subprocess.run(CHEPTA + ["request", "--summary", "--out", str(o), "--time-ms", TIME_MS, str(f)],
                           capture_output=True, text=True, timeout=WALL_S)
    except subprocess.TimeoutExpired:
        p = subprocess.CompletedProcess([], returncode=-9, stdout="", stderr=f"stopped by Lab's runner after {WALL_S} s\n")
    wall = (datetime.datetime.now(datetime.timezone.utc) - t0).total_seconds()
    (OUT / f"{rid}.summary.json").write_text(p.stdout)
    if p.stderr.strip():
        (OUT / f"{rid}.stderr.txt").write_text(p.stderr)
    try:
        res = json.loads(o.read_text()) if o.exists() else {}
    except json.JSONDecodeError:
        res = {}
    err = res.get("error") or {}
    runinfo = res.get("run") or {}
    rep = res.get("reproduction") or {}
    row = {"id": rid, "note": note, "started_at": t0.isoformat(timespec="seconds"), "exit_code": p.returncode,
           "outcome": res.get("outcome"), "status": (res.get("value") or {}).get("status") if isinstance(res.get("value"), dict) else None,
           "error_code": err.get("code"), "error_message": (err.get("message") or "")[:1500],
           "library": rep.get("library"), "engine_commit": rep.get("engine_commit"),
           "local_changes": rep.get("engine_local_changes"), "input_hash": rep.get("input_hash"),
           "databank_hash": rep.get("databank_hash"), "user_data_hash": rep.get("user_data_hash"),
           "elapsed_ms": runinfo.get("elapsed_ms"), "wall_s": round(wall, 2),
           "request_file": f.name, "output_file": o.name if o.exists() else None, "summary_file": f"{rid}.summary.json",
           "request_sha256": sha(f.read_bytes()), "output_sha256": sha(o.read_bytes()) if o.exists() else None}
    if rep.get("engine_commit") and rep.get("engine_commit") != PIN:
        print(f"WARNING: engine commit {rep.get('engine_commit')} is not the pin {PIN}", flush=True)
    man = OUT / "runs.json"
    with open(OUT / ".runs.lock", "w") as lk:   # several runners may share runs.json
        fcntl.flock(lk, fcntl.LOCK_EX)
        rows = json.loads(man.read_text()) if man.exists() else []
        rows.append(row)
        man.write_text(json.dumps(rows, indent=1) + "\n")
    print(f"{rid}: exit {p.returncode} {res.get('outcome')} {err.get('code') or ''} {(err.get('message') or '')[:300]} [{runinfo.get('elapsed_ms')} ms, wall {wall:.1f} s]", flush=True)
    return rid, res


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for rid, rq, note in mod.RUNS:
        if not only or rid in only:
            run(rid, rq() if callable(rq) else rq, note)
            if hasattr(mod, "report"):
                mod.report(rid)
