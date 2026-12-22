# Ethyl acetate S2: one-pin comparison on chepta 0.6.4 and main 939ec66 (2026-12-12)

Draft, AI session (Sonnet 5.5). No human review is recorded. The case README is not changed (the study record pins its
hash). Comparison script: [../compare_s2_onepin.py](../compare_s2_onepin.py) (no CHEPTA call); full numbers:
`comparison-onepin.json` here.

**One run, one request, two engines.** Request `new-plant-dsinit-dist260`, byte-identical (sha256 50ba3807...ffffe).
- **0.6.4:** the saved run `../results-chepta-0.6.4/new-plant-dsinit-dist260` (npm, 2026-12-04, no rerun).
- **939ec66:** replayed unchanged, nothing tuned, built from source (`npm ci`, `npm run build`):
  `scripts/replay_chepta.py --engine-dir <clone> --engine-commit 939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0`.
  `which.engine.commit` = 939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0, `local_changes` = false, library 0.6.4.
  Wall time 118 s, run run-mxkwbjf3-1.

**Criterion 1 (closed), both pins:** `outcome ok`, `status done`; no BALANCE warning (material 3.6e-5 kmol/h against a
limit of 0.125); one loop, tears S27, S7, S21, S15, S24, 34 iterations, last change 2.48e-6 against tolerance 1e-5
(**loosened from the 1e-8 default**; a documented adjustment of this plant, see the case README); SCDS5, SCDS11, SCDS15
converged and SCDS15's bottoms specification (water 0.9999) met; UNIQUAC, all pairs fitted; 3 range warnings, 6
extrapolations (listed in the run summary and output).

**Result: the two engines agree.** Largest relative difference in any stream component flow 2.4e-7; in any block duty
2.3e-7. Every row below is identical to the digits printed. So the engine change does not move this plant, and the
draft verdict does not depend on the pin.

## Table (CHEPTA minus paper; paper = Piotrowski & Kubica 2021 Table A2, pp.13-14, design S2, and Table 1, p.11)

Mass % uses CHEPTA's component flows and CHEPTA's molar masses (the 0.6.2 `info-*` runs; the same for both engines).

| Item | Paper | 0.6.4 | 939ec66 | Tolerance | Within? |
|---|---:|---:|---:|---|---|
| Product 16 flow, kg/h | 12,434 | 12,485 (+0.41 %) | 12,485 (+0.41 %) | ±2 % | **yes** |
| Product 16 ester, mass % | 99.90 | 99.5607 (−0.34 points) | 99.5607 (−0.34 points) | ±0.10 points | **no** |
| Product 16 water / ethanol / acid, mass % | 0.07 / 0.02 / 0.01 | 0.3992 / 0.0401 / 0.000008 | same | not separately toleranced | listed |
| Plant streams, 28 in all | Table A2 | 22 within; S12, S13 +6.83 %; S21 +5.06 %; S14, S15 +12.20 % | same | ±5 % | S12, S13, S21 **no**; S14, S15 imposed (see 4) |
| Reactor KREA 4, kW | 13,586.2 | 15,251.9 (+12.3 %) | same | ±10 % | **no** |
| Column 11 condenser, kW | −9,180.3 | −10,302.9 (+12.2 %) | same | ±10 % | **no** |
| Column 11 reboiler, kW | 9,219.2 | 7,976.6 (−13.5 %) | same | ±10 % | **no** |
| Column 15 condenser, kW | −12,127.2 | −13,876.2 (+14.4 %) | same | ±10 % | **no** |
| Column 15 reboiler, kW | 16,136.6 | 17,056.2 (+5.7 %) | same | ±10 % | yes |

Streams within ±5 % (all others): S1 −0.07, S2 0.00, S3 and S4 −0.03, S5 and S6 +1.83, S7 −1.42, S8 and S9 +1.21,
S10 +2.65, S11 +2.14, S16 +0.41, S17 0.00, S18 and S19 0.00, S20 and S28 +0.83, S22 −0.02, S23 and S24 0.00, S25
−0.14, S26 and S27 0.00 %. The table of every stream with its mass fractions is in `comparison-onepin.json`.

Heaters and coolers (not in the row's tolerance set, listed): HTXR 2 +8.5 %, HTXR 6 +4.1 %, HTXR 17 0.0 %; HTXR 10
+333 %, HTXR 19 +386 %, HTXR 18 −65 %. These three are explained in the case README (HTXR 10: CHEPTA's mixture boils
below 71 C, 59 % vapour at the outlet; HTXR 18 and 19: the paper's two printed duties are exchanged, confirmed by the
maintainer's spot check of 2026-11-12). They are not counted.

## Does the draft verdict "partial" hold?

**Yes, on the saved result of both pins.** Criterion 2 fails: the product purity (−0.34 points), three streams (S12, S13,
S21) and four of five column and reactor duties are outside their tolerances. Criterion 1 holds (above); criterion 3
holds (the imposed items are listed in PASS_CRITERIA and none is compared except as noted in 4 and 5); criterion 4
depends on the adjustment table in the case README, not checked here. The "to do before approval" item of the row is
done by this page.

## Explanations of the misses (process logic)

All trace to one thing, located upstream of column 11 and already recorded in the plant brief: **more ethanol circulates
in CHEPTA's plant than in the paper's, with fresh ethanol the same.**

| Stream | Ethanol, kg/h: CHEPTA vs paper | Water | Ester |
|---|---|---|---|
| S1 fresh ethanol | 6,506 vs 6,511 | | |
| S8 azeotrope column distillate | 11,305 vs 8,392 (+35 %) | 7,010 vs 6,572 | 81,252 vs 83,407 |
| S20 extract (to column 15) | 9,760 vs 7,294 (+34 %) | 117,201 vs 116,986 | 13,397 vs 14,923 |
| S21 column 15 distillate, recycled | 9,748 vs 7,270 (+34 %) | 1,444 vs 1,215 | 13,397 vs 14,921 |
| S12 raffinate to column 11 | 754 vs 508 (+48 %) | 1,471 vs 1,284 (+15 %) | 26,955 vs 25,519 (+5.6 %) |
| S14 column 11 distillate | 749 vs 506 | 1,421 vs 1,275 | 14,526 vs 13,099 |
| S16 product | 5 vs 2 | 50 vs 9 | 12,430 vs 12,422 |

1. **Purity −0.34 points.** The feed to column 11 is wetter (water 5.04 against 4.70 mass %) and holds more ethanol
   (2.58 against 1.86 %). Column 11's distillate carries the water as the ester-water azeotrope, and its flow is imposed,
   so the extra water that the distillate cannot remove leaves in the product: product water 50 against 9 kg/h. The
   existing brief shows column 11 alone, on the paper's own stream 13, gives 99.897 % (recorded earlier, on 0.6.2-era
   runs; **not rerun here**), so the gap is not column 11 itself. **Why the loop holds more ethanol is not isolated:**
   fresh ethanol and the imposed splits match, so the extra is recycled through EXTR8 and SCDS15; the earlier scans
   (extractor temperature, water-to-feed ratio, stages, column 11 reflux and distillate) did not remove it. The
   unchecked candidate is the extraction (liquid-liquid) distribution in CHEPTA's UNIQUAC set against the paper's
   model; Lab does not remeasure phase equilibrium (AGENTS.md), and measured tie-line data would decide it. Stays
   unexplained at the cause level.
2. **S12, S13 +6.83 %.** Same cause: the stream is the raffinate. Component flows: ester +5.6 %, water +15 %, ethanol
   +48 %. S13 is S12 after HTXR 10 (same flow).
3. **S21 +5.06 %** (0.06 points over). Column 15's distillate is the ethanol recycle: ethanol 39.6 against 31.1 mass %,
   +34 % in kg/h, ester −10 %. Same cause. It is a hair over the tolerance; no tolerance is loosened.
4. **S14, S15 +12.20 %: imposed, not counted.** Column 11's distillate is set to 260 kmol/h on purpose (row: imposed);
   the paper's S14 is 230.4 kmol/h, +12.8 % molar. The result follows the setting.
5. **Column 11 condenser +12.2 %.** It follows the imposed distillate (same +12.2 %, at the imposed reflux ratio 3 on
   distillate). Consistent with 4; it is the same imposed quantity seen as a duty.
   **Column 11 reboiler −13.5 %.** Consistent with, not proven by: CHEPTA's feed at 71 C is 59 % vapour (vapour
   fraction 0.595 at S13), so the reboiler has less to do; the paper's feed state is not printed.
6. **Column 15 condenser +14.4 %.** Consistent with the +5 % heavier and much more ethanol-rich distillate (ethanol
   has a larger heat of vaporisation per kg than the ester); column 15's reboiler (+5.7 %) is within tolerance.
7. **Reactor KREA 4 +12.3 %.** Conversion is imposed, and the inlet is only +1.83 % (S5). **Stays unexplained**: ruled
   out are the conversion and the feed rate; not tested here are the reaction enthalpy and the heat-capacity basis of
   CHEPTA's reactor-evaporator against the paper's. The case README's earlier plant showed +12.9 % on 0.6.2.

## Decision 4 (a purer product counts only if its flow is within tolerance; a much smaller flow means product lost)

Purity differs (−0.34 points) and the flow is within tolerance (+0.41 %). The product is **not** smaller than the
paper's, so no product is lost. The ester in the product is 12,430 against 12,422 kg/h (+0.06 %); the whole excess
mass is water (+41 kg/h) and ethanol (+3 kg/h). The wastewater S25 holds 0.01 mass % organics (ethanol 2 kg/h, no
ester), and the plant balance closes, so the ester that does not appear in the product is also not lost
elsewhere. The extra ester circulates, with the extra ethanol and water, in the raffinate and column 11's distillate (S12 and S14
+1,400 kg/h each). The product is **impure, not short**.

## What this does not establish

Convergence and balance closure do not establish physical accuracy; the paper's values are a published Chemcad
simulation, not measurements. The 0.6.2 explanation of the heater duties, the 99.897 % column-11-alone figure and the
adjustment table were not rechecked here. No human review is recorded for this page.
