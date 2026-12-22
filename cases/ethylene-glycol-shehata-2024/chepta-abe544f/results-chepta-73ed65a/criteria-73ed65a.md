
**w01-plant-p03-nocap-r2**: outcome ok, CHEPTA run 51.0 s; tear residual 3.4e-12 (tolerance 1e-08); design specs met: True; material balance 3.3e-08 kmol/h (limit 0.229)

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
