# Ethylene glycol (Shehata et al. 2024, direct hydration): Table 3 baseline; 75 % water removal as a sensitivity

**Disposition (Turn 1, 2026-12-08): Table 3 baseline reproduced unit by unit on chepta 0.6.4; plant not closed; the
plant close depends on engine work** (requests R2 and R3 below). A justified stop, not a reproduced plant. Pull request
[#46](https://github.com/FaireDose/CHEPTA-Lab/pull/46) (draft, stacked on #43, branch-pinned 0.6.4) awaits its AI
review and the person's spot check. The 49 runs made before the rule-A stop (TEG as local user data) stay quarantined
and void. The case record owns the
result: [cases/ethylene-glycol-shehata-2024/](../../cases/ethylene-glycol-shehata-2024/README.md).

## The plant in ordinary words

Ethylene oxide and a large excess of water react to monoethylene glycol (MEG), with diethylene and triethylene glycol
(DEG, TEG) as by-products. The dilute reactor outlet (stream 4) enters the **first** of three evaporators at falling
pressure (1600, 804.5, 400 kPa); the concentrated liquid (stream 1) leaves the **third** and feeds a vacuum
dehydration tower, then a vacuum MEG column that separates MEG from DEG + TEG. Water from the evaporators and from the
dehydration tower is combined (WATER REC), chilled, pumped and recycled to the reactor.

## The boundary (the maintainer, 2026-12-08)

- **Table 3 is the reproducible baseline.** The three effects remove about **2,885 of 9,683 kmol/h water (29.8 %)**.
- The text's "about 75 %" is a **sensitivity case**, run only if informative and only after the baseline; it does not
  hold up the baseline disposition.
- Keep **section** water removal (the three effects) apart from the **total** water recycled (WATER REC, which also
  collects the dehydration tower's water).
- Utilities: compare the evaporators with the text's 17.8 MW (= Q1 + Q2 + Q3 = 17,757 kW from Table 8; heat passed
  between effects is not purchased steam twice) and every duty with **Table 8**.
- Earlier decisions (2026-12-01): units the paper runs at 199–203 C run at 195 C (below ethylene oxide's critical
  temperature in CHEPTA), recorded as an adjustment; Wilson for the whole plant.

## Turn 1 outcome

**Rule A is met.** TEG is released in 0.6.4 (ChemSep records; vapour pressure 265.95–731.02 K, covering every unit).
Every pair exists with Wilson: five fitted or databank sets (water with MEG, DEG and TEG, the last with CHEPTA's
quality warning; EO + water; MEG + DEG) and five estimated by Modified UNIFAC 2.0 (EO with MEG, DEG and TEG;
MEG + TEG; DEG + TEG, the last two used 55–60 K below their fit points in the MEG column). No unit is stopped by TEG.

**Units on the paper's inlets (all Wilson):**

| Unit | Paper (Table 3 / Table 8) | CHEPTA | Deviation | Imposed or predicted |
|---|---:|---:|---:|---|
| Reactor outlet stream 4 | Table 3 | equal by construction | — | conversions **imposed**; 195 C cap (adjustment) |
| Reactor duty | −32.9 MW | −40.5 MW | +23 % (more heat removed) | predicted; CHEPTA puts 10 % of the EO-rich feed in the vapour |
| Feed heater E-100 | 44.46 MW (Table 8; the text says 4.446) | 51.8 MW | +16.5 % | predicted; supports Table 8 over the text |
| Water removed by the three effects | 2,885 kmol/h (29.8 %) | 2,875 kmol/h (29.7 %) | −0.3 % | each effect **set by its Table 3 vapour flow** |
| Evaporator duty Q1+Q2+Q3 | 17,757 kW (text: 17.8 MW) | 19,336 kW | +8.9 % | predicted; per effect −17.6, +75, +4.9 % |
| Effect temperatures | EVA_2 175 C, EVA_3 150 C; EVA_1 at 1600 kPa | 174.4 C, 148.7 C; EVA_1 needs 1453 kPa at 195 C | −0.6, −1.3 K | predicted |
| Dehydration tower distillate | 6,802 kmol/h | 6,801 kmol/h | −0.01 % | predicted |
| Dehydration reboiler (at the paper's condenser duty) | 94,108 kW | 94,772 kW | +0.7 % | condenser duty **imposed** |
| MEG product (side draw) | 1,113 kmol/h | 1,107.99 kmol/h | −0.45 % | predicted |
| MEG purity (wt %) | — | 99.951 (water 0.004, DEG 0.045) | — | predicted; meets a polyester-grade water limit the paper's own product (0.067 wt % water) does not |
| MEG column reboiler | Table 8 | — | +0.7 % | predicted |

At the paper's effect temperatures CHEPTA vaporises 75–145 % more; a limiting case (stream 6 without its ethylene
oxide is all liquid at 175 C) shows that dissolved EO causes it, so each effect is set by its vapour flow. Table 3's
heavy product (20.43 kmol/h with 0.472 MEG) is infeasible by mass balance: the feed carries 19.94 kmol/h of DEG + TEG.

**Plant: not closed in four attempts** (three allowed, a fourth on the coordinator's decision). The recycle loop was
contracting each time; a column failed. p01 and p02: a specification error (MEG had only fixed-rate exits and built up
in the recycle). p03: the MEG column's free side draw was refused inside the loop (request R3). p04 (tower bottoms
free, side draw fixed): the MEG column's bubble-point start met ethylene oxide at 469.03 K, above its critical
temperature in CHEPTA (request R2); CHEPTA also warned that the fixed side draw exceeded the liquid reaching its stage.
Which cause dominates was not tested. A 1 kmol/h loop purge is a labelled model addition. The 75 % sensitivity was
not run.

**Engine requests written in the case, not sent:** R1 (a bubble-point or P + VF search fails when DEG or TEG is listed,
even at zero flow, above about 800 kPa), R2 (EO above its critical temperature in a liquid), R3 (a free side draw with
a product specification inside a loop). Lab's alternatives today: give temperatures, the 195 C cap, a fixed side draw.

## Evidence, one link deeper

- [Case README](../../cases/ethylene-glycol-shehata-2024/README.md), [stream audit](../../cases/ethylene-glycol-shehata-2024/STREAM_AUDIT.md),
  [dataset table](../../cases/ethylene-glycol-shehata-2024/DATASET_TABLE.md)
- Review of the dataset table: [eg-dataset-table-review.md](../../dataset/reviews/eg-dataset-table-review.md)
- Plant lessons: [run log page](../../dataset/index/plants/ethylene-glycol-shehata-2024.md); in PR #46:
  `RULE_A.md`, `COMPARISON.md`, `CHEPTA_REQUESTS_0.6.4.md`, `chepta-0.6.4/results/`, and the rows
  `section-vs-total-water`, `effects-set-by-vapour-flow`, `meg-column-side-draw-grade`, `plant-loop-component-exits`,
  `plant-attempt-4-meg-column-eo-start`.
