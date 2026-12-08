# n-Butyl acetate (Al-Rabiah 2022, conventional route): reactor, units and solvent loop documented; whole plant open

**Status (2026-12-08, Turn 1 in progress).** The units and the solvent loop are documented; the whole plant is open.
The maintainer accepted two documented adjustments and allowed one bounded stand-in loop check (below). The case
record owns the result: [cases/butyl-acetate-al-rabiah-2022/](../../cases/butyl-acetate-al-rabiah-2022/README.md)
(on branch `claude/lab-butyl-acetate-plant` until its pull request merges; runs on chepta 0.6.4, branch-pinned).

## The plant in ordinary words

n-Butanol and acetic acid are mixed and react to butyl acetate and water in a fixed-bed reactor (R-101). The first
column, **T-101 (the ester column)**, should send the ester out of its bottom as product (stream 6) and the rest
overhead (stream 5). In the extractive column **T-102**, a heavy solvent (1,4-butanediol) takes the butanol away from
the water, so wastewater leaves at the top. The solvent recovery column **T-103** returns butanol and acid to the
reactor (recycle 12) and the cleaned solvent, cooled, to T-102.

## What CHEPTA gives against the paper (chepta 0.6.4)

| Part | Result | Imposed or predicted |
|---|---|---|
| Reactor R-101 | conversion 69.81 %; stream 4 equals Table 7 by construction | **imposed** |
| T-101 ester column | **cannot make the paper's split** at any setting tried (20–80 stages, reflux 0.3–6, 101–500 kPa, NRTL and UNIQUAC): it pinches with about 52 of 100.8 kmol/h ester in the bottoms | predicted |
| T-102 extractive column | works on the paper's stream 5 with 40 stages (paper 29), solvent on stage 4, reflux 0.3; wastewater 0.982 against 0.995 water (ester goes up with the water) | settings **adjusted**, outlet predicted |
| T-103 solvent recovery | works; recycle 84.87 against 85.7 kmol/h (−1.0 %) | predicted |
| Solvent loop | closed and balanced (run c01d) | predicted |
| Whole plant with a Table 7 stand-in for T-101 | not converged in four runs (c02b–c02e) before Turn 1 | stand-in **imposed** |

## Why T-101 fails

- **Ester–water heteroazeotrope.** At the paper's own top composition CHEPTA gives K(ester) 0.65 above K(acid) 0.51:
  water carries the ester up.
- **Estimated acid + n-butanol pair** (Modified UNIFAC 2.0) adds a maximum-boiling azeotrope.
- **Diagnostic b04** makes that pair ideal, with 80 stages and reflux 6: 25 of 100.8 kmol/h ester still go overhead.
  Better data for the pair alone would not reproduce the split.
- Two formulations reach the same flat stripping profile at every stage count and reflux: a simulated pinch in the
  tested region, not a solver failure. Independent mixture data could revise its physical interpretation.

## Decisions (the maintainer, 2026-12-08)

| Question | Decision |
|---|---|
| T-102 at 40 stages (paper 29) | accepted as a **documented adjustment** |
| Fresh butanol 100.931 kmol/h (paper 100.1), offsetting CHEPTA's larger butanol loss in the wastewater | accepted as a **documented adjustment** |
| Close the whole plant with the labelled T-101 stand-in | allowed, **at most two whole-plant attempts**, reusing the last valid solvent loop; isolate the failed outlet flash; track the acid in the recycle; stop earlier if the result cannot change the disposition. Even a closed stand-in loop proves only the chosen balance |
| CR1 (vapour-fraction flash refused) and CR2 (estimated acid + butanol pair) | two separate public reduced requests, sent through the maintainer; CR2 alone will not make T-101 reproducible |
| Ester and water overhead to a decanter | a labelled **design variant**, not a fix to the paper's case |

**Turn 1 outcome:** filled in when the worker reports (see the handoff in
[reports/lab-turn1-handoff.md](../../reports/lab-turn1-handoff.md)).

## Evidence, one link deeper

On branch `claude/lab-butyl-acetate-plant`: `COMPARISON.md`, `HANDOFF-HOLD.md`, `results-chepta-0.6.4/`,
`runs.json`. The dataset table review on main: [butyl-acetate-dataset-table-review.md](../../dataset/reviews/butyl-acetate-dataset-table-review.md).
Plant lessons: [run log page](../../dataset/index/plants/butyl-acetate-al-rabiah-2022.md).
