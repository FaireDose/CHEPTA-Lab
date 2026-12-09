# Pass criteria for the four plants (DRAFT for review)

**Status: draft.** Written by the Lab coordinator (an AI session) on 2026-12-09, as the first item of Lab Turn 3
(CHEPTA decision 2026-12-09-01, section 6). Next steps:
1. CHEPTA's coordinator reviews the engine items: method, pin and solver states.
2. The maintainer approves or changes it.
3. Only then does it apply, and only then is the fifth case run.

Nothing here is a review by a person. The fifth case's own criterion is private to Lab and not in this file.

## 1. The general rule

### What counts as "complete"

A plant is **complete** when all four of these hold:

1. **Closed.** One whole-plant run on the pinned engine:
   - outcome `ok`;
   - every recycle tear converged below CHEPTA's tolerance;
   - every design specification met;
   - the overall component balance closed within CHEPTA's balance check.

   A run that stopped on its time limit, a `not_converged` run, or a run with a **stand-in** for a unit the paper
   simulates does not count.
2. **Every compared quantity** (section 2, per plant) is **within its tolerance**, or is excused by a recorded
   "not physical" ruling (section 1.4).
3. **The imposed quantities are listed**, and no compared quantity is itself imposed. A quantity given to CHEPTA from
   the paper (a conversion, a column specification equal to a paper flow) is not agreement, and is not counted in
   item 2.
4. **The adjustments are documented.** Every deviation from the paper's settings is in the case's adjustment table,
   with its reason and its runs (solving-simulations skill).

### What counts as "partial"

A plant is **partial** if any of these four fails. The disposition says which item fails and why.

- A partial plant counts as complete **only by the maintainer's explicit release decision** (CHEPTA decision
  2026-12-09-01, section 1).
- A correctly parked investigation is not a complete plant by itself.

### Default tolerances

These apply unless a plant's section says otherwise. They reflect the uncertainty of the property models, not the
paper's printed digits.

| Quantity | Tolerance | Why |
|---|---|---|
| Main product flow | ±2 % | phase-equilibrium differences between simulators move product flows by about 1 % in Lab's cases |
| Main product purity (≥ 99 %) | ±0.10 percentage points, in the basis the paper prints (mol % or mass %) | stricter would test the last digit of another simulator's model |
| Product purity against a named grade | each impurity at or below the grade limit | only where the maintainer names a grade; otherwise "paper reproduction only" |
| Other key stream flows (recycles, by-products, wastewater) | ±5 % | — |
| Major duties (reactor, reboilers, evaporators, the largest exchangers) | ±10 % | duties follow vaporization, which differs most between models |
| Temperatures | ±3 K | — |
| Pressures | as specified | pressures are inputs |

### A paper value that is not physical

A printed value is **not physical** when it contradicts one of:
- the paper's own mass or energy balance, or
- independent measured data at the same conditions, cited with a locator.

When that happens:
- **Record it** in the case's comparison, with the evidence. It becomes "not physical" only once the maintainer
  accepts it; until then, "proposed".
- **Exclude it from the tolerance test.**
- **Quantities that follow from it** (a recycle, a compressor, an exchanger) are compared by direction and
  explanation, not by tolerance. The list of those quantities is written down.
- **A disagreement with another simulator alone is not enough.** "Our model differs" does not make the paper
  non-physical.

**The test case, methanol.** The paper's high-pressure flash liquid holds 18.5 mol % CO2. CHEPTA gives about 3.4 %,
and measured CO2 solubility in methanol + water near those conditions supports CHEPTA's direction (case README and
methanol lesson `lesson-dissolved-co2-sets-co2-recycle-c1`). Under this rule:
- the 18.5 % is excluded;
- the quantities that follow from it are explained, not tolerance-tested: recycle 39-REC, CO2 compression CP1–CP3,
  and exchangers HE4–HE7.

### Property method, pin and record

- **One property method per plant**, chosen for CHEPTA (rule E), named below.
- **The engine is named exactly:** the npm version, or the CHEPTA commit for a build from source.
- **The compared run must be reproducible** from its saved request on that engine.
- **The CHEPTA warnings attached to the result are listed**: extrapolations, estimated pairs, the proposal 0033
  warning.

## 2. Per plant

### Methanol (Campos et al. 2022)

| Item | Criterion |
|---|---|
| Engine | chepta 0.6.4 (npm), replay of run `plant-pr-B4581` |
| Method | Peng–Robinson with CHEPTA's k_ij everywhere (the paper: PR in the reactors, NRTL2 elsewhere) |
| Compared | product 31-MEOH flow (±2 %) and purity (±0.10 points, mol %); water 30-WATER purity (±0.10 points); reactor outlet flows (±5 %); major duties (±10 %) except those excused below |
| Imposed, not compared | 30-WATER flow 4,581 kmol/h (column specification); HE5 at a 2 K minimum approach |
| Not physical (proposed) | the 18.5 mol % CO2 in the high-pressure flash liquid. Explained, not tolerance-tested: 39-REC, CP1–CP3, HE4–HE7 |
| Draft verdict on saved results | **complete**: product +0.16 % and +0.050 points; water purity +0.015 points; the plant is closed. The reactor-outlet and duty checks are to be confirmed from the saved run when this is approved |

### Ethyl acetate (Piotrowski & Kubica 2021, design S2)

| Item | Criterion |
|---|---|
| Engine | chepta 0.6.4 (npm), run `new-plant-dsinit-dist260` |
| Method | UNIQUAC, all six pairs fitted sets |
| Compared | product 16 flow (±2 %) and purity (±0.10 points, mass %); plant streams (±5 %); column and reactor duties (±10 %) |
| Imposed, not compared | reactor conversion; splitter flows 26 and 23; column 11 reflux 3 and distillate 260 kmol/h; column 15 bottoms purity; feeds at 15 C; ethanol feed |
| Not physical | none proposed. Column 11 alone, on the paper's inlet, gives 99.897 %, so the paper's 99.90 % is consistent at the unit level |
| Draft verdict on saved results | **partial**: purity 99.5607 against 99.90 mass % (−0.34 points) on 0.6.4; the gap is located upstream, in the extraction and ethanol balance. Plant-wide streams are within −1.2 to +6.5 % on the settled 0.6.2 plant (the largest deviations exceed ±5 %). It can count as complete only by the maintainer's release decision |

### n-Butyl acetate (Al-Rabiah 2022)

| Item | Criterion |
|---|---|
| Engine | chepta 0.6.4 (npm) |
| Method | NRTL. Fitted and databank sets, and three pairs estimated by Modified UNIFAC 2.0, among them acetic acid + n-butanol (BA-CR2, data task in CHEPTA's next turn) |
| Compared | product stream 6 flow (±2 %) and ester purity (±0.10 points, mol %); acid in the product (wt %); wastewater water fraction (±0.005 mole fraction); recycle 12 (±5 %); major duties (±10 %) |
| Imposed, not compared | reactor R-101 (stream 4 equal to Table 7); T-102 bottoms 524.82 kmol/h; fresh butanol 100.931 kmol/h |
| Not physical | none proposed. The T-101 split is not reproducible in CHEPTA: the estimated acid + butanol maximum-boiling azeotrope, the acid dimer and the acid + ester pair. That is a property-data question, not a non-physical paper value |
| Draft verdict on saved results | **partial**: closed at the unit level (the maintainer, 2026-12-08). The only closed whole plant (c03a) uses a stand-in for T-101, so criterion 1 fails. Revisit after BA-CR2's fit |

### Ethylene glycol (Shehata et al. 2024)

| Item | Criterion |
|---|---|
| Engine | **CHEPTA main `abe544f`** (built from source; the library reports "0.6.4"; the commit is recorded) |
| Method | Wilson for the whole plant. Five pairs estimated by Modified UNIFAC 2.0, listed in the case. Units above ethylene oxide's critical temperature use proposal 0033 (accepted 2026-12-09), with its warning listed |
| Compared | MEG product (side draw) flow 1,113 kmol/h (±2 %) and purity (±0.10 points, mol %); water removed by the three effects 2,885 kmol/h (±5 %); WATER REC (±5 %); dehydration distillate (±5 %); evaporator duty Q1+Q2+Q3 against 17,757 kW (Table 8) and the other Table 8 duties (±10 %) |
| Imposed, not compared | reactor conversions; each effect set by its Table 3 vapour flow; the dehydration tower's condenser duty; MEG column condenser duty, distillate and MEG in the bottoms |
| Not physical (proposed) | Table 3's heavy product (20.43 kmol/h with 0.472 MEG): infeasible by mass balance, since the feed carries 19.94 kmol/h of DEG + TEG. It is compared by balance, not by its printed flow. The text's E-100 duty "4.446 MW" is a typo for Table 8's 44.46 MW: Table 8 is used |
| Draft verdict | **open**: the plant run on `abe544f` is the first Turn 3 work. The 195 °C cap is lifted. Units on the paper's inlets already meet most items on 0.6.4; the reactor duty +23 % and E-100 +16.5 % are outside ±10 % and need an explanation or a ruling |

## 3. Questions for the reviewers

**For CHEPTA's coordinator** (engine items):
1. Are the convergence items right for each pin? These are: outcome `ok`, tears below tolerance, design
   specifications met, and CHEPTA's balance check.
2. Is `abe544f` built from source the right pin for ethylene glycol, recorded with `which.engine.commit`?

**For the maintainer:**
1. Are the default tolerances acceptable? They are ±2 % product flow, ±0.10 points purity, ±5 % other streams,
   ±10 % major duties and ±3 K.
2. Do you accept the "not physical" rule and the two proposed rulings: methanol's 18.5 % CO2, and ethylene glycol's
   heavy product?
3. Do you agree that a stand-in for a paper-simulated unit makes a plant partial?
