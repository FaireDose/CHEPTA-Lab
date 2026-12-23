#!/usr/bin/env python3
"""Replay earlier CHEPTA request files, unchanged, on the CHEPTA pinned in package.json (Lab's independent replay of a
release). Each request file is copied byte for byte into cases/<case>/results-chepta-<version>/<id>.request.json (the
source path and its sha256 are recorded) and run with

    chepta request --time-ms N --summary --out <id>.output.json <id>.request.json

The full result is kept unchanged in <id>.output.json, the summary (stdout) in <id>.summary.json, stderr in
<id>.stderr.txt. A replay never overwrites a kept run (a second one gets -r2). The manifest
(results-chepta-<version>/run-manifest.json) records the command, CHEPTA's version and tag commit, the exit code, the
outcome, CHEPTA's run id, run.timing.total_s and the wall time, and how many runs shared the machine (timing note).

  python3 scripts/replay_chepta.py --case cases/methanol-co2-campos-2022 --jobs 2 --time-ms 1800000 \
      results-chepta-0.6.3/mini-ph-H2-CO2-H2O-mhv1 results-chepta-main-415da41/plant-vl-boilup ...

Each run argument is <earlier results folder>/<run id> relative to the case folder. A request written into
results-chepta-<version>/ itself (a new variant, not a replay) is run in place; its manifest entry says so
(replay_of names the same folder).
"""
import argparse
import concurrent.futures as cf
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXIT = {-9: "stopped by Lab (wall time)", 0: "ok", 2: "invalid_input", 3: "missing_data", 4: "unsupported",
        5: "not_converged", 6: "cancelled", 7: "out_of_time", 8: "error", 1: "command line error"}
TAG_COMMIT = {"0.6.4": "53769a545f3960a5b9a390d2559c931db3257468",
              "0.7.0": "3722c9380b39f4a2ceb497c0cc6514cd09fc3b23"}
LOCK = threading.Lock()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--time-ms", default="1800000")
    ap.add_argument("--wall-s", type=int, default=0, help="Lab's own stop (0: time-ms/1000 + 300)")
    ap.add_argument("--engine-dir", help="a CHEPTA clone built from source (npm run build); runs bin/chepta.mjs with node "
                    "instead of the npm pin. Needs --engine-commit; results go to results-chepta-<7-char commit>/")
    ap.add_argument("--engine-commit", help="the full commit the clone is checked out at (verified with git)")
    ap.add_argument("runs", nargs="+")
    a = ap.parse_args()
    case = (ROOT / a.case).resolve()
    source = bool(a.engine_dir)
    if source:
        eng = Path(a.engine_dir).resolve()
        head = subprocess.run(["git", "-C", str(eng), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(eng), "status", "--porcelain", "--untracked-files=no"],
                               capture_output=True, text=True).stdout.strip()
        if not a.engine_commit or head != a.engine_commit or dirty:
            sys.exit(f"engine clone is at {head!r} (local changes: {bool(dirty)}), asked {a.engine_commit!r}")
        chepta = [str(eng / "bin" / "chepta.mjs")]
        chepta = ["node"] + chepta
        version = a.engine_commit[:7]
    else:
        chepta = [str(ROOT / "node_modules" / ".bin" / "chepta")]
        version = subprocess.run(chepta + ["--version"], capture_output=True, text=True).stdout.strip()
        pin = json.loads((ROOT / "package.json").read_text())["dependencies"]["chepta"]
        if version != pin:
            sys.exit(f"node_modules has chepta {version!r}, package.json pins {pin}; run npm ci")
    out = case / f"results-chepta-{version}"
    out.mkdir(exist_ok=True)
    wall = a.wall_s or int(a.time_ms) // 1000 + 300
    lock = {} if source else json.loads((ROOT / "package-lock.json").read_text())["packages"]["node_modules/chepta"]

    def one(spec):
        src = case / f"{spec}.request.json"
        rid = Path(spec).name
        with LOCK:
            if src.parent == out and not (out / f"{rid}.output.json").exists():
                run_id, f = rid, src   # a request written for this version (not a replay): run where it is
            else:
                run_id, k = rid, 2
                while (out / f"{run_id}.request.json").exists():
                    run_id, k = f"{rid}-r{k}", k + 1
                f = out / f"{run_id}.request.json"
                shutil.copyfile(src, f)
        res_f = out / f"{run_id}.output.json"
        t0 = datetime.datetime.now(datetime.timezone.utc)
        cmd = chepta + ["request", "--time-ms", a.time_ms, "--summary", "--out", str(res_f), str(f)]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=wall)
        except subprocess.TimeoutExpired:
            p = subprocess.CompletedProcess(cmd, -9, "", f"Stopped by Lab's runner after {wall} s of wall time.\n")
        t1 = datetime.datetime.now(datetime.timezone.utc)
        (out / f"{run_id}.summary.json").write_text(p.stdout)
        (out / f"{run_id}.stderr.txt").write_text(p.stderr)
        try:
            res = json.loads(res_f.read_text())
        except (OSError, json.JSONDecodeError):
            res = {}
        if not res_f.exists():
            res_f.write_text("")
        run = res.get("run") or {}
        err = res.get("error") or {}
        rec = {"id": run_id, "replay_of": f"{spec}", "source_request_sha256": sha(src),
               "command": f"{'node bin/chepta.mjs' if source else 'chepta'} request --time-ms {a.time_ms} --summary --out {res_f.name} {f.name}",
               "started_at": t0.isoformat(), "wall_s": round((t1 - t0).total_seconds(), 1),
               "exit_code": p.returncode, "exit_meaning": EXIT.get(p.returncode, "unknown"),
               "outcome": res.get("outcome"), "error_code": err.get("code"), "error_message": err.get("message"),
               "chepta_run_id": run.get("id"), "timing_total_s": (run.get("timing") or {}).get("total_s"),
               "elapsed_ms": run.get("elapsed_ms"), "parallel_jobs": a.jobs,
               "request_file_sha256": sha(f), "output_file_sha256": sha(res_f)}
        with LOCK:
            print(run_id, rec["exit_meaning"], rec["timing_total_s"], (err.get("message") or "")[:200], flush=True)
            mf = out / "run-manifest.json"
            man = json.loads(mf.read_text()) if mf.exists() else {"runs": []}
            man.update({"engine": (f"chepta main {a.engine_commit} (built from source; the library version is in each summary; local_changes false)"
                                   if source else f"chepta {version} (npm, Lab's pin; integrity {lock.get('integrity')})"),
                        "chepta_tag_commit": a.engine_commit if source else TAG_COMMIT.get(version),
                        "reporting_note": ("source build: which.engine.commit and local_changes are read from each summary" if source else "on chepta 0.6.4 a result's which.engine.commit is null (on 0.6.3 it named the caller's, Lab's, HEAD); CHEPTA's version is which.engine.library and the engine line above (corrected 2026-12-04 after the AI review, finding 9)"),
                        "node": subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip(),
                        "interface": "chepta request --time-ms N --summary --out RESULT <file> (command line)",
                        "runner": "scripts/replay_chepta.py", "runner_sha256": sha(__file__),
                        "machine": f"{os.cpu_count()} cores; runs listed with parallel_jobs > 1 shared them, so their times are upper bounds"})
            man["runs"] = sorted([r for r in man["runs"] if r["id"] != run_id] + [rec], key=lambda r: r["started_at"])
            mf.write_text(json.dumps(man, indent=1) + "\n")
        return rec

    with cf.ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(one, a.runs))


if __name__ == "__main__":
    main()
