# Reduced capability requests from the ethylene glycol case, chepta 0.6.4

Written 2026-12-08 by an AI worker session (Claude Opus 5.5). **Written in the case, not sent** to CHEPTA (the
coordinator decides). Public: no held-out material. Engine: chepta 0.6.4, branch-pinned (stacked on PR #43). The
earlier component request ([CHEPTA_COMPONENT_REQUEST.md](CHEPTA_COMPONENT_REQUEST.md), item 1: triethylene glycol)
is met by 0.6.4 ([RULE_A.md](RULE_A.md)).

**Status on CHEPTA main abe544f (2026-12-09, Lab Turn 3):** R1, R2 and R3 are fixed there. Lab reran the three reduced files unchanged and each agrees with CHEPTA's coordinator's expected answer (runs q01-q04 in [chepta-abe544f/results/](chepta-abe544f/results/); [COMPARISON.md](COMPARISON.md), abe544f section). The text below is kept as written.

## R1. A bubble-point feed (or a P + VF flash) at high pressure is refused when a heavy component is listed

| | |
|---|---|
| Operation | a feed given by P and VF = 0 (bubble point); also a flash drum given by P and VF |
| Conditions | 3534 kPa (fresh EO feed); 1600 and 804.5 kPa (EVA_1, EVA_2); Wilson |
| Smallest input | [chepta-0.6.4/reduced/r1-eo-teg-bubble.request.json](chepta-0.6.4/reduced/r1-eo-teg-bubble.request.json): components ethylene oxide and triethylene glycol, a feed of 1160 kmol/h ethylene oxide only (TEG flow 0), P 3534 kPa, VF 0, Wilson |
| Expected | the bubble temperature of pure ethylene oxide at 3534 kPa: 422.69 K (CHEPTA gives it when TEG is not listed, same file with components ["ethylene-oxide"]) |
| Observed | exit 2, `invalid_input`, `OUT_OF_RANGE`: "Feed EO: Triethylene glycol: its vapour-pressure curve, extrapolated to 775.00 K (critical temperature 769.5 K), has no finite value, so WILSON cannot describe it; use Peng-Robinson or SRK for a mixture with this gas." With diethylene glycol in place of TEG: the same at 850 K. The same message for a flash drum at 1600 kPa, VF 0.0736 and at 804.5 kPa, VF 0.118 on Table 3 mixtures (runs b02, b04), and bubble points of streams 5 and 6 (c01, c02); at 400 kPa the same kind of request succeeds (b06, c01-bubble-1) |
| Reading (Lab) | the temperature bracket of the P + VF search seems to reach a fixed upper end (775 K, 850 K) where a listed heavy component has no vapour pressure, even when its flow is zero or the answer lies far below; not specific to TEG |
| Decision needed | whether the bracket should stop below the heaviest component's critical temperature (or skip components with zero flow), so that P + VF works at these pressures with an activity model |
| Today's alternative | give the temperature: the EO feed at 149.5 C (below its bubble temperature 149.54 C at 3534 kPa); the effects by T (EVA_2) or P (EVA_1) with a design specification on the vapour flow (run e04). Works; costs a design spec per effect |
| Likely solved? | likely (a bracket bound; Lab's judgement) |

## R2. Ethylene oxide above its critical temperature in a liquid (kept from the earlier request, item 3)

| | |
|---|---|
| Operation | a heater, conversion reactor or flash with liquid containing ethylene oxide above 468.92 K |
| Conditions | 199-203 C (472-476 K), 1600-3480 kPa; EO 1.5-10.9 mol % in water and glycols; Wilson |
| Smallest input | [chepta-0.6.4/reduced/r2-eo-water-200C.request.json](chepta-0.6.4/reduced/r2-eo-water-200C.request.json): 90 kmol/h water and 10 kmol/h ethylene oxide, 473.15 K, 3480 kPa, Wilson |
| Expected | a liquid (the mixture is far below its bubble pressure at 3480 kPa) with EO as a dissolved supercritical component, as Henry's law or an equation-of-state liquid would give |
| Observed | exit 2, `invalid_input`, `OUT_OF_RANGE`: "Ethylene oxide: no heat of vaporization at 473.15 K, at or above its critical temperature (468.92 K): there is no liquid there (its record covers 160.65-445.47 K)." (runs a03, a05). Also in the whole plant (run p04): the MEG column's bubble-point start met it at 469.03 K, although the column runs at 13 kPa, and its continuations then stopped |
| Decision needed | whether CHEPTA should treat a dilute supercritical component in an activity-model liquid (Henry's constant, or a liquid enthalpy path that does not need its heat of vaporization above Tc) |
| Today's alternative | the maintainer's cap (2026-12-01): those units run at 195 C, recorded as an adjustment; EVA_1's pressure is then lowered to 1453 kPa to keep the paper's vapour |
| Likely solved? | uncertain (a modelling choice; Lab's judgement) |

## R3. A column with a free side-draw rate and a product specification is refused inside a recycle loop

| | |
|---|---|
| Operation | rigorous column with a liquid side draw whose rate is found, plus a component-flow specification on the bottoms, solved inside a flowsheet loop |
| Conditions | MEG column: 28 stages, feed stage 14, 13 kPa, total condenser, distillate 5 kmol/h, condenser 21,513.56 kW, side draw on stage 4, MEG in the bottoms 0.4719 kmol/h; Wilson; feed 1133 kmol/h (98 % MEG) |
| Smallest input | [chepta-0.6.4/reduced/r3-side-draw-free-in-loop.request.json](chepta-0.6.4/reduced/r3-side-draw-free-in-loop.request.json) (= run r02): the column of run h07 with its 5 kmol/h distillate recycled to its own feed (one tear, guessed at h07's distillate) |
| Expected | the answer of the column alone (run h07, ok): side draw 1107.99 kmol/h (97 % of the feed), found "by an outer loop around the stage solver" |
| Observed | r02: exit 2, `invalid_input`, `OUT_OF_RANGE`: "the flow of Ethylene glycol in the bottoms cannot be 0.131083 in this column with distillate_rate 1.389 and condenser_duty 21510000 given: over the whole range of the rate of side draw 1 (0.3161 to 252.9 mol/s, 17 columns solved) it stays between 56.3019 (at 252.9) and 308.898 (at 0.3161)". The scan stops at 252.9 mol/s (80 % of the feed); the answer is about 308 mol/s; Newton started at 31.6 mol/s and was cut short by columns that could not be solved (details.tried). In the whole plant (run p03, iteration 2): "Column MEGCOL: a side draw whose rate is found among the MESH equations takes a product specification (set by specifications.js)." (the same message as the quarantined 0.6.3 run d02, now on CHEPTA's own components) |
| Reading (Lab) | inside a loop the side-draw rate's search starts and is bracketed differently from the column alone; the bracket (to 80 % of the feed) excludes a side draw that takes most of the feed, as a product side draw does |
| Decision needed | whether the side-draw rate's search should reach the feed less the other products (and start from the previous solution in a loop) |
| Today's alternative | fix the side-draw rate and let the heavy product's rate follow (runs p01, p02 used this for the MEG column; their failure was in the dehydration tower); or MEG as distillate (h06) |
| Likely solved? | likely (a search bound; Lab's judgement) |
