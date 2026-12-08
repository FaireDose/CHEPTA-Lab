# Lessons across the plants, by topic (generated; do not edit)

What Lab's plants taught, gathered across cases by topic. Each lesson links to its plant page, which keeps When / Do / Why / Check / Result, its source and the runs behind it. Reviewed guidance is a row whose review is recorded; every other line is an observation from Lab's runs, labelled with its status. [All topics](rules-readable.md)

| Kind | Rows | Reviewed guidance | Observations or leads |
|---|---|---|---|
| Plant lessons (Lab's runs) | 32 | 0 | 32 |
| Literature rules (topic pages) | 161 | 0 | 161 |

## Product grades (1)

- [Judge a product against a named grade impurity by impurity, with test methods, not by the published purity digit](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; lead, draft)

## Property selection and phase checks (3)

- [Once the recycles return wetter reflux, a second liquid forms in the acid-stripping column: allow two liquids](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [In a methanol loop, check the CO2 dissolved at 70 bar against measured solubility: the published 18.5 mol % is not physical](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [H2, CO, CO2 and N2 with methanol and water: use Peng-Robinson with fitted k_ij where no NRTL pairs exist](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)

## Column convergence and specifications (11)

- [Acid-stripping column of 8 stages: a reflux of 55,000 to 65,000 kg/h holds 0.005 % acid overhead](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Check that the published stream table meets its own limits before chasing them in the simulation](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; lead, draft)
- [Without acid, give the product column its purity, not the published flow, and allow time](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Product column with a trace of acetic acid: set the bottoms flow about 1 % below the published flow](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Product purity short in a closed plant: feed the product column its published inlet first to find where the gap is](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Wastewater column: raise the distillate a few per cent to strip the ethanol; the acid stays in the water](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Methanol column in the loop: give it the bottoms flow, not a purity, recovery or boil-up](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [Column feed with ppm of H2, CO or N2: on chepta 0.6.2 send the traces round the column; on 415da41 they can go through](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [Choose the methanol column's specification by the product flows and purities it gives, not by the setting's name](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [On chepta 415da41 (request M6 open): fix a condenser with little vapour in the recycle plant by its vapour share, not its temperature](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [A condenser with vapour and liquid distillates: where only one distillate exists, use a partial condenser and a flash at its temperature](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)

## Recycles and plant closure (9)

- [Close the ester plant on outlet purities, not on the published column settings](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Hold an excess reactant with no exit by a design specification on its feed, aimed at its limit in the product](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Never fix a product flow above what the fresh feeds can form, nor every outlet of a closed plant](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Tighten the tolerance from a saved answer; a loose one showed 99.673 % where the settled plant gives 99.109 %](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [The closed methanol plant matches Campos et al. 2022 at the column ends; compare the CO2 loop separately](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [On chepta 0.6.3 the methanol plant closes with the published condenser, column feed, bottoms flow and HE5 approach](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [Before claiming a speed-up, rerun the same input on the same machine; converged is not accepted](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [On chepta 0.6.3, PR + MHV1 runs this plant's flashes but not its enthalpy-specified units: report, do not work around](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; failed, draft)
- [Feed-effluent exchangers add cycles: choose tears that break every cycle, and give a slow loop more iterations](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)

## Exchangers and heat (4)

- [Keep the trace of acetic acid in every two-liquid unit; do not drop it to make the flash converge](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Pure acetic acid fed below its triple point: expect extrapolated acid data and a heater duty a few per cent high](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [When a paper's duty and its stream enthalpies disagree, run the exchanger on its inlet and see which one it supports](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)
- [Feed-effluent exchanger with a condensing hot side and a boiling cold side: specify a 2 K minimum approach, not the published outlets](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)

## Reactors (2)

- [Reactor-evaporator without a usable rate law: impose the conversion per pass from the streams; it does not set the product](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Boiling-water-cooled tubular reactor: the outlet hardly moves with U between 150 and 1000 W/m2/K; the published 155 lies in that range](plants/methanol-co2-campos-2022.md) (methanol-co2-campos-2022; worked, draft)

## Other units (2)

- [Extractor's mixed feed: an adiabatic mixer ran alone on chepta 0.6.2 but left too much vapour in the plant; keep it saturated liquid](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
- [Water wash without a printed stage count: use two isothermal equilibrium stages at the outlet temperature](plants/ethyl-acetate-piotrowski-2021.md) (ethyl-acetate-piotrowski-2021; worked, draft)
