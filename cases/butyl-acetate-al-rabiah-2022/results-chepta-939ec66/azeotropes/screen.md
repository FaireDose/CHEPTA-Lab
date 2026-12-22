# Azeotrope screen (chepta 0.6.4)

Components: acetic-acid, 1-butanol, n-butyl-acetate, water. Vapour association (acid dimer): on (CHEPTA's default). Homogeneous liquid: confirm any azeotrope with water using a flash or column allowing two liquids.

## NRTL

| Pair | Tier | Set | Source |
|---|---|---|---|
| Acetic acid + 1-Butanol | fitted | fitted-grob2004 | Fitted to 32 T-x-y points at 30, 50, 70 and 90 kPa (82.8-119.2 degC) from S. Grob, doctoral thesis, Universitaet Stuttgart (2004), Table D.11, pp. 131-134 (open |
| Acetic acid + n-Butyl acetate | fitted | fitted-lladosa2008 | Fitted to 19 T-x-y points at 101.3 kPa from Lladosa et al., J. Chem. Eng. Data 53 (2008) 108-115 (data public in the NIST TRC ThermoML Archive; validation/data/ |
| Acetic acid + Water | fitted | fitted-chang2005 | Fitted to 18 T-x-y points at 101.33 kPa from Chang, Guan, Li, Yao, J. Chem. Eng. Data 50 (2005) 1129 (data public in the NIST TRC ThermoML Archive; validation/d |
| 1-Butanol + n-Butyl acetate | fitted | fitted-lladosa2008-etal | Fitted to 19 T-x-y points at 101.3 kPa from Lladosa et al., J. Chem. Eng. Data 53 (2008) 108-115 (data public in the NIST TRC ThermoML Archive; validation/data/ |
| 1-Butanol + Water | fitted | fitted-lladosa2008 | Fitted to 15 bubble temperatures (T-x, Barker's method; no consistent vapour compositions) at 101.3 kPa from Lladosa et al., J. Chem. Eng. Data 53 (2008) 108-11 |
| n-Butyl acetate + Water | databank | chemsep | ChemSep NRTL databank (via the open-source thermo library). The set predicts two liquid phases (273.15 K: x(n-butyl-acetate) 0.000305-0.837; 298.15 K: x(n-butyl |

### NRTL, 101.325 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 100 |
| 1-butanol | 117.6 |
| acetic-acid | 117.8 |
| n-butyl-acetate | 125.9 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.487 | 122.5 | maximum-boiling |
| 1-butanol + n-butyl-acetate | x(1-butanol) 0.775 | 116.6 | minimum-boiling |
| 1-butanol + water | x(1-butanol) 0.229 | 93.3 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 92.6 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.282 | 91 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 86.8 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 1.5 % at 122.7 °C; acetic-acid+1-butanol+water 37.3 % at 104.7 °C; acetic-acid+n-butyl-acetate+water 45.4 % at 104.6 °C; 1-butanol+n-butyl-acetate+water 33.3 % at 87 °C

**Flags**

- acetic-acid + 1-butanol maximum-boiling azeotrope at 122.5 °C is within 5 K of n-butyl-acetate (125.9 °C): it will collect in the bottom with the product
- acetic-acid + 1-butanol + n-butyl-acetate: no ternary azeotrope, but the volatilities are within 1.5 % of each other near x = 0.46/0.34/0.2, 122.7 °C: a column crossing that region can pinch

### NRTL, 203 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 120.7 |
| 1-butanol | 138.6 |
| acetic-acid | 141.9 |
| n-butyl-acetate | 151.1 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.565 | 144.6 | maximum-boiling |
| 1-butanol + n-butyl-acetate | x(1-butanol) 0.853 | 138.1 | minimum-boiling |
| 1-butanol + water | x(1-butanol) 0.246 | 112.5 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 111.7 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.275 | 110.9 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 106.3 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 5.9 % at 145.8 °C; acetic-acid+1-butanol+water 40.4 % at 126.9 °C; acetic-acid+n-butyl-acetate+water 42.6 % at 125 °C; 1-butanol+n-butyl-acetate+water 24.0 % at 106.4 °C

No flags.

### NRTL, 304 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 134 |
| 1-butanol | 152.2 |
| acetic-acid | 157.4 |
| n-butyl-acetate | 167.3 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.621 | 159.2 | maximum-boiling |
| 1-butanol + n-butyl-acetate | x(1-butanol) 0.892 | 152 | minimum-boiling |
| 1-butanol + water | x(1-butanol) 0.255 | 124.8 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 124 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.271 | 123.6 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 118.8 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 7.7 % at 158.9 °C; acetic-acid+1-butanol+water 42.7 % at 139.1 °C; acetic-acid+n-butyl-acetate+water 42.0 % at 138.8 °C; 1-butanol+n-butyl-acetate+water 19.4 % at 118.9 °C

No flags.

### NRTL, 324 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 136.2 |
| 1-butanol | 154.5 |
| acetic-acid | 160 |
| n-butyl-acetate | 170 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.63 | 161.6 | maximum-boiling |
| 1-butanol + n-butyl-acetate | x(1-butanol) 0.897 | 154.3 | minimum-boiling |
| 1-butanol + water | x(1-butanol) 0.256 | 126.8 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 126 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.27 | 125.7 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 120.9 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 8.0 % at 161.3 °C; acetic-acid+1-butanol+water 42.6 % at 141.3 °C; acetic-acid+n-butyl-acetate+water 42.1 % at 141.1 °C; 1-butanol+n-butyl-acetate+water 19.3 % at 121 °C

No flags.

### NRTL, 405 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 144.1 |
| 1-butanol | 162.8 |
| acetic-acid | 169.2 |
| n-butyl-acetate | 179.6 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.667 | 170.3 | maximum-boiling |
| 1-butanol + n-butyl-acetate | x(1-butanol) 0.916 | 162.6 | minimum-boiling |
| 1-butanol + water | x(1-butanol) 0.26 | 134.1 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 133.3 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.269 | 133.2 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 128.3 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 8.7 % at 172.7 °C; acetic-acid+1-butanol+water 42.6 % at 149.4 °C; acetic-acid+n-butyl-acetate+water 42.4 % at 149.2 °C; 1-butanol+n-butyl-acetate+water 19.0 % at 128.4 °C

No flags.

### NRTL, 506 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 152.3 |
| 1-butanol | 171.5 |
| acetic-acid | 178.8 |
| n-butyl-acetate | 189.6 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.708 | 179.5 | maximum-boiling |
| 1-butanol + n-butyl-acetate | x(1-butanol) 0.932 | 171.4 | minimum-boiling |
| 1-butanol + water | x(1-butanol) 0.264 | 141.7 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 140.9 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.262 | 141 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 136 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 9.4 % at 181.5 °C; acetic-acid+1-butanol+water 42.5 % at 157.8 °C; acetic-acid+n-butyl-acetate+water 42.7 % at 157.8 °C; 1-butanol+n-butyl-acetate+water 18.8 % at 136.1 °C

No flags.

## MOD-UNIFAC-2

| Pair | Tier | Set | Source |
|---|---|---|---|
| Acetic acid + 1-Butanol | predicted **(estimated)** | mod-unifac-2.0 | Modified UNIFAC 2.0 (Hayer, Hasse and Jirasek, Ind. Eng. Chem. Res. 64 (2025) 10304; arXiv:2412.12962, CC BY 4.0): predicted from the functional groups, not fit |
| Acetic acid + n-Butyl acetate | predicted **(estimated)** | mod-unifac-2.0 | Modified UNIFAC 2.0 (Hayer, Hasse and Jirasek, Ind. Eng. Chem. Res. 64 (2025) 10304; arXiv:2412.12962, CC BY 4.0): predicted from the functional groups, not fit |
| Acetic acid + Water | predicted **(estimated)** | mod-unifac-2.0 | Modified UNIFAC 2.0 (Hayer, Hasse and Jirasek, Ind. Eng. Chem. Res. 64 (2025) 10304; arXiv:2412.12962, CC BY 4.0): predicted from the functional groups, not fit |
| 1-Butanol + n-Butyl acetate | predicted **(estimated)** | mod-unifac-2.0 | Modified UNIFAC 2.0 (Hayer, Hasse and Jirasek, Ind. Eng. Chem. Res. 64 (2025) 10304; arXiv:2412.12962, CC BY 4.0): predicted from the functional groups, not fit |
| 1-Butanol + Water | predicted **(estimated)** | mod-unifac-2.0 | Modified UNIFAC 2.0 (Hayer, Hasse and Jirasek, Ind. Eng. Chem. Res. 64 (2025) 10304; arXiv:2412.12962, CC BY 4.0): predicted from the functional groups, not fit |
| n-Butyl acetate + Water | predicted **(estimated)** | mod-unifac-2.0 | Modified UNIFAC 2.0 (Hayer, Hasse and Jirasek, Ind. Eng. Chem. Res. 64 (2025) 10304; arXiv:2412.12962, CC BY 4.0): predicted from the functional groups, not fit |

### MOD-UNIFAC-2, 101.325 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 100 |
| 1-butanol | 117.6 |
| acetic-acid | 117.8 |
| n-butyl-acetate | 125.9 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.512 | 126.3 | maximum-boiling |
| acetic-acid + n-butyl-acetate | x(acetic-acid) 0.268 | 128 | maximum-boiling |
| 1-butanol + n-butyl-acetate | x(1-butanol) 0.873 | 117.4 | minimum-boiling |
| 1-butanol + water | x(1-butanol) 0.253 | 92.5 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 91.4 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.297 | 87.5 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 82.5 °C, not physical) |
| acetic-acid + 1-butanol + n-butyl-acetate | 0.491 / 0.293 / 0.216 | 125.5 | ternary |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 1.2 % at 125.5 °C; acetic-acid+1-butanol+water 39.2 % at 117 °C; acetic-acid+n-butyl-acetate+water 39.7 % at 117.5 °C; 1-butanol+n-butyl-acetate+water 51.8 % at 90.5 °C

**Flags**

- acetic-acid + 1-butanol maximum-boiling azeotrope at 126.3 °C is **above** n-butyl-acetate (125.9 °C): it will collect in the bottom with the product
- acetic-acid + n-butyl-acetate maximum-boiling azeotrope at 128 °C is **above** n-butyl-acetate (125.9 °C): it will collect in the bottom with the product
- acetic-acid + 1-butanol + n-butyl-acetate ternary azeotrope at 125.5 °C is within 5 K of n-butyl-acetate (125.9 °C): it will collect in the bottom with the product

### MOD-UNIFAC-2, 203 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 120.7 |
| 1-butanol | 138.6 |
| acetic-acid | 141.9 |
| n-butyl-acetate | 151.1 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.55 | 149.4 | maximum-boiling |
| acetic-acid + n-butyl-acetate | x(acetic-acid) 0.249 | 152.9 | maximum-boiling |
| 1-butanol + water | x(1-butanol) 0.266 | 111.7 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 110.5 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.292 | 106.6 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 101.6 °C, not physical) |
| acetic-acid + 1-butanol + n-butyl-acetate | 0.533 / 0.362 / 0.105 | 149.2 | ternary |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 1.5 % at 149.2 °C; acetic-acid+1-butanol+water 38.2 % at 141.6 °C; acetic-acid+n-butyl-acetate+water 42.1 % at 141.5 °C; 1-butanol+n-butyl-acetate+water 48.8 % at 109.7 °C

**Flags**

- acetic-acid + 1-butanol maximum-boiling azeotrope at 149.4 °C is within 5 K of n-butyl-acetate (151.1 °C): it will collect in the bottom with the product
- acetic-acid + n-butyl-acetate maximum-boiling azeotrope at 152.9 °C is **above** n-butyl-acetate (151.1 °C): it will collect in the bottom with the product
- acetic-acid + 1-butanol + n-butyl-acetate ternary azeotrope at 149.2 °C is within 5 K of n-butyl-acetate (151.1 °C): it will collect in the bottom with the product

### MOD-UNIFAC-2, 304 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 134 |
| 1-butanol | 152.2 |
| acetic-acid | 157.4 |
| n-butyl-acetate | 167.3 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.569 | 164.4 | maximum-boiling |
| acetic-acid + n-butyl-acetate | x(acetic-acid) 0.236 | 168.9 | maximum-boiling |
| 1-butanol + water | x(1-butanol) 0.272 | 124 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 122.8 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.288 | 118.8 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 113.8 °C, not physical) |
| acetic-acid + 1-butanol + n-butyl-acetate | 0.562 / 0.404 / 0.033 | 164.4 | ternary |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 1.8 % at 164.4 °C; acetic-acid+1-butanol+water 39.2 % at 157.1 °C; acetic-acid+n-butyl-acetate+water 43.2 % at 157 °C; 1-butanol+n-butyl-acetate+water 42.9 % at 121.8 °C

**Flags**

- acetic-acid + 1-butanol maximum-boiling azeotrope at 164.4 °C is within 5 K of n-butyl-acetate (167.3 °C): it will collect in the bottom with the product
- acetic-acid + n-butyl-acetate maximum-boiling azeotrope at 168.9 °C is **above** n-butyl-acetate (167.3 °C): it will collect in the bottom with the product
- acetic-acid + 1-butanol + n-butyl-acetate ternary azeotrope at 164.4 °C is within 5 K of n-butyl-acetate (167.3 °C): it will collect in the bottom with the product

### MOD-UNIFAC-2, 324 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 136.2 |
| 1-butanol | 154.5 |
| acetic-acid | 160 |
| n-butyl-acetate | 170 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.572 | 166.9 | maximum-boiling |
| acetic-acid + n-butyl-acetate | x(acetic-acid) 0.234 | 171.5 | maximum-boiling |
| 1-butanol + water | x(1-butanol) 0.273 | 126 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 124.8 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.288 | 120.9 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 115.9 °C, not physical) |
| acetic-acid + 1-butanol + n-butyl-acetate | 0.567 / 0.411 / 0.022 | 166.9 | ternary |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 2.3 % at 166.9 °C; acetic-acid+1-butanol+water 39.3 % at 159.6 °C; acetic-acid+n-butyl-acetate+water 43.3 % at 159.5 °C; 1-butanol+n-butyl-acetate+water 42.7 % at 123.9 °C

**Flags**

- acetic-acid + 1-butanol maximum-boiling azeotrope at 166.9 °C is within 5 K of n-butyl-acetate (170 °C): it will collect in the bottom with the product
- acetic-acid + n-butyl-acetate maximum-boiling azeotrope at 171.5 °C is **above** n-butyl-acetate (170 °C): it will collect in the bottom with the product
- acetic-acid + 1-butanol + n-butyl-acetate ternary azeotrope at 166.9 °C is within 5 K of n-butyl-acetate (170 °C): it will collect in the bottom with the product

### MOD-UNIFAC-2, 405 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 144.1 |
| 1-butanol | 162.8 |
| acetic-acid | 169.2 |
| n-butyl-acetate | 179.6 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.581 | 175.9 | maximum-boiling |
| acetic-acid + n-butyl-acetate | x(acetic-acid) 0.225 | 181 | maximum-boiling |
| 1-butanol + water | x(1-butanol) 0.276 | 133.3 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 132 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.286 | 128.1 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 123.1 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 3.5 % at 175.9 °C; acetic-acid+1-butanol+water 39.7 % at 168.8 °C; acetic-acid+n-butyl-acetate+water 43.7 % at 168.7 °C; 1-butanol+n-butyl-acetate+water 42.0 % at 131.2 °C

**Flags**

- acetic-acid + 1-butanol maximum-boiling azeotrope at 175.9 °C is within 5 K of n-butyl-acetate (179.6 °C): it will collect in the bottom with the product
- acetic-acid + n-butyl-acetate maximum-boiling azeotrope at 181 °C is **above** n-butyl-acetate (179.6 °C): it will collect in the bottom with the product

### MOD-UNIFAC-2, 506 kPa

| Component | Boils at (°C) |
|---|---:|
| water | 152.3 |
| 1-butanol | 171.5 |
| acetic-acid | 178.8 |
| n-butyl-acetate | 189.6 |

| Azeotrope | Composition | T (°C) | Type |
|---|---|---:|---|
| acetic-acid + 1-butanol | x(acetic-acid) 0.588 | 185.3 | maximum-boiling |
| acetic-acid + n-butyl-acetate | x(acetic-acid) 0.217 | 190.9 | maximum-boiling |
| 1-butanol + water | x(1-butanol) 0.279 | 140.9 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 139.6 °C, not physical) |
| n-butyl-acetate + water | x(n-butyl-acetate) 0.284 | 135.6 | minimum-boiling, two liquids (heterogeneous) (one-liquid estimate 130.6 °C, not physical) |

Closest to equal volatility in each triple: acetic-acid+1-butanol+n-butyl-acetate 4.2 % at 185.3 °C; acetic-acid+1-butanol+water 40.0 % at 178.4 °C; acetic-acid+n-butyl-acetate+water 44.0 % at 178.3 °C; 1-butanol+n-butyl-acetate+water 40.9 % at 137.2 °C

**Flags**

- acetic-acid + 1-butanol maximum-boiling azeotrope at 185.3 °C is within 5 K of n-butyl-acetate (189.6 °C): it will collect in the bottom with the product
- acetic-acid + n-butyl-acetate maximum-boiling azeotrope at 190.9 °C is **above** n-butyl-acetate (189.6 °C): it will collect in the bottom with the product

