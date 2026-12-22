# Fifth case (PRIVATE to Lab and the maintainer): HDA with membrane H2 recovery — predeclared specification

Written 2026-12-09 by the Lab coordinator BEFORE any CHEPTA run of this case. Never in the public repo, never to CHEPTA
sessions (rule 7). Source: Almutaz & Al-Rabiah, Processes 14(23) 3786 (2025/26), main text (Tables 1-6, Figs 1, 5) and
Supplementary File S1 (Tables S1-S5), supplied by the maintainer 2026-12-09.

## Engine and method
- Engine: released npm chepta 0.6.4 (/home/user/chepta-064), command line `chepta request --summary --out`. (The
  released pin; abe544f only replays if a 0.6.4 failure is engine-side.)
- Method: SRK (the paper's, Table S1), CHEPTA's own SRK databank and k_ij (recorded, not tuned).
- Criteria: reports/lab-turn3/PASS_CRITERIA.md section 1 (criterion 1 from the summary; default tolerances; a miss is
  explained, tolerances never loosened; "not physical" values monitored; a stand-in makes the plant partial).

## Model choices declared before running (paper's assumption or a documented conversion; not stand-ins)
1. Reactor: conversion reactor, toluene conversion 0.75, adiabatic (duty 0), 24 bar (2400 kPa).
2. Compressors: the paper gives polytropic efficiency 0.90; CHEPTA takes isentropic. Convert per compressor with the
   ideal-gas relation eta_s = (r^((k-1)/k) - 1) / (r^((k-1)/(k*0.90)) - 1), k from CHEPTA's inlet cp/cv (or 1.40 if
   not reported); the conversion is recorded.
3. Membrane: CHEPTA membrane block, counter-current, 100 cells is above MAX useful; use 50 cells (results stop changing
   above ~5 per the model reference), Copolymer IV 700 / 5.38 GPU (Table 1), 4000 m2, permeate 5 bar (500 kPa).
   The paper's bore-side pressure loss (0.184 bar, Table S5) is not in CHEPTA's model: declared model difference.
4. Pretreatment (knockout, coalescer, carbon bed): the paper's "conditioned-feed assumption" (binary H2/CH4 to the
   membrane) is modelled as a component separator sending all benzene and toluene to stream 28 (liquid to column).
5. Stabiliser vessel after the 18-heater: its temperature is not reported. Lab sets it by a design spec on its vapour
   (CH4 in 18, 0.9 kmol/h, leaves overhead): a Lab assumption, labelled. If it cannot be met, the vessel is dropped
   and the 0.9 kmol/h CH4 goes to the column (reported).
6. Column: shortcut FUG, total condenser, 2.5 bar top, 0.3 bar drop, LK benzene recovery 0.99, HK toluene 0.011428 to
   distillate, R/Rmin 1.3 (paper's reflux 1.48676 is compared, not imposed).
7. Fresh H2 feed: 286.0 H2 + 15.0 CH4 kmol/h at 25 C, 25.5 bar (S2 stream 3). Toluene 108.7 kmol/h, 25 C, 1.9 bar.
8. Conventional recycle: splitter on stream 8: recycle fraction (5+7)/8 = 801.5/1101.0; second splitter 7/(5+7) =
   42.6/801.5. Membrane case: no purge splitter (all of 8 to pretreat); fresh H2 by a design spec holding the reactor
   inlet H2/toluene ratio at the conventional run's value (paper: "maintained close to 5.2:1"), fresh gas at the
   conventional H2:CH4 ratio (286:15).
9. Temperatures/pressures from S2 where given (4: 225 C; 6: 600 C; flash 38 C 23.9 bar; second flash 2.8 bar; 15:
   38 C, 2.3 bar; compressor out 25.5 bar). The feed heater (to 4) and furnace (to 6) set by T.

## Compared quantities and tolerances (defaults of PASS_CRITERIA section 1)
Conventional base case (S2, Table 2, S4):
| Quantity | Paper | Tolerance |
|---|---|---|
| Benzene product flow (15) | 105.079 kmol/h | ±2 % |
| Benzene product purity | 0.9962 | ±0.10 points |
| Fuel gas (16) | 304.219 kmol/h | ±5 % |
| H2 in fuel gas | 178.010 kmol/h | ±5 % |
| Streams 5, 7, 8, 9, 11, 18 total flows | S2 | ±5 % each |
| Reactor outlet T (9) | 653.7 C | ±3 K |
| Compressor power | 41.91 kW | ±10 % |
| Reboiler duty | 2336.31 kW | ±10 % |
| Heating utility (sum of heaters, furnace, reboiler) | 51.67 GJ/h | ±10 % |
| Cooling utility (sum of coolers and condenser) | 55.52 GJ/h | ±10 % |
| Reflux ratio (computed) | 1.48676 | ±5 % |

Selected single-stage membrane case, 5 bar, 4000 m2 (Tables 3, 5, S3, S4; main-text reactor 679.5 C):
| Quantity | Paper | Tolerance |
|---|---|---|
| Fresh H2 requirement | 110.70 kmol/h | ±5 % |
| Fuel-gas flow | 125.244 kmol/h | ±5 % |
| H2 in fuel gas | 1.815 kmol/h | ±5 % (reported; small absolute) |
| Membrane feed flow / x_H2 | 817.143 / 0.7980 | ±5 % / ±0.5 points |
| Combined permeate flow / x_H2 | 694.7504 / 0.93726 | ±5 % / ±0.5 points |
| Retentate flow / x_H2 | 122.3922 / 0.00795 | ±5 % / reported |
| Membrane H2 recovery | 99.85 % | ±0.5 points |
| Total compressor power | 1192.60 kW | ±10 % |
| Reactor outlet T | 679.5 C | ±3 K |
| Heating / cooling utility | 39.64 / 47.57 GJ/h | ±10 % |
| Reboiler duty | 2418.81 kW | ±10 % |
| Benzene purity | 0.9962 | ±0.10 points |
Secondary (reported, no verdict): the 10-bar single stage (S3/S4 column) and the Table 4 trend at 3 and 15 bar.

## Verdict rule
Complete only if, for both cases: criterion 1 holds (outcome ok, status done, no BALANCE warning, every loop
last_change <= tolerance, every design spec met, every column converged); every compared quantity is within tolerance
or its miss is explained from the process logic (decision 1) with no tolerance loosened; no stand-in for a unit the
paper simulates. Otherwise partial, naming the failing items. Engine faults found are written as engine-safe capability
requests without any case material.
