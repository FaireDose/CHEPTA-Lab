# Comparison with Table 3 and Table 8: Table 3 baseline, unit by unit, chepta 0.6.4

Written 2026-12-08 by an AI worker session (Claude Opus 5.5). Every run: **chepta 0.6.4, branch-pinned (stacked on
PR #43)**, Wilson for the whole plant, ideal-gas vapour. Draft; no person has checked it.

Paper numbers: Table 3 (p.10) streams as transcribed in [streams.json](streams.json) (kmol/h x mole fraction,
derived), Fig. 5 temperatures, Table 8 (p.14) duties in [equipment.json](equipment.json). Vapours 7, 16, 18 and the
dehydration distillate are not printed: by difference ([STREAM_AUDIT.md](STREAM_AUDIT.md)). Signed deviation =
CHEPTA - paper. Every number below comes from a kept run in [chepta-0.6.4/results/](chepta-0.6.4/results/) (tables
printed by [chepta-0.6.4/compare.py](chepta-0.6.4/compare.py)); "imposed" means given to CHEPTA from the paper,
"predicted" means calculated by CHEPTA. The paper's numbers are an Aspen HYSYS simulation, not measurements:
agreement is two models agreeing.

Tolerances declared before the runs (record.json, approved 2026-11-27): MEG purity +-0.001, flows +-1 %, duties
reported.

## Summary

| Unit | Inlet | Imposed | Reproduces Table 3? | Largest deviations | Duty: CHEPTA vs Table 8 |
|---|---|---|---|---|---|
| E-100 feed heater | 22 = stream 3 flows, 41.12 C, 3450 kPa (a02) | outlet 195 C (cap; paper 200 C) | outlet flows unchanged | outlet is 10.0 % vapour (EO-rich) | **51,838 kW** vs 44,462.57 (Table 8, +16.6 %) vs 4,446 (text): **supports Table 8** |
| Hydration reactor | stream 3 at 195 C, 3480 kPa (a04) | conversions (extents 1131.39 / 19.8 / 8.8 kmol/h) and T | **yes, by construction** (stream 4 within 0.3 kmol/h per component) | 195 vs 199 C (cap); feed 9.7 % vapour in CHEPTA, liquid in the paper | -40,528 kW vs Q-100 -32,917.29 kW (-23 %, more heat removed; the feed's vapour condenses) |
| Three effects | stream 4 at 195 C (e04) | each effect's vapour flow (810 / 1203 / 1052, paper by difference) | **yes on totals**: streams 5, 6, 1 within 1 kmol/h; water removed 2875 vs 2885 kmol/h | EO stripped faster (stream 1 EO 1.40 vs 5.55 kmol/h; MEG -5.1 kmol/h) | **19,336 kW vs Q1+Q2+Q3 = 17,757 kW (+8.9 %)** |
| Dehydration tower | stream 1, 150 C, 400 kPa (f01) | bottoms 1133 kmol/h, water 0.0023 | **yes**: distillate 6801 vs 6802, bottoms 149.3 vs 149 C | reflux 0.03 (separation spec) | 83,140 / 56,128 kW vs 107,393 / 94,108 (spec-set duties, not comparable; see below) |
| same, at the paper's condenser duty | stream 1 saturated (g02) | bottoms 1133, condenser 107,392.75 kW | yes; water in bottoms 0.0020 | reflux 0.330 | **reboiler 94,772 vs 94,108 kW (+0.7 %)** |
| MEG column, MEG as distillate | MEG Column FEED (water 0.0023) (h06) | condenser 21,513.56 kW, MEG 0.472 kmol/h in heavy | **yes**: MEG product 1112.96 vs 1113 kmol/h | heavy 187.96 vs 190 C; DEG 0.25 kmol/h in MEG | **reboiler 20,961 vs 20,870 kW (+0.4 %)** |
| MEG column, MEG as side draw (the maintainer's choice) | same (h07) | condenser 21,513.56 kW, distillate 5 kmol/h, MEG 0.472 in heavy | **yes within 1 %**: MEG product 1107.99 vs 1113 kmol/h (-0.45 %) | water to the 5 kmol/h top; product 0.0039 wt % water | **reboiler 21,017 vs 20,870 kW (+0.7 %)** |

## Feed heater and reactor (runs a02, a04; refusals a03, a05)

- E-100 from stream 22 (41.12 C, 3450 kPa; Fig. 5) to 195 C: **51,838 kW predicted**. Table 8 prints 44,462.57 kW
  (to 200 C), the text 4.446 MW (p.8). CHEPTA's value is ten times the text's and 16.6 % above Table 8: it
  supports Table 8's order. Part of the difference: CHEPTA puts 10.0 % of the outlet in the vapour (744.8 of the
  1330.75 kmol/h EO and 466.8 kmol/h water; run a02); the paper's stream 3 is a reactor feed it treats as liquid. To
  the paper's 200 C the heater is refused (EO above its critical temperature, run a03).
- Reactor (conversion reactor, extents imposed from Table 3, at 195 C and 3480 kPa): stream 4 reproduced by
  construction (water -0.25, EO +0.26 kmol/h; MEG, DEG, TEG exact). Outlet all liquid, as the paper's vapour outlet
  10 (0 kmol/h). Duty -40,528 kW predicted (heats of reaction from CHEPTA's formation enthalpies) vs Q-100
  -32,917.29 kW: the inlet's 9.7 % vapour condenses in the reactor at 195 C. At 199 C refused (run a05).

## The three effects (runs b01-b06, c01-c04, d01-d02, e01-e04)

At the paper's settings, CHEPTA vaporizes far more than Table 3: EVA_2 at 175 C, 804.5 kPa on stream 5: 2112 vs
1203 kmol/h (b03); EVA_3 at 150 C, 400 kPa on stream 6: 2576 vs 1052 kmol/h (b05). EVA_1 at the cap 195 C and
1600 kPa gives 327 vs 810 kmol/h (b01, 7.8 K below the paper's 202.8 C).

**Where the difference is (limiting case, c01-c04):** the paper's stream 6 at its own 175 C and 804.5 kPa is 568
kmol/h vapour in CHEPTA, but all liquid once its 0.3 mol % EO is removed. Stream 1 at 400 kPa bubbles at 147.90 C,
or 149.03 C without EO (paper 150 C). So the water-glycol equilibrium is close to the paper's, and the dissolved EO
(estimated EO + glycol pairs, a databank EO + water set, liquid records extrapolated above 172 C) makes the effects
more volatile. A 1 K change near the bubble point moves 10-15 % of the feed to vapour.

**Matched by the separation (e04):** each effect's free setting found by a design spec on its vapour flow:

| Effect | Setting found (paper) | Liquid out: total, CHEPTA vs paper | EO in liquid, CHEPTA vs paper | Duty, CHEPTA vs Table 8 |
|---|---|---|---|---|
| EVA_1 | 195 C (cap), **1452.6 kPa** (202.8 C, 1600 kPa) | 5: 10190.00 vs 10190 | 54.9 vs 90.7 kmol/h | 7,318 vs Q1 8,879.99 kW (-17.6 %) |
| EVA_2 | 804.5 kPa, **174.43 C** (175 C) | 6: 8987.00 vs 8986.1 | 9.7 vs 27.0 | 6,733 vs Q2 3,839.25 kW (+75 %) |
| EVA_3 | 400 kPa, **148.71 C** (150 C) | 1: 7935.00 vs 7934.2 | 1.40 vs 5.55 | 5,285 vs Q3 5,037.75 kW (+4.9 %) |
| **Sum** | | | | **19,336 vs 17,757 kW (+8.9 %)**, against the text's 17.8 MW |

Vapour coolers at Fig. 5's outlet temperatures: E-102 -7,244 kW vs "First Effect" 8,348.11 (-13 %), E-104 -12,907
vs "Second Effect" 12,793.01 (+0.9 %), E-103 -11,850 vs "Third Effect" 11,709.60 (+1.2 %) (E-104 at 804.5 kPa,
Fig. 5 prints 895 kPa).

**Water removal (the maintainer's baseline, 2026-12-08):** the three effects remove **2,875 kmol/h of the 9,683
kmol/h water in stream 4 (29.7 %)**, against 2,885 (29.8 %) from Table 3. Total water recycled (WATER REC) is a
different quantity: it also collects the dehydration tower's ~6,800 kmol/h distillate. The text's "about 75 %" is a
sensitivity case and was not run (not needed for the baseline).

Individual effect duties differ more than their sum: CHEPTA's EVA_1 is 7.8 K cooler than the paper's, so less heat
enters there and more in EVA_2. The +8.9 % on the sum includes the reactor outlet at 195 instead of 199 C (about
1 MW more heat needed downstream, Lab's estimate from the stream's heat capacity) and the faster EO stripping.

## Dehydration tower (runs f01, f02, g01, g02)

Specified by the separation (bottoms 1133 kmol/h, water 0.0023 mol; the maintainer's reading of Table 3), 17
equilibrium stages, one pressure:

| Quantity | 20 kPa (f01) | 15 kPa (f02) | Paper |
|---|---|---|---|
| Distillate, kmol/h | 6801.21 | 6801.21 | 6802 (by difference) |
| Top / bottom T, C | 57.23 / 149.28 | **50.93** / 142.02 | 50.74 (15 kPa) / **149** (20 kPa) |
| Reflux ratio found | 0.030 | 0.015 | not printed |
| Condenser / reboiler, kW | 83,140 / 56,128 | 82,484 / 54,148 | 107,392.75 / 94,108.24 |

Feed stage 5, 9 and 13 give the same products (the separation is easy). The duties are low because (a) the reflux
needed for the purity is tiny and (b) at the printed 150 C and 400 kPa the inlet is already 16 % vapour in CHEPTA.
**Distinguishing test:** the inlet as a saturated liquid (g01) raises the reboiler to 70,207 kW; then with the
paper's condenser duty (g02) the **reboiler is 94,772 kW vs 94,108 kW (+0.7 %)** at reflux 0.330, water in bottoms
0.0020. CHEPTA's energy balance agrees with the paper's; the paper's column runs at about 13 times the reflux its
bottoms purity needs (Lab's derivation from g01 and g02).

## MEG column (runs h01-h07)

- h01 and h04 (MEG as distillate, heavy product 20.43 kmol/h with 0.472 kmol/h MEG): **refused / out of time**:
  the best reached 0.489 kmol/h MEG even at reflux 115-176. **The target is infeasible by mass balance**: the feed's
  DEG + TEG is 19.94 kmol/h, so a 20.43 kmol/h heavy product holds at least 0.49 kmol/h of MEG and water. Table 3's
  heavy product fractions sum to 1.0023 (STREAM_AUDIT.md). Not tuned further (the saved evidence settles it).
- h02, h03: refused, BAD_INPUT (distillate, bottoms and a free side draw over-specified; Lab's error).
- h05: stopped by Lab (exit -15): the same infeasible 20.43 kmol/h heavy product as h04.
- h06 (MEG as distillate) and h07 (MEG side draw on stage 4, distillate 5 kmol/h), both with the paper's condenser
  duty and MEG 0.472 kmol/h in the heavy product, heavy rate free, 28 stages, feed stage 14, 13 kPa:

| Quantity | h06 distillate | h07 side draw | Paper |
|---|---|---|---|
| MEG product, kmol/h | 1112.96 | **1107.99** (-0.45 %) | 1113 |
| MEG product T, C | 137.78 | 138.99 | 136.7 (12.5 kPa) |
| MEG product, mol: MEG / water / DEG | 0.99743 / 0.00234 / 0.00023 | 0.99960 / 0.00014 / 0.00026 | 0.9977 / 0.0023 / 0 |
| MEG product, wt %: MEG / water / DEG | 99.894 / 0.068 / 0.039 | **99.951 / 0.004 / 0.045** | 99.93 / 0.067 / 0 (derived) |
| Top product, kmol/h | (the MEG) | 5.00 (2.46 water, 2.54 MEG) | none printed |
| Heavy product, kmol/h; T, C | 20.16; 187.96 | 20.12; 187.97 | 20.43; 190 (13 kPa) |
| DEG / TEG in heavy, kmol/h | 10.74 / 8.95 | 10.70 / 8.95 | 10.98 / 8.98 |
| Reboiler, kW (condenser imposed 21,513.56) | 20,961 (+0.4 %) | 21,017 (+0.7 %) | 20,870.47 |

Product grade (rule D; MEGlobal polyester grade: at least 99.9 wt % MEG, at most 0.05 wt % water and 0.05 wt % DEG,
README): the side draw meets it (water 0.004, DEG 0.045 wt %); the distillate layout and the paper's own product
(0.067-0.068 wt % water) do not. The side draw is what makes the water limit; DEG (0.045 wt %) is close to its limit.

## Whole plant (runs p01-p03): not closed

| Attempt | Changes | Outcome (CHEPTA code) | Time | Where and why |
|---|---|---|---|---|
| p01 | water loop closed, splitter 9870, make-up by design spec (purge 1 kmol/h), Broyden | NO_CONVERGENCE (exit 5) | 32.6 s | dehydration tower (bottoms 1133 + condenser 107,392.75 kW) did not converge at loop iteration 3 |
| p02 | as p01, direct substitution | NO_CONVERGENCE (exit 5) | 29.9 s | the same, same iteration: not the accelerated guess. Net change per pass MEG +3.36, water -3.34 kmol/h: MEG has only fixed-rate exits and accumulates |
| p03 | product rates freed (tower: reflux 0.3304 + water 0.0020; MEG column: side rate free) | NO_CONVERGENCE (exit 5) | 49.0 s | MEG column at iteration 2: "a side draw whose rate is found among the MESH equations takes a product specification"; reduced in r01, r02 (request R3) |

| p04 (the coordinator's decision, 2026-12-08: exactly one further attempt) | tower as p03 (bottoms free), MEG column as p01 (side draw fixed 1107.99, heavy free), Broyden | NO_CONVERGENCE (exit 5) | 114.0 s | **MEG column on the first pass**: its bubble-point start failed ("Ethylene oxide: no heat of vaporization at 469.03 K, at or above its critical temperature (468.92 K)", request R2); both continuations stopped (99.51 % and 43.93 % of the way); CHEPTA adds that a 307.8 mol/s liquid draw larger than the liquid reaching stage 4 has no solution |

p04's justification (recorded as the coordinator gave it): p01/p02 failed on a specification error now understood and
p03 on a characterised engine limit (R3); this formulation avoids both, so it asked what the saved evidence could not:
does the Table 3 baseline close as a plant? It does not on chepta 0.6.4: the MEG column, fed by the tower specified
by reflux and bottoms water, met a trace of EO above its critical temperature in its starting profile. Not tuned
further (the coordinator's bound: one run). **Disposition: Table 3 baseline reproduced unit by unit; plant not closed
on 0.6.4; R3 and the reformulation recorded.**

The tear stream changed by 2.8e-3 and 3.4e-4 (relative) on the first passes of p01 and p02, so the loop itself was
contracting; each failure was a column's. No plant number is reported as a result. That formulation was run as p04 (above) and failed in the MEG column.

## What is imposed and what is predicted

| Quantity | Imposed (from the paper) | Predicted by CHEPTA |
|---|---|---|
| Reactor outlet composition | extents of Table 3 (as conversions) | duty, phase |
| Effects | vapour flows (by difference from Table 3), pressures of EVA_2 and EVA_3, the cap 195 C | EVA_1 pressure, EVA_2 and EVA_3 temperatures, compositions, duties |
| Dehydration tower | bottoms rate, water fraction or the paper's condenser duty | distillate, temperatures, reflux, reboiler |
| MEG column | condenser duty, MEG in the heavy product, distillate 5 kmol/h | product flows and purities, temperatures, reboiler |
| Feed heater | inlet and outlet temperatures | duty |
