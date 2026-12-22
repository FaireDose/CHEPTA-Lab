#!/usr/bin/env python3
"""Run requests of the HDA case on CHEPTA main 73ed65a (built from source; the library reports 0.6.4) through
`chepta request --summary --out X.output.json X.request.json > X.summary.json`, keeping every run (failures
included) in results/ with a row in results/runs.json. A kept run is never overwritten: a rerun gets a suffix.

Engine: git clone https://github.com/FaireDose/CHEPTA chepta; git checkout 73ed65a2c46416a53b86f3cba59f10456d488d5a;
npm ci; npm run build. Path in HDA_CHEPTA (default: the scratch clone of the Lab Turn 7 worker).

  python3 cases/hda-almutaz-2026/chepta-73ed65a/run.py <steps module> [run ids ...]
"""
import datetime, fcntl, hashlib, importlib, json, os, subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
COMMIT = "73ed65a2c46416a53b86f3cba59f10456d488d5a"
OUT = H / "results"
CHEPTA = ["node", os.environ.get("HDA_CHEPTA", "/tmp/claude-0/s/664548127718/scratchpad/chepta/bin/chepta.mjs")]
TIME_MS = os.environ.get("HDA_TIME_MS", "600000")
WALL_S = int(os.environ.get("HDA_WALL_S", "900"))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def run(run_id, request, note=""):
    OUT.mkdir(exist_ok=True)
    k, rid = 2, run_id
    while (OUT / f"{rid}.request.json").exists():
        rid = f"{run_id}-r{k}"; k += 1
    f = OUT / f"{rid}.request.json"
    f.write_text(json.dumps(request, indent=1) + "\n")
    o = OUT / f"{rid}.output.json"
    t0 = datetime.datetime.now(datetime.timezone.utc); w0 = t0.timestamp()
    try:
        p = subprocess.run(CHEPTA + ["request", "--time-ms", TIME_MS, "--summary", "--out", str(o), str(f)],
                           capture_output=True, text=True, timeout=WALL_S)
    except subprocess.TimeoutExpired:
        p = subprocess.CompletedProcess([], returncode=-9, stdout="", stderr=f"stopped by Lab's runner after {WALL_S} s\n")
    wall = round(datetime.datetime.now(datetime.timezone.utc).timestamp() - w0, 1)
    (OUT / f"{rid}.summary.json").write_text(p.stdout)
    if p.stderr.strip():
        (OUT / f"{rid}.stderr.txt").write_text(p.stderr)
    try:
        res = json.loads(o.read_text()) if o.exists() else {}
    except json.JSONDecodeError:
        res = {}
    err = res.get("error") or {}
    rep = res.get("reproduction") or {}
    row = {"id": rid, "note": note, "started_at": t0.isoformat(timespec="seconds"), "exit_code": p.returncode,
           "outcome": res.get("outcome"), "error_code": err.get("code"), "error_message": (err.get("message") or "")[:1500],
           "engine_commit": rep.get("engine_commit"), "engine_local_changes": rep.get("engine_local_changes"),
           "input_hash": rep.get("input_hash"), "databank_hash": rep.get("databank_hash"),
           "elapsed_ms": (res.get("run") or {}).get("elapsed_ms"), "wall_s": wall,
           "request_sha256": sha(f.read_bytes()), "output_sha256": sha(o.read_bytes()) if o.exists() else None}
    man = OUT / "runs.json"
    with open(H / ".runs.lock", "w") as lock:   # runs go in parallel; one writer of runs.json at a time
        fcntl.flock(lock, fcntl.LOCK_EX)
        rows = json.loads(man.read_text()) if man.exists() else []
        rows.append(row); man.write_text(json.dumps(rows, indent=1) + "\n")
    print(f"{rid}: exit {p.returncode} {res.get('outcome')} {err.get('code') or ''} {(err.get('message') or '')[:600]} [wall {wall} s]", flush=True)
    return rid, res


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for rid, rq, note in mod.RUNS:
        if not only or rid in only:
            run(rid, rq() if callable(rq) else rq, note)
