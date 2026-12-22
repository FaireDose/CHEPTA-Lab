# Methanol from CO2 and hydrogen (Campos et al. 2022): accepted for comparison with the paper

**Decision (the maintainer, 2026-12-08): accepted** for its purpose, a comparison with the published plant. Closed;
no further runs. The case record owns the result and its revisions:
[cases/methanol-co2-campos-2022/](../../cases/methanol-co2-campos-2022/README.md). This page explains it.

**Lab Turn 5 (2026-12-12), against the pass criteria approved after that decision:** replayed on CHEPTA main `939ec66`,
the plant still closes and the product and water purities hold. The duty checks the criteria left to confirm find three
duties outside ±10 % that are not excused, the same on 0.6.4: column reboiler +21.0 %, HE1 −42.3 %, HE2 −28.9 %
(PR #52). PR #54 explains them:
- HE1 and HE2 follow from the smaller CO2 recycle;
- the reboiler is explained by the property model and the dissolved CO2.

**The maintainer, 2026-12-22, on PR #54:** HE1 and HE2 are tagged as explained, and the reboiler (+21 %, tolerance
unchanged) meets the criteria. The pass-criteria verdict is complete. The acceptance above is unchanged.

## The plant in ordinary words

Hydrogen and carbon dioxide are compressed and react to methanol and water in two cooled tubular reactors. The hot
reactor outlet heats the incoming feed in three exchangers, then is cooled and flashed at high pressure:
- the gas goes back to the reactors through the main recycle (36-REC), with a small purge;
- the liquid is let down to low pressure, where dissolved CO2 comes out; it is recompressed in three stages (CP1–CP3)
  and returned (39-REC);
- the remaining liquid is distilled into product methanol (31-MEOH, top) and water (30-WATER, bottom).

## What CHEPTA gives against the paper

Comparator: run `plant-pr-B4581`, chepta 0.6.3, replayed unchanged on 0.6.4 with the same answer (PR #43, branch-pinned
until it merges). Method: Peng–Robinson with binary interaction coefficients (k_ij) everywhere.

| Quantity | Paper | CHEPTA | Deviation | Imposed or predicted |
|---|---:|---:|---:|---|
| Methanol product 31-MEOH | 4,542 kmol/h | 4,549.4 kmol/h | +0.16 % | predicted |
| Methanol purity (mol %) | 99.667 | 99.717 | +0.050 points | predicted |
| Water bottoms 30-WATER flow | 4,581 kmol/h | 4,581 kmol/h | 0 | **imposed** (column specification) |
| Water purity (mol %) | 99.985 | 99.9996 | +0.015 points | predicted |
| CO2 recovery recycle 39-REC | 2,786 kmol/h | 394.4 kmol/h | −85.8 % | predicted |
| CO2 compression CP1+CP2+CP3 | 32.35 MW (derived from the paper's enthalpies: 10.93 + 10.61 + 10.81) | 23.52 MW (7.90 + 7.87 + 7.75) | −27.3 % | predicted |
| Exchanger HE4 | 105.5 MW | 114.1 MW | +8.2 % | predicted |
| Exchanger HE5 | 103.3 MW | 93.7 MW | −9.3 % | **imposed as a 2 K minimum approach** |
| Exchanger HE6 | 5.0 MW | 1.20 MW | −76 % | predicted |
| Cooler HE7 | 24.2 MW | 28.7 MW | +18.6 % | predicted |

Main impurity in the product: CO2 (0.165 mol %) and water (0.118 mol %).

## Why it differs, and why that is accepted

- **Solubility.** The paper's high-pressure flash liquid holds 18.5 mol % CO2; CHEPTA gives about 3.4 %, and measured
  CO2 solubility in methanol + water near those conditions supports CHEPTA's direction. Less CO2 dissolves, so far
  less is released at low pressure: the recovery recycle is 86 % smaller and its compression 27 % smaller.
- **Duties move with it.** Less gas flashes on pressure reduction, so heat moves between the exchangers. Equal duty
  would not mean equal equipment, and different duty here is a consequence, not a failure.
- **HE5.** The paper's two outlets cross in temperature inside our loop, so HE5 is set by a 2 K minimum approach.
- **Column.** The bottoms flow is the specification that represents the plant; purity, recovery and boil-up
  alternatives were compared against both outlets and gave worse or unreachable products.

## Kept separate, and limits

- The PR + MHV1 run (99.613 % with the 4,581 bottoms) shows a new simulator capability; it is not the plant result.
- The commercial acidity estimate (dissolved CO2 expressed as acetic acid) was not checked against the analytical
  test method. It matters only if a commercial grade becomes a goal.
- Correction, 2026-12-08: the case's adjustment table says the reactor U is "not printed"; the paper prints 155 W/m2/K.
  It does not change the result (U 150–1000 moves the outlet by at most 0.4 K).

## Evidence, one link deeper

- [Case README](../../cases/methanol-co2-campos-2022/README.md) (disposition and correction at the top) and
  [COMPARISON.md](../../cases/methanol-co2-campos-2022/COMPARISON.md)
- Raw runs: [results on 0.6.3](../../cases/methanol-co2-campos-2022/results-chepta-0.6.3/README.md),
  [replay on 0.6.4](../../reports/replay-chepta-0.6.4.md)
- Reviews: [AI review on 0.6.3](../../dataset/reviews/methanol-063-review.md),
  [AI review of the replay](../../dataset/reviews/replay-064-review.md) (person spot check pending on PR #43)

## Lessons promoted to the general collection

[Plant lessons page](../../dataset/index/plants/methanol-co2-campos-2022.md); across plants:
[lessons by topic](../../dataset/index/lessons-by-topic.md). The four kept from this plant:
- check a published recycle against measured solubility before tuning toward it;
- choose the column specification by the products it gives at both ends;
- replace crossing exchanger outlets with a minimum approach, and record where the duty moves;
- compare speed only on the same input and machine; converged is not accepted.
