# Comparison with Table 3 and Table 8: CHEPTA main abe544f (plant closed) and chepta 0.6.4 (unit by unit)

The 0.6.4 sections (Lab Turn 1): written 2026-12-08 by an AI worker session (Claude Opus 5.5). Every run there: **chepta 0.6.4, branch-pinned (stacked on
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

## CHEPTA main abe544f (Lab Turn 3, 2026-12-09): plant closed; draft verdict partial

Written 2026-12-09 by an AI worker session (Claude Opus 5.5). **Engine: CHEPTA main
`abe544f566db0688fee503c587bfe22116044b91`, built from source (the library reports "0.6.4"; not an npm release)**,
recorded in every row of [chepta-abe544f/results/runs.json](chepta-abe544f/results/runs.json) (`engine`,
`engine_commit`). Wilson for the whole plant, as before. The 195 C cap is lifted (proposal 0033, accepted 2026-12-09:
a supercritical component in an activity-model liquid up to 1.2 Tc and 0.05 summed mole fraction). Draft: no person
has checked it; no human review is recorded. The 0.6.4 sections below are kept unchanged.

### Reduced requests R1-R3 on abe544f (runs q01-q04): all agree with CHEPTA's coordinator

| Request | Expected (CHEPTA's coordinator) | abe544f (Lab) | Agreement |
|---|---|---|---|
| R1 `r1-eo-teg-bubble` | ok, 422.686 K | ok, 422.6863 K (q01); the EO-only control gives the same, 422.6863 K (q02) | yes |
| R2 `r2-eo-water-200C` | ok, VF 0.104, liquid x_EO 0.0452, 0033 warning | ok, VF 0.10398, liquid x_EO 0.04524, the 0033 warning (implied Henry constant about 52.1 MPa) (q03) | yes |
| R3 `r3-side-draw-free-in-loop` | ok in about 24-32 s; side 1,113.02, EG in bottoms 0.4719, bottoms 20.09 kmol/h | ok in 30.9 s; side 1,113.020, EG in bottoms 0.4719, bottoms 20.093 kmol/h (q04) | yes |

The request files are those in [chepta-0.6.4/reduced/](chepta-0.6.4/reduced/), unchanged.

### Saved runs a01-a06 rerun without the cap (steps_a of 0.6.4, unchanged)

All six are `ok` (on 0.6.4 a01, a03 and a05 were refused). a03 (E-100 to 200 C): liquid x_EO 0.0446, 0033 warning,
duty 55,561 kW. a05 (reactor at 199 C on a 195 C inlet): liquid x_EO 0.0155, 0033 warning, duty -39,251 kW. a01 (the
fresh EO as P 3534 kPa + VF 0): 149.54 C, so the R1 work-around (149.5 C given) is no longer needed, though kept in the
plant for comparability.

### Units the cap changed, at the paper's temperatures (runs a03, u01-u06)

| Unit | Run | Setting (paper) | CHEPTA | Paper | Deviation |
|---|---|---|---|---|---|
| E-100 | a03 | 41.12 to 200 C, 3450 kPa (Fig. 5) | 55,561 kW; outlet VF 0.124 (856 kmol/h EO, 650 water in the vapour) | 44,462.57 kW (Table 8) | +25.0 % |
| Reactor | u01 | stream 3 at 200 C, outlet 199 C, 3480 kPa | -42,947 kW; stream 4 equal to Table 3 by construction (largest -0.25 kmol/h water) | Q-100 -32,917.29 kW | +30.5 % more heat removed |
| E-100 + reactor | a03 + u01 | | 12,614 kW net | 11,545.28 kW net | +9.3 % |
| EVA_1 alone | u02 | 202.8 C, 1600 kPa on stream 4 at 199 C | 1571 kmol/h vapour, 15,781 kW | 810 kmol/h (by difference), Q1 8,879.99 kW | vapour +94 % |
| EVA_1 alone | u03 | 1600 kPa, VF 810/11000 (refused on 0.6.4, R1) | 199.63 C, 7,385 kW | 202.8 C | -3.17 K |
| Three effects | u04 | paper pressures 1600 / 804.5 / 400 kPa, each T by a design spec on its vapour | 199.63 / 174.40 / 148.70 C; streams 5, 6, 1 within 0.9 kmol/h; water removed 2,875 kmol/h | 202.8 / 175 / 150 C; 2,885 kmol/h | -3.17 / -0.60 / -1.30 K; -0.35 % |
| Three effects, duties | u04 | | 7,385 + 5,425 + 5,290 = **18,100 kW** | 8,879.99 + 3,839.25 + 5,037.75 = 17,757 kW | **+1.9 %** (0.6.4 at the cap: +8.9 %) |
| Vapour coolers | u04 | Fig. 5 outlet T | E-102 7,481 / E-104 12,887 / E-103 11,849 kW | 8,348.11 / 12,793.01 / 11,709.60 kW | -10.4 / +0.7 / +1.2 % |

**Kept from 0.6.4, unchanged:** the dehydration tower and the MEG column were run on Table 3's own inlets (streams 1
and MEG Column FEED), which the cap did not touch. Their 0.6.4 requests replayed on abe544f give identical results
(v01 = g02: distillate 6801.21 kmol/h, reboiler 94,771.83 kW; v02 = h07: side draw 1107.99 kmol/h, reboiler
21,016.64 kW). The 0.6.4 unit-by-unit tables below still hold for them.

**Why E-100 is +25 % and the reactor +31 % (Lab's diagnosis).** CHEPTA puts 12.4 % of stream 3 in the vapour at 200 C
and 3450 kPa (1,505 kmol/h, 57 % of it EO): the heat to make that vapour is about 15.7 MW (Lab's estimate from the
phase enthalpies of run a03, vapour flow x (h_V - h_L)). E-100 pays it and the reactor gets it back when the vapour
dissolves and reacts. Without it E-100 would be about 39.9 MW (-10.3 %) and the reactor about -27.6 MW (-16 %). The
sum E-100 + reactor is within 9.3 % of the paper's. The paper's stream 3 is a liquid reactor feed (its reactor's vapour
outlet 10 is 0 kmol/h). The direct test, a liquid stream 3 at 200 C (8000 kPa, u05), is refused by proposal 0033's
bound: the liquid would hold 0.109 EO, above 0.05. The slope below the cap agrees: 190, 195, 200 C give 48,073,
51,838, 55,561 kW with VF 0.077, 0.100, 0.124 (u06, a02, a03); the vapour, not the sensible heat, carries most of the
rise. On 0.6.4 (195 C) the same mechanism gave +16.6 % and +23 %; the 5 K to 200 C add 3.7 MW to E-100, 3.0 MW of it
vapour heat.

### Whole plant on abe544f (runs w01-w03): closed

| Attempt | Changes | Outcome (CHEPTA code) | Time (CHEPTA / wall) | Where and why |
|---|---|---|---|---|
| w01 | 0.6.4's p03 (free product rates; MEG column side draw free, distillate 5 kmol/h, condenser 21,513.56 kW, MEG 0.4719 kmol/h in bottoms; tower by reflux 0.3304 + water 0.0020 in bottoms), no cap: E-100 200 C, reactor 199 C, EVA_1 at 1600 kPa with its T by the design spec; purge 1 kmol/h kept; Broyden | **ok** (exit 0) | 54.3 s / 54.6 s | tear 11 residual 3.4e-12 (tolerance 1e-8); four design specs met; material balance 3.3e-8 kmol/h (limit 0.229) |
| w02 | sensitivity: as w01 with the MEG column as drawn on Fig. 5 (MEG as distillate, h06 specifications), to test the paper's purity | NO_CONVERGENCE (exit 5) | 23.3 s / 23.7 s | at the design specs' start values the loop lost 1.17 kmol/h water per pass: without the top stream about 2.3 kmol/h water leaves in the MEG product, and the make-up start 1132.5 kmol/h left the 1 kmol/h purge no room. Lab's start value, not an engine fault |
| w03 | w02 with the make-up start 1134.6 kmol/h (water balance from w01: reaction 1131.38 + MEG product 2.27 + purge 0.98) | **ok** (exit 0) | 48.6 s / 48.9 s | tear residual 8.8e-13; design specs met; balance 8.7e-9 kmol/h |
| w01-r2, w03-r2 | w01 and w03 rerun with their requests unchanged, with `chepta request --summary --out` ([run_summary.py](chepta-abe544f/run_summary.py)), from the abe544f clone with `git status --porcelain` empty; summaries kept as `results/<rid>.summary.json` (the Lab coordinator's review of PR #49, 2026-12-09) | **ok**, status done | 60.3 s; 53.1 s (CHEPTA) | **criterion 1 read from the summary:** loop last_change 3.4e-12 / 8.8e-13 (tolerance 1e-8), four design specs met, material balance 3.3e-8 / 8.7e-9 kmol/h. Every stream flow, temperature and block duty equal to w01 / w03 exactly (largest difference 0) |

**Pin, from the summaries:** `which.engine.commit` = `abe544f566db0688fee503c587bfe22116044b91`, `which.engine.local_changes`
= false, library "0.6.4", method Wilson with ideal-gas vapour, `user_data_hash` null; w01-r2 `input_hash`
`a84ed3670435529c`, w03-r2 `input_hash` `1ee4dbb8a0123b0e`, both `databank_hash` `40e86661e135e4f8`. w01 and w03
themselves were run without `--summary` (their pin is the clone's commit recorded by run.py); the -r2 reruns are the
pin record.

Time limit for every plant run: `--time-ms 3300000` and the flowsheet's `timeLimit_s` 3200, as in the saved runs.
**No unit stopped the plant, so no engine request is written.** The 1 kmol/h purge is a model addition (the loop's
water needs an exit that follows its inventory: with 11 fixed at 9870 kmol/h and no purge the make-up would have to
match consumption exactly and the inventory would be undetermined); it carries 0.98 kmol/h water and 0.02 EO.

CHEPTA's warnings on w01 and w03 (listed as the criteria ask): the proposal 0033 warning on streams 3, 4, 5 and 7 (EO
above 468.92 K; liquid x_EO up to 0.0454 in stream 3, close to the 0.05 bound); five Wilson pairs estimated by Modified
UNIFAC 2.0 (EO + MEG, EO + DEG, EO + TEG, MEG + TEG, DEG + TEG); extrapolations of EO's liquid heat capacity (up to
56.17 K above 416.98 K), heat of vaporization (up to 21.02 K above 445.47 K) and vapour pressure (4.23 K above 468.92
K), and MEG's vapour pressure 16.08 K below its range (in the chilled water loop); Wilson above 10 bar (method
warning); the mixer MIX101 at 15 kPa above its 13 kPa inlet (the MEG column's top; a pump needed in a real plant).

### Against the draft pass criteria (reports/lab-turn3/PASS_CRITERIA.md, PR #48, draft)

w01 is the maintainer's layout (MEG as a side draw with a 5 kmol/h top stream, README); w03 is Fig. 5 as drawn (MEG as
distillate). Tables printed by [chepta-abe544f/plant_criteria.py](chepta-abe544f/plant_criteria.py). Default
tolerances of the draft; temperatures at ±3 K are listed for information (the ethylene glycol row names flows,
purity and duties).

**w01-plant-p03-nocap**: outcome ok, CHEPTA run 54.3 s; tear residual 3.4e-12 (tolerance 1e-08); design specs met: True; material balance 3.3e-08 kmol/h (limit 0.229)

| Quantity | CHEPTA | Paper | Deviation | Tolerance | Verdict | Paper locator / note |
|---|---|---|---|---|---|---|
| MEG product flow, kmol/h | 1,111.5450 | 1,113.0000 | -0.13 % | ±2 % | within | Table 3 MEG |
| MEG product purity, mol fraction MEG | 0.9996 | 0.9977 | +0.191 points | ±0.1 points | **outside** | Table 3 MEG 0.9977 |
| Water removed by the three effects, kmol/h | 2,874.5393 | 2,885.0000 | -0.36 % | ±5 % | within | Table 3 by difference (STREAM_AUDIT.md) |
| WATER REC, kmol/h | 9,871.0000 | 9,867.0000 | +0.04 % | ±5 % | within | Table 3 WATER REC |
| Dehydration distillate, kmol/h | 6,801.0000 | 6,802.0000 | -0.01 % | ±5 % | within | Table 3 by difference |
| Evaporators Q1+Q2+Q3, kW | 18,090.8750 | 17,757.0000 | +1.88 % | ±10 % | within | Table 8: 8879.99 + 3839.25 + 5037.75 |
| E-100 feed heater, kW | 55,592.2572 | 44,462.5700 | +25.03 % | ±10 % | **outside** | Table 8 Feed Heater Duty |
| Reactor Q-100, kW (heat removed) | 43,120.8791 | 32,917.2900 | +31.00 % | ±10 % | **outside** | Table 8 Q-100 -32917.29 |
| Dehydration condenser, kW | 107,020.4545 | 107,392.7500 | -0.35 % | ±10 % | within | Table 8 DEH CON Q (reflux 0.3304 derived from it, g02) |
| Dehydration reboiler, kW | 94,523.9889 | 94,108.2400 | +0.44 % | ±10 % | within | Table 8 DEH REQ Q |
| MEG column reboiler, kW | 20,990.0284 | 20,870.4700 | +0.57 % | ±10 % | within | Table 8 MEG Q (condenser imposed) |
| E-101 chiller Q-104, kW | 18,953.9089 | 16,645.2700 | +13.87 % | ±10 % | **outside** | Table 8 Q-104 |
| P-100 Q-105, kW | 237.9100 | 231.2700 | +2.87 % | ±10 % | within | Table 8 Q-105 |
| P-101 Q-101, kW | 47.1436 | 47.1300 | +0.03 % | ±10 % | within | Table 8 Q-101 |
| E-102 First Effect cooler, kW | 7,479.9149 | 8,348.1100 | -10.40 % | ±10 % | **outside** | Table 8 First Effect |
| E-104 Second Effect cooler, kW | 12,885.9038 | 12,793.0100 | +0.73 % | ±10 % | within | Table 8 Second Effect |
| E-103 Third Effect cooler, kW | 11,849.3932 | 11,709.6000 | +1.19 % | ±10 % | within | Table 8 Third Effect |
| EVA_1 / stream 5 T, C | 199.6627 | 202.8000 | -3.14 K | ±3 K | **outside** | Fig. 5 |
| EVA_2 / stream 6 T, C | 174.4362 | 175.0000 | -0.56 K | ±3 K | within | Fig. 5 |
| EVA_3 / stream 1 T, C | 148.7485 | 150.0000 | -1.25 K | ±3 K | within | Table 3 |
| WATER REC T, C | 49.5554 | 48.1700 | +1.39 K | ±3 K | within | Table 3 |
| MEG Column FEED T, C | 149.3957 | 149.0000 | +0.40 K | ±3 K | within | Table 3 (20 kPa) |
| MEG product T, C | 139.0054 | 136.7000 | +2.31 K | ±3 K | within | Table 3 (12.5 kPa; ours 13 kPa) |
| Heavy product T, C | 187.8455 | 190.0000 | -2.15 K | ±3 K | within | Table 3 (13 kPa) |

Heavy product (proposed not physical as printed, compared by balance): 19.96 kmol/h, MEG 0.4719, DEG 10.69, TEG 8.80 kmol/h; DEG + TEG made in the reactor 19.80 kmol/h (Table 3: 20.43 kmol/h printed; DEG + TEG fed to the column 19.94).
MEG product: 0.127 kmol/h water, 0.309 DEG; MEG 99.949 wt % (Lab's conversion, molar masses rounded).

**w03-plant-meg-distillate-makeup-guess**: outcome ok, CHEPTA run 48.6 s; tear residual 8.8e-13 (tolerance 1e-08); design specs met: True; material balance 8.7e-09 kmol/h (limit 0.229)

| Quantity | CHEPTA | Paper | Deviation | Tolerance | Verdict | Paper locator / note |
|---|---|---|---|---|---|---|
| MEG product flow, kmol/h | 1,113.6338 | 1,113.0000 | +0.06 % | ±2 % | within | Table 3 MEG |
| MEG product purity, mol fraction MEG | 0.9977 | 0.9977 | +0.003 points | ±0.1 points | within | Table 3 MEG 0.9977 |
| Water removed by the three effects, kmol/h | 2,874.6107 | 2,885.0000 | -0.36 % | ±5 % | within | Table 3 by difference (STREAM_AUDIT.md) |
| WATER REC, kmol/h | 9,871.0000 | 9,867.0000 | +0.04 % | ±5 % | within | Table 3 WATER REC |
| Dehydration distillate, kmol/h | 6,806.0000 | 6,802.0000 | +0.06 % | ±5 % | within | Table 3 by difference |
| Evaporators Q1+Q2+Q3, kW | 18,089.1540 | 17,757.0000 | +1.87 % | ±10 % | within | Table 8: 8879.99 + 3839.25 + 5037.75 |
| E-100 feed heater, kW | 55,591.0743 | 44,462.5700 | +25.03 % | ±10 % | **outside** | Table 8 Feed Heater Duty |
| Reactor Q-100, kW (heat removed) | 43,126.9184 | 32,917.2900 | +31.02 % | ±10 % | **outside** | Table 8 Q-100 -32917.29 |
| Dehydration condenser, kW | 107,099.0102 | 107,392.7500 | -0.27 % | ±10 % | within | Table 8 DEH CON Q (reflux 0.3304 derived from it, g02) |
| Dehydration reboiler, kW | 94,595.8832 | 94,108.2400 | +0.52 % | ±10 % | within | Table 8 DEH REQ Q |
| MEG column reboiler, kW | 20,944.4460 | 20,870.4700 | +0.35 % | ±10 % | within | Table 8 MEG Q (condenser imposed) |
| E-101 chiller Q-104, kW | 18,946.9633 | 16,645.2700 | +13.83 % | ±10 % | **outside** | Table 8 Q-104 |
| P-100 Q-105, kW | 237.7698 | 231.2700 | +2.81 % | ±10 % | within | Table 8 Q-105 |
| P-101 Q-101, kW | 47.1284 | 47.1300 | -0.00 % | ±10 % | within | Table 8 Q-101 |
| E-102 First Effect cooler, kW | 7,479.5464 | 8,348.1100 | -10.40 % | ±10 % | **outside** | Table 8 First Effect |
| E-104 Second Effect cooler, kW | 12,885.5430 | 12,793.0100 | +0.72 % | ±10 % | within | Table 8 Second Effect |
| E-103 Third Effect cooler, kW | 11,849.0895 | 11,709.6000 | +1.19 % | ±10 % | within | Table 8 Third Effect |
| EVA_1 / stream 5 T, C | 199.6469 | 202.8000 | -3.15 K | ±3 K | **outside** | Fig. 5 |
| EVA_2 / stream 6 T, C | 174.4202 | 175.0000 | -0.58 K | ±3 K | within | Fig. 5 |
| EVA_3 / stream 1 T, C | 148.7319 | 150.0000 | -1.27 K | ±3 K | within | Table 3 |
| WATER REC T, C | 49.5479 | 48.1700 | +1.38 K | ±3 K | within | Table 3 |
| MEG Column FEED T, C | 149.3971 | 149.0000 | +0.40 K | ±3 K | within | Table 3 (20 kPa) |
| MEG product T, C | 137.9502 | 136.7000 | +1.25 K | ±3 K | within | Table 3 (12.5 kPa; ours 13 kPa) |
| Heavy product T, C | 187.8239 | 190.0000 | -2.18 K | ±3 K | within | Table 3 (13 kPa) |

Heavy product (proposed not physical as printed, compared by balance): 20.01 kmol/h, MEG 0.4719, DEG 10.74, TEG 8.80 kmol/h; DEG + TEG made in the reactor 19.80 kmol/h (Table 3: 20.43 kmol/h printed; DEG + TEG fed to the column 19.94).
MEG product: 2.267 kmol/h water, 0.258 DEG; MEG 99.901 wt % (Lab's conversion, molar masses rounded).

**Imposed, not compared** (criterion item 3): reactor conversions (Table 3 extents); each effect's vapour flow (810,
1203, 1052 kmol/h, by difference) through design specs; the tower's reflux 0.3304, taken from run g02 at the paper's
condenser duty, so the tower's condenser (-0.35 %) is effectively imposed and its reboiler (+0.44 %) is the predicted
check; the MEG column's condenser duty 21,513.56 kW and MEG 0.4719 kmol/h in its bottoms; w01's 5 kmol/h top stream;
the 1 kmol/h purge; 11 at 9870 kmol/h; E-100 200 C, reactor 199 C, the effects' pressures, the coolers' outlet T.

**The proposed "not physical" heavy product:** compared by balance. w01 gives 19.96 kmol/h (MEG 0.4719, DEG 10.69,
TEG 8.80); the reactor makes 19.80 kmol/h DEG + TEG (Table 3 extents), 0.31 kmol/h DEG leaves in the MEG. The printed
20.43 kmol/h with 0.472 MEG cannot be met with 19.94 kmol/h of DEG + TEG fed; nothing new changes that reading.

**Duties outside ±10 % and why (Lab's reading):**
- **E-100 +25.0 %, reactor Q-100 +31.0 %:** the EO-rich vapour CHEPTA forms in stream 3 (above). Their sum is +8.0 %
  (w01: 12,471 vs 11,545 kW). A pairwise comparison would need the maintainer's ruling.
- **E-101 chiller +13.9 %:** WATER REC leaves the adiabatic mixer at 15 kPa 8.2 % vapour in CHEPTA (808 kmol/h:
  648 water, 160 EO); condensing it is about 9.7 MW of the chiller's 18.95 MW (Lab's estimate, as above). The paper
  prints WATER REC at 48.17 C, not its phase. The recycled EO itself agrees (stream 11: 170.7 vs 170.8 kmol/h, Table 3).
- **E-102 -10.4 % (just outside):** CHEPTA's vapour 7 carries more EO and less water than the paper's (114.6 / 689.6
  kmol/h against 79.8 / 726.3 by difference from Table 3 streams 4 and 5), and 133.5 kmol/h stays uncondensed at
  156.5 C (85 of it EO). The faster EO stripping is the same as on 0.6.4.
- Per-effect duties (Q1 -16.7 %, Q2 +41 %, Q3 +4.8 %) are not compared one by one: the criterion is their sum
  (+1.9 %).

**First draft verdict (before the maintainer's rulings), kept for the record; the updated verdict follows the
rulings below.** Partial. Item 1 (closed) holds for w01 and w03. **Item 2 fails** on the E-100 and reactor duties
(and E-101; E-102 by 0.4 points), and, for w01 only, on the MEG purity: 0.99961 against 0.9977 (+0.19 points),
because the 5 kmol/h top stream takes the water the paper's product carries (w01: 0.127 kmol/h water in the MEG,
99.949 wt % MEG, meeting the polyester-grade water limit; w03: 2.27 kmol/h, 99.901 wt %, purity +0.003 points).
EVA_1 is 3.1 K below 202.8 C (informational ±3 K). Items 3 and 4 hold once the adjustment table (README) is read with
this section. What would change the verdict is a maintainer's ruling, not more tuning: (a) which MEG layout is
compared (side draw, the maintainer's choice, or Fig. 5's distillate); (b) whether E-100 and Q-100 are compared as a
pair, given the stream 3 vapour that proposal 0033's bound does not let Lab remove at 200 C; (c) the chiller's vapour
inlet.

### The maintainer's rulings (2026-12-09, relayed by the Lab coordinator) and what they give

The rulings, in Lab's words:
- **Duties.** Compute E-100, the reactor and the chiller from the paper's own mass balance. If the purities are met, a
  larger heat-exchanger duty is accepted as a problem in the paper, but each one must be explained this way. A miss is
  the start of an explanation, not the verdict, and no tolerance is loosened.
- **MEG column.** Compare the column the process description (the text) defines.
- **Purge.** Label it a model addition.

**1. E-100 and the reactor: reference duties from Table 3.** Run x02 uses CHEPTA only as a property calculator:
- each state is a feed at the paper's T and P with the paper's flows, wired straight to a product block;
- stream 3's flows are the sum of the Table 3 streams Ethylene Oxid, WATER MKUP and 11, since stream 3 itself is not
  in Table 3;
- stream 7 is stream 4 minus stream 5 (EVA_1's vapour by difference);
- in stream 7, DEG −0.209 and TEG −0.371 kmol/h from the rounded fractions are set to 0 (Lab's choice; run x01 was
  refused on them and is kept);
- the reactor adds the heat of reaction at Table 3's extents. Table: [chepta-abe544f/ref_duties.py](chepta-abe544f/ref_duties.py).

The deviation is (CHEPTA − paper)/|paper|. For a cooler, a positive deviation means less heat removed than Table 8.

Heat of reaction at Table 3's extents (CHEPTA's formation data): -31,589.1 kW

| Duty (kW; + heat in, - heat out) | Table 8 printed | From Table 3's states (CHEPTA, x02) | vs Table 8 | Plant w01-r2 | vs Table 8 | Plant w03-r2 | vs Table 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| E-100 | 44,463 | 55,364 | +24.5 % | 55,592 | +25.0 % | 55,591 | +25.0 % |
| Reactor (Q-100) | -32,917 | -42,950 | -30.5 % | -43,121 | -31.0 % | -43,127 | -31.0 % |
| E-101 chiller (Q-104) | -16,645 | -16,450 | +1.2 % | -18,954 | -13.9 % | -18,947 | -13.8 % |
| E-102 (First Effect) | -8,348 | -8,096 | +3.0 % | -7,480 | +10.4 % | -7,480 | +10.4 % |
| E-100 + reactor | 11,545 | 12,414 | +7.5 % | 12,471 | +8.0 % | 12,464 | +8.0 % |

- stream 3, 200 C, 3480 kPa: VF 0.1215 (vapour kmol/h: water 631.4, ethylene-oxide 845.4, ethylene-glycol 0.1)
- stream 4, 199 C, 3480 kPa: VF 0.0000 (vapour kmol/h: -)
- WATER REC, 48.17 C, 15 kPa: VF 0.0629 (vapour kmol/h: water 465.0, ethylene-oxide 155.8)
- stream 12, 0.7706 C, 10 kPa: VF 0.0000 (vapour kmol/h: -)
- stream 7, 202.8 C, 1600 kPa: VF 1.0000 (vapour kmol/h: water 726.3, ethylene-oxide 79.8, ethylene-glycol 4.5)
- stream 17, 156.5 C, 1495 kPa: VF 0.0933 (vapour kmol/h: water 27.3, ethylene-oxide 48.3)

- **Does Table 8 agree with the paper's own mass balance?** For the pair, nearly: E-100 + reactor from Table 3's
  states is +7.5 % against Table 8, and the plant gives +8.0 %. Taken one by one, no. With CHEPTA's properties,
  Table 3's states give E-100 +24.5 % and the reactor +30.5 % more heat removed, almost the plant's +25.0 % and
  +31.0 %. So the gap is not made by Lab's plant model. It appears at the paper's own stream 3 state.
- **Stream 3's phase.** CHEPTA finds VF 0.1215 at 200 C and 3480 kPa: 1,477 kmol/h of vapour, 845 of it EO.
- **Does the paper give a phase for stream 3?** No. Table 3 has no stream 3, and Fig. 5 prints only "*200 C" and
  "*3480 kPa". The paper gives a phase only downstream: the reactor's vapour outlet 10 is 0 kmol/h at 199 C. CHEPTA
  agrees there, finding stream 4 all liquid.
- **Lab's reading.** Table 8's split between E-100 and Q-100 matches a stream 3 that the paper's HYSYS model kept
  liquid. CHEPTA's Wilson model with proposal 0033 vaporizes 12 % of it, and that vapour moves about 15.7 MW from the
  reactor into E-100 (Lab's estimate, above).
- **Can Lab test a liquid stream 3?** Not at 200 C: a liquid stream 3 holds 0.109 EO, outside 0033's 0.05 bound
  (run u05, refused).
- **Is the vapour plausible?** Lab's estimate, not a CHEPTA calculation: water's vapour pressure at 200 C is about
  1.55 MPa, and the dissolved EO adds several MPa more at that fraction. So 3480 kPa lies below the mixture's bubble
  pressure. Whether the paper's split or CHEPTA's is right cannot be settled without measured data at these
  conditions. A disagreement between two simulators does not make the paper's value non-physical.
- **Under the ruling** this is a paper problem explained by the stream 3 phase. The purity condition is discussed in
  the draft verdict below.

**2. MEG column: the text's column.** The process description says (p.8): "MEG is separated from high grades and
withdrawn as a side stream" (equipment.json, Purification Tower, locator p.8). Fig. 5 draws the MEG at the
condenser, but its column icon has no side outlet. **The compared run is w01 (w01-r2 for the pin), and no rerun is
needed.** w01 draws MEG as a liquid side stream on stage 4 at a free rate.

- **The top stream.** The text names no top product and Table 3 lists none. w01's 5 kmol/h top stream is Lab's
  addition (adjustment table). A total condenser with a side draw needs a top outlet for whatever does not go down.
- **What it does to purity.** The top stream takes the water: MEG 0.99961 mol against Table 3's 0.9977, which is
  +0.19 points, outside ±0.10. The paper's product carries 0.0023 water, about all the water fed to the column. That
  suggests the paper's column sends nearly nothing overhead (Lab's reading).
- **Why Lab did not tune the top rate.** Setting it to reproduce the printed purity would match the paper's last
  digit, not a product grade (rule D). w01's product meets the polyester-grade water limit (0.004 wt %); the paper's
  (0.067 wt %) does not.
- **w03** (MEG as distillate, Fig. 5's drawing) stays as a sensitivity run. It reproduces the purity (+0.003
  points).

**3. Chiller E-101 and E-102 from the paper's states.**
- **E-101 from Table 3:** WATER REC (48.17 C, 15 kPa) to stream 12 (0.7706 C, 10 kPa) gives -16,450 kW, 1.2 % below
  Q-104's 16,645 kW. That is within ±10 %.
  - **Vapour at the paper's own state.** CHEPTA finds WATER REC 6.3 % vapour there (465 kmol/h water, 156 EO). This
    follows from the paper's composition, T and P with CHEPTA's model. Water's vapour pressure at 48.17 C is about
    11 kPa, and 1.73 mol % dissolved EO (normal boiling point about 10.7 C) adds enough partial pressure to pass the
    15 kPa. So the stream lies above its bubble point. The paper prints no phase for WATER REC.
  - **Why the plant is -13.9 %.** The plant's chiller inlet carries about 2.4 MW more enthalpy than the paper's
    WATER REC state: -105,975 against -108,360 kW. Its vapour fraction is 0.082 at 49.56 C. Lab's breakdown:
    - about 1.2 MW comes from the dehydration distillate. It leaves at 59.31 C because a CHEPTA column has one
      pressure (20 kPa; adjustment table), against the paper's 50.74 C at 15 kPa. That is 6,801 kmol/h, 8.6 K warmer.
    - about 0.6 MW comes from stream 17, which leaves E-102 with more uncondensed vapour (item below).
    - the rest is not split further.
  - **Ruling for E-101.** The miss follows from Lab's one-pressure column and CHEPTA's EVA_1 vapour, not from the
    chiller.
- **E-102 from Table 3:** stream 7 by difference (202.8 C, 1600 kPa, all vapour in CHEPTA) to stream 17 (156.5 C,
  1495 kPa) gives -8,096 kW, 3.0 % below the paper's 8,348 kW. That is within ±10 %.
  - **Vapour at the outlet.** Stream 17 keeps VF 0.093 (48 EO, 27 water) at the paper's own state. That is a
    consequence of EO's volatility in CHEPTA's model. Fig. 5 gives no phase for 17.
  - **Why the plant is 10.4 % low.** The plant's vapour 7 has a different composition: 114.6 EO and 689.6 water
    against 79.8 and 726.3 by difference. CHEPTA's EVA_1 runs 3.1 K cooler and strips EO faster, so less water
    condenses.
  - **Ruling for E-102.** The miss follows from CHEPTA's EVA_1 equilibrium, not from the cooler.

**4. The 1 kmol/h purge: a model addition.**
- **Not in the paper.** Fig. 5 and Table 3 have no purge.
- **What w01-r2 gives.** 1.000 kmol/h at 1.91 C and 3500 kPa: water 0.9803, EO 0.0173, MEG 0.00242, DEG 0.00001
  kmol/h. That is the composition of stream 11.
- **Why it is needed.** Stream 11 is fixed at 9,870 kmol/h by the splitter (the maintainer's rule: fix a recycle flow
  and let the make-up follow). The loop's **water** then needs an outlet whose flow follows its inventory, and the
  splitter's remainder is that outlet. The make-up is found by a design spec so that the purge is 1 kmol/h. EO and the
  glycols already have such exits: the reactor consumes EO at its imposed conversions, and the glycols leave in the
  column products.
- **What goes wrong without it.** The loop's water balance closes only if the make-up equals consumption plus product
  losses exactly. With the recycle flow also fixed, the water inventory is then either over-specified or undetermined.
  w02 shows the failure mode: at a make-up 2.3 kmol/h too low, the tear lost 1.17 kmol/h water per pass and did not
  converge.
- **A no-purge closure was not tried.** It would need a different formulation: no splitter, and a design spec on 11's
  flow that varies the make-up. Within the three-attempt limit it was not run.
- **Effect on the products, w01-r2:**
  - MEG: 0.00242 kmol/h is lost in the purge, 0.0002 % of the 1,111.11 kmol/h MEG product, so 0.00 % to two
    decimals.
  - Water: 0.980 kmol/h, **0.09 %** of the 1,132.49 kmol/h make-up. The make-up is that much larger than without the
    purge.
  - EO: 0.0173 kmol/h, 0.0015 % of the fresh EO.
  - w03-r2: the same to 0.01 % (MEG 0.00212 kmol/h; water 0.09 % of 1,134.63).

**Draft verdict after the rulings (2026-12-09): partial.** The compared run is w01-r2, the text's side-stream
column.
- **Item 1 (closed): holds.** Read from the summary (above).
- **Item 2 (compared quantities):**
  - Within tolerance: MEG flow −0.13 %, water removed −0.36 %, WATER REC +0.04 %, dehydration distillate −0.01 %,
    evaporators Q1+Q2+Q3 +1.9 %, and the dehydration and MEG reboilers.
  - **MEG purity fails:** +0.19 points, the product purer than the paper's, caused by Lab's 5 kmol/h top stream.
    The tolerance stays ±0.10.
  - **E-100 (+25.0 %) and the reactor (+31.0 %):** explained by the stream 3 phase at the paper's own state
    (+24.5 % and +30.5 % from Table 3; the pair +7.5 %). Accepted as a paper problem under the ruling only if the
    maintainer counts w01's purity, which exceeds the paper's and meets the grade, as "met".
  - **Chiller and E-102:** within ±10 % when computed from the paper's states (−1.2 % and −3.0 % in heat removed).
    The plant's −13.9 % and +10.4 % follow from Lab's one-pressure dehydration column and CHEPTA's EVA_1, as
    explained above.
  - EVA_1's temperature is 3.1 K below the paper's. This is informational, since the ±3 K tolerance is not named for
    ethylene glycol.
- **Items 3 and 4 (imposed quantities listed, adjustments documented): hold.** The purge is labelled a model
  addition.
- **What stays open, for the maintainer:**
  - whether w01's purity (+0.19 points, the purer side) counts as "met";
  - if it does not, whether the top stream should be sized to the paper's purity instead of the grade.

## Replay on CHEPTA main 939ec66 (Lab Turn 5, 2026-12-12): nothing moves

The compared plant run w01-r2 and the public requests q01, q03, q04, a03, a05 were replayed unchanged on CHEPTA main
939ec66 (`which.engine.commit` 939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0, `local_changes: false`). Every number is identical to
abe544f, so every item above keeps its verdict, and the draft verdict stays **partial** (MEG purity +0.19 points).
Table and details: [chepta-abe544f/results-chepta-939ec66/README.md](chepta-abe544f/results-chepta-939ec66/README.md).
Draft, AI session; no person has checked it.

## Chepta 0.6.4 (Lab Turn 1, 2026-12-08): unit by unit, plant not closed

### Summary

| Unit | Inlet | Imposed | Reproduces Table 3? | Largest deviations | Duty: CHEPTA vs Table 8 |
|---|---|---|---|---|---|
| E-100 feed heater | 22 = stream 3 flows, 41.12 C, 3450 kPa (a02) | outlet 195 C (cap; paper 200 C) | outlet flows unchanged | outlet is 10.0 % vapour (EO-rich) | **51,838 kW** vs 44,462.57 (Table 8, +16.6 %) vs 4,446 (text): **supports Table 8** |
| Hydration reactor | stream 3 at 195 C, 3480 kPa (a04) | conversions (extents 1131.39 / 19.8 / 8.8 kmol/h) and T | **yes, by construction** (stream 4 within 0.3 kmol/h per component) | 195 vs 199 C (cap); feed 9.7 % vapour in CHEPTA, liquid in the paper | -40,528 kW vs Q-100 -32,917.29 kW (-23 %, more heat removed; the feed's vapour condenses) |
| Three effects | stream 4 at 195 C (e04) | each effect's vapour flow (810 / 1203 / 1052, paper by difference) | **yes on totals**: streams 5, 6, 1 within 1 kmol/h; water removed 2875 vs 2885 kmol/h | EO stripped faster (stream 1 EO 1.40 vs 5.55 kmol/h; MEG -5.1 kmol/h) | **19,336 kW vs Q1+Q2+Q3 = 17,757 kW (+8.9 %)** |
| Dehydration tower | stream 1, 150 C, 400 kPa (f01) | bottoms 1133 kmol/h, water 0.0023 | **yes**: distillate 6801 vs 6802, bottoms 149.3 vs 149 C | reflux 0.03 (separation spec) | 83,140 / 56,128 kW vs 107,393 / 94,108 (spec-set duties, not comparable; see below) |
| same, at the paper's condenser duty | stream 1 saturated (g02) | bottoms 1133, condenser 107,392.75 kW | yes; water in bottoms 0.0020 | reflux 0.330 | **reboiler 94,772 vs 94,108 kW (+0.7 %)** |
| MEG column, MEG as distillate | MEG Column FEED (water 0.0023) (h06) | condenser 21,513.56 kW, MEG 0.472 kmol/h in heavy | **yes**: MEG product 1112.96 vs 1113 kmol/h | heavy 187.96 vs 190 C; DEG 0.25 kmol/h in MEG | **reboiler 20,961 vs 20,870 kW (+0.4 %)** |
| MEG column, MEG as side draw (the maintainer's choice) | same (h07) | condenser 21,513.56 kW, distillate 5 kmol/h, MEG 0.472 in heavy | **yes within 1 %**: MEG product 1107.99 vs 1113 kmol/h (-0.45 %) | water to the 5 kmol/h top; product 0.0039 wt % water | **reboiler 21,017 vs 20,870 kW (+0.7 %)** |

### Feed heater and reactor (runs a02, a04; refusals a03, a05)

- E-100 from stream 22 (41.12 C, 3450 kPa; Fig. 5) to 195 C: **51,838 kW predicted**. Table 8 prints 44,462.57 kW
  (to 200 C), the text 4.446 MW (p.8). CHEPTA's value is ten times the text's and 16.6 % above Table 8: it
  supports Table 8's order. Part of the difference: CHEPTA puts 10.0 % of the outlet in the vapour (744.8 of the
  1330.75 kmol/h EO and 466.8 kmol/h water; run a02); the paper's stream 3 is a reactor feed it treats as liquid. To
  the paper's 200 C the heater is refused (EO above its critical temperature, run a03).
- Reactor (conversion reactor, extents imposed from Table 3, at 195 C and 3480 kPa): stream 4 reproduced by
  construction (water -0.25, EO +0.26 kmol/h; MEG, DEG, TEG exact). Outlet all liquid, as the paper's vapour outlet
  10 (0 kmol/h). Duty -40,528 kW predicted (heats of reaction from CHEPTA's formation enthalpies) vs Q-100
  -32,917.29 kW: the inlet's 9.7 % vapour condenses in the reactor at 195 C. At 199 C refused (run a05).

### The three effects (runs b01-b06, c01-c04, d01-d02, e01-e04)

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

### Dehydration tower (runs f01, f02, g01, g02)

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

### MEG column (runs h01-h07)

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

### Whole plant (runs p01-p03): not closed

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

### What is imposed and what is predicted

| Quantity | Imposed (from the paper) | Predicted by CHEPTA |
|---|---|---|
| Reactor outlet composition | extents of Table 3 (as conversions) | duty, phase |
| Effects | vapour flows (by difference from Table 3), pressures of EVA_2 and EVA_3, the cap 195 C | EVA_1 pressure, EVA_2 and EVA_3 temperatures, compositions, duties |
| Dehydration tower | bottoms rate, water fraction or the paper's condenser duty | distillate, temperatures, reflux, reboiler |
| MEG column | condenser duty, MEG in the heavy product, distillate 5 kmol/h | product flows and purities, temperatures, reboiler |
| Feed heater | inlet and outlet temperatures | duty |
