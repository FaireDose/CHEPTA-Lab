# Ethyl acetate: replay on CHEPTA 73ed65a (the 0.7 release candidate)

Draft, written by an AI worker session on 2026-12-22 (Lab Turn 7). **No human review is recorded.** PASS_CRITERIA and the
plant brief are not edited. The compared request is replayed **unchanged** (byte-identical copy; source path and sha256 in
[run-manifest.json](run-manifest.json)), built from source at `73ed65a2c46416a53b86f3cba59f10456d488d5a`
(`git clone`, `git checkout`, `npm ci`, `npm run build`; node 22.24.0). Each summary reads that commit and
`local_changes: false` (the library reports "0.6.4", which is not the pin).

Run `new-plant-dsinit-dist260`, `ok`, `done`; input_hash `0071cd7c070ff491`, databank_hash `2fb376c4b7fc1501` (both as on
939ec66). 134 s (shared machine).

**Criterion 1 holds, unchanged:** tears S27, S7, S21, S15, S24, 34 iterations, last_change 2.48e-6 ≤ 1e-5 (documented
loosened tolerance); no `BALANCE` warning (3.6e-5 kmol/h, limit 0.125); SCDS5, SCDS11, SCDS15 converged; SCDS15's water
specification met.

| Item | 939ec66 | 73ed65a | Change | Tolerance | Crosses? |
|---|---:|---:|---:|---|---|
| product 16, kg/h (+0.41 %) | 12485 | 12485 | none (≤1e-6) | ±2 % | no |
| product 16 ester, mass % (−0.34 points, miss) | 99.5607 | 99.5607 | none (≤1e-6) | ±0.10 points | no |
| S12, S13, kg/h (+6.83 %, miss) | 29180 | 29180 | none (≤1e-6) | ±5 % | no |
| S21, kg/h (+5.06 %, miss) | 24589 | 24589 | none (≤1e-6) | ±5 % | no |
| S14, S15, kg/h (+12.20 %, imposed) | 16696 | 16696 | none (≤1e-6) | excused | no |
| other 22 streams | within | within | none (≤1e-6) | ±5 % | no |
| reactor KREA 4, kW (+12.3 %, miss) | 15251.9 | 15251.9 | none (≤1e-6) | ±10 % | no |
| SCDS11 condenser / reboiler, kW (excused) | −10302.9 / 7976.6 | −10302.9 / 7976.6 | none (≤1e-6) | excused | no |
| SCDS15 condenser, kW (+14.4 %, miss) | −13876.2 | −13876.2 | none (≤1e-6) | ±10 % | no |
| SCDS15 reboiler, kW (+5.7 %) | 17056.2 | 17056.2 | none (≤1e-6) | ±10 % | no |

**No compared quantity moved. The recorded verdict (partial) does not change.**

## The only numbers that moved (beyond 1e-6 relative, anywhere in the four plants)

55 numbers of 2,569, all at trace or residual level; full list with both values in
[diff-939ec66-vs-73ed65a.txt](diff-939ec66-vs-73ed65a.txt).

| What | Relative change | Size |
|---|---|---|
| trace acetic acid in S11, S18–S20, S22–S24, S28 and EXTR8's profile (5e-5 to 2e-4 kmol/h) | 1.3e-5 to 2.3e-5 | about 2e-9 kmol/h |
| EXTR8 acetic-acid recovery | 1.6e-6 (0.7543092 → 0.7543104) | 1e-6 |
| whole-plant energy and material residuals | 2.4e-5 (energy), 4.5e-3 (material) | 4e-5 kW, 2e-7 kmol/h |
| block and column energy residuals, acid balance residual | up to 1.9 (sign changes of values near zero) | about 1e-4 or smaller |
| the loop's `negligibleNegative.passes` | 4 → 5 | one pass |

**Which change.** The same request run on this machine at 939ec66 reproduces the saved 939ec66 output exactly (0
differences), so this is the engine. Rebuilt commit by commit: identical up to `cfaed43`, different from
`b77bf2b` ("Column with much gas ...", part of PR #314, decision 2026-12-22-03). The plant has no gases, so the likely
part is that commit's "trace-sized slopes" for product specifications (SCDS15 has one, the water fraction in the
bottoms): a different Newton step, the same answer within tolerance. That reading of the code was not tested by
removing the lines. Reduced request: [reports/lab-turn7/reduced](../../../reports/lab-turn7/reduced/).
