# n-Butyl acetate (Al-Rabiah 2022, conventional route): reactor, units and solvent loop documented; whole plant open

**Recommended disposition (Turn 1, 2026-12-08): close at the unit level.** The reactor is imposed; T-102 and T-103 run
with documented adjustments; the solvent loop is closed (c01d); one whole-plant run with a labelled Table 7 stand-in for
T-101 closed (c03a) as a **loop check only**. T-101 stays "not reproducible in CHEPTA: a simulated pinch in the tested
region; independent mixture data could revise its interpretation". This is not a reproduced plant. Pull request
[#45](https://github.com/FaireDose/CHEPTA-Lab/pull/45) awaits its AI review and the person's spot check. The case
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

## Turn 1 outcome: the bounded stand-in loop check

One of the two allowed whole-plant attempts was used; it **converged** (run c03a, 191 passes, 699 s, balance within
CHEPTA's limit). The second was not run: another balance choice could not change the disposition.

- **Why the earlier attempts drifted.** T-102's distillate was fixed at 100.9 kmol/h, but CHEPTA's distillate also
  carries ester and butanol, so about 0.83 kmol/h of the water made had no exit (one pass with the tears opened: +0.82
  kmol/h water per pass, e04). With T-102 given its **bottoms flow, 524.82 kmol/h** (the closed solvent loop's value;
  paper 525.6) instead, every component changes by at most 0.03 kmol/h per pass (e05). This is a third documented
  adjustment, accepted by the coordinator as a routine choice and flagged for the AI review.
- **The failed outlet flash** (c02e, 363 K) could not be reproduced on reconstructed inlets; it was removed by giving
  the stand-in's outlets the printed states of streams 5 and 6. Lost by that bypass: any state of the cuts at 363 K
  (T-101's equilibrium was already replaced by the stand-in).
- **Acid inventory** in the recycle: 41.80 kmol/h at the start, +0.0235 per pass at pass 31, 72.28 at convergence
  (paper 41.8). CHEPTA 0.6.4 reports no per-pass tear composition, so this is the full record available.

| c03a against Table 7 | Paper | CHEPTA | Deviation |
|---|---:|---:|---:|
| Product: ester flow | 99.9 kmol/h | 78.49 kmol/h | −21.4 % |
| Product purity (mol % ester) | 98.91 | 97.10 | −1.81 points |
| Acid in product (wt %) | 0.52 | 1.42 | +0.90 points |
| Wastewater water (mole fraction) | 0.995 | 0.654 | −0.341 |
| Recycle 12: acid | 41.8 kmol/h | 72.28 kmol/h | +73 % |
| Recycle 12: n-butanol | 43.0 kmol/h | 12.52 kmol/h | −71 % |

The closed loop proves only the chosen balance: T-101 is imposed and both column bottoms flows are fixed. Its large
deviations (a wet, acid- and butanol-laden wastewater, an acid-rich recycle) are what CHEPTA's T-102 does with that
imposed feed, not a test of the paper's plant.

Engine requests, written in the case and not sent: **BA-CR1** (a vapour-fraction flash refused) and **BA-CR2** (the
acid + n-butanol pair estimated by Modified UNIFAC 2.0; it alone will not make T-101 reproducible).

## Evidence, one link deeper

In [PR #45](https://github.com/FaireDose/CHEPTA-Lab/pull/45) (branch `claude/lab-butyl-acetate-plant`, head 67e97c7):
`COMPARISON.md` (section 4: the whole plant), `CAPABILITY_REQUESTS.md`, the adjustment table, `results-chepta-0.6.4/`,
`runs.json`. Lessons: `lesson-pinch-not-solver-064`, `lesson-feed-stage-order-064`,
`lesson-vll-where-two-liquids-064`; the decision row `case-q1-whole-plant-standin-064`; the design variant
`design-variant-inverted-ester-column` (a lead, not run). The dataset table review on main: [butyl-acetate-dataset-table-review.md](../../dataset/reviews/butyl-acetate-dataset-table-review.md).
Plant lessons: [run log page](../../dataset/index/plants/butyl-acetate-al-rabiah-2022.md).
