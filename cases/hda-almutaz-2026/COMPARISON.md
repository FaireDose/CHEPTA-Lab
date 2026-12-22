# HDA with membrane hydrogen recovery: comparison with the paper (Lab Turns 5 and 7)

Almutaz & Al-Rabiah, *Processes* 14(23) 3786, doi:10.3390/pr14233786 (CC BY 4.0). The Turn 5 runs (CHEPTA
`939ec66`) were made by the Lab Turn 5 worker (an AI session) on 2026-12-12, the Turn 7 runs (`73ed65a`) by another AI session on 2026-12-22. **Nothing here has been reviewed by a person; no AI review session
has checked it yet.** Tasks stay draft.

**Wording corrected 2026-12-22 (no number of Turn 5 changed).** "Stabiliser" is Lab's word. After the second flash the
paper draws a heater and an unnamed drum (Fig. 1) and prints no setting for them; the main text and S1 do not mention
the vessel. The large benzene loss below follows from **Lab's own target** for that drum (0.01 kmol/h methane in the
column feed), not from the paper's drum. See the [drum map](#drum-map-what-the-drum-does-at-other-temperatures).

## Turn 7: with Lab's column (CHEPTA `73ed65a`, 2026-12-22)

**The paper-reproduction verdict stays PARTIAL.** The column below is **Lab's addition to the paper's flowsheet**: the
paper has a heater and an unnamed drum there (Fig. 1). These runs follow `predeclared/PREDECLARED_T7_AMENDMENT.md`,
fixed before any run (all four fingerprints `OK`). Built and run by an AI session; not reviewed by anyone.

**Result.** With a small stabiliser column in place of the drum, the conventional plant is within tolerance on all 16
quantities, the 5 bar membrane plant on 14 of its 15 (the miss is the small H2 residual in the fuel gas, +9.0 %), and the 10 bar
plant (secondary, no verdict) on all 15. The column loses 0.05 % of the benzene made; the drum with Lab's 0.01 kmol/h target lost 25 %.

**The column:** 10 theoretical stages, condenser and reboiler included, feed on stage 4 at 80 °C, 280 kPa, no pressure
drop; partial condenser at 38 °C, vapour to the fuel gas; bottoms to the benzene column. In the membrane cases fresh methane is held
at 15.0 kmol/h and only H2 varies, to the conventional run's reactor-inlet H2/toluene ratio (5.28283).

Engine: `73ed65a2c46416a53b86f3cba59f10456d488d5a`, built from source, `local_changes: false` in all 30 runs. Criterion 1
holds for `s05`, `m05` and `m06`: `ok`/`done`, no BALANCE warning, loop last change ≤ 1e-8, every design
specification met, the rigorous column converged. One shortcut column (the benzene column) as in Turn 5.

### Reflux ratio chosen: 0.5

| Reflux ratio | Run | Methane in the bottoms, kmol/h (limit 0.01) | Benzene lost at the top, kmol/h | Condenser, kW | Reboiler, kW |
|---|---|---|---|---|---|
| **0.5** | `s05` (`s01` refused, see below) | 1.3e-9 | 0.05320 | 3.65 | 271.3 |
| 1 | `s02` | 3.7e-10 | 0.05332 | 7.26 | 274.9 |
| 2 | `s03` | 1.5e-10 | 0.05335 | 14.51 | 282.1 |
| 5 | `s04` | 3.9e-11 | 0.05335 | 36.32 | 304.0 |

All four meet the limit by a factor of a million or more, so the rule (the smallest that works) gives 0.5. The reflux
hardly matters: the loss is set by the 38 °C condenser, which fixes how much benzene the gas carries.

**A solver route was needed at 0.5.** The column's own search refused `condenser_T_K` 38 °C with a reflux ratio of 0.5
(`s01`, and alone `a01`: OUT_OF_RANGE), wrongly (CR-2 below). In `s05`, `m05` and `m06` the same 38 °C is reached
by a flowsheet design specification on the distillate flow. Both predeclared specifications hold. Check at a reflux ratio of 1, where both
routes work: `s06` equals `s02` to 7 digits in the benzene loss.

### Conventional plant

| Quantity | Paper | Tolerance | **With Lab's column** `s05-conv-R0.5-spec` | Deviation | Within | Turn 5 verdict run `c04` | Ideal separator `p01` |
|---|---|---|---|---|---|---|---|
| Benzene product flow (15), benzene kmol/h | 105.079 | ±2 % | 105.09 | +0.01 % | yes | −28.84 % (miss) | +0.06 % |
| Benzene product purity (mole fraction) | 0.9962 | ±0.1 points | 0.996217 | +0.002 points | yes | −0.071 points | +0.002 points |
| Fuel gas (16) kmol/h | 304.219 | ±5 % | 304.211 | −0.00 % | yes | +9.98 % (miss) | −0.02 % |
| H2 in fuel gas kmol/h | 178.01 | ±5 % | 178.007 | −0.00 % | yes | +2.56 % | −0.00 % |
| Stream 5 total kmol/h | 758.9 | ±5 % | 761.843 | +0.39 % | yes | +0.46 % | +0.39 % |
| Stream 7 total kmol/h | 42.6 | ±5 % | 42.7652 | +0.39 % | yes | +0.46 % | +0.39 % |
| Stream 8 total kmol/h | 1101 | ±5 % | 1105.27 | +0.39 % | yes | +0.46 % | +0.39 % |
| Stream 9 total kmol/h | 1246.8 | ±5 % | 1249.89 | +0.25 % | yes | −0.22 % | +0.25 % |
| Stream 11 total kmol/h | 35.6 | ±5 % | 35.583 | −0.05 % | yes | −17.97 % (miss) | −0.04 % |
| Stream 18 total kmol/h | 142 | ±5 % | 141.724 | −0.19 % | yes | −4.69 % | −0.19 % |
| Reactor outlet T (9) C | 653.7 | ±3 K | 653.333 | −0.37 K | yes | −1.76 K | −0.37 K |
| Compressor power kW | 41.91 | ±10 % | 42.0526 | +0.34 % | yes | +0.48 % | +0.34 % |
| Reboiler duty kW | 2336.31 | ±10 % | 2135.23 | −8.61 % | yes | −33.12 % (miss) | +1.05 % |
| Heating utility GJ/h (heaters, furnace, reboiler) | 51.67 | ±10 % | 51.7545 | +0.16 % | yes | −4.05 % | −0.15 % |
| Cooling utility GJ/h (coolers, condenser) | 55.52 | ±10 % | 55.579 | +0.11 % | yes | −6.42 % | −0.19 % |
| Reflux ratio (computed) | 1.48676 | ±5 % | 1.49934 | +0.85 % | yes | +4.19 % | −2.58 % |

### Membrane plant, 5 bar

| Quantity | Paper | Tolerance | **With Lab's column** `m06-mem5-R0.5-start` | Deviation | Within | Turn 5 verdict run `m01` | Ideal separator `p12` |
|---|---|---|---|---|---|---|---|
| Fresh H2 requirement kmol/h | 110.7 | ±5 % | 110.252 | −0.40 % | yes | −3.73 % | −0.40 % |
| Fuel-gas flow kmol/h | 125.244 | ±5 % | 125.42 | +0.14 % | yes | +6.68 % (miss) | +0.11 % |
| H2 in fuel gas kmol/h | 1.815 | ±5 % | 1.97758 | +8.96 % | **no** | −17.27 % (miss) | +8.96 % (miss) |
| Membrane feed flow kmol/h | 817.143 | ±5 % | 819.548 | +0.29 % | yes | +1.88 % | +0.29 % |
| Membrane feed x_H2 | 0.798 | ±0.5 points | 0.797486 | −0.051 points | yes | +1.786 points (miss) | −0.052 points |
| Combined permeate flow kmol/h | 694.75 | ±5 % | 696.393 | +0.24 % | yes | +3.97 % | +0.24 % |
| Permeate x_H2 | 0.93726 | ±0.5 points | 0.93684 | −0.042 points | yes | +0.212 points | −0.042 points |
| Retentate flow kmol/h | 122.392 | ±5 % | 123.155 | +0.62 % | yes | −9.94 % (miss) | +0.62 % |
| Retentate x_H2 (reported) | 0.00795 | reported | 0.00949699 | +0.155 points | reported | −0.156 points | +0.155 points |
| Membrane H2 recovery | 0.9985 | ±0.5 points | 0.99821 | −0.029 points | yes | +0.046 points | −0.029 points |
| Total compressor power kW | 1192.6 | ±10 % | 1187.14 | −0.46 % | yes | +3.27 % | −0.46 % |
| Reactor outlet T C | 679.5 | ±3 K | 679.14 | −0.36 K | yes | −1.77 K | −0.36 K |
| Heating utility GJ/h | 39.64 | ±10 % | 39.6897 | +0.13 % | yes | −3.73 % | −0.27 % |
| Cooling utility GJ/h | 47.57 | ±10 % | 47.5609 | −0.02 % | yes | −5.02 % | −0.35 % |
| Reboiler duty kW | 2418.81 | ±10 % | 2218.47 | −8.28 % | yes | −24.82 % (miss) | +0.90 % |
| Benzene purity | 0.9962 | ±0.1 points | 0.996201 | +0.000 points | yes | −0.048 points | +0.000 points |

### Membrane plant, 10 bar (secondary, no verdict)

| Quantity | Paper | Tolerance | **With Lab's column** `m05-mem10-R0.5-start` | Deviation | Within | Turn 5 verdict run `m03` | Ideal separator `p22` |
|---|---|---|---|---|---|---|---|
| Fresh H2 requirement kmol/h | 133.3 | ±5 % | 133.438 | +0.10 % | yes | −5.37 % (miss) | +0.10 % |
| Fuel-gas flow kmol/h | 147.851 | ±5 % | 148.6 | +0.51 % | yes | +3.82 % | +0.48 % |
| H2 in fuel gas kmol/h | 24.421 | ±5 % | 25.1629 | +3.04 % | yes | −14.16 % (miss) | +3.04 % |
| Membrane feed flow kmol/h | 804.64 | ±5 % | 806.833 | +0.27 % | yes | +2.12 % | +0.27 % |
| Membrane feed x_H2 | 0.810495 | ±0.5 points | 0.810041 | −0.045 points | yes | +1.705 points (miss) | −0.046 points |
| Permeate flow kmol/h | 659.533 | ±5 % | 660.426 | +0.14 % | yes | +4.74 % | +0.13 % |
| Permeate x_H2 | 0.953076 | ±0.5 points | 0.952758 | −0.032 points | yes | +0.210 points | −0.032 points |
| Retentate flow kmol/h | 145.106 | ±5 % | 146.407 | +0.90 % | yes | −9.80 % (miss) | +0.90 % |
| Retentate x_H2 | 0.16244 | ±0.5 points | 0.166265 | +0.382 points | yes | −0.847 points (miss) | +0.382 points |
| Membrane H2 recovery | 0.9638 | ±0.5 points | 0.962755 | −0.105 points | yes | +0.656 points (miss) | −0.105 points |
| Total compressor power kW | 579.1 | ±10 % | 578.384 | −0.12 % | yes | +4.48 % | −0.12 % |
| Heating utility GJ/h | 41.38 | ±10 % | 41.4413 | +0.15 % | yes | −3.18 % | −0.23 % |
| Cooling utility GJ/h | 47.1 | ±10 % | 47.1156 | +0.03 % | yes | −4.76 % | −0.30 % |
| Reboiler duty kW | 2418.66 | ±10 % | 2218.18 | −8.29 % | yes | −24.25 % (miss) | +0.90 % |
| Benzene purity | 0.9962 | ±0.1 points | 0.996201 | +0.000 points | yes | −0.046 points | +0.000 points |

Heating and cooling here include the added column's own reboiler and condenser. "Reboiler duty" is the benzene column's
alone, as in the paper.

**Reading the tables.**
- **Reboiler −8.6, −8.3, −8.3 %: within tolerance, but lower than with the ideal separator, because of the added column.** It sends its bottoms
  to the benzene column at 123 °C; the separator sent them at 80 °C. The heat has moved: the two reboilers
  together take 2406.5 kW in the conventional plant (+3.0 % on the paper's one).
- **H2 in the fuel gas, 5 bar, +9.0 %: the same miss as the ideal separator.** It is 2.0 against 1.8 kmol/h, 0.2 to 0.3 % of the
  membrane-feed H2, and it changes sign with the number of membrane cells (−10.8 % at 100). The added column has no part in it.
- **The agreement does not show that the paper had such a column.** The ideal separator agrees equally well.

### Where the benzene goes

kmol/h, and share of the benzene made in the reactor (9 minus the reactor inlet).

| | Conventional, drum (`c04`) | **Conventional, Lab's column (`s05`)** | 5 bar, drum (`m01`, Turn 5) | **5 bar, Lab's column (`m06`)** | **10 bar, Lab's column (`m05`)** |
|---|---|---|---|---|---|
| Made in the reactor | 103.435 | 107.993 | 105.065 | 108.274 | 108.275 |
| Lost at the top of the column (or in the drum vapour) | 25.833 (24.98 %) | **0.0532 (0.049 %)** | 18.086 (17.21 %) | **0.0392 (0.036 %)** | **0.0380 (0.035 %)** |
| Lost in the purge (membrane cases: in the retentate) | 2.651 (2.56 %) | 2.661 (2.46 %) | 0 | 0 | 0 |
| Lost in the second-flash gas | 0.175 (0.17 %) | 0.189 (0.17 %) | 0.106 (0.10 %) | 0.115 (0.11 %) | 0.112 (0.10 %) |
| Benzene product | 74.776 | 105.090 (97.31 %) | 86.873 | 108.120 (99.86 %) | 108.125 (99.86 %) |
| Methane in the benzene product | 0.010 | 1.3e-9 | 0.010 | 1.1e-9 | 1.1e-9 |
| Column condenser / reboiler, kW | — | 3.65 / 271.3 | — | 2.70 / 266.0 | 2.62 / 266.2 |

- **The coordinator's estimate before the run, about 0.05 kmol/h (0.05 %) at the column top, was right** for the
  conventional plant: 0.053 kmol/h, 0.049 %. The membrane cases are lower, 0.04 kmol/h, because less gas is dissolved.
- In the conventional plant the purge is now the largest benzene loss, 50 times the column's. No benzene leaves in the retentate because the
  pretreatment is an ideal separator (the paper's conditioned-feed assumption), not because a real one would lose none.
- **Methane balance, 5 bar:** 15.000 fresh + 108.274 made = 123.274 in the fuel gas (retentate 121.985, second flash
  0.899, column top 0.390).

### Sensitivities (no verdict)

| Varied | Runs | Result |
|---|---|---|
| Stages 6, 8, 12, 15 (feed kept on 4; conventional, reflux 0.5) | `n11`-`n14` | methane left 0.0016, 1.4e-6, then below 1e-11 kmol/h; benzene lost 0.0530 to 0.0532; no compared quantity leaves its tolerance. Six stages already meet the limit |
| 100 membrane cells, 5 bar | `n06` | H2 in the fuel gas −10.8 % (50 cells: +9.0 %); all others within |
| 100 membrane cells, 10 bar | `n03` | all within |

### Bridge: Turn 5's requests on the new engine

`c04` and `m01` replayed unchanged (same input and databank hashes), both `ok`. Every stream and every other unit is the
same to 1e-6 relative; only the shortcut benzene column's internals moved. No row changed between within and not within.

| | `c04` 939ec66 → 73ed65a | `m01` 939ec66 → 73ed65a |
|---|---|---|
| Reboiler, kW | 1562.60 → 1567.09 (+0.29 %) | 1818.55 → 1823.53 (+0.27 %) |
| Condenser, kW | 1562.25 → 1566.74 | 1794.11 → 1799.08 |
| Reflux ratio | 1.5491 → 1.5565 (+0.47 %) | 1.5213 → 1.5283 (+0.46 %) |
| Equilibrium stages | 25.21 → 25.29 | 25.27 → 25.34 |
| Volatility benzene/toluene at the feed | 2.1253 → 2.1192 | 2.1254 → 2.1195 |
| Its reference temperature, °C | 123.30 → 124.10 | 123.05 → 123.82 |
| Run time, s | 11.4 → 19.9 | 74.7 → 119.0 (other runs shared the machine; not a speed comparison) |

Cause: CHEPTA #313 takes the feed's volatilities without its dissolved gases (its decision 2026-12-22-02). The effect is small here because
0.01 kmol/h methane is left. The Turn 5 separator runs `p01`, `p12` and `p22` have no gas in that feed; they were not rerun.

### Adjustments in Turn 7

| Unit | Setting | Paper | Ours | Change | Why | Runs |
|---|---|---|---|---|---|---|
| Drum after the second flash | unit type | a heater and an unnamed drum (Fig. 1) | a stabiliser column: 10 stages, feed on 4, 38 °C, 280 kPa, reflux 0.5 | **Lab's addition** | the maintainer's decision, 2026-12-22 | s, m, n runs |
| 18-heater | outlet | not reported | 80 °C, 280 kPa | Lab choice, predeclared | feed of the column | all |
| Lab's column | how 38 °C is reached at reflux 0.5 | — | flowsheet design specification TCOND on the distillate flow | solver route | the column's own search refuses it (CR-2) | s01, a01 → s05, a06; check s06 = s02 |
| Fresh gas (membrane) | methane | 15.0 by the paper's balance (derived) | 15.0 kmol/h held, only H2 varied | predeclared rule | the maintainer's decision (2) | m, n01-n06 |
| Membrane runs, reflux 0.5 | solver start | — | tears, fresh H2 and distillate flow from the reflux 1 run of the same case; distillate bounds 0.95 to 2.5 times that start | solver start | from the default start the distillate asked was below the gas in the feed, or its bound was reached | m01, m02, n01, n02, n04 failed → m06, m05, n06, n03 (starts m03, m04, n05) |

### Range notes in Turn 7

The same pairs as in Turn 5 (below), now also inside Lab's column at 311 to 396 K: H2 + CH4 from data at 100 to 120 K,
benzene + toluene from data at 354 to 379 K. Methane + benzene, which governs the methane left, is inside its data
(278 to 501 K). The benzene lost at the top follows from its vapour pressure at 38 °C.

## Turn 5 verdict: **PARTIAL** (both cases)

Read against `predeclared/PREDECLARED.md` as amended by `predeclared/PREDECLARED_T5_ADDENDUM.md` (the addendum wins).
The fingerprints in `predeclared/SHA256SUMS` were checked before the first run and again before commit: both files
`OK` (`sha256sum -c SHA256SUMS`). Neither file was edited.

| | Conventional (run `c04-conv-A-90-125`) | Membrane 5 bar (run `m01-mem5-A`) |
|---|---|---|
| Criterion 1 (closed) | **holds**: `ok`/`done`, no BALANCE warning, one loop (tears 12, 11) last change 5.7e-9 ≤ 1e-8, design spec STAB met, shortcut column solved | **holds**: `ok`/`done`, no BALANCE warning, loop last change ≤ 1e-8, STAB and H2RATIO met |
| Stand-in for a paper unit | none (the drum after the second flash is a flash, as predeclared; its methane target is Lab's) | none (the pretreatment separator is the paper's own ideal component separator) |
| Compared quantities | **4 of 16 miss**: benzene product −28.8 %, fuel gas +10.0 %, stream 11 −18.0 %, reboiler −33.1 % | **5 of 15 miss** (1 reported only): fuel gas +6.7 %, H2 in fuel gas −17.3 %, membrane feed x_H2 +1.79 points, retentate −9.9 %, reboiler −24.8 % |
| Verdict | **partial** | **partial** |

Engine: CHEPTA main `939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0`, built from source (`npm ci`, `npm run build`); every
summary reports `which.engine.commit` = that commit and `local_changes: false` (results/runs.json lists it per run).
The library reports "0.6.4", which is not the pin. Databank hash `f18e65d2d8fda412`. Method SRK with CHEPTA's own
k_ij, not tuned.

**Why partial, in one sentence:** Lab's predeclared target for the drum after the second flash (a design specification of
0.01 kmol/h methane in the column feed; the paper gives no setting) can only be met by boiling off a quarter of the benzene,
and the predeclared fresh-gas rule (286:15) gives the membrane loop a third of the paper's fresh methane; the two
post-hoc readings that remove those two choices bring every compared quantity but one small residual within tolerance
(below), so the misses come from the two predeclared modelling choices, not from CHEPTA's units or thermodynamics.
These post-hoc readings explain; they are never the verdict.

## Conventional base case

Paper: Table S2, Table 2, Table S4 (locators in `streams.json`, `equipment.json`). "Ours" is run `c04-conv-A-90-125`
(the verdict run). The last column is the post-hoc component-separator stabiliser, run `p01-conv-SEP`
(**post-hoc explanation only**).

| Quantity | Paper | Ours (verdict) | Deviation | Tolerance | Within | Post-hoc SEP `p01` |
|---|---|---|---|---|---|---|
| Benzene product flow (benzene in 15), kmol/h | 105.079 | 74.776 | −28.84 % | ±2 % | **no** | 105.144 (+0.06 %) |
| Benzene product purity, mole fraction | 0.9962 | 0.99549 | −0.071 points | ±0.10 points | yes | 0.99622 (+0.002) |
| Fuel gas (16), kmol/h | 304.219 | 334.585 | +9.98 % | ±5 % | **no** | 304.157 (−0.02 %) |
| H2 in fuel gas, kmol/h | 178.010 | 182.565 | +2.56 % | ±5 % | yes | 178.007 (−0.00 %) |
| Stream 5, kmol/h | 758.9 | 762.40 | +0.46 % | ±5 % | yes | 761.84 (+0.39 %) |
| Stream 7, kmol/h | 42.6 | 42.80 | +0.46 % | ±5 % | yes | 42.77 (+0.39 %) |
| Stream 8, kmol/h | 1101.0 | 1106.07 | +0.46 % | ±5 % | yes | 1105.27 (+0.39 %) |
| Stream 9, kmol/h | 1246.8 | 1244.09 | −0.22 % | ±5 % | yes | 1249.89 (+0.25 %) |
| Stream 11, kmol/h | 35.6 | 29.20 | −17.97 % | ±5 % | **no** | 35.58 (−0.04 %) |
| Stream 18, kmol/h | 142.0 | 135.34 | −4.69 % | ±5 % | yes | 141.73 (−0.19 %) |
| Reactor outlet T (9), °C | 653.7 | 651.94 | −1.76 K | ±3 K | yes | 653.33 (−0.37 K) |
| Compressor power, kW | 41.91 | 42.11 | +0.48 % | ±10 % | yes | 42.05 (+0.34 %) |
| Reboiler duty, kW | 2336.31 | 1562.60 | −33.12 % | ±10 % | **no** | 2360.80 (+1.05 %) |
| Heating utility (HTR, furnace, 18-heater, reboiler), GJ/h | 51.67 | 49.58 | −4.05 % | ±10 % | yes | 51.59 (−0.15 %) |
| Cooling utility (reactor cooler, product cooler, condenser), GJ/h | 55.52 | 51.95 | −6.42 % | ±10 % | yes | 55.41 (−0.19 %) |
| Reflux ratio (computed) | 1.48676 | 1.5491 | +4.19 % | ±5 % | yes | 1.4485 (−2.58 %) |

Also reported (not compared): bottoms 11 at 149.38 °C (paper 149.3 °C; post-hoc 149.19 °C); the stabiliser vessel at
123.3 °C (the design spec's answer, HTR18 T = 396.45 K); vessel vapour 31.0 kmol/h (benzene 25.83, toluene 4.63,
methane 0.53, hydrogen 0.026), against the paper's 0.8 kmol/h derived by difference (`streams.json`, audit notes).

### The misses, explained from the process (decision 1; no tolerance loosened)

1. **Benzene product −28.8 %, fuel gas +10.0 %, stream 11 −18 %, reboiler −33 % have one cause: Lab's
   0.01 kmol/h methane target for the drum.** Stream 18 carries about 0.57 kmol/h of methane dissolved in 135 kmol/h of aromatics. To leave only
   0.01 kmol/h methane in the column feed (predeclared A), one equilibrium stage at 280 kPa has to be heated to its
   near-bubble region: the map runs `c11`-`c23` (vessel fixed at 90, 110, 115, 118, 120, 122, 124, 126 °C) give
   methane in the column feed 0.395, 0.196, 0.128, 0.084, 0.054, 0.025, 0.0056, 0.0011 kmol/h while the vapour's
   benzene rises 0.13, 0.93, 1.9, 3.3, 5.6, 12.5, 37.2, 65.9 kmol/h. At 0.01 kmol/h (123.3 °C) 25 % of the benzene goes
   overhead to the fuel gas. The column then gets less benzene and toluene (stream 11 down, reboiler down). A milder drum keeps the benzene but
   leaves methane in the product (drum map below). The paper's own balance puts only 0.8 kmol/h in the drum's vapour (derived
   by difference), and its Table S2 shows 0.0 methane in the benzene product. No drum run here gives both; an ideal
   component separator does (post-hoc `p01`, every quantity within tolerance). That the authors used one is Lab's
   inference: the paper does not say. Product purity is within tolerance, but by
   decision 4 a purer product counts only if its flow is within tolerance: it is not.
2. **The fallbacks that would avoid the flash fail.** B (no vessel, total condenser): refused, the gases reach the
   total condenser and the distillate (x_CH4 0.0054, x_H2 0.00025) has no bubble temperature at 250 kPa (`c06-conv-B`,
   NO_CONVERGENCE). B2 (Lab addition: partial condenser, then the product cooler to 38 °C at 230 kPa and a flash):
   refused with **the same message** (`c07-conv-B2`): CHEPTA's shortcut column takes the bubble point of the
   distillate's composition at the top pressure even with a partial condenser. This is an engine limitation, written
   case-free as CR-1 below. B2 therefore produced no plant.
3. **Diagnostic (labelled, not a verdict):** `d01-conv-A-databank-kij` reruns A with every SRK pair on the databank tier
   (`thermo.prefer: ["databank"]`): benzene product −29.9 %, fuel gas +10.3 %. The new fitted k_ij of `939ec66` are not
   the cause.

### Drum map: what the drum does at other temperatures

Added 2026-12-22 from the saved Turn 5 outputs; no new run. The drum (280 kPa) is held at a fixed temperature, with no
methane target; `c04` is the verdict run with the target. Deviations are from the paper; tolerances are PREDECLARED's.
Reproduce with `python3 -B chepta-939ec66/drum_map.py`. These runs explain; they are not verdicts.

| Run | Drum, °C | Methane left in the column feed, kmol/h | Benzene in the drum vapour, kmol/h | … as a share of the benzene made | Benzene product | within ±2 % | Purity | within ±0.10 points |
|---|---|---|---|---|---|---|---|---|
| `c10` | 60 | no plant: `not_converged` | | | | | | |
| `c11` | 90.0 | 0.3951 | 0.13 | 0.12 % | −0.07 % | yes | −0.379 points | **no** |
| `c12` | 110.0 | 0.1955 | 0.93 | 0.86 % | −0.95 % | yes | −0.189 points | **no** |
| `c13` | 115.0 | 0.1282 | 1.88 | 1.75 % | −2.00 % | yes | −0.127 points | **no** |
| `c14` | 118.0 | 0.0843 | 3.33 | 3.10 % | −3.58 % | **no** | −0.088 points | yes |
| `c20` | 120.0 | 0.0540 | 5.63 | 5.25 % | −6.12 % | **no** | −0.064 points | yes |
| `c21` | 122.0 | 0.0245 | 12.46 | 11.75 % | −13.71 % | **no** | −0.051 points | yes |
| `c04` | 123.3 | 0.0100 | 25.83 | 24.98 % | −28.84 % | **no** | −0.071 points | yes |
| `c22` | 124.0 | 0.0056 | 37.16 | 36.83 % | −42.02 % | **no** | −0.103 points | **no** |
| `c23` | 126.0 | 0.0011 | 65.94 | 72.21 % | −78.49 % | **no** | −0.249 points | **no** |

- **The 25 % benzene loss follows from Lab's 0.01 kmol/h target.** At 90 to 115 °C the drum loses 0.1 to 1.8 % of the
  benzene made, and the product flow is within ±2 % (at 115 °C only just).
- **What a milder drum costs is purity.** The column has a total condenser and no vent, so all the methane left in the
  column feed ends in the benzene product (0.395, 0.196 and 0.128 kmol/h at 90, 110 and 115 °C).
- **No drum temperature run met both limits.** The flow is within tolerance up to 115 °C and the purity only from
  118 °C. Nothing was run between 115 and 118 °C; both trends are smooth there, and the flow is already at its limit
  at 115 °C while the purity is not yet within its own, so a drum that meets both is not expected.
- Above about 122 °C the purity falls again: so much benzene has left that the toluene in the distillate weighs more.
- At 60 °C (`c10`) the column refused its distillate: too much dissolved gas for a total condenser at 250 kPa.

## Membrane case, 5 bar, 4000 m² (selected single stage)

Paper: Tables 3, 5, S3, S4; reactor 679.5 °C from the main text. "Ours" is run `m01-mem5-A` (stabiliser A; fresh gas at
286:15 by the design spec H2RATIO holding the reactor-inlet H2/toluene at `c04`'s 5.6043). The last two columns are
**post-hoc explanations only**: `p11` = stabiliser as a component separator (ratio from `p01`, 5.2828); `p12` = the
same plus fresh methane held at 15.0 kmol/h (only H2 varied).

| Quantity | Paper | Ours (verdict) | Deviation | Tolerance | Within | Post-hoc `p11` | Post-hoc `p12` |
|---|---|---|---|---|---|---|---|
| Fresh H2, kmol/h | 110.70 | 106.57 | −3.73 % | ±5 % | yes | 109.89 (−0.7 %) | 110.25 (−0.4 %) |
| Fuel-gas flow, kmol/h | 125.244 | 133.61 | +6.68 % | ±5 % | **no** | 115.78 (−7.6 %) | 125.38 (+0.1 %) |
| H2 in fuel gas, kmol/h | 1.815 | 1.502 | −17.27 % | ±5 % (small absolute) | **no** | 1.614 (−11.1 %) | 1.978 (+9.0 %) |
| Membrane feed, kmol/h | 817.143 | 832.53 | +1.88 % | ±5 % | yes | 810.36 (−0.8 %) | 819.55 (+0.3 %) |
| Membrane feed x_H2 | 0.7980 | 0.81586 | +1.786 points | ±0.5 points | **no** | +0.852 | −0.052 |
| Combined permeate, kmol/h | 694.7504 | 722.31 | +3.97 % | ±5 % | yes | +0.29 % | +0.24 % |
| Permeate x_H2 | 0.93726 | 0.93938 | +0.212 points | ±0.5 points | yes | −0.038 | −0.042 |
| Retentate, kmol/h | 122.3922 | 110.23 | −9.94 % | ±5 % | **no** | −7.18 % | +0.62 % |
| Retentate x_H2 | 0.00795 | 0.00639 | −0.156 points | reported | — | 0.00701 | 0.00950 |
| Membrane H2 recovery | 99.85 % | 99.896 % | +0.046 points | ±0.5 points | yes | +0.028 | −0.029 |
| Total compressor power, kW | 1192.60 | 1231.58 (K2 1169.67 + K1 61.90) | +3.27 % | ±10 % | yes | −0.41 % | −0.46 % |
| Reactor outlet T, °C | 679.5 | 677.73 | −1.77 K | ±3 K | yes | +0.44 K | −0.36 K |
| Heating utility, GJ/h | 39.64 | 38.16 | −3.73 % | ±10 % | yes | −0.97 % | −0.27 % |
| Cooling utility, GJ/h | 47.57 | 45.18 | −5.02 % | ±10 % | yes | −0.91 % | −0.35 % |
| Reboiler duty, kW | 2418.81 | 1818.55 | −24.82 % | ±10 % | **no** | +0.89 % | +0.90 % |
| Benzene purity | 0.9962 | 0.99572 | −0.048 points | ±0.10 points | yes | 0.99620 | 0.99620 |

Also reported: benzene product 86.87 kmol/h (verdict) against the main text's 108.132 (Section 3.4); `p12` 108.159
(+0.03 %). Membrane duty (isothermal) −6.0 kW, pretreatment separator −68.5 kW: neither is in the utility sums. The
added compressor's outlet is 232 °C; the paper draws no aftercooler (Fig. 5) and none is modelled.

### The misses, explained

1. **Reboiler −24.8 %**: Lab's methane target for the drum, as in the conventional case (column feed 111.8 against 141 kmol/h).
2. **Membrane feed x_H2 +1.79 points, retentate −9.9 %, fuel gas +6.7 %**: two predeclared choices act together.
   (a) PREDECLARED item 8 keeps the fresh gas at 286:15, so with 106.6 kmol/h H2 it brings 5.6 kmol/h methane. The
   paper's own Table S3 implies about 15: its retentate carries 122.39 × (1 − 0.00795) = 121.4 kmol/h methane, which
   with about 108 kmol/h formed needs about 15 kmol/h fresh (derived; `streams.json` audit notes). Less methane in the
   loop means a richer membrane feed and a smaller retentate. (b) The ratio target 5.604 comes from `c04`, whose
   stabiliser sent toluene to the fuel gas and so lowered the toluene recycle: the reactor sees more H2 per toluene
   than the paper's 5.29 (S2 streams 6 + 7). The fuel gas is higher than the retentate alone because the stabiliser
   vapour (21.7 kmol/h, mostly benzene) joins it. Post-hoc `p11` (separator) leaves (a): fuel gas −7.6 %, retentate
   −7.2 %, x_H2 +0.85, the same pattern as Turn 3. Post-hoc `p12` (fresh methane 15.0) closes all three.
3. **H2 in fuel gas −17.3 %**: the residual H2 is 0.2 % of the membrane-feed H2. It moves by ±10 % with the cell count
   (`p12` 50 cells +9.0 %; `p14` 100 cells −10.8 %; `p13`/`p16` the same direction), so it is not a robust test of the
   plant. CHEPTA's membrane has no bore-side pressure loss (Table S5: 0.184 bar, declared model difference in
   PREDECLARED item 3), which lowers the local H2 driving force in the paper's model; the paper also uses 100 equal-area
   segments. The predeclared table already marks this row "small absolute".

## Secondary: membrane 10 bar (reported, no verdict)

Run `m03-mem10-A-g140` (stabiliser A, ratio 5.6043). The first attempt `m02-mem10-A` failed: the two design
specifications' Broyden step put the fresh gas at 84.8 kmol/h and an accelerated recycle guess then gave the reactor
less H2 than 75 % conversion needs (NO_CONVERGENCE). `m03` starts the fresh gas at 140 kmol/h with bounds 100-400
(a solver start, not a paper setting).

| Quantity | Paper (Table S3/S4, 10 bar) | `m03` (A) | Post-hoc `p21` (SEP) | Post-hoc `p22` (SEP + CH4 15) |
|---|---|---|---|---|
| Fresh H2, kmol/h | 133.30 | 126.15 (−5.4 %) | 130.24 (−2.3 %) | 133.44 (+0.1 %) |
| Fuel gas, kmol/h | 147.851 | 153.50 (+3.8 %) | 137.19 (−7.2 %) | 148.56 (+0.5 %) |
| H2 in fuel gas, kmol/h | 24.421 | 20.96 (−14.2 %) | 21.97 (−10.1 %) | 25.16 (+3.0 %) |
| Membrane feed / x_H2 | 804.640 / 0.8105 | +2.1 % / +1.71 | −0.7 % / +0.78 | +0.3 % / −0.05 |
| Permeate / x_H2 | 659.5333 / 0.95308 | +4.7 % / +0.21 | +0.6 % / −0.01 | +0.1 % / −0.03 |
| Retentate / x_H2 | 145.1064 / 0.16244 | −9.8 % / −0.85 | −6.9 % / −0.60 | +0.9 % / +0.38 |
| H2 recovery | 96.38 % | +0.66 points | +0.39 | −0.11 |
| Compressor power, kW | 579.1 | 605.1 (+4.5 %) | 581.2 (+0.4 %) | 578.4 (−0.1 %) |
| Heating / cooling, GJ/h | 41.38 / 47.10 | −3.2 % / −4.8 % | −0.9 % / −0.8 % | −0.2 % / −0.3 % |
| Reboiler, kW | 2418.66 | 1832.1 (−24.3 %) | +0.9 % | +0.9 % |

With both post-hoc readings, every 10-bar quantity is within the default tolerances (`p22`). Table 4's 3 and 15 bar
points were not run in this turn.

## Comparison with Lab Turn 3 (npm chepta 0.6.4)

Turn 3's run files are not in the repository; its numbers are cited as "Lab Turn 3, 0.6.4, coordinator report".

| Item | Turn 3 (0.6.4, coordinator report) | Turn 5 (`939ec66`, this case) | What changed and why |
|---|---|---|---|
| Verdict | PARTIAL | **PARTIAL** | unchanged: same two predeclared choices |
| Stabiliser flash as predeclared (A) | engine ok; 64 % of the benzene overhead; benzene −64 %, fuel gas +22 % | engine ok; 25 % of the benzene overhead; benzene −28.8 %, fuel gas +10.0 % | smaller miss, same cause. Not the new k_ij: `d01` (databank k_ij) gives −29.9 %. Turn 3's request is not here, so its exact target or vessel pressure cannot be compared; Lab cannot say more |
| No-vessel fallback (B) | engine failure: bubble temperature, NOT_CONVERGED, "non-finite residual from Wilson's K-values" | refused, NO_CONVERGENCE, with a physical reason: the distillate has no bubble temperature at 250 kPa (bubble pressure minimum 354 kPa near 257 K) | #303 turned a numerical failure into an explained refusal; the plant still cannot run B |
| B2 (Lab addition) | not run | refused with the same message | CHEPTA's shortcut column needs the distillate's bubble point even with a partial condenser (CR-1) |
| Post-hoc separator stabiliser | all within except the reboiler (−10.4 %) | **all 16 within**; reboiler +1.05 %, bottoms 149.19 °C | T3-3 (#304): the shortcut now takes the paper's 0.3 bar drop (`dP_kPa` 30), so the reboiler works at 280 kPa |
| Membrane 5 bar, post-hoc drum | fuel gas −7.4 %, retentate −7.2 %, x_H2 +1.08 points | fuel gas −7.6 %, retentate −7.2 %, x_H2 +0.85 (`p11`) | essentially unchanged |
| + fresh CH4 at 15.0 | fuel gas +0.2 %, retentate +0.6 %, x_H2 +0.18 | fuel gas +0.1 %, retentate +0.6 %, x_H2 −0.05 (`p12`) | unchanged; confirmed |
| Hypothesis "aromatics stay in the membrane gas" | rejected | not rerun (not in the addendum's list) | — |
| 100 membrane cells | H2 in fuel gas within tolerance (+2.6 %) | **not within**: −10.8 % (`p14`, with CH4 15), −27.0 % (`p13`); 50 cells +9.0 % (`p12`) | changed. The residual H2 is 0.2 % of the feed H2 and sits between the 50- and 100-cell answers; small changes in the loop (new k_ij in the 38 °C flash, the column's pressure drop) move it by ±10 %. Turn 3's request is not here to replay |
| Column at 280 kPa (Turn 3 post-hoc) | reboiler −8 %, bottoms 149.2 vs 149.3 °C | now predeclared (250 kPa top, dP 30): reboiler +1.05 % (`p01`), bottoms 149.19-149.38 °C | the pressure-drop key replaces the post-hoc pressure |

## Adjustment table

Every setting that is not the paper's printed value. Runs are in `chepta-939ec66/results/` (request, output, summary;
`runs.json` lists all 37 with outcome, code, hashes and time).

| Unit | Setting | Paper | Ours | Change | Why | Runs |
|---|---|---|---|---|---|---|
| Compressors K1, K2 | efficiency | polytropic 0.90 (Table S1) | isentropic 0.8991 (K1, r 1.067); 0.8762 (K2, 5 bar, r 4.78); 0.8871 (K2, 10 bar, r 2.39) | conversion | PREDECLARED item 2, ideal-gas relation; k = 1.40 because CHEPTA's stream result reports no cp/cv | all |
| Drum after the second flash (Lab's "stabiliser") | temperature, pressure | not reported (Fig. 1 only: a heater and an unnamed drum) | 18-heater to T, adiabatic flash at 280 kPa; T by design spec STAB (CH4 in 10 = 0.01 kmol/h): 123.3 °C | Lab assumption | PREDECLARED item 5, addendum 4A; 280 kPa = stream 18's pressure (no pressure change given). The target is what costs 25 % of the benzene; fixed temperatures are in the drum map | c04, m01, m03; map c10-c14, c20-c23 |
| Design spec STAB | bounds | — | 38-125 °C, start 110 (c04) or 118 | solver | 38-200 and 38-130: the vessel boils dry, "the feed has no flow" (c01-r2, c02); 38-120: target unreachable, column refused at 38 °C (c03) | c01-c05 |
| Stabiliser B, B2, SEP | 18-heater outlet | not reported | 80 °C, 280 kPa | Lab choice | B and B2 fail at the condenser whatever this T; SEP is post-hoc | c06, c07, p01, p1x, p2x |
| Recycle | tear streams | — | 12 (compressor outlet) and 11, started from Table S2 | solver | a tear on 8 from Table S2 is 0.013 % liquid in SRK and the compressor refuses it (c01) | all |
| Splitters | fractions | streams 5, 7, 8 (Table S2) | SP1 801.5/1101.0 to recycle; SP2 42.6/801.5 to the reactor | imposed (item 8) | the paper gives no splitter settings | conventional; SP2 in membrane runs |
| Fresh gas (membrane) | flow | 110.70 H2 (Table S3) | design spec H2RATIO on the total flow at 286:15, ratio 5.6043 from c04 | predeclared rule | PREDECLARED item 8 | m01, m03 |
| Fresh gas (10 bar) | design-spec start, bounds | — | 140 kmol/h, 100-400 | solver | m02 failed on an accelerated step at 84.8 kmol/h | m02, m03 |
| Membrane | cells | 100 segments (Table S5) | 50 | predeclared | PREDECLARED item 3 (100 only post-hoc) | m01, m03 |
| Membrane | bore-side pressure loss | 0.184 bar (Table S5) | none | model difference | not in CHEPTA's model (declared) | all membrane runs |
| Membrane | aromatics permeance | — | 0 (none reach the membrane) | — | conditioned feed: PRET removes them | all membrane runs |
| Column | pressure | 2.5 bar, 0.3 bar drop | P_kPa 250, dP_kPa 30 | none | addendum 2 | all |
| Pump | efficiency | not reported | CHEPTA default 0.75 | default | pump power is not compared | all |
| Reactor inlet | mixer MIXR (6 + 7) | Fig. 1 two inlets | one mixer before the reactor | modelling | gives the stream on which the H2/toluene ratio is read | all |
| Fuel-gas valves and mixer | pressure | 16 at 2.5 bar | 250 kPa | none | Table S2 stream 16 | all |
| Product cooler | outlet | 15: 38 °C, 2.3 bar | 38 °C, 230 kPa | none | Table S2 stream 15 | all |

## Range notes and warnings (listed, not blocking)

From the summaries of `c04`, `m01` and `m03` (`rangeMode` lenient; the full text is in each summary file):

- H2 + CH4 SRK k_ij (`fitted-hu2014`, data 100.1-120.5 K) used from 298 to 951 K: the set's temperature dependence is
  used as it is. This pair matters at the 38 °C flash and the membrane, so the methane split in stream 8 rests on an
  extrapolated pair.
- Benzene + toluene (`fitted-li2014`, 354-379 K) used at 308-951 K.
- H2 + benzene (`fitted-connolly1962-etal`, 303-533 K) and H2 + toluene (`fitted-simnick1978-etal`, 293-575 K): k_ij =
  a + b/T held beyond the data and joined over 10 K (furnace, reactor).
- CH4 + benzene (`fitted-lin1979`, 278-501 K): used to 951 K in the furnace and reactor.
- CH4 + toluene: ChemSep databank set (no fitted set).
- Ideal-gas heat capacities of methane, benzene and toluene beyond their records at 925-951 K (furnace and reactor).
- Pump: DENSITY_MISSING for H2 and CH4 at mole fractions below 1e-30 (no effect).

## Engine findings, case-free

**CR-1. A shortcut column with a partial condenser is refused when the distillate holds dissolved light gases.**
Request (`chepta-939ec66/results/e05-shortcut-partial-gases.request.json`): SRK; hydrogen 0.026, methane 0.57,
benzene 106.0, toluene 35.0 kmol/h at 353.15 K and 280 kPa into `column` mode shortcut, light key benzene (0.99 to the
distillate), heavy key toluene (0.988572 to the bottoms), `reflux_over_minimum` 1.3, `condenser: "partial"`, `P_kPa`
250, `dP_kPa` 30. Outcome `not_converged`, exit 5, NO_CONVERGENCE: "Column C: SRK bubble temperature at P = 250 kPa:
this liquid has no bubble temperature at 250 kPa ... its SRK bubble pressure has a minimum of 354.65 kPa near
256.95 K, above 250 kPa. The dissolved light components Hydrogen (x = 0.000245 ...) and Methane (x = 0.00538 ...) keep
it there ..." (`details.reason: "bubble_pressure_above_P"`). The total condenser (`e06`) gives the same message, which
is right for it; the control without the gases (`e07`) solves.
Where: `src/units/columns/column.js`, `solveShortcut`: the keys' volatility at the top is `bubbleK(sys, r.x_D, P)` for
both condensers, and the condenser duty takes the distillate's composition at VF 0 for a partial condenser as well.
Expected: with a partial condenser, the top state is the vapour distillate at its dew point (and the reflux the liquid
in equilibrium with it), so light gases in the distillate should be allowed, as CHEPTA's rigorous column now allows
(#305, #309). Likely to be solved: yes, it is local to the shortcut. Alternative today: a rigorous column with a
partial condenser, or removing the gases before the column. The total-condenser refusal could also name the partial
condenser as the remedy, as the rigorous column's refusal does.

**CR-2 (Turn 7, `73ed65a`). A condenser temperature is refused as impossible when the distillate is below 1 % of the feed.**
Request (`chepta-73ed65a/results/a01-column-R0.5.request.json`): SRK; hydrogen 0.025864, methane 0.571892, benzene 106.206138, toluene
34.921344 kmol/h at 353.15 K and 280 kPa into a `column`: `mode` rigorous, `stages` 10, `feed_stage` 4, `condenser`
"partial", `condenser_T_K` 311.15, `reflux_ratio` 0.5, `P_kPa` 280. Outcome `invalid_input`, exit 2, OUT_OF_RANGE:
"Column STAB: the temperature of stage 1 cannot be 311.15 in this column with reflux_ratio 0.5 given: over the whole range
of the distillate flow (0.3937 to 38.97 mol/s, 19 columns solved) it stays between 370.84 (at 0.3937) and 400.621 (at
38.97). With reflux_ratio fixed at 0.5, no distillate flow gives it ..."
That is not so. With `distillate_kmol_h` 0.6516 in place of the temperature the same column solves and its condenser is at
311.18 K (`a05`); at 0.65152 kmol/h (0.181 mol/s) it is at 311.15 K (`a06`). The refusal's own `details` hold a column at 0.1857 mol/s and
317.39 K, outside the "whole range" the message states.
Where: `src/units/columns/specifications.js:403`: the scan's grid for the distillate flow starts at 0.01 of its maximum. With
`reflux_ratio` 1, 2 and 5 Newton's method finds the answer before the scan is needed (`a02`-`a04`).
Expected: a scan that goes on down to the gases in the feed when the value asked lies beyond its lowest point, or
NO_CONVERGENCE instead of "no distillate flow gives it". Likely to be solved: yes, it is local to the search. It touches the
specification CHEPTA's `docs/models/columns.md` recommends first for a stabiliser. Alternative today: a flowsheet design specification on
`distillate_kmol_h` with the stream's temperature as target, or a higher reflux ratio.

**Observation (Turn 7), not a request.** A partial-condenser column with a fixed distillate flow inside a recycle stops the
plant (NO_CONVERGENCE, "the bubble-point start failed ... this liquid has no bubble temperature") when an iteration's feed
holds more gas than that flow (`m02`, `n02`, `n04`). A start from a nearby converged run solved it.

**CR-1:** CHEPTA reports it fixed by #312 and #313 (its decisions 2026-12-22-01 and -02). Lab did not rerun `e05` on `73ed65a`.

**T3-1 on `939ec66` (task 5).** The request kept in CHEPTA (`validation/data/lab-t3-1-bubble-light-gases/
t3-1-h2-ch4-toluene-250kPa.request.json`), run as given (`e01-t3-1-P250-VF0`, `input_hash` 39b05503f5801190, the same
hash as on 0.6.4): **`ok`**, bubble temperature 283.83 K at 250 kPa (0.6.4: NOT_CONVERGED, "non-finite residual from
Wilson's K-values"). Pairs: H2 + CH4 `fitted-hu2014`, H2 + toluene `fitted-simnick1978-etal`, CH4 + toluene `chemsep`.
Range notes: H2 + CH4 used 163 K above its data; H2 + toluene 9.17 K below its data (293 K), "held, joined smoothly
over 10 K", so the answer sits inside the join, as CHEPTA's DECISIONS.md calls borderline. By the T + VF route (#303):
`e02` T 283.83 K, VF 0 → bubble pressure 250.00015 kPa (consistent); `e03` 311.15 K → 260.48 kPa; `e04` 400 K →
398.12 kPa. All `ok`. No request to CHEPTA: the liquid now boils, but only just, near 284 K with an extrapolated pair;
the measurement CHEPTA names as missing (hydrogen in toluene at 290-320 K, 1-8 MPa) is what would settle it.

**Design specifications with a recycle (`m02`).** Two design specifications solved by Broyden reached a point where an
accelerated recycle guess fed the conversion reactor too little H2, and the run stopped (NO_CONVERGENCE) instead of
backing off. A closer start solved it (`m03`). Recorded as an observation, not a request: a start near the answer is
the documented remedy.

## What is checked and what is not

- Executed: 37 runs on `939ec66` and 30 on `73ed65a` (23 `ok`, 7 failed), all kept, each with request, output and summary.
- Checked by the AI that built the case: the transcription against `pdftotext -layout` of the S1 PDF and the main
  text; the paper's stream balances (`streams.json`, every S2 stream's components sum to its total within 0.2 kmol/h).
- Not checked: no person has checked any number; no separate AI review session has run. The Table 4 points at 3 and
  15 bar and the cascade were not run. The rights of the S1 file (supplied by the maintainer; CC BY 4.0 like the
  article) are not reviewed for release.
- Tasks stay draft; no human review is recorded for anyone.
