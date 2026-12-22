# Methanol: replay on CHEPTA 73ed65a (the 0.7 release candidate)

Draft, written by an AI worker session on 2026-12-22 (Lab Turn 7). **No human review is recorded.** PASS_CRITERIA and the
plant brief are not edited. The compared request is replayed **unchanged** (byte-identical copy; source path and sha256 in
[run-manifest.json](run-manifest.json)), built from source at `73ed65a2c46416a53b86f3cba59f10456d488d5a`
(`git clone`, `git checkout`, `npm ci`, `npm run build`; node 22.24.0). Each summary reads that commit and
`local_changes: false` (the library reports "0.6.4", which is not the pin).

Run `plant-pr-B4581`, `ok`, `done`; input_hash `9f0bf35e6a062a2b`, databank_hash `79438428d2ffa8e6` (both as on 939ec66).
CHEPTA time 457 s against 342 s (shared machine; not a speed comparison).

**Criterion 1 holds, unchanged:** tears 19, 35, 26, 28, 39-REC, 52 iterations, last_change 8.85e-8 ≤ 1e-7 (the documented
tolerance); no `BALANCE` warning (4.5e-3 kmol/h, limit 1.93); the column converged.

**Nothing moved:** 0 of 14,806 numbers differ ([diff](diff-939ec66-vs-73ed65a.txt); one solver-log run time).

| Item | 939ec66 | 73ed65a | Change | Tolerance | Crosses? |
|---|---:|---:|---:|---|---|
| 31-MEOH flow, kmol/h (+0.19 %) | 4550.48 | 4550.48 | none (≤1e-6) | ±2 % | no |
| 31-MEOH purity, mol % (+0.039 points) | 99.706 | 99.706 | none (≤1e-6) | ±0.10 points | no |
| 30-WATER purity, mol % | 100.000 | 100.000 | none (≤1e-6) | ±0.10 points | no |
| reactor outlet total, kmol/h (each) | 31642.10 | 31642.10 | none (≤1e-6) | ±5 % | no |
| reactor duty, MW (each) | 35.29 | 35.29 | none (≤1e-6) | ±10 % | no |
| column condenser, MW | 148.36 | 148.36 | none (≤1e-6) | ±10 % | no |
| column reboiler, MW (+21.0 %, ruled "meets") | 64.95 | 64.95 | none (≤1e-6) | ±10 % | no |
| HE1, MW (explained) | 7.85 | 7.85 | none (≤1e-6) | ±10 % | no |
| HE2, MW (explained) | 7.89 | 7.89 | none (≤1e-6) | ±10 % | no |
| HE3, MW | 6.04 | 6.04 | none (≤1e-6) | ±10 % | no |
| CPH2, MW | 12.94 | 12.94 | none (≤1e-6) | ±10 % | no |
| CP-REC, MW | 0.520 | 0.520 | none (≤1e-6) | ±10 % | no |
| excused: 39-REC, kmol/h | 394.34 | 394.34 | none (≤1e-6) | explained | no |
| excused: CO2 in stream 24, mol % | 3.412 | 3.412 | none (≤1e-6) | monitored | no |

All streams and duties: [comparison-939ec66-vs-73ed65a.json](comparison-939ec66-vs-73ed65a.json) (from `../compare_939ec66.py`
with its two folders pointed at 939ec66 and 73ed65a). **The recorded verdict (complete) does not change.**
