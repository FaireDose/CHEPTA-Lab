# Rule A on chepta 0.6.4: components, properties and pairs against the plant's conditions

Written 2026-12-08 by an AI worker session (Claude Opus 5.5). Engine: **chepta 0.6.4, branch-pinned (stacked on PR
#43)**, npm package `chepta@0.6.4` (tag v0.6.4, commit 53769a5). Draft; no person has checked it.

Sources read: the pinned package's `src/data/components.json` and `src/data/binaries.json`, and what CHEPTA itself
reports in each run (`qualifications.pairs`, `qualifications.estimated_pairs`, `value.extrapolations`; first in
run a02, chepta-0.6.4/results/). Lab reuses CHEPTA's records and their provenance; it does
not refit or revalidate them (AGENTS.md). Method: **Wilson for the whole plant** (the maintainer, 2026-12-01).

## Verdict

**Rule A is met: triethylene glycol is a released component of chepta 0.6.4** (`triethylene-glycol`, CAS 112-27-6,
C6H14O4, 150.173 g/mol), with every property record the plant needs and ranges that cover every unit's conditions.
Every pair the plant needs has Wilson parameters: four fitted or databank sets, the rest estimated by CHEPTA's
predictive method (Modified UNIFAC 2.0), which rule A allows ("pairs may be estimated by a CHEPTA predictive
method; a missing component may not"). No unit is stopped by TEG's data.

What does limit the plant is not TEG's data but two older items, both recorded below and in
[CHEPTA_REQUESTS_0.6.4.md](CHEPTA_REQUESTS_0.6.4.md):

1. **Ethylene oxide above its critical temperature** (468.92 K = 195.77 C): CHEPTA refuses a liquid with EO there
   (runs a03, a05). The maintainer's cap (2026-12-01) runs E-100's outlet, the reactor and EVA_1 at 195 C. Between
   416.98 and 468.92 K CHEPTA extrapolates EO's liquid heat capacity (to 51 K above its record at 195 C) and its heat
   of vaporization (to 23 K above), and reports it on every run.
2. **A bubble-point feed or a P + VF flash at high pressure** is refused when a heavy component is in the component
   list: the temperature bracket reaches 775 K (850 K for DEG), above TEG's (DEG's) critical temperature, where the
   vapour-pressure equation has no value (runs a01, b02, b04, c01, c02). Not specific to TEG: it reproduces with DEG.
   Worked around with T-specified units.

## Components (chepta 0.6.4, `components.json`)

Plant conditions (Fig. 5, Table 3): 0.77 C (stream 12) to 202.8 C (EVA_1), 10 to 3534 kPa. Units at the cap: 195 C.

| Component | Constants (source) | Vapour pressure range, K (source) | Liquid Cp, K | Heat of vaporization, K | Liquid density, K | Formation enthalpy (ideal gas, 298.15 K) |
|---|---|---|---|---|---|---|
| water | Tc 647.10 K, Pc 22.06 MPa (thermo library / IAPWS-95) | 273.16-523.15 (fitted, thermo library) | 273.17-580.58 | 273.17-614.74 | 273.17-614.74 | -241.814 kJ/mol (ChemSep v8.3) |
| ethylene oxide | Tc 468.92 K, Pc 7.305 MPa (CoolProp 8.0.0, Thol et al. 2015) | 160.65-468.92 (fitted to CoolProp) | **160.65-416.98** | **160.65-445.47** | 160.65-445.47 | -52.63 kJ/mol |
| ethylene glycol | Tc 719.0 K, Pc 10.51 MPa | 290-560 (fitted, thermo library) | 260.15-493.15 | 260.15-695.8 | 260.15-695.8 | -392.2 kJ/mol |
| diethylene glycol | Tc 744.6 K, Pc 4.60 MPa (ChemSep v8.3) | 262.7-707.37 (ChemSep v8.3) | 262.7-513.15 | 262.7-743.85 | 262.7-719.24 | -546.4 kJ/mol |
| **triethylene glycol** | Tc 769.5 K, Pc 3.32 MPa, omega 0.756 (ChemSep v8.3) | **265.95-731.02** (ChemSep v8.3 eq. 101, databank) | 265.95-666.48 (refit of ChemSep eq. 16) | 265.95-768.73 | 265.95-769.5 | -725.1 kJ/mol (ChemSep v8.3) |

Every unit lies inside every record above (273.9 to 468.15 K) **except ethylene oxide's liquid heat capacity above
416.98 K (143.8 C) and heat of vaporization above 445.47 K (172.3 C)**: E-100's outlet, the reactor, EVA_1, EVA_2,
streams 5 and 6 (CHEPTA extrapolates and reports it; the size is in each run's `extrapolations`). EO is 10.9 mol %
of the reactor feed and 1.5 mol % or less after it.

TEG's records cover the units where it matters: the dehydration tower (about 50-150 C), the MEG column (136.7-190 C
on Fig. 5) and every effect.

## Pairs (Wilson), with the range of their data against the units that use them

Data ranges are those CHEPTA's records state; temperatures of the data are Lab's reading (derived from the pure
components' boiling points at the data pressure with CHEPTA's records), marked "derived".

| Pair | chepta 0.6.4 set (tier) | Data or estimate range | Where the plant uses it | Covered? |
|---|---|---|---|---|
| water + MEG | fitted-kamihama2012 (fitted) | 19 T-x-y points at 101.3 kPa; 373-470 K (derived) | every unit, 51-195 C, 10-3480 kPa | in T from 100 C up; below (dehydration top, about 51 C) extrapolated in T (temperature-dependent Wilson) |
| water + DEG | chemsep (databank) | ChemSep databank, range not stated | every unit; DEG under 0.2 mol % before the MEG column | databank, no range: used as is |
| water + TEG | fitted-mostafazadeh2009-etal (fitted, **quality warning**: AAD 1.47 K, 0.0080 in y, outside the main limits) | bubble temperatures at 50-100 kPa (Aniya 2015, Chouireb 2018) | every unit; TEG under 0.11 mol % before the MEG column | yes in composition; dehydration tower at 15-20 kPa is below the data's pressure (T extrapolation) |
| EO + water | chemsep (databank) | ChemSep databank, range not stated; CHEPTA asks for open data (`data_wanted`) | reactor, effects, recycle | databank, no range |
| MEG + DEG | fitted-yang2014 (fitted) | 11 bubble temperatures at 40.0 kPa; about 430-480 K (derived) | MEG column, 136.7-190 C at 12.5-13 kPa | near the data; the top (136.7 C) about 20 K below (extrapolated in T) |
| EO + MEG | estimated, Modified UNIFAC 2.0 (predicted) | fitted by CHEPTA at 283.66, 376.99, 470.31 K; rms 0.062 in ln gamma | reactor, effects | yes (283-470 K) |
| EO + DEG | estimated, Modified UNIFAC 2.0 (predicted) | 283.66-517.67 K; rms 0.285 in ln gamma (max 1.17) | reactor, effects | yes |
| EO + TEG | estimated, Modified UNIFAC 2.0 (predicted) | 283.66-550 K; rms 0.339 in ln gamma (max 1.56) | reactor, effects (TEG < 0.1 %) | yes |
| MEG + TEG | estimated, Modified UNIFAC 2.0 (predicted) | 470.31-550 K; rms 0.0091 | MEG column 410-463 K | **below the estimate's points by up to 60 K** (a Wilson b/T term; Modified UNIFAC itself is valid there) |
| DEG + TEG | estimated, Modified UNIFAC 2.0 (predicted) | 517.67-550 K; rms 0.0012 | MEG column bottoms (190 C = 463 K) | below the points by about 55 K, same remark |

Reading (Lab's judgement, not a measurement):
- No pair is missing (`missing_pairs: []` in every run). Rule A asks for the pairs to exist, measured or estimated by
  CHEPTA; it does not ask Lab to revalidate them (AGENTS.md).
- The MEG + TEG and DEG + TEG estimates matter only in the MEG column, where they set how much TEG and DEG leave with
  MEG. Their fit points lie above the column's temperatures; the extrapolation is in a b/T term of a nearly ideal
  pair (rms 0.009 and 0.001 in ln gamma), so the effect is expected small. This is noted, not a stop.
- **The EO pairs matter most** for the effects: the limiting case (runs c02, c04) shows the effects' vapour is set by
  EO (stream 6 without its 0.3 % EO is all liquid at 175 C, 804.5 kPa; with it, 568 kmol/h of vapour). EO + water is
  a databank set with no stated range, EO + glycols are estimates, and EO's liquid records are extrapolated above
  172 C. The effects' temperatures and duties are therefore the least certain property-driven numbers of the plant.

## What remains usable, per unit

| Unit | Conditions (paper) | Rule A | Note |
|---|---|---|---|
| fresh EO, feed train | 149.6 C, 3534 kPa | yes | the bubble-point feed is refused (item 2); given at 149.5 C, 3534 kPa (CHEPTA gives 422.69 K = 149.54 C with EO alone listed, chepta-0.6.4/reduced/r1-control-eo-only) |
| E-100, reactor | 200 / 199 C, 3480 kPa | yes at 195 C | 200 / 199 C refused (item 1, runs a03, a05) |
| EVA_1 | 202.8 C, 1600 kPa | yes at 195 C | P matched to the paper's vapour instead |
| EVA_2, EVA_3 | 175 C, 804.5 kPa; 150 C, 400 kPa | yes | EO records extrapolated in EVA_2 |
| dehydration tower | 15/20 kPa, about 51-149 C | yes | water + MEG extrapolated in T at the top |
| MEG column | 12.5/13 kPa, 136.7-190 C | yes | MEG/DEG + TEG estimates below their points |
| water loop, chiller | 0.77-50 C, 10-3500 kPa | yes | |
