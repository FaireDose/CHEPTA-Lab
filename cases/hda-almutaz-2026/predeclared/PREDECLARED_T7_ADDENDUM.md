# HDA, the next Lab turn: second addendum to PREDECLARED.md

Written 2026-12-22 by the Lab coordinator, before any run of this specification. PREDECLARED.md and
PREDECLARED_T5_ADDENDUM.md still apply, with the changes below. The changes follow the maintainer's decisions on
PR #53 (2026-12-22):
- the stabiliser: "what is in industry done we go with that recommendation";
- the fresh gas: "if that is ok with the thermodynamics and makes is work yes".

1. Engine: CHEPTA main `939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0` built from source, or a later main named by CHEPTA's
   coordinator at the start of the turn. Record the commit and `local_changes: false`. If the engine changes, rerun
   `c04` and `m01` unchanged first, as the bridge.
2. **Item 5, the stabiliser, is a stabiliser column**, the industrial practice for HDA. In the usual HDA flowsheet the
   flash liquid goes to a small stabiliser column. Its partial condenser sends H2, CH4 and a little benzene to the
   fuel gas, and its bottoms feed the benzene column. The paper does not print its stabiliser vapour; by difference it
   is 0.8 kmol/h, almost all methane (streams.json, stream 16 note).
   - CHEPTA's rigorous column, with a partial condenser and a vapour distillate to the fuel-gas header. A total
     condenser is not used: CHEPTA refuses one with dissolved gases.
   - Feed: the 18-heater outlet at 80 C and 280 kPa (as runs B and B2). Column top 280 kPa, no pressure drop.
   - 10 theoretical stages, condenser and reboiler included, feed on stage 4 from the top. A Lab assumption; the
     paper gives none.
   - Specification 1: methane in the bottoms 0.01 kmol/h, the same target as addendum 1, item 4A.
   - Specification 2: the condenser at 38 C, cooling water, as the plant's high-pressure flash. If CHEPTA cannot
     hold a condenser temperature, set the reflux ratio by a design specification that reaches 38 C. Record which
     was used.
   - The benzene lost overhead is predicted, not imposed.
   - Sensitivity, reported with no verdict: 6, 8, 12 and 15 stages.
   - This is the model of the paper's stabiliser by the maintainer's decision, not a stand-in. The flash (A), no
     vessel (B) and the component separator stay as earlier results.
3. **Item 8, the fresh gas in the membrane cases: methane held at 15.0 kmol/h**, as in the conventional fresh gas
   (Table S2, stream 3: 286.0 H2 + 15.0 CH4). Only the H2 flow varies, by the design specification on the reactor-inlet
   H2/toluene ratio. This replaces the 286:15 ratio rule.
   - Basis: the paper's mass balance. Its 5-bar retentate and fuel gas carry about 15 kmol/h of methane more than
     the plant makes or recycles (COMPARISON.md, membrane case).
   - This is a feed specification. No property method or interaction parameter is involved. Report the inlet and
     the retentate methane balance.
4. Cases: conventional; membrane at 5 bar; membrane at 10 bar as the secondary. Membrane cells: 50 as predeclared;
   100 as a sensitivity.
5. Compared quantities, tolerances and the verdict rule: unchanged (PREDECLARED.md, reports/lab-turn3/PASS_CRITERIA.md
   with the maintainer's decisions 1-4).
