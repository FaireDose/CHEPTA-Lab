# Run log: ethylene-glycol-shehata-2024 (generated; do not edit)

Run log of the plant, not yet written as lessons. One line per decision or CHEPTA run, grouped by unit, best-supported first; the row id is in an HTML comment for `kb.py show`. A struck-through line was corrected by a later row and no longer counts; the correcting row gives its reason. [All topics](../rules-readable.md)

Engine names: a number such as 0.6.2 is a CHEPTA release; abe544f is an unreleased development version of CHEPTA (a commit), later than release 0.6.2 and not yet released. Results on it are labelled separately from the release's.

## distillation (9)

- **Vacuum dehydration of the glycol: compare duties at Shehata et al. 2024's condenser duty and a saturated feed**
  - When: A vacuum column strips water from a glycol stream and its duties are compared with a published simulation.
  - Do: Specify the separation (bottoms 1133 kmol/h, water 0.0023 mol); feed [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s inlet as a saturated liquid; then repeat with [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s condenser duty in place of the purity.
  - Why: At its printed 150 C and 400 kPa the inlet is already 16 % vapour in CHEPTA (about 14 MW more feed enthalpy), and the purity is met at a reflux ratio of only 0.017-0.03, so neither duty is set by the separation.
  - Check: With [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s condenser duty (107,393 kW) the reboiler is 94,772 kW against Table 8's 94,108 kW (+0.7 %), reflux 0.330, water in bottoms 0.0020.
  - Result: Streams reproduced (distillate 6801 vs 6802 kmol/h; bottoms 149.4 C vs 149 C at 20 kPa; top 50.9 C vs 50.74 C at 15 kPa). [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s column runs at about 13 times the reflux its bottoms purity needs (Lab's derivation).
  - Status: worked — Lab ran it in CHEPTA (chepta@0.6.4) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Runs f01, f02, g01, g02; Table 8 DEH CON Q and DEH REQ Q (p.14); Fig. 5 temperatures. <!-- ethylene-glycol-shehata-2024.dehydration-duty-feed-state -->
- **Vacuum MEG column: a side draw with a small top stream meets the polyester-grade water limit**
  - When: MEG is separated from DEG and TEG under vacuum and a trace of water reaches the column.
  - Do: Draw MEG as a liquid side stream a few stages below the condenser with a small distillate (5 kmol/h here); before specifying the heavy product's rate and MEG content together, check them against the DEG + TEG fed.
  - Why: The water leaves overhead instead of in the product; and Table 3's heavy product (20.43 kmol/h with 0.472 kmol/h MEG) cannot hold the 19.94 kmol/h of DEG + TEG fed plus the MEG and water (its fractions sum to 1.0023).
  - Check: Side draw: 1107.99 kmol/h, 99.951 wt % MEG, 0.004 wt % water, 0.045 wt % DEG; reboiler 21,017 kW vs 20,870 kW (Table 8) at [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s condenser duty.
  - Result: Meets polyester grade (at least 99.9 wt % MEG, at most 0.05 wt % water and DEG; MEGlobal 2024); MEG as distillate gives 0.068 wt % water, as [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s product (0.067). The infeasible target ran out of time (h04, 600 s; best 0.489 kmol/h MEG at reflux 176).
  - Status: worked — Lab ran it in CHEPTA (chepta@0.6.4) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Runs h01-h07; Table 3 (p.10) MEG Column FEED, MEG, DEG+TEG; Table 8 MEG CON Q, MEG Q; README rule D. <!-- ethylene-glycol-shehata-2024.meg-column-side-draw-grade -->
- **MEG side draw with a top stream exceeds Shehata et al. 2024's purity; MEG at the top matches it once the make-up start follows the water**
  - When: The MEG column's layout is changed inside a closed water loop whose make-up is found by a design spec on a small purge.
  - Do: When a change moves a component's exit (here water from the column top, which returns to the loop, to the MEG product, which leaves), move the make-up's start value by the same amount from the water balance.
  - Why: At the old start value the purge had no room, the loop drained 1.17 kmol/h water per pass and the design specs could not start.
  - Check: w01 (side draw + 5 kmol/h top): 0.99961 mol MEG, +0.19 points against 0.9977. w02 (MEG at the top, make-up start 1132.5): exit 5. w03 (start 1134.6): ok, MEG 1,113.63 kmol/h, 0.9977 (+0.003 points).
  - Result: Both layouts close; the purity criterion depends on the layout the maintainer compares.
  - Status: worked — Lab ran it in CHEPTA (chepta@abe544f) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Runs w01-w03; Table 3 MEG (p.10); Fig. 5 (MEG at the condenser) and p.8 (side stream). <!-- ethylene-glycol-shehata-2024.meg-layout-purity-and-makeup-start -->
- **Water from a dilute glycol solution: three evaporators at falling pressure, then a vacuum column**
  - When: The reactor effluent holds 88.03 mol % water and 10.24 mol % MEG.
  - Do: Flash it in three evaporators at 1600, 804.5 and 400 kPa, then finish in a 15-tray column at 15/20 kPa ([Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, Table 1).
  - Why: The evaporators take part of the water at higher pressure; the column under vacuum keeps the glycol bottoms cool.
  - Check: MEG column feed carries no water in Table 3; the column duties are 107.4 / 94.1 MW (Table 8).
  - Status: worked — shown by the paper's own simulation; Lab's runs of it are in the run log of this plant.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: Fig. 5 (1600, 804.5, 400 kPa; stream 5 is the first evaporator's liquid), Table 1 (15 trays, 15/20 kPa), Table 3 (stream 4: 88.03 % water, 10.24 % MEG), Table 8 (DEH CON Q 107392.75 kW, DEH REQ Q 94108.24 kW, i.e. 107.4 / 94.1 MW). <!-- ethylene-glycol-shehata-2024.paper-evaporators-and-vacuum-dehydration -->
- **MEG from DEG and TEG: a 26-tray column at 12.5-13 kPa**
  - When: MEG must be parted from the heavier glycols; [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y) want the column below 170 C, yet their own bottoms leave at 190 C.
  - Do: Distil at 12.5/13 kPa in 26 sieve trays ([Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y), Table 1).
  - Why: Vacuum lowers the boiling temperatures, here to 190 C at the bottom.
  - Check: MEG 0.9977 mol fraction (Table 3); DEG+TEG bottoms at 190 C in Fig. 5, above the 170 C of p. 8.
  - Status: worked — shown by the paper's own simulation; Lab's runs of it are in the run log of this plant.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: Table 1 (26 sieve trays, condenser 12.5 kPa, reboiler 13 kPa), Table 3 (MEG 0.9977), Fig. 5 (DEG+TEG 190 C). <!-- ethylene-glycol-shehata-2024.paper-vacuum-glycol-column -->
- **Plan: specify the vacuum dehydration column by its outlets, not by settings Shehata et al. 2024 does not print**
  - When: 15 trays at 15/20 kPa; feed tray, reflux and distillate not printed.
  - Do: Specify by bottoms water (the published 0 mol fraction cannot be met exactly; scan a small limit) and by distillate flow near 6802 kmol/h (derived); scan feed tray and reflux.
  - Why: The published purities and flows are what CHEPTA should match; its column settings are not given.
  - Check: Bottoms temperature against the published 149 C and the 170 C limit; duties against Table 8 (107.4 / 94.1 MW).
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: bottoms water 0 (Table 3, MEG Column FEED); distillate 6802 kmol/h derived (STREAM_AUDIT.md); 149 C (Fig. 5); 170 C (p. 8); 107.4 / 94.1 MW (Table 8). <!-- ethylene-glycol-shehata-2024.plan-dehydration-column-specs -->
- **Plan: MEG column with MEG as the distillate as drawn; a side-draw variant only if the maintainer chooses it**
  - When: Text says side stream, Fig. 5 shows MEG at the condenser pressure and no other top product.
  - Do: Run 26 stages at 12.5/13 kPa with MEG as distillate specified by purity 0.9977 or flow 1113 kmol/h; compare the bottoms temperature with 190 C and with the 170 C limit.
  - Why: Fig. 5 and the printed pressures agree with a distillate; a side draw would need a top product [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y) does not print.
  - Check: MEG purity and flow; DEG+TEG composition; reboiler and condenser 20.87 / 21.51 MW.
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: 20.87 / 21.51 MW reboiler / condenser (p. 14); 0.9977, 1113 kmol/h (Table 3); 190 C (Fig. 5); 12.5/13 kPa (Table 1). <!-- ethylene-glycol-shehata-2024.plan-meg-column-distillate-first -->
- **Plan: NRTL for water, ethylene oxide and the glycols, knowing that every oxide pair will be estimated**
  - When: Polar, associating liquids from 10 to 3534 kPa; the first evaporator makes vapour at 1600 kPa and 202.8 C, above the oxide's critical temperature (195.77 C in chepta 0.6.2).
  - Do: Use NRTL with an ideal-gas vapour; first see what chepta 0.6.2 does with the oxide above its critical temperature in the reactor and the first evaporator; run Wilson as a variant.
  - Why: An activity model fits polar liquids; chepta 0.6.2 has fitted NRTL pairs for water + MEG and MEG + DEG, a databank pair for DEG + water, only a Wilson pair for the oxide + water and none for the oxide + glycols.
  - Check: Every result names each pair's source; the oxide pairs are flagged as estimated before any comparison.
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: Fig. 5 (1600 kPa and 202.8 C at the first evaporator; 10-3534 kPa over the plant); 195.77 C is 468.92 K in chepta 0.6.2 components.json; UNIFAC 2.0 from CHEPTA's method guide. <!-- ethylene-glycol-shehata-2024.plan-property-method-nrtl -->
- **Plan: triethylene glycol is not a CHEPTA component; supply it as user data or declare a lumping**
  - When: [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y) carries triethylene glycol (0.08 mol % of the reactor outlet, 44 mol % of the heavy-glycol product), but CHEPTA has no such component.
  - Do: Give CHEPTA triethylene glycol as a user component from an open source with its pure-component constants, vapour pressure, heat capacity and pairs; if none is usable, lump it into DEG and say so in every comparison.
  - Why: Without it, the heavy product and the purification column cannot be compared.
  - Check: The DEG+TEG stream composition and the bottoms temperature.
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: Table 3 (TEG 0.0008 in stream 4, i.e. 0.08 mol %; 0.4396 in DEG+TEG, i.e. 44 mol %). <!-- ethylene-glycol-shehata-2024.plan-teg-user-component -->

## flash (2)

- **A bubble-point feed or P + VF flash above about 800 kPa is refused when a glycol is listed; give T instead**
  - When: A feed or flash is specified by pressure and vapour fraction at high pressure, with DEG or TEG in the component list (even at zero flow), under an activity model.
  - Do: Give the temperature: the fresh EO at 149.5 C (bubble temperature 149.54 C at 3534 kPa); each effect by T or P with a design specification on its vapour flow.
  - Why: The temperature search reaches 775 K (TEG) or 850 K (DEG), where the heavy component's vapour-pressure equation has no value.
  - Check: Exit 2, OUT_OF_RANGE, 'its vapour-pressure curve, extrapolated to 775.00 K (critical temperature 769.5 K), has no finite value'. The same request with only EO listed gives 422.69 K.
  - Result: Worked around; at 400 kPa the P + VF flash works (run b06).
  - Status: failed — Lab's CHEPTA run (chepta@0.6.4) did not converge or missed its target.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Reduced input chepta-0.6.4/reduced/r1-eo-teg-bubble.request.json and its control r1-control-eo-only; request R1 in CHEPTA_REQUESTS_0.6.4.md. <!-- ethylene-glycol-shehata-2024.bubble-feed-bracket-heavy-listed -->
- **Plan: each evaporator as a valve and a heated flash at the published pressure, its vapour cooled**
  - When: Three evaporators with valves, heat inputs Q1-Q3 and a condenser on each vapour.
  - Do: Run VLV + flash at 1600, 804.5 and 400 kPa with the printed duty (8880, 3839, 5038 kW), and scan the duty to match the liquid flows of streams 5, 6 and 1; cool each vapour to the printed outlet temperature.
  - Why: Matching the liquid flows (the water removed) matters more than the duty, which belongs to HYSYS's property model.
  - Check: Liquid flows 10190, 8987 and 7935 kmol/h; vapours by difference 810, 1203 and 1052 kmol/h (derived).
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: duties Q1 8879.99, Q2 3839.25, Q3 5037.75 kW, rounded 8880, 3839, 5038 (Table 8); liquids 10190, 8987, 7935 kmol/h (Table 3, streams 5, 6, 1); vapours 810, 1203, 1052 kmol/h derived by difference (STREAM_AUDIT.md). <!-- ethylene-glycol-shehata-2024.plan-evaporators-as-flashes -->

## heat exchange (3)

- **Feed heater and reactor duties: compare their sum when the model puts part of the reactor feed in the vapour**
  - When: A heater brings a water-rich feed with a dissolved light reactant (here 11 % EO) to reaction temperature and the next unit is a liquid-phase reactor whose duty is compared with a paper.
  - Do: Report the feed's vapour fraction and the heat in that vapour (vapour flow x (h_V - h_L)); compare the heater and the reactor separately and as a sum.
  - Why: The vapour's heat is paid in the heater and returned in the reactor when it dissolves and reacts, so the split differs between models while the sum does not.
  - Check: E-100 to 200 C: 55,561 kW against 44,462.57 (Table 8, +25 %); reactor -42,947 against -32,917.29 kW (+30.5 %); sum 12,614 against 11,545 kW (+9.3 %). Stream 3 is 12.4 % vapour in CHEPTA (856 kmol/h EO), about 15.7 MW (Lab's estimate).
  - Result: Mechanism located; the separate duties stay outside ±10 % and need a ruling on comparing them as a pair.
  - Status: worked — Lab ran it in CHEPTA (chepta@abe544f) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10. Runs a02, a03, u01, u06 (190, 195, 200 C: VF 0.077, 0.100, 0.124); Table 8 Feed Heater Duty and Q-100 (p.14). <!-- ethylene-glycol-shehata-2024.heater-reactor-duty-split-feed-vapour -->
- **Plan: E-105 specified by the product's outlet temperature (34.65 C)**
  - When: E-105 cools the MEG product (137.1 to 34.65 C) against the cold reactor feed (19.65 to 41.12 C); no duty printed.
  - Do: Specify the hot outlet at 34.65 C and compare the cold outlet with 41.12 C; scan the outlet if the approach is too close.
  - Why: Both sides are liquid without phase change, so an outlet temperature is a safe specification.
  - Check: Cold outlet temperature against 41.12 C.
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: Fig. 5 (21 at 137.1 C, MEG To Storage 34.65 C, 2 at 19.65 C, 22 at 41.12 C). <!-- ethylene-glycol-shehata-2024.plan-e105-by-hot-outlet -->
- **Plan: run the feed heater on its printed inlet and outlet to see whether it supports 44.46 MW (Table 8) or 4.446 MW (text)**
  - When: [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y) prints the feed heater duty as 4.446 MW (p. 8) and 44462.57 kW (Table 8).
  - Do: Heat the reactor feed from 41.12 C to 200 C at the published pressures (its composition from MIX-100, derived) and read the duty; then give each duty and read the outlet temperature.
  - Why: A unit run on the printed states tells which printed duty is consistent.
  - Check: CHEPTA duty against both values.
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10. Numbers: 4.446 MW (p. 8); 44462.57 kW, i.e. 44.46 MW (Table 8); 41.12 C (stream 22) and 200 C (stream 3), Fig. 5. <!-- ethylene-glycol-shehata-2024.plan-feed-heater-duty-check -->

## pfr (4)

- **EO above its critical temperature in a Wilson liquid: run Shehata et al. 2024's 199-203 C under proposal 0033, within its 0.05 bound**
  - When: A heater, reactor or flash holds a liquid with dissolved ethylene oxide above 468.92 K under an activity model, on an engine with proposal 0033.
  - Do: Run at [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s temperature; list the 0033 warning per stream; check the liquid's EO mole fraction against the 0.05 bound before changing pressure or composition.
  - Why: 0033 treats a dilute supercritical component as a hypothetical liquid (vapour pressure continued, heat of vaporization 0 above Tc), up to 1.2 Tc and 0.05 summed mole fraction.
  - Check: R2 reduced request ok: VF 0.104, liquid x_EO 0.0452; E-100 to 200 C ok, x_EO 0.0446; reactor at 199 C ok, x_EO 0.0155. A liquid stream 3 at 200 C and 8000 kPa (x_EO 0.109) is refused by the bound.
  - Result: The 195 C cap is no longer needed; stream 3 sits at x_EO 0.0454, close to the bound.
  - Status: worked — Lab ran it in CHEPTA (chepta@abe544f) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10. Runs q03, a03, a05, u01, u05; COMPARISON.md abe544f section; proposal 0033 accepted 2026-12-09 (relayed by the coordinator). <!-- ethylene-glycol-shehata-2024.eo-supercritical-0033-paper-temperatures -->
- **Ethylene oxide hydration: liquid reactor at 199 C and 3480 kPa with about 10 mol water per mol oxide**
  - When: Ethylene oxide reacts with water to MEG, and with MEG and DEG to the heavier glycols.
  - Do: Run the reactor in the liquid at 199 C and 3480 kPa with about 10 mol of water per mol oxide ([Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y), p. 8).
  - Why: The water excess makes the oxide meet water rather than glycol.
  - Check: Outlet 88.03 / 1.55 / 10.24 / 0.10 / 0.08 mol % water / EO / MEG / DEG / TEG (Table 3, stream 4).
  - Status: worked — shown by the paper's own simulation; Lab's runs of it are in the run log of this plant.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10. Numbers: Shehata et al. 2024, p. 8 (199 C, 3480 kPa, water to EO 10:1) and Table 3, stream 4 (p. 10). <!-- ethylene-glycol-shehata-2024.paper-reactor-water-excess -->
- **A liquid with ethylene oxide above 195.77 C is refused: run the reactor and first effect at 195 C**
  - When: A unit holds a liquid with dissolved ethylene oxide above its critical temperature (468.92 K) under an activity model.
  - Do: Run it at 195 C (the maintainer's cap, 2026-12-01) and keep the separation by moving another setting (EVA_1's pressure from 1600 to 1453 kPa).
  - Why: CHEPTA needs EO's heat of vaporization for the liquid enthalpy and has none at or above its critical temperature.
  - Check: Exit 2, OUT_OF_RANGE, 'no heat of vaporization at 473.15 K, at or above its critical temperature (468.92 K)'.
  - Result: Reactor at 195 C reproduces stream 4 (imposed conversions); the effects are matched by their vapour flows.
  - Status: failed — Lab's CHEPTA run (chepta@0.6.4) did not converge or missed its target.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10. Runs a03, a05; reduced input chepta-0.6.4/reduced/r2-eo-water-200C.request.json (request R2 in CHEPTA_REQUESTS_0.6.4.md). <!-- ethylene-glycol-shehata-2024.eo-above-critical-cap-195c -->
- **Plan: no rate law, so impose the reactor's extents from the published streams**
  - When: [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y) gives no kinetics: HYSYS used a conversion reactor and Table 3 gives the outlet.
  - Do: Model the reactor as a conversion reactor with the three reactions and the extents fitted from Table 3 (1131.4, 19.8 and 8.8 kmol/h for Eqs. 5, 6, 7; derived), at 199 C and 3480 kPa, liquid outlet.
  - Why: Imposing what the published streams show is the only reactor [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y) support; the reactor is then not an independent test.
  - Check: The outlet equals stream 4 by construction; the reactor duty (Q-100 -32.9 MW) is the comparison.
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10. Numbers: extents 1131.4, 19.8 and 8.8 kmol/h for Eqs. 5, 6 and 7 derived from Table 3 (cases/ethylene-glycol-shehata-2024/STREAM_AUDIT.md); Q-100 -32917.29 kW, i.e. -32.9 MW (Table 8). <!-- ethylene-glycol-shehata-2024.plan-reactor-conversion-from-table3 -->

## process route (1)

- **Rule A met on chepta 0.6.4: triethylene glycol is released; five glycol and oxide pairs are estimated**
  - When: A plant needs a heavy side product (here TEG) that an earlier engine release lacked.
  - Do: Before any unit, list each component's property records and their temperature ranges, and each pair's set and tier as CHEPTA reports them (qualifications.pairs, estimated_pairs, extrapolations), against every unit's conditions.
  - Why: Rule A: no plant starts until every component, property and pair is in the pinned engine; pairs may be estimated by CHEPTA's predictive method.
  - Check: triethylene-glycol in chepta 0.6.4 (ChemSep v8.3 records, vapour pressure 265.95-731.02 K); Wilson pairs: 5 fitted or databank, 5 estimated by Modified UNIFAC 2.0; missing_pairs empty.
  - Result: No unit stopped by TEG. The limits found are EO above its critical temperature and a P + VF bracket (requests R1, R2).
  - Status: worked — Lab ran it in CHEPTA (chepta@0.6.4) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 1, p. 3: general assumptions and the direct hydration row; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. RULE_A.md in the case; components.json and binaries.json of the npm package chepta@0.6.4. <!-- ethylene-glycol-shehata-2024.rule-a-teg-released-064 -->

## reactor evaporator (1)

- **Evaporator effects: specify each by its vapour flow, not Shehata et al. 2024's temperature; dissolved EO sets the vapour**
  - When: A train of flash effects on a water-glycol liquid with a little dissolved ethylene oxide is compared with a published simulation.
  - Do: Give each effect [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s vapour flow (by difference from the liquid streams) with a design spec on its free setting; compare temperatures and duties afterwards.
  - Why: A 1 K change near the bubble point moves 10-15 % of the feed to vapour, and the dissolved EO (0.3 mol %) carries most of that sensitivity: Table 3 stream 6 without its EO is all liquid at 175 C and 804.5 kPa, with it 568 kmol/h is vapour.
  - Check: Section from stream 4: streams 5, 6, 1 within 1 kmol/h; water removed 2875 vs 2885 kmol/h; EVA_2 174.43 C (paper 175), EVA_3 148.71 C (paper 150).
  - Result: Reproduced on flows. CHEPTA strips EO faster than the paper (EO in stream 1: 1.40 vs 5.55 kmol/h). Duties 7318 / 6733 / 5285 kW against Q1-Q3 8880 / 3839 / 5038 kW; sum 19.34 MW against 17.76 MW (+8.9 %).
  - Status: worked — Lab ran it in CHEPTA (chepta@0.6.4) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Runs b03, b05 (paper T: 2112 and 2576 kmol/h vapour against 1203 and 1052), c03/c04 limiting case, e04; COMPARISON.md. <!-- ethylene-glycol-shehata-2024.effects-set-by-vapour-flow -->

## recycle (6)

- **Water recycle about 8.5 times the fresh oxide, with a fresh-water make-up for the water reacted**
  - When: The reactor needs about 10 mol water per mol oxide but only 1 mol reacts.
  - Do: Collect all evaporator vapours and the column distillate, cool, pump and return them; add fresh water for what reacts ([Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, Table 3).
  - Why: Only the water consumed and lost with the products must be fresh.
  - Check: Stream 11 9870 kmol/h; WATER MKUP 1130 kmol/h; fresh EO 1160 kmol/h (Table 3).
  - Status: worked — shown by the paper's own simulation; Lab's runs of it are in the run log of this plant.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: Table 3 (11: 9870 kmol/h; WATER MKUP 1130; Ethylene Oxid 1160; MEG 1113), Fig. 5 (streams 5 and 12, 13). <!-- ethylene-glycol-shehata-2024.paper-water-recycle -->
- **The ethylene glycol plant closes once the free side draw works in a loop and the cap is lifted**
  - When: A large water recycle with design specs on three effects and a make-up, a tower with a free bottoms rate and a column with a free side draw, on an engine that fixed R1-R3.
  - Do: Rerun the last formulation that failed on an engine limit (p03) unchanged except for the fixed limits; keep the 1 kmol/h purge as a labelled model addition.
  - Why: p03's only failure was the side-draw search inside the loop (R3); with every component given a free exit the loop was already contracting.
  - Check: w01: ok in 54.3 s, tear residual 3.4e-12, four design specs met, balance 3e-8 kmol/h; MEG 1,111.54 kmol/h (-0.13 %), water removed -0.36 %, WATER REC +0.04 %, evaporators +1.9 %.
  - Result: Closed at the first attempt; draft verdict partial on duties (E-100, reactor, chiller +14 %, E-102 -10.4 %).
  - Status: worked — Lab ran it in CHEPTA (chepta@abe544f) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Run w01; COMPARISON.md abe544f section; draft pass criteria reports/lab-turn3/PASS_CRITERIA.md (PR #48, draft). <!-- ethylene-glycol-shehata-2024.plant-closed-abe544f-free-exits -->
- **Keep apart water removed by the three effects (29.8 %) and total water recycled (WATER REC)**
  - When: Reading or reproducing the evaporator train of a direct-hydration MEG plant against [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s text.
  - Do: Report section removal as the effects' vapour water over the reactor outlet water (Table 3: 2885 of 9683 kmol/h, 29.8 %), and total recycle as WATER REC (9867 kmol/h), which also collects the dehydration tower's distillate (about 6800 kmol/h).
  - Why: [Shehata et al. 2024](https://doi.org/10.1038/s41598-024-77713-y)'s 'about 75 %' (p.8) cannot be the effects' share of stream 4's water; Table 3 is the reproducible baseline (the maintainer, 2026-12-08); 75 % is a sensitivity case only.
  - Check: CHEPTA section run: 2875 kmol/h water removed (29.7 %); the dehydration distillate 6801 kmol/h.
  - Result: Baseline reproduced on the section basis. Limit: the 75 % reading was not run (not needed for the baseline).
  - Status: worked — Lab ran it in CHEPTA (chepta@0.6.4) and it converged.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 6, 'Direct hydration of ethylene oxide' (Fig. 3a description, Eqs. 5-7; the section starts after the p. 5 footer); Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), p. 8, 'MEG production via direct EO hydration process'; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 8, p. 14, EO-MEG rows; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Table 3 (p.10) streams 4, 1, WATER REC; text p.8; run e04; the maintainer's boundary decision 2026-12-08. <!-- ethylene-glycol-shehata-2024.section-vs-total-water -->
- **Fourth plant attempt (tower bottoms free, MEG side draw fixed): the MEG column fails on the first pass**
  - When: The closed plant is retried with every component given a free exit and no free side draw (avoiding request R3).
  - Do: Run once, as decided by the coordinator (2026-12-08), and record the failing unit; no tuning around it.
  - Why: It asks what the saved evidence could not: does the Table 3 baseline close as a plant on this engine?
  - Check: Exit 5, NO_CONVERGENCE: the MEG column's bubble-point start met ethylene oxide above its critical temperature (469.03 K), and both continuations stopped.
  - Result: Not closed. Disposition: Table 3 baseline reproduced unit by unit; plant not closed on chepta 0.6.4; requests R2, R3 and the reformulation recorded.
  - Status: failed — Lab's CHEPTA run (chepta@0.6.4) did not converge or missed its target.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Run p04 (114 s); COMPARISON.md, whole plant; CHEPTA_REQUESTS_0.6.4.md R2. <!-- ethylene-glycol-shehata-2024.plant-attempt-4-meg-column-eo-start -->
- **Closing a large water recycle: every component needs an exit whose rate follows its inventory**
  - When: A plant's unit runs are matched with fixed product rates and the recycle is then closed.
  - Do: Before closing, list each component's exits; keep at least one exit per component free (a purity, reflux or duty specification, not a fixed rate). Here: the dehydration tower by reflux and bottoms water, not by a fixed bottoms rate.
  - Why: With the tower's bottoms and the MEG side draw both fixed, the MEG made (about 1111.6 kmol/h net) had about 1108 kmol/h of fixed exits; the rest went round the water loop and the tower failed on the third pass.
  - Check: p01 (Broyden) and p02 (direct substitution) fail identically at iteration 3; net change per pass MEG +3.36, water -3.34 kmol/h.
  - Result: Not closed in 3 attempts. With the rates freed (p03) the MEG column's free side draw is refused inside the loop (request R3). Next attempt recommended: free tower bottoms with the MEG side draw fixed and the heavy product free.
  - Status: failed — Lab's CHEPTA run (chepta@0.6.4) did not converge or missed its target.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Runs p01-p03, r01, r02; COMPARISON.md, CHEPTA_REQUESTS_0.6.4.md R3. <!-- ethylene-glycol-shehata-2024.plant-loop-component-exits -->
- **Plan: tear the water recycle at stream 11, fix one flow in the loop, let the make-up follow**
  - When: A water loop of about 9870 kmol/h with 1130 kmol/h fresh water, and E-105 joining the MEG product to the reactor feed (a second cycle).
  - Do: Tear stream 11 (and the E-105 cold outlet 22) from the Table 3 / Fig. 5 values; fix the fresh EO at 1160 kmol/h and the recycle (or the reactor water/EO ratio) and let the fresh water follow; Broyden first; check each component of the tear, then tighten from the saved answer.
  - Why: With every outlet and the make-up fixed, the water balance over-specifies the plant; the published own loop leaves 3 kmol/h open.
  - Check: Tear closure per component; water make-up against 1130 kmol/h; MEG product against 1113 kmol/h.
  - Status: untested — Lab's idea, not yet tested.
  - Source: Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Table 3, p. 10; Shehata et al. 2024, *A comparative study of mono ethylene glycol…* (https://doi.org/10.1038/s41598-024-77713-y), Fig. 5, p. 10. Numbers: streams 11 and 22 of Fig. 5 (p. 10); recycle mismatch 3 kmol/h and fresh EO 1160, make-up 1130, MEG 1113 kmol/h from Table 3 (p. 10). <!-- ethylene-glycol-shehata-2024.plan-water-loop-tear-and-make-up -->
