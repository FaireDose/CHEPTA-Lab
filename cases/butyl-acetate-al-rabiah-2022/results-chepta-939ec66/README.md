# Butyl acetate on CHEPTA 939ec66: T-101 with the fitted acetic acid + 1-butanol pair (Lab Turn 5)

Run by a CHEPTA-Lab worker session (Claude) on 2026-12-12. **Not reviewed by a person; not yet checked by a separate AI
reviewer.**

- **Engine:** CHEPTA commit `939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0` (CHEPTA Turn 4 close-out, PR #311), built from
  source: `git clone https://github.com/FaireDose/CHEPTA chepta && cd chepta && git checkout 939ec66… && npm ci && npm run build`.
  The library still reports "0.6.4", so the commit is the pin. Every run's `--summary` reports `engine.commit` 939ec66
  and `local_changes: false`. `runs.json` records each run's commit, `local_changes`, `input_hash` and `databank_hash`,
  all read from the result.
- **What changed in the engine:** acetic acid + 1-butanol is now fitted to Grob 2004, as set `fitted-grob2004` (CHEPTA
  BA-CR2, PR #302). It is the default for NRTL, UNIQUAC and Wilson, and every result here lists it in
  `reproduction.parameter_sets`. The fit has a known issue, kept as the default by the maintainer's decision of
  2026-12-11: the excess enthalpy has the wrong sign against Golikova 2023 (`src/data/known-issues.json`; CHEPTA
  decision 2026-12-09-10).
- **Method:** as the case: NRTL, ideal vapour with the acetic acid dimer on (CHEPTA's default), 1-butanol + water
  `fitted-lladosa2008`. The other pairs are CHEPTA's defaults: 7 fitted, 1 databank (ester + water, ChemSep), and
  2 estimated (acid + diol, ester + diol).
- **Runner:** `../run_chepta_939ec66.py` (`chepta request --summary --out`). Steps: `../steps_g_t101_grob.py` (T-101
  alone), `../steps_h2_t102.py` (T-102 alone), `../steps_h_plant_grob.py` (whole plant). Comparison:
  `../compare_939ec66.py`.
- **Files:** for each run, `<id>.request.json`, `<id>.output.json` (the full result), `<id>.summary.json` (CHEPTA's
  summary) and, where there was any, `<id>.stderr.txt`. Failed runs are kept.

## 1. Azeotrope screen (`azeotropes/`)

`node scripts/azeotrope_screen.mjs --components acetic-acid,1-butanol,n-butyl-acetate,water --pressures 101.325,203,304,324,405,506 --models NRTL,MOD-UNIFAC-2 --sets 1-butanol+water=fitted-lladosa2008 --heavy n-butyl-acetate`,
with `CHEPTA_DIR` set to the 939ec66 build. The output is in `azeotropes/screen.md` and `screen.json`. The header
says "chepta 0.6.4" because it prints the library version. The 0.6.4 screen is
`../results-chepta-0.6.4/t101-diagnosis/azeotropes/screen.md`.

| NRTL, acid dimer on | 0.6.4 (pair estimated by Mod. UNIFAC 2.0) | 939ec66 (`fitted-grob2004`) |
|---|---|---|
| acid + butanol max-boiling azeotrope, 101.325 kPa | 126.0 °C, x(acid) 0.518, **above** the ester (125.9 °C) | **122.5 °C**, x 0.487, 3.4 K below the ester |
| ternary acid + butanol + ester azeotropes, 101.325 kPa | two: 124.6 °C and 126.2 °C | **none** |
| closest-to-equal volatility in that triple, 101.325 kPa | 0.4 % | 1.5 % (x 0.46 / 0.34 / 0.20, 122.7 °C), still flagged |
| acid + butanol, 304 kPa | 162.4 °C, x 0.569 | 159.2 °C, x 0.621 (ester 167.3 °C: 8.1 K below) |
| acid + butanol, 324 kPa (T-101's pressure) | not screened | 161.6 °C, x 0.630 (ester 170.0 °C: 8.4 K below) |
| closest-to-equal volatility, 304 kPa | **0.8 %** (pinch flag) | **7.7 %** (no flag) |
| closest-to-equal volatility, 324 / 405 / 506 kPa | — / 2.1 % / 2.8 % | 8.0 % / 8.7 % / 9.4 % |
| flags at the column pressures (203–506 kPa) | pinch at 304 kPa; azeotrope within 5 K of the ester | **none** |

What moved: the acid + butanol azeotrope is 3–4 K cooler and leans further to the acid side. The ternary azeotropes
at 1 atm are gone. At T-101's pressure, the three volatilities are now 8 % apart instead of 0.8 %. The other binary
azeotropes (butanol + ester; butanol + water and ester + water, both heterogeneous) are unchanged, as is Modified
UNIFAC 2.0 for every pair (it does not use the fitted set; it still shows an acid + ester maximum-boiling azeotrope
and a ternary up to 324 kPa). The CHEPTA decision (2026-12-09-10, "check 5") gives the same binary azeotrope
(122.45 °C at 1 atm, 161.59 °C at 324 kPa). It did not screen the ternary; this screen did.

## 2. T-101 alone on the paper's inlet (`g01`–`g07`)

Feed: Table 7 stream 4 (p.14), as in the 0.6.4 runs b02–b07: butanol 43.2, acid 42.8, ester 100.8, water 99.9 kmol/h,
363.0 K, 304 kPa. Column at 324 kPa (the paper's bottom pressure, Table 7 stream 6), partial condenser, dimer on.
The paper's specifications: bottoms ester purity 0.989109 and ester recovery 0.991071 (Table 7 streams 6 and 4).
The paper does not print stages or reflux.

| Run | Column | Result (bottoms: butanol / acid / ester, kmol/h) | Reflux | Reboiler |
|---|---|---|---:|---:|
| g01 N20/fs10, paper's specs | 20 stages, feed 10 (as b02) | **out of time** (600 s); 0.6.4 b02 the same | — | — |
| g01 N40/fs20, paper's specs | 40 / 20 | **out of time** (600 s) | — | — |
| g01 N60/fs30, paper's specs | 60 / 30 | **met**: 0.00 / 1.10 / 99.90 | 31.7 | 60.5 MW |
| g06 N80/fs40, paper's specs | 80 / 40 | **met**: 0.00 / 1.10 / 99.90; top 43.20 / 41.70 / 0.90 / water 99.90; bottoms 443.0 K | 13.78 | 27.9 MW |
| g06 N100/fs50, paper's specs | 100 / 50 | met | 10.55 | 22.1 MW |
| g06 N120/fs60, paper's specs | 120 / 60 | met | 9.19 | 19.6 MW |
| g02 N20–60, R 0.3–6, bottoms 101.0 | scan around the 0.6.4 settings | ester 58.4–87.7 in the bottoms (best N60/fs30/R6: 1.60 / 11.75 / 87.65) | 0.3–6 | 3.5–14.7 MW |
| g03 N80/fs20/R6, bottoms 101.0 | 0.6.4's x00 column | 2.29 / 14.09 / 84.62 (0.6.4 x00: 14.2 / 33.1 / 53.7) | 6 | 14.4 MW |
| g03 N80/fs40, R 6 / 10 | feed in the middle | 1.11 / 9.91 / 89.98 · 0.05 / 2.81 / 98.14 | 6 / 10 | 14.2 / 21.2 MW |
| g06 N80/fs40, R 8 / 12 / 15 | reflux scan | 95.33 · 99.39 · 100.10 ester | 8–15 | 17.7–30.1 MW |
| g03 N120/fs60/R10 | | 0.00 / 0.69 / 100.31 | 10 | 21.0 MW |
| g04 N60/fs30/R6 at 203 / 405 / 506 kPa | pressure | 203 kPa: **refused**, `PHASE_SPLIT` on stage 1 (two liquids in the top); 405: ester 90.31; 506: 92.24 | 6 | 14.1 MW |
| g07 N80/fs40, R 13.78 and boil-up 29.34 | g06's ratios as the specifications | identical to g06 | 13.78 | 27.9 MW |

**Answer: yes, T-101 alone now reaches the paper's split** (stream 6: butanol 0.1, acid 1.0, ester 99.9; stream 5:
43.1 / 41.8 / 0.9 / 99.9, Table 7). It needs a larger column than the 0.6.4 runs tried: at least 60 stages (the paper
prints none). The reflux falls from 31.7 (60 stages) to 13.8 (80) and 9.2 (120). The 0.6.4 pinch is gone. Separation
now improves steadily with stages and reflux (g02, g03, g06), where on 0.6.4 every setting stopped at about 52 of
100.8 kmol/h ester.

**Why it takes so much reflux (the T101_DIAGNOSIS approach; `profile-g06-N80-fs40.txt`).** On stages 5–60 the liquid
holds acid 0.49–0.61 and butanol 0.13–0.36. On an acid + butanol basis that is x(acid) 0.63, the acid + butanol
maximum-boiling azeotrope at 324 kPa (161.6 °C, screen). Through that region, K(acid)/K(ester) is 1.10–1.17 and
K(butanol)/K(ester) 1.15–1.19. The azeotrope still collects in the column's middle and holds acid and butanol there.
It now boils 8.4 K below the ester and is no longer near-tangent, so it can be stripped from the ester, but only
slowly. Below stage 65 the ratios open to 1.3 (acid) and 2.1 (butanol) and the ester purifies. At the top,
K(acid)/K(ester) is 0.66 on stage 1. The water carries ester up, the ester + water heteroazeotrope effect of the 0.6.4
diagnosis, and that sets the 0.9 kmol/h ester overhead.

**Which pair now holds acid and butanol (g05; diagnostic, pairs set ideal through `user_data`, not property claims;
base: 80/20/R6/bottoms 101, g03-N80-fs20).**

| Change | Ester overhead | Acid in bottoms | Butanol in bottoms |
|---|---:|---:|---:|
| CHEPTA 939ec66 as it is (g03-N80-fs20) | 16.18 | 14.09 | 2.29 |
| acid + butanol ideal | 24.99 | 22.83 | 2.36 |
| ester + water ideal | 6.90 | 6.65 | 0.45 |
| acid + ester ideal | 26.90 | 27.10 | 0.00 |
| acid + ester and ester + water ideal | 26.90 | 27.10 | 0.00 |
| (0.6.4 as it was, x00) | 47.12 | 33.1 | 14.2 |

With the fitted pair, acid + butanol is no longer a cause. Making it ideal is now *worse* (16.2 → 25.0): the fitted
set is less non-ideal than the estimate and helps the split. The remaining loss at this short reflux comes from the
ester + water databank pair, which carries ester up with the water (16.2 → 6.9 when ideal). The fitted acid + ester
pair helps (ideal: 26.9). With acid + ester ideal the result is the same to 0.01 kmol/h with or without ester + water,
as on 0.6.4 (runs w1–w3, 26.90). That was not investigated.

## 3. T-102 alone (`k01`–`k03`)

On the paper's stream 5 and solvent (as b20 on 0.6.4), with c03a's settings (40 stages, solvent on 4, feed on 30,
reflux 0.3, VLL, 142 kPa):

| Run | Flow specification | Wastewater 10 (butanol / ester / water) | Water in the bottoms |
|---|---|---|---:|
| k01 | bottoms 524.82 kmol/h (c03a) | 0.995 / 0.898 / 99.286 | **0.614** |
| k02 | water recovery to the distillate 0.999 | 1.063 / 0.899 / 99.800 | 0.100 |
| k03 | water recovery 0.9999 | 1.324 / 0.899 / 99.890 | 0.010 |

k02 and k03 each take about 576 s, against 83 s for k01.

## 4. Whole plant without the stand-in (`h01`–`h03`)

c03a's request (`../results-chepta-0.6.4/c03a-plant-standin-printed-B524.82.request.json`) with the separator
`T101SPLIT` replaced by the rigorous T-101 (80 stages, feed 40, 324 kPa, partial condenser; vapour distillate to
VLV5, bottoms to VLV6). Everything else is c03a's: the reactor imposed (conversion 0.698113), fresh butanol 100.931,
T-103 20/8/R2/bottoms 439.95, make-up 0.07, direct substitution at 1e-5, and the same tear guesses.

| Run | T-101 | T-102 flow specification | Outcome | Time |
|---|---|---|---|---:|
| h01 | paper's purity + recovery | bottoms 524.82 (c03a) | **not converged**: 400 passes. The tears drift by −0.084 kmol/h acid and +0.084 water per pass. T-102's fixed bottoms takes water into the recycle (k01: 0.61 kmol/h), and with the total fixed, the acid is pushed out | 803 s |
| h02 | paper's purity + recovery | water recovery 0.999 | **not converged**: 400 passes, +0.025 kmol/h acid per pass. The imposed purity fixes the product's impurities (about 1.09 kmol/h); the diol make-up takes 0.07 of them, so less acid can leave than the fresh excess brings (COMPARISON.md, section 8) | 1227 s |
| **h03** | **reflux 13.78, boil-up 29.34** (g06's ratios, not paper values) | water recovery 0.999 | **closed**: `outcome: ok`, `status: done`, 40 passes, tears 8.56e-6 ≤ 1e-5, no `BALANCE` warning, every column converged and every specification met, no stand-in | 809 s |

h03 sets T-101 by ratios so that the product's purity and flow are predicted. With the paper's purity as a
specification (h01, h02), the purity is imposed (pass criteria, item 3). The judgement of h03 against the pass
criteria is in `h03-compare.txt` and in COMPARISON.md, section 8.

## 5. The H^E sign issue and T-101's energy balance (`he-check/`)

`he-check/he_check.mjs` computes each liquid's excess enthalpy with CHEPTA's default sets and with the acid + butanol
pair made ideal. The difference is the pair's contribution d. The fitted set gives about −500 J/mol at the binary
maximum where Golikova measured +475 (313.15 K), so the error in d is taken as about −2d. That is an
order-of-magnitude bound, not a fit, and it assumes the 313 K measurement holds at 410–445 K, which nothing measures.

| Where | Pair contribution d | Bound on the energy error |
|---|---:|---:|
| T-101 feed (stream 4, 363 K) | −148 to −155 J/mol | 23–25 kW (net duty 2829–2869 kW: ≤ 0.9 %) |
| T-101 bottoms | about 0 | 0 |
| T-101 reflux (stage 1 liquid) | −187 to −189 J/mol | about 264 kW on the condenser and reboiler (24.9–27.9 MW: about 1 %) |
| V-101 outlet (stream 3, 298 K, close to Golikova's 313 K) | −568 J/mol | **89 kW** (V-101 duty −473 kW: about 19 %; not a compared quantity) |
| recycle 12 (406 K) | −337 J/mol | 15 kW |

T-101's net duty is set by its feed and products, so the issue moves it by under 1 %. The vapour distillate carries
no H^E, and the bottoms is nearly pure ester. The issue matters more where acid and butanol mix cold: V-101 and the
reactor's heat balance.
