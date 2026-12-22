#!/usr/bin/env python3
"""List every number (and string/bool) that differs between two saved outputs of the same request.
Numbers differ when |b-a| > 1e-6 * max(|a|,|b|) and |b-a| > 1e-9 (absolute floor for traces near zero).
Run-specific fields (run, engine, timing) are skipped.
  python3 reports/lab-turn7/diff_replay.py <old>.output.json <new>.output.json [--all]"""
import json
import sys

SKIP = {"run", "engine", "timing", "elapsed_ms", "engine_commit", "engine_local_changes"}


def walk(a, b, p, out, n):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k in SKIP:
                continue
            if k not in a or k not in b:
                out.append((f"{p}.{k}", a.get(k, "<absent>"), b.get(k, "<absent>"), None))
            else:
                walk(a[k], b[k], f"{p}.{k}", out, n)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f"{p}[{i}]", out, n)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        n[0] += 1
        d = abs(b - a)
        if d > 1e-6 * max(abs(a), abs(b)) and d > 1e-9:
            out.append((p, a, b, d / max(abs(a), abs(b))))
    elif a != b:
        out.append((p, a, b, None))


def main(old, new, show_all=False):
    a, b = json.load(open(old)), json.load(open(new))
    out, n = [], [0]
    walk(a, b, "", out, n)
    nums = [x for x in out if x[3] is not None]
    print(f"{n[0]} numbers compared; {len(nums)} differ; {len(out) - len(nums)} other differences")
    for p, x, y, r in (out if show_all else out[:60]):
        print(f"{p}: {str(x)[:90]} -> {str(y)[:90]}" + ("" if r is None else f"  (rel {r:.2e})"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--all" in sys.argv)
