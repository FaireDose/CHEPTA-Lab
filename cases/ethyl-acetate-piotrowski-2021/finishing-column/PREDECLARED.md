# Ethyl acetate: finishing column with a decanter (Lab's addition), specification fixed before any run

Lab Turn 7, 2026-12-22. Written by the Lab coordinator (an AI session) before any run. Not reviewed by a person.

**The maintainer's decision (2026-12-22): "for ethyl acetate we do only the decanter".** So: no rerun at 240 kmol/h, no
change of the wastewater limit, no colder extraction. Every setting of the plant stays as in the base run.

**This column is Lab's addition.** The paper has no such unit. The paper comparison stays the base run's (partial), whatever
this gives. Results are labelled "with Lab's finishing column".

## Base

`results-chepta-73ed65a/new-plant-dsinit-dist260`, CHEPTA `73ed65a2c46416a53b86f3cba59f10456d488d5a`. Its product, stream 16:
12,485 kg/h, 99.561 mass % ethyl acetate, 0.399 % water (49.8 kg/h), 0.040 % ethanol (5.0 kg/h), 75.5 °C, 100 kPa, liquid.

## The column

| Item | Value | Why |
|---|---|---|
| Feed | stream 16, as it leaves column 11 | the wet product |
| Stages | 10 theoretical, decanter (stage 1) and reboiler included | Lab choice |
| Feed stage | 2, the first below the decanter | the feed is already nearly dry ester: all stages below it strip water |
| Pressure | 100 kPa, no pressure drop | as the plant's other columns |
| Top | condenser `"decanter"`, `phases: "VLL"`, `reflux_liquid` `"light"` | the ester layer returns, the water layer leaves |
| Specification | boil-up ratio (the decanter leaves one free) | scan 0.2, 0.3, 0.4, 0.5, 0.7, 1.0 (molar, vapour/bottoms) |
| Bottoms | the final product | dry ethyl acetate |
| Water layer | to column 15, mixed with extract 20 before HTXR19 | recovers the ester and ethanol dissolved in it |

**Chosen boil-up:** the smallest of the scan whose bottoms meet **at least 99.90 mass % ethyl acetate and at most 0.03 mass %
water** (the paper's product limits). If none does, report that and stop there; do not add stages or change the plant to
make it work.

## Order of runs

1. The column alone on stream 16: the scan, then the choice.
2. The closed plant with the chosen column and the water layer returned to column 15.
3. If the closed plant does not converge after ordinary solver starts: the same plant with the water layer leaving as its
   own stream, reported as **not integrated**, with the ester and ethanol lost in it.
4. Check of the phase split, column alone: a total condenser, the condensate cooled to 40 °C into a separate decanter
   with the property sets the extractor uses, the ester layer returned, the same boil-up. Column results from the two must
   lead to the same conclusion on purity, or the difference is reported as the main uncertainty.
5. Sensitivities on the column alone, no verdict: 6, 15 and 20 stages.

## To report

- Product: flow, ester, water and ethanol against 12,434 kg/h, 99.90 %, 0.03 % and 0.04 %. By the maintainer's decision 4 a purer
  product counts only if its flow is within ±5 %.
- Ethyl acetate and ethanol in the water layer, the wastewater and the product, in kg/h: what is lost, if anything.
- What moved in the rest of the plant against the base run (streams 5, 8, 12, 20, 21, 25; reactor, column 11 and column 15 duties).
- Condenser and reboiler duty, and their share of the two existing columns' reboilers.
- **The decanter's size**, which the maintainer asked about: volume flow of each layer, and the size from CHEPTA's
  `sizeDecanter` (docs/models/sizing.md) beside the volume for 10 minutes' residence.
- The water content of both layers at the decanter's temperature against measured solubilities where Lab or CHEPTA holds them,
  and which property set gave them.

## Expected before the run (the coordinator's hand estimates)

- Purity about 99.9 to 99.96 %; ethanol sets the ceiling. Reboiler under 1 MW. Decanter 1 to 3 m³.
- The plant feeds about 0.15 kmol/h more ethanol than it uses, and only the product and the wastewater carry it out. Ethanol
  taken by the water layer returns to the loop, so the product's ethanol stays near 5 kg/h (at the 0.04 % limit) and more
  ethanol may circulate. This is the likeliest cause if the closed plant does not converge.
