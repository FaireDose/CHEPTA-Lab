# Ethylene glycol plant replayed on CHEPTA main 939ec66 (Lab Turn 5, 2026-12-12)

Draft, written by an AI worker session (Claude Sonnet 5.5). **No human review is recorded**; PASS_CRITERIA's verdicts are not
edited. Shehata et al. 2024. The compared plant run `w01-plant-p03-nocap-r2` and the public requests `q01`, `q03`, `q04`,
`a03`, `a05` of [../COMPARISON.md](../COMPARISON.md) (abe544f) are replayed **unchanged** on CHEPTA main
`939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0` (Turn 4: EOS flashes at VF 0/1, #308; a k_ij outside its range held at the end value
and joined over 10 K, #310). The plant uses Wilson, so the question is whether anything moves at all. No tuning.

Two extra property-calculation runs were replayed so the reference duties could be recomputed on the same engine
(`x02-paper-states`, `u01-reactor-200to199C`; both inputs of [ref_duties.py](ref_duties.py)).

## Runs and engine record

Each request is copied byte for byte (source path and sha256 in [run-manifest.json](run-manifest.json)); each summary reads
`which.engine.commit` = `939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0` and `local_changes: false` (the library reports "0.6.4", which is
not the pin). Built from source: `git clone`, `git checkout 939ec66...`, `npm ci`, `npm run build`. The runner is
[../../../../scripts/replay_chepta.py](../../../../scripts/replay_chepta.py) with `--engine-dir` and `--engine-commit`.

| Run | abe544f | 939ec66 | Numeric change |
|---|---|---|---|
| q01-r1-eo-teg-bubble | ok, 422.686 K | ok, 422.6863 K | none (0 of all numbers differ) |
| q03-r2-eo-water-200C | ok, VF 0.1040 | ok, VF 0.10398, x_EO(liquid) 0.0452 | none |
| q04-r3-side-draw-free-in-loop | ok | ok; MEG side 1,113.02 kmol/h, EG fraction 0.99737, bottoms 20.09 kmol/h with 0.4719 EG | none |
| a03-e100-22-to-3-200C | ok (3 extrapolations) | ok; stream 3 VF 0.1238, E-100 55,560.9 kW | none |
| a05-reactor-199C | ok (8 extrapolations) | ok; RX -39,250.8 kW | none |
| **w01-plant-p03-nocap-r2** | ok; tear 3.4e-12; input_hash a84ed3670435529c, databank_hash 40e86661e135e4f8 | ok; tear 3.4e-12; **the same input_hash and databank_hash** | none |
| x02-paper-states, u01-reactor-200to199C | ok | ok | none |

The method: every number in `value`, `checks`, `qualifications` and `reproduction` of the eight outputs was compared with the
abe544f output of the same run (a recursive comparison, script in the session, not kept in the repository): **no numeric
value differs at all** (not even in the last digit). The only differences are the engine fields (`engine_commit` and
`engine_local_changes` were written by Lab's runner into the abe544f outputs, not by CHEPTA) and two solver-log texts that
carry a run time in milliseconds. The CHEPTA run times: w01-r2 37.0 s against 60.3 s on abe544f (another machine state;
not a speed comparison).

So on this plant Turn 4 changed nothing, as expected for Wilson with ideal-gas vapour: the changed EOS code paths are not used.

## Criterion 1 on 939ec66 (w01-plant-p03-nocap-r2, read from the summary)

Commit 939ec66, `local_changes: false`; `outcome: ok`, `status: done`; `balance.warnings` null (material 3.3e-8 kmol/h, limit
0.229); the one tear (stream 11) last_change 3.4e-12 at tolerance 1e-8 (default, not loosened); the four design specifications
met (DS-EVA1, DS-EVA2, DS-EVA3, DS-makeup); both columns converged with their specifications met; `rangeMode: lenient`
(proposal 0033 is refused in strict mode); no stand-in. Warnings are the same as on abe544f (range extrapolations, the
proposal 0033 liquid-heat-capacity note for ethylene oxide, five estimated Modified UNIFAC 2.0 pairs).

## Comparison with the paper (same numbers on both engines)

Paper: Table 3 ([../streams.json](../streams.json)), Table 8 and Fig. 5 ([../equipment.json](../equipment.json)); the maintainer's
rulings of 2026-12-09 (as recorded in PASS_CRITERIA): E-100 and the reactor are compared against duties computed from Table 3's
mass balance, not Table 8's printed values; if the purities are met, larger heat-exchanger duties are accepted as a problem in
the paper, each explained; the MEG column compared is the one of the process description.

| Item | Paper | abe544f / 0.6.4 | 939ec66 | Tolerance | Within? |
|---|---:|---:|---:|---|---|
| MEG side draw flow, kmol/h | 1,113 (Table 3) | 1,111.55 (-0.13 %) | 1,111.55 (-0.13 %) | ±2 % | within |
| **MEG side draw purity, mol fraction** | 0.9977 | 0.99961 (+0.191 points) | 0.99961 (+0.191 points) | ±0.10 points | **outside**, on the purer side; 99.949 wt %, 0.127 kmol/h water, 0.309 DEG in the product |
| Water removed by the three effects, kmol/h | 2,885 (by difference) | 2,874.5 (-0.36 %) | 2,874.5 (-0.36 %) | ±5 % | within |
| WATER REC, kmol/h | 9,867 | 9,871 (+0.04 %) | 9,871 (+0.04 %) | ±5 % | within |
| Dehydration distillate, kmol/h | 6,802 (by difference) | 6,801 (-0.01 %) | 6,801 (-0.01 %) | ±5 % | within |
| Evaporators Q1+Q2+Q3, kW | 17,757 (Table 8) | 18,090.9 (+1.88 %) | 18,090.9 (+1.88 %) | ±10 % | within |
| E-100 against Table 3's mass balance (ruling 1), kW | 55,364 (CHEPTA enthalpies of Table 3's states; Table 8 prints 44,463) | 55,592 (+0.41 %); vs Table 8 +25.0 % | the same | ±10 % | within against the Table 3 reference |
| Reactor against Table 3's mass balance, kW removed | 42,950 (Table 8 prints 32,917) | 43,121 (+0.40 %); vs Table 8 +31.0 % | the same | ±10 % | within against the Table 3 reference |
| E-100 + reactor, kW | 12,414 (Table 3 states; Table 8: 11,545) | 12,471 (+0.5 %; vs Table 8 +8.0 %) | the same | ±10 % | within |
| Chiller E-101 (Q-104), kW removed | 16,450 (Table 3 states; Table 8: 16,645) | 18,954 (+15.2 % vs Table 3 states; +13.9 % vs Table 8) | the same | ±10 % | **outside** |
| E-102 (first-effect cooler), kW removed | 8,096 (Table 3 states; Table 8: 8,348) | 7,480 (-7.6 % vs Table 3 states; -10.4 % vs Table 8) | the same | ±10 % | within against the Table 3 reference; **outside** (by 0.4 points) against Table 8 |
| Dehydration reboiler / MEG reboiler, kW | 94,108 / 20,870 | 94,524 (+0.44 %) / 20,990 (+0.57 %) | the same | ±10 % | within |
| EVA_1 T, C (informational) | 202.8 | 199.66 (-3.14 K) | the same | ±3 K (not named for this plant in PASS_CRITERIA) | informational |
| Heavy product (DEG + TEG), kmol/h | 20.43 printed (proposed not physical) | 19.96 (0.4719 EG; 19.80 formed) | the same | by balance | compared by balance |
| Purge, kmol/h | not in the paper | 1.0 (0.98 water, 0.017 EO, 0.0024 EG) | the same | model addition | **labelled a model addition**; it is needed so the water loop has an exit, with its effect on the products shown in COMPARISON.md |

The reference duties (the "Table 3 states" column) are recomputed by [ref_duties.py](ref_duties.py) from the 939ec66
`x02` and `u01` outputs and agree with the abe544f ones to the digit shown.

**Verdict.** The draft verdict on file in PASS_CRITERIA and docs/plants/ethylene-glycol.md is **partial**, not complete: the
plant is closed (criterion 1), but item 2 fails on the MEG purity (+0.19 points, the purer side), and on the chiller (and
E-102 against Table 8) the rulings accept the heat-exchanger misses only "if the purities are met". The replay changes none of
this: every item is on the same side of its tolerance, with the same numbers. Open questions already recorded for the maintainer
stay open (whether the purer product counts as "met"; E-100 and Q-100 judged as a pair; the chiller's vapour inlet; the purge as a
model addition).

## Full output of the criteria scripts on 939ec66

`EG_RESULTS=results-chepta-939ec66 python3 plant_criteria.py w01-plant-p03-nocap-r2` and `python3 ref_duties.py` (the scripts
read the folder named in `EG_RESULTS`; their default is the abe544f `results/` folder). w03-r2 was not replayed.


**w01-plant-p03-nocap-r2**: outcome ok, CHEPTA run 37.1 s; tear residual 3.4e-12 (tolerance 1e-08); design specs met: True; material balance 3.3e-08 kmol/h (limit 0.229)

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

Heat of reaction at Table 3's extents (CHEPTA's formation data): -31,589.1 kW

| Duty (kW; + heat in, - heat out) | Table 8 printed | From Table 3's states (CHEPTA, x02) | vs Table 8 | Plant w01-r2 | vs Table 8 | Plant w03-r2 | vs Table 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| E-100 | 44,463 | 55,364 | +24.5 % | 55,592 | +25.0 % | not replayed | |
| Reactor (Q-100) | -32,917 | -42,950 | -30.5 % | -43,121 | -31.0 % | not replayed | |
| E-101 chiller (Q-104) | -16,645 | -16,450 | +1.2 % | -18,954 | -13.9 % | not replayed | |
| E-102 (First Effect) | -8,348 | -8,096 | +3.0 % | -7,480 | +10.4 % | not replayed | |
| E-100 + reactor | 11,545 | 12,414 | +7.5 % | 12,471 | +8.0 % | not replayed | |

- stream 3, 200 C, 3480 kPa: VF 0.1215 (vapour kmol/h: water 631.4, ethylene-oxide 845.4, ethylene-glycol 0.1)
- stream 4, 199 C, 3480 kPa: VF 0.0000 (vapour kmol/h: -)
- WATER REC, 48.17 C, 15 kPa: VF 0.0629 (vapour kmol/h: water 465.0, ethylene-oxide 155.8)
- stream 12, 0.7706 C, 10 kPa: VF 0.0000 (vapour kmol/h: -)
- stream 7, 202.8 C, 1600 kPa: VF 1.0000 (vapour kmol/h: water 726.3, ethylene-oxide 79.8, ethylene-glycol 4.5)
- stream 17, 156.5 C, 1495 kPa: VF 0.0933 (vapour kmol/h: water 27.3, ethylene-oxide 48.3)

