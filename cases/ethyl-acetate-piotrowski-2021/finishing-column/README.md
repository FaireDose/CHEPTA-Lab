# Ethyl acetate: Lab's finishing column with a decanter, results on CHEPTA 73ed65a

Draft, written by an AI worker session on 2026-12-22 (Lab Turn 7). **No human review is recorded.** The specification is
[PREDECLARED.md](PREDECLARED.md), then [AMENDMENT_1.md](AMENDMENT_1.md), which wins where they differ. **The amendment was
written after the first scan had been seen**: it is a design change, not a prediction. **The paper has no such column**; the
paper comparison stays the base run's (partial).

## Result: with Lab's finishing column, the closed plant meets both product limits

A reboiled stripper of 10 stages on stream 16, its top vapour condensed and cooled to 40 °C, a separate decanter, the ester
layer back to the top stage, the water layer back to column 15. Boil-up ratio **1.3**, the smallest of the scan that passes.
Run `closed-cooled40-n10-bu1.3`.

| Product | Base run | With Lab's column | Limit or paper value | Met? |
|---|---:|---:|---:|---|
| Flow, kg/h | 12,484.5 | 12,437.0 | 12,434 (±5 %, decision 4) | yes, +0.02 % |
| Ethyl acetate, mass % | 99.561 | **99.941** | at least 99.90 | yes |
| Water, mass % | 0.399 | **0.0186** | at most 0.03 | yes |
| Ethanol, mass % | 0.0401 | 0.0402 | 0.04 (not in the choice rule) | at the limit; equal only when rounded |

**What did the work was mostly the higher boil-up, not the cooling.** The built-in decanter at 70 °C also passes at 1.3, but only
just (0.0297 % water). It was not run in the closed plant.

## The two scans (column alone on the base run's stream 16, 10 stages)

| Boil-up | Decanter built in, about 70 °C: ester / water, mass % | Decanter separate, 40 °C: ester / water, mass % | Reboiler, kW (built in / separate) |
|---:|---|---|---:|
| 0.2, 0.3, 0.4 | `NO_CONVERGENCE`, twice each | not in the scan | – |
| 0.5 | `NO_CONVERGENCE`, twice | refused, twice (one liquid in the decanter) | – |
| 0.7 | 99.602 / 0.358 | 99.615 / 0.345 | 928 / 927 |
| 1.0 | 99.863 / 0.097 | 99.886 / 0.074 | 1,291 / 1,287 |
| **1.3** | 99.932 / 0.0297 (meets, no margin) | **99.944 / 0.0180 (chosen)** | 1,665 / 1,662 |
| 1.6 | 99.949 / 0.014 | 99.957 / 0.008 | 2,045 / 2,043 |

- **The failures at low boil-up are physical.** With a total condenser and almost no distillate (runs `diag-total-reflux-*`)
  the condensate is one liquid at 0.2 to 0.5 (8 to 15 mol % water) and two at 0.7 and above. Below a boil-up between 0.5 and
  0.7 no water layer forms, so no water can leave.
- **Why the boil-up matters.** The ester layer returns saturated with water: in the closed plant it carries 29.2 kmol/h back,
  about 10 times what stream 16 brings (2.99 kmol/h). The column must strip all of it again.
- **Why cooling adds little.** At 40 °C the extractor's property set still puts 19.7 mol % water in the ester layer, about the
  19.6 % that the default set gives at 70 °C. The amendment's reason (a colder layer holds less) is right in direction but
  small.

## What is lost: nothing measurable

| kg/h | Ethyl acetate | Ethanol | Water |
|---|---:|---:|---:|
| Product | 12,429.7 (base 12,429.7) | 5.00 (5.00) | 2.31 (49.84) |
| Water layer, returned to column 15 | 3.86 | 0.35 | 51.63 |
| Wastewater, stream 25 | 0.00 (0.00) | 2.00 (2.00) | 20,017 (19,970) |

If the water layer were thrown away instead, 3.9 kg/h of ester (0.03 %) would be lost. The not-integrated fallback was not
needed.

## What moved in the plant

| Quantity | Base | With the column | Change |
|---|---:|---:|---:|
| S5, reactor feed, kg/h | 54,267 | 54,507 | +0.4 % |
| S8, kg/h (its ethanol) | 99,567 (11,305) | 99,788 (11,474) | +0.2 % (+1.5 %) |
| S12, kg/h | 29,180 | 29,181 | 0.0 % |
| S20, kg/h | 140,357 | 140,570 | +0.2 % |
| S21, kg/h (its ethanol) | 24,589 (9,748) | 24,810 (9,892) | +0.9 % (+1.5 %) |
| S25, wastewater, kg/h | 19,972 | 20,019 | +0.2 % |
| S16, now the column's feed, kg/h (its water) | 12,484.5 (49.8) | 12,492.8 (53.9) | +0.1 % (+8.2 %) |
| Reactor, kW | 15,252 | 15,308 | +0.4 % |
| Column 11 condenser / reboiler, kW | 10,303 / 7,977 | 10,304 / 7,952 | 0.0 / −0.3 % |
| Column 15 condenser / reboiler, kW | 13,876 / 17,056 | 14,028 / 17,203 | +1.1 / +0.9 % |

Every flow moved by less than 1 %. Slightly more ethanol circulates.

**Closure (criterion 1's run checks).** `ok`, `done`; 39 iterations; last change 3.7e-6 against the base run's documented 1e-5;
no `BALANCE` warning (2.1e-5 kmol/h, limit 0.125); every column converged; column 15's specification met. Run again from its
own answer at 1e-6: it changes by 2.9e-8 and the product is the same to every digit shown, so it has settled. Ethanol: 0.1519
kmol/h fed beyond what reacts, 0.1519 leaves (product 0.1085, wastewater 0.0434).

## Duties of the new equipment (closed plant)

| | kW |
|---|---:|
| Reboiler | 1,663: 6.6 % of the two existing column reboilers (25,155) |
| Condenser | 1,453 |
| Cooler, condensate to 40 °C | 207 |

With the changes in columns 11 and 15, the three column reboilers together need 1,785 kW more than the base run (+7.1 %).

## The decanter's size (the maintainer's question)

| Closed plant, 40 °C | |
|---|---:|
| Ester layer (returns) | 12.45 m³/h |
| Water layer (leaves) | 0.057 m³/h (57 L/h) |
| Liquid volume for 10 minutes | **2.1 m³** |
| `sizeDecanter`, vertical (H = 2 D) | 1.21 m × 2.42 m, 2.79 m³ |
| `sizeDecanter`, horizontal (L = 4 D) | 0.54 m × 2.15 m, 0.49 m³; holds the liquid only 2.3 minutes |

An ordinary small vessel, sized by the ester that circulates, not by the water. The practical point is that water is only
0.5 % of the liquid: the water layer would be drawn off slowly, or from a collecting boot (not studied). `sizeDecanter` assumes
150 µm drops (its default) and warns for both shapes that drops stay under 2 minutes in the dispersion band; for the vertical one
also that 13.4 minutes is above its 2 to 10 minute rule of thumb. Real drop sizes are unknown.

## Water in the two layers, against measurements

The decanter used the extractor's sets (UNIQUAC, `fitted-lle-roque2018`): 19.69 mol % water in the ester layer, 98.24 % in the
water layer, with a little ethanol present. Water + ethyl acetate alone (runs `solubility-*`), against Grande and Marschoff
2005 (doi:10.1021/je050051h) as CHEPTA holds it, measured up to 60 °C:

| T | Water in the ester layer, mol %: measured | extractor's sets | plant's default set | Water in the water layer, mol %: measured | extractor's | default |
|---:|---:|---:|---:|---:|---:|---:|
| 25 °C | 17.33 (Čehreli 2006: 13.23) | 18.06 | 17.30 | 98.37 (98.24) | 98.27 | 98.21 |
| 40 °C | 21.11 | 19.34 | 17.88 | 98.56 | 98.54 | 98.52 |
| 60 °C | 24.14 | 21.30 | 18.87 | 98.67 | 98.76 | 98.79 |
| 69.85 °C | none held | 22.34 | 19.42 | none held | 98.84 | 98.89 |

**The main uncertainty:** the measured ester layer at 40 °C is wetter than either set gives. The 60 °C sensitivity below is a rough
stand-in for that (its set gives 21.3 %, close to the 21.1 % measured at 40 °C), and it still meets both limits with 0.0255 %
water. The built-in decanter has less protection: it used the default set, 5.3 points too dry at 60 °C, and passes with
almost no margin.

## Sensitivities (column alone, boil-up 1.3, no verdict)

| Change | Ester, mass % | Water, mass % | Meets both? |
|---|---:|---:|---|
| chosen: 40 °C, extractor's sets, 10 stages | 99.944 | 0.0180 | yes |
| decanter at 25 °C | 99.948 | 0.0148 | yes |
| decanter at 60 °C | 99.936 | 0.0255 | yes |
| default property set in the decanter | 99.948 | 0.0141 | yes |
| 6 stages | 99.830 | 0.1307 | **no** |
| 15 stages | 99.963 | 0.0013 | yes |
| 20 stages | 99.967 | 0.0001 | yes |

These are theoretical stages; tray efficiency was not considered.

## The coordinator's estimates

| Estimate (before any run) | Outcome |
|---|---|
| Purity 99.9 to 99.96 %, ethanol sets the ceiling | **Wrong for the first scan** (at most 99.863 %, limited by water). Right for the amended design at 1.3 (99.941 %) |
| Reboiler under 1 MW | **Wrong**: 1.66 MW |
| Decanter 1 to 3 m³ | Right: 2.1 m³ for 10 minutes, 2.8 m³ for the vertical vessel |
| Product ethanol stays near 5 kg/h; more ethanol may circulate | Right: 5.00 kg/h; ethanol in S8 +1.5 % |
| This may stop the plant converging | Did not happen |

## Adjustments

| Unit | Setting | Specification | Ours | Why | Runs |
|---|---|---|---|---|---|
| Decanter | how it is modelled | separate decanter with the extractor's sets | a **one-stage extraction block**, the condensate fed to it in two equal halves | CHEPTA's flash drum takes no property sets of its own (`reduced-flash-own-method`). One stage is one liquid-liquid equilibrium, so it is equivalent | `cooled*`, `closed-*` |
| Built-in decanter, 0.2 to 0.5 | solver start | CHEPTA's own | second try from the 0.7 profile; did not help | ordinary restart | `alone-n10-bu0.2-r2` to `bu0.5-r2` |
| Separate decanter, 0.5 | recycle start | Lab's guess | second try from the 0.7 answer; did not help | ordinary restart | `cooled40-n10-bu0.5-r2` |
| Separate decanter, 60 °C | recycle start | Lab's guess | reflux guess with 25 % more water; **converged** | the first guess made one liquid | `cooled60-n10-bu1.3-r2` |
| Closed plant | starts | base run's converged streams | the same, plus the column profiles and the column-alone reflux | starts only | `closed-cooled40-n10-bu1.3` |
| Closed plant | recycle tolerance | the base run's 1e-5 | also 1e-6 | tightened, to check it had settled | `...-tol1e-6` |

No tolerance or specification was loosened. The plant's own settings are the base run's. The runs `diag-*`, `solubility-*`,
`reduced-*` and `...-tol1e-6` are additions to the specification; none was used to choose the design.

## Range and method notes

- Water + ethyl acetate default set (data 273.35 to 343.55 K): the finishing column's lower stages run to 349.7 K, about 6 K
  above. The base plant already uses it to 372.75 K.
- `METHOD_SPLIT` on the decanter, as on the plant's extractor: by the plant's default set the returning ester layer would
  split. The column accepted it. At 1.6 and at 60 °C the column also warns `FEED_TWO_LIQUIDS`.
- The decanter block shows a duty of 11.8 kW that a real vessel would not have (0.7 % of the reboiler); it probably comes from
  the change of property set at its boundary.
- All other range warnings are the base run's.

## For the maintainer to decide

1. **Whether to keep this column as Lab's labelled addition.** It meets the product limits for 1.66 MW of reboiler heat, a
   condenser, a cooler, a 10-stage column and a decanter of 2 to 3 m³. It does not change the paper verdict (partial).
2. **Which decanter.** The separate, cooled one is recommended for its margin. The built-in one needs no cooler or second
   vessel but has almost no margin on water.

## Files

[results-chepta-73ed65a/](results-chepta-73ed65a/): request, output and summary of all 52 runs, failures included.
`run-manifest.json` lists commit, `local_changes: false`, hashes, codes and times (closed plant 24 s, every other run about 4 s
or less); `results.json` and `closed-vs-base.json` hold the tables' numbers. `build_requests.py` writes the requests, `run.sh`
runs them, `collect.py` checks the pin and rebuilds the JSON files. Engine findings, without the case:
[ENGINE_FINDINGS.md](ENGINE_FINDINGS.md).
