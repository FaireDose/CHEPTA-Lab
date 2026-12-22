# Butyl acetate: replay on CHEPTA 73ed65a (the 0.7 release candidate)

Draft, written by an AI worker session on 2026-12-22 (Lab Turn 7). **No human review is recorded.** PASS_CRITERIA and the
plant brief are not edited. The compared request is replayed **unchanged** (byte-identical copy; source path and sha256 in
[run-manifest.json](run-manifest.json)), built from source at `73ed65a2c46416a53b86f3cba59f10456d488d5a`
(`git clone`, `git checkout`, `npm ci`, `npm run build`; node 22.24.0). Each summary reads that commit and
`local_changes: false` (the library reports "0.6.4", which is not the pin).

Run `h03-plant-t101ratios-t102wrec0.999`, `ok`, `done`; input_hash `88d69f963a0619c7`, databank_hash `168c67c127e8c867` (both as on 939ec66).
CHEPTA time 910 s against 809 s (shared machine for part of the run; not a speed comparison).

**Criterion 1 holds, unchanged:** tears 12 and 14, 40 passes, last_change 8.56e-6 ≤ 1e-5 (the documented loosened
tolerance); no `BALANCE` warning (6.9e-4 kmol/h, limit 0.0202); T-101, T-102, T-103 converged; T-102's water-recovery
specification met.

**Nothing moved:** 0 of 3,248 numbers differ ([diff](diff-939ec66-vs-73ed65a.txt); only solver-log run times). T-101 has a
partial condenser but is a rigorous column, so the shortcut-column changes do not reach it.

| Item | 939ec66 | 73ed65a | Change | Tolerance | Crosses? |
|---|---:|---:|---:|---|---|
| product flow, kmol/h (−0.92 % vs paper) | 100.07 | 100.07 | none (≤1e-6) | ±2 % | no |
| ester purity, mol % (−0.02 points) | 98.89 | 98.89 | none (≤1e-6) | ±0.10 points | no |
| acid in product, wt % | 0.538 | 0.538 | none (≤1e-6) | none set | no |
| wastewater water fraction (miss) | 0.9807 | 0.9807 | none (≤1e-6) | ±0.005 | no |
| recycle 12, kmol/h (−6.2 %, miss) | 80.37 | 80.37 | none (≤1e-6) | ±5 % | no |
| E-101, kW | −958.4 | −958.4 | none (≤1e-6) | ±10 % | no |
| E-102, kW | −5911 | −5911 | none (≤1e-6) | ±10 % | no |
| T-101 net, kW | 2829 | 2829 | none (≤1e-6) | ±10 % | no |
| T-102 net, kW | 3061 | 3061 | none (≤1e-6) | ±10 % | no |
| T-103 net, kW (−34 %, miss) | 822.7 | 822.7 | none (≤1e-6) | ±10 % | no |
| four reboilers, MW (reported steam figure) | 35.5 | 35.5 | none (≤1e-6) | reported | no |

Full table: [comparison-73ed65a.txt](comparison-73ed65a.txt). **The recorded verdict (released) does not change.**
