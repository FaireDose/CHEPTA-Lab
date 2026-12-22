# Ethylene glycol: replay on CHEPTA 73ed65a (the 0.7 release candidate)

Draft, written by an AI worker session on 2026-12-22 (Lab Turn 7). **No human review is recorded.** PASS_CRITERIA and the
plant brief are not edited. The compared request is replayed **unchanged** (byte-identical copy; source path and sha256 in
[run-manifest.json](run-manifest.json)), built from source at `73ed65a2c46416a53b86f3cba59f10456d488d5a`
(`git clone`, `git checkout`, `npm ci`, `npm run build`; node 22.24.0). Each summary reads that commit and
`local_changes: false` (the library reports "0.6.4", which is not the pin).

Runs `w01-plant-p03-nocap-r2` (compared plant), `x02-paper-states` and `u01-reactor-200to199C` (the reference duties of
ruling 1 are computed from the last two; u01 was added for that), all `ok`. w01: input_hash `a84ed3670435529c`,
databank_hash `40e86661e135e4f8` (as on 939ec66); 50.8 s.

**Criterion 1 holds, unchanged:** `done`; one tear (stream 11), last_change 3.4e-12 ≤ 1e-8; no `BALANCE` warning
(3.3e-8 kmol/h, limit 0.229); DEH and MEGCOL converged; the four design specifications met; `rangeMode: lenient`.

**Nothing moved:** 0 numbers differ in the three runs (2,489, 426 and 188 compared; [diff](diff-939ec66-vs-73ed65a.txt)).

| Item | 939ec66 | 73ed65a | Change | Tolerance | Crosses? |
|---|---:|---:|---:|---|---|
| MEG side draw, kmol/h (−0.13 %) | 1111.55 | 1111.55 | none (≤1e-6) | ±2 % | no |
| MEG purity, mol fraction (+0.19 points, purer side) | 0.99961 | 0.99961 | none (≤1e-6) | ±0.10 points | no |
| water removed by effects, kmol/h | 2874.5 | 2874.5 | none (≤1e-6) | ±5 % | no |
| WATER REC, kmol/h | 9871 | 9871 | none (≤1e-6) | ±5 % | no |
| dehydration distillate, kmol/h | 6801 | 6801 | none (≤1e-6) | ±5 % | no |
| Q1+Q2+Q3, kW | 18090.9 | 18090.9 | none (≤1e-6) | ±10 % | no |
| E-100, kW (+25.0 % Table 8; +0.41 % Table 3 states) | 55592 | 55592 | none (≤1e-6) | ±10 % | no |
| reactor, kW (+31.0 % Table 8; +0.40 % Table 3 states) | 43121 | 43121 | none (≤1e-6) | ±10 % | no |
| chiller E-101, kW (+13.9 %) | 18954 | 18954 | none (≤1e-6) | ±10 % | no |
| E-102, kW (−10.4 %) | 7480 | 7480 | none (≤1e-6) | ±10 % | no |
| dehydration condenser / reboiler, kW | 107020 / 94524 | 107020 / 94524 | none (≤1e-6) | ±10 % | no |
| MEG reboiler, kW | 20990 | 20990 | none (≤1e-6) | ±10 % | no |

Full criteria output: [criteria-73ed65a.md](criteria-73ed65a.md). **The recorded verdict (complete by the maintainer's
rulings) does not change.**
