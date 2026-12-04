# Rules A and E on chepta 0.6.4 (step 0, before any plant run)

Written 2026-12-04 by a CHEPTA-Lab worker session (Claude); not reviewed by a person. CHEPTA 0.6.4 from npm
(`chepta@0.6.4`), tag v0.6.4, commit 53769a545f3960a5b9a390d2559c931db3257468 (the npm package's `src/` is identical
to the tag's; checked with `diff -r`). Runs: `p00-*` to `p07-*` in this folder (`runs.json` has each run's time).
Plant range: 298.2-512.2 K, 111-324 kPa (Table 7).

## Rule A: the plant can start

**Components** (`component_info`, runs p00-info-*): all five present, records unchanged from 0.6.3 (compared key by key
with `results-chepta-0.6.3/component-info/`).

| Component | CHEPTA id | Records that do not cover the plant |
|---|---|---|
| n-Butanol | `1-butanol` | liquid heat capacity to 390.81 K, used to about 476 K (T-102 bottoms) |
| Acetic acid (vapour dimer, chemical theory) | `acetic-acid` | liquid heat capacity to 400 K |
| n-Butyl acetate | `n-butyl-acetate` | liquid heat capacity to 461.7 K (a trace in T-102's bottoms) |
| Water | `water` | none |
| 1,4-Butanediol (solvent) | `bdo` | **liquid heat capacity fitted only to 283.15-353.15 K, used to 512 K** (T-103 bottoms, E-102 inlet). Above it CHEPTA uses the ideal-gas path minus the heat of vaporization and warns ("sensible heat too high for polar liquids by about 5-30 % between 300 and 400 K"). It affects every duty that heats or cools the solvent: E-102, T-102 and T-103 reboilers |

**NRTL pairs** (as CHEPTA reports them in a result, run p01-pairs-all5, `qualifications.pairs`):

| Pair | Set | Tier | Note |
|---|---|---|---|
| acetic acid + water | fitted-chang2005 | fitted | default |
| acetic acid + n-butyl acetate | fitted-lladosa2008 | fitted | default |
| n-butanol + n-butyl acetate | fitted-lladosa2008-etal | fitted | default |
| n-butanol + 1,4-butanediol | fitted-yang2016 | fitted | default; 12 bubble temperatures at 70 kPa |
| n-butanol + water | **fitted-lladosa2008** (chosen; the default is `chemsep`, databank) | fitted | CHEPTA's quality warning: AAD 1.64 K, "use with care"; data 288.2-389.44 K, extrapolated above (warned) |
| water + 1,4-butanediol | **fitted-seo2024 (new default in 0.6.4)** | fitted | CHEPTA's quality warning: AAD 3.92 K in T, 0.0315 in y (outside CHEPTA's limits; written by the maintainer's exception, CHEPTA decision 2026-12-03-02). The ChemSep set's false liquid split is gone (below) |
| n-butyl acetate + water | chemsep | databank | |
| acetic acid + n-butanol | estimated-mod-unifac-2 | **predicted** | b_ij -644.5, b_ji 989.4, alpha 0.3; rms ln gamma 0.034 (decision c: run with it) |
| acetic acid + 1,4-butanediol | estimated-mod-unifac-2 | **predicted** | b_ij -284.1, b_ji 149.0; rms 0.073 |
| n-butyl acetate + 1,4-butanediol | estimated-mod-unifac-2 | **predicted** | b_ij 487.9, b_ji 230.3; rms 0.077 |

4 + 2 fitted with the two chosen/new sets (6 fitted, 1 databank, 3 predicted), against 4 fitted, 3 databank, 3 missing
on 0.6.3. CHEPTA's warning, recorded as decision c asks, in every result's `value.extrapolations` (kind
`estimatedPair`): "X + Y: no measured NRTL parameters; estimated from Modified UNIFAC 2.0 (predicted, not data)".

## Property checks (runs p02-p07; the plan's step 0)

| Check | Result on chepta 0.6.4 | Paper / meaning |
|---|---|---|
| water + bdo, x(bdo) 0.2-0.9, 300-470 K (p02, 20 flashes) | **one liquid everywhere** | the false split of the ChemSep set (0.6.3 default) is gone; no column-level method needed for T-102/T-103 |
| n-butanol + water at 101.325 kPa (p03, p03b) | heteroazeotrope between 366.42 and 366.6 K (93.3-93.5 C), vapour x(BuOH) 0.234, liquids 0.022 / 0.490 | paper (Aspen) 91.6 C, 23.5 % (p.3): composition agrees, temperature about 2 K higher. The vapour-fraction flash inside the two-liquid region is refused (p03 x 0.05-0.3: "the result jumps across the specification at 366.4202 K ... no three-phase state explains the jump"); T-P flashes work (p03b) |
| n-butanol + n-butyl acetate (p04) | minimum-boiling azeotrope near x(BuOH) 0.8 at 101.3 kPa (389.8 K); at 304 kPa still one, near x(BuOH) 0.9 (425.1 K) | paper p.7: the pair "forms an azeotrope at 1 atm"; at 304 kPa it moves towards pure butanol but does not vanish in CHEPTA's NRTL |
| stream 5 condensed, 313-353 K, 284 kPa (p05) | **one liquid** (with 41.8 kmol/h acid) | a decanter on T-101's top could not split the water off: one reason for "no decanter" (rule C) |
| stream 5 dew point at 284 kPa (p05-s5-dew) | 412.6 K | paper 411.1 K (vapour): 1.5 K |
| stream 3 at 363 K (p06, p06b) | bubble pressure between 20 and 30 kPa (the VF flash at 363 K is refused, "K-values did not converge" at 25.5 kPa; T-P flashes work) | 284 kPa is not needed to keep the reactor liquid (stream 4's bubble pressure at 363.3 K: 90 kPa, p06-s4) |
| bubble points of the printed column streams (p07) | 6 at 324 kPa: 443.0 K (paper 444.9); 11 at 142 kPa: **475.9 K (paper 462.6)**; 13 at 142 kPa: 511.9 K (paper 512.2); 10 at 111 kPa: 375.2 K (paper 373.1); 12 at 132 kPa: 407.2 K (paper 393.6, printed as a liquid, so subcooled about 14 K in the paper) | stream 11 is 13 K hotter at its bubble point in CHEPTA: its composition holds the three estimated pairs and the extrapolated bdo; T-102's bottoms will not match within 5 K at the paper's composition |

## Rule E: one method for the whole plant

**NRTL**, ideal-gas vapour with CHEPTA's acetic acid dimerization, for every unit; n-butanol + water from
`fitted-lladosa2008`; all other pairs CHEPTA's defaults; the three missing pairs estimated (Modified UNIFAC 2.0).

Why, for CHEPTA (not because the paper used NRTL):
1. Two liquids are possible (n-butanol + water, ester + water): Wilson is out.
2. NRTL and UNIQUAC have the same coverage in 0.6.4 (the new Seo et al. 2024 water + bdo set exists for both), but
   only NRTL has a n-butanol + water set fitted to the measured two-liquid point and azeotrope (`fitted-lladosa2008`);
   UNIQUAC's is the ChemSep databank set. The water + butanol pair is the azeotrope T-102 must break.
3. The reactor, T-101's overhead, T-102 and the recycle share the same pairs: one method avoids property jumps where
   the sections join (rule E).
4. Step 0 shows no reason for a column-level method: the water + bdo set no longer splits.

UNIQUAC for the whole plant only as a variant.
