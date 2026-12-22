# Ethyl acetate: finishing column with a decanter (Lab's addition), results on CHEPTA 73ed65a

Draft, written by an AI worker session on 2026-12-22 (Lab Turn 7). **No human review is recorded.** The specification is
[PREDECLARED.md](PREDECLARED.md), fixed before any run and not edited. **The paper has no such column**; the paper
comparison stays the base run's (partial).

## Result

**No boil-up of the scan meets both product limits, so by the specification the work stopped after the scan.** The best
point, boil-up 1.0, gives 99.863 mass % ethyl acetate and 0.097 % water; the limits are at least 99.90 % and at most
0.03 %. No boil-up is chosen.

**Not run, because of that rule:** the closed plant, the not-integrated fallback, the phase-split check at 40 °C with a
separate decanter, and the 6, 15 and 20 stage sensitivities. So nothing here says what the column would do to the rest
of the plant.

## The scan (column alone on the base run's stream 16, 10 stages, feed on stage 2)

| Boil-up | Outcome | Product, kg/h (paper 12,434) | Ester, mass % (≥ 99.90) | Water, mass % (≤ 0.03) | Ethanol, mass % (0.04) | Condenser / reboiler, kW |
|---:|---|---:|---:|---:|---:|---:|
| none (stream 16) | base run | 12,484.5 | 99.561 | 0.399 | 0.040 | – |
| 0.2, 0.3, 0.4, 0.5 | `not_converged`, `NO_CONVERGENCE`, twice each | – | – | – | – | – |
| 0.7 | ok | 12,479.1 | 99.602 | 0.358 | 0.040 | 928 / 928 |
| 1.0 | ok | 12,444.6 (+0.09 %) | **99.863, misses** | **0.097, misses** | 0.039 | 1,287 / 1,291 |

The reboiler at 1.0 is 5.2 % of the plant's two existing column reboilers (7,977 + 17,056 kW); at 0.7 it is 3.7 %.

**The four failures are physical, not a solver problem.** The same column with a total condenser and almost no distillate
(0.001 kmol/h), runs `diag-total-reflux-*`, converges at every boil-up. Its condensate is **one liquid** at 0.2 to 0.5
(8.4, 10.4, 12.8 and 15.4 mol % water) and two liquids at 0.7 and 1.0; the ester layer holds about 19.5 mol % water when it
splits. Below a boil-up somewhere between 0.5 and 0.7 the vapour is too dry for a water layer to form: the decanter has
nothing to separate and no water leaves. Those points could not have met the limits.

**Why 1.0 is not enough.** The ester layer that returns is saturated with water. At 1.0 it brings back 25.8 kmol/h of
water, 9 times what stream 16 carries (2.77 kmol/h), and all of it must be stripped again. The stripping factor for water
(K V/L, from the run's profile) is only 1.06 on stage 2 and 1.52 on stage 9; at 0.7 it is 0.91 on stage 2, and stages 2 to
4 hardly change. The limits need about 46 of the 49.8 kg/h of water removed; 1.0 removes 37.7 and 0.7 removes 5.1.

## What is lost

In the water layer, which would have gone back to column 15:

| Boil-up | Water, kg/h | Ethyl acetate, kg/h | Ethanol, kg/h |
|---:|---:|---:|---:|
| 0.7 | 5.12 | 0.28 | 0.01 |
| 1.0 | 37.74 | 2.09 | 0.11 |

At 1.0 the product carries 12,427.6 kg/h of ester and 4.89 kg/h of ethanol. If the water layer were thrown away, 0.017 % of
the ester would be lost. The wastewater and streams 5, 8, 12, 20, 21 and 25 were not recalculated.

## The decanter's size (the maintainer's question)

For the two scan points that converged. **Neither is a chosen design**; a column that meets the limits needs a larger one.

| | Boil-up 0.7 | Boil-up 1.0 |
|---|---:|---:|
| Ester layer (returns) | 8.51 m³/h | 11.61 m³/h |
| Water layer (leaves) | 0.0056 m³/h (5.6 L/h) | 0.041 m³/h (41 L/h) |
| Liquid volume for 10 minutes | 1.42 m³ | 1.94 m³ |
| `sizeDecanter`, vertical (H = 2 D) | 0.87 m × 1.73 m, 1.03 m³ | 1.01 m × 2.03 m, 1.63 m³ |
| `sizeDecanter`, horizontal (L = 4 D) | 0.38 m × 1.54 m, 0.18 m³ | 0.45 m × 1.80 m, 0.28 m³ |

The vessel is small, but the water layer is only 0.36 % of the liquid entering it at 1.0. The recirculating ester sets the
size, not the water. `sizeDecanter` settles 150 µm drops (its default) and warns that the drops stay less than 2 minutes in
the dispersion band for all four; the horizontal vessels also hold the liquid for only 1.3 and 1.5 minutes, below its 2 to
10 minutes. The 10 minute volume is therefore the safer figure. How such a thin water layer would be held and drawn off was
not studied.

## Water in the two layers

The column used the plant's default UNIQUAC sets (water + ethyl acetate: `fitted-grande2005-etal`, fitted to data up to
343.55 K). In the decanter (343.52 K, 70.4 °C) at 1.0: 19.59 mol % water in the ester layer, 98.77 mol % in the water layer.
CHEPTA holds measured solubilities (Grande and Marschoff 2005, doi:10.1021/je050051h) only up to 60 °C. Water +
ethyl acetate alone, runs `solubility-*`:

| T | Water in the ester layer, mol %: measured | default set (the column) | `fitted-lle-roque2018` (the extractor's) | Water in the water layer, mol %: measured | default | Roque |
|---:|---:|---:|---:|---:|---:|---:|
| 25 °C | 17.33 (Čehreli 2006: 13.23) | 17.30 | 18.06 | 98.37 (98.24) | 98.21 | 98.27 |
| 40 °C | 21.11 | 17.88 | 19.34 | 98.56 | 98.52 | 98.54 |
| 60 °C | 24.14 | 18.87 | 21.30 | 98.67 | 98.79 | 98.76 |
| 69.85 °C | none held | 19.42 | 22.34 | none held | 98.89 | 98.84 |

**This is the main uncertainty.** At 60 °C the column's set puts 5.3 mol % less water in the ester layer than Grande
measured. If the real ester layer is that wet, the reflux brings back more water and drying is probably harder than
calculated here. That is reasoning, not a run: the phase-split check that would test it was not reached.

## The coordinator's estimates

| Estimate | Outcome |
|---|---|
| Purity 99.9 to 99.96 % | **Wrong within the scan**: 99.863 % at best. Water, not ethanol, sets it |
| Reboiler under 1 MW | **Wrong**: 1.29 MW still misses the limits |
| Decanter 1 to 3 m³ | Right for the 10 minute volume (1.4 and 1.9 m³) and the vertical vessel (1.0 and 1.6 m³), though not for a column that meets the limits |
| More ethanol may circulate and stop the plant converging | Not tested |

## Adjustments

| Unit | Setting | Specification | Ours | Why | Runs |
|---|---|---|---|---|---|
| Finishing column | solver start at boil-up 0.2 to 0.5 | CHEPTA's own start | second try from the converged 0.7 column's profile | the first try did not converge; a start only. It did not help | `alone-n10-bu0.2-r2` to `bu0.5-r2` |
| Finishing column | condenser, for diagnosis only | decanter | total condenser, distillate 0.001 kmol/h | to see whether the condensate splits at all | `diag-total-reflux-*` |
| Decanter sizing | temperature | the decanter's | 0.01 K lower | so the flash block holds no vapour | `size-decanter-*` |

No tolerance or specification was loosened. The diagnosis, solubility and reduced runs are additions to the specification;
none was used to choose anything.

## Range notes

- Water + ethyl acetate UNIQUAC set: used up to 349.48 K, 5.9 K above its data (273.35 to 343.55 K), on the lower stages.
- No `BALANCE` warning in any converged run. All pairs have fitted sets.
- Trace acetic acid (0.001 kg/h) uses the chemical theory in the vapour, as in the base run.

## For the maintainer to decide

The scan's upper end was too low. Each option needs a new specification fixed before it is run; none was tried.

1. **Extend the boil-up scan above 1.0** (for example 1.2, 1.5, 2.0) with the same 10 stages. Recommended first: it changes
   one number. Duty rises about in proportion, so about 1.5 to 2.6 MW (hand estimate), and the decanter grows with it.
2. **More stages** at about the same duty. The profile at 1.0 is still improving at the bottom, so stages should help.
3. **Stop here** and keep the base run's 99.56 %.

## Files

[results-chepta-73ed65a/](results-chepta-73ed65a/): request, output and summary of all 30 runs, failures included;
`run-manifest.json` (commit, `local_changes: false`, hashes, codes, times: under 5 s each) and `results.json`.
`build_requests.py` writes the requests, `run.sh` runs them, `collect.py` checks the pin and rebuilds the two JSON files.
The engine finding, without the case: [ENGINE_FINDINGS.md](ENGINE_FINDINGS.md).
