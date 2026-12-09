# Pass criteria for the four plants

**Status: approved by the maintainer on 2026-12-09, in Lab's session** (decisions in section 3). Written by the Lab coordinator (an AI session) on 2026-12-09, as the first item of Lab Turn 3
(CHEPTA decision 2026-12-09-01, section 6). Steps:
1. CHEPTA's coordinator reviews the engine items: method, pin and solver states. **Done on 2026-12-09**, checked
   against the code on `abe544f`. Its points are folded in below: criterion 1, the record, the ethylene glycol and
   butyl acetate rows, and the ethyl acetate pin.
2. The maintainer approves or changes it. **Decisions given in CHEPTA's session on 2026-12-09 and passed on by
   CHEPTA's coordinator** (section 3). Lab records them as the maintainer's once the maintainer confirms them in
   Lab's session.
3. Only then does it apply, and only then is the fifth case run.

Nothing here is a review by a person. The fifth case's own criterion is private to Lab and not in this file.

## 1. The general rule

### What counts as "complete"

A plant is **complete** when all four of these hold:

1. **Closed.** One whole-plant run on the pinned engine. Read from CHEPTA's own result fields (engine review,
   2026-12-09):
   - **Outcome.** `outcome: "ok"` and `status: "done"`. Every other outcome fails: `not_converged`, `out_of_time`,
     `invalid_input` (including OUT_OF_RANGE), `missing_data`, `unsupported`, `cancelled`, `error`.
   - **Balance.** `balance.warnings` holds **no entry with `code: "BALANCE"`** ("This answer is not a steady state of
     the plant"), at the default `balance_tolerance` of 1e-4 of the fresh feed. In lenient range mode an unbalanced
     run can still return `ok`, so `ok` alone is not enough. A request that raises `solver.balanceTolerance` above
     1e-4 does not count as closed.
   - **Tears.** For every `loops[]` entry, `last_change` ≤ `tolerance` (solver default 1e-8). A loosened
     `solver.tolerance` is allowed only as a documented adjustment, and the balance condition still holds.
     `loops[].safeguards` (damping and similar) and the clipping of negligible negatives are listed, not blocking.
   - **Specifications.** Every `design_specs[].met`, every `columns[id].specifications[].met` and every
     `columns[id].converged` is true. A design specification with its own tolerance (`tolerance_default: false`) is
     listed as an adjustment. A design specification that carries a warning is listed; it is still decided by `met`.
   - **No stand-in** for a unit the paper simulates.
   - **Warnings that do not block** but are listed with the result:
     - range extrapolations (`range_warnings`; lenient mode, with `rangeMode` recorded);
     - estimated pairs and parameter sets (`qualifications`);
     - the proposal 0033 warning;
     - `other_warnings`.

     If a compared quantity depends on one of these and misses its tolerance, the warning goes into that quantity's
     explanation. It does not change the verdict by itself.
2. **Every compared quantity** (section 2, per plant) is **within its tolerance**, or is excused by a recorded
   "not physical" ruling (see "A paper value that is not physical" below).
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
| Main product purity (≥ 99 %) | ±0.10 percentage points, in the basis the paper prints (mol % or mass %). **A purer product is met only if its flow is within tolerance** (section 3, decision 4) | stricter would test the last digit of another simulator's model |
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
- **The engine is named exactly.**
  - For npm, the version: `which.engine.commit` is always `null` for an npm install.
  - For a build from source, the full CHEPTA commit with `which.engine.local_changes: false`. A `null` commit means
    the run did not come from CHEPTA's own clone, so the pin is not shown. `library: "0.6.4"` is not the pin.
- **The reproduction record** of each compared run is the engine plus `which.input_hash` and
  `which.databank_hash`, saved with the run.
- **The compared request is kept public, as a single file.** At the release closeout CHEPTA replays each plant's
  compared request on the release-candidate commit, with no new tuning. For the three 0.6.4 plants, that replay
  reports any change from R1 (bubble and dew brackets taken only from the components present).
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
| Draft verdict on saved results | **partial**: purity 99.5607 against 99.90 mass % (−0.34 points) on 0.6.4; the gap is located upstream, in the extraction and ethanol balance. **To do before approval:** take the plant-wide stream and duty comparison from the 0.6.4 compared run (one pin). The figures in the plant brief (−1.2 to +6.5 %) come from the settled 0.6.2 plant. It can count as complete only by the maintainer's release decision |

### n-Butyl acetate (Al-Rabiah 2022)

| Item | Criterion |
|---|---|
| Engine | chepta 0.6.4 (npm) |
| Method | NRTL, with the acetic acid vapour dimer **on** (the flowsheet cannot switch it off, BA-CR3; CHEPTA's acid pairs were fitted with it on). Fitted and databank sets, and three pairs estimated by Modified UNIFAC 2.0, among them acetic acid + n-butanol (BA-CR2, data task in CHEPTA's next turn) |
| Compared | product stream 6 flow (±2 %) and ester purity (±0.10 points, mol %); acid in the product (wt %); wastewater water fraction (±0.005 mole fraction); recycle 12 (±5 %); major duties (±10 %) |
| Imposed, not compared | reactor R-101 (stream 4 equal to Table 7); T-102 bottoms 524.82 kmol/h; fresh butanol 100.931 kmol/h |
| Not physical | none proposed. The T-101 split is not reproducible in CHEPTA: the estimated acid + butanol maximum-boiling azeotrope, the acid dimer and the acid + ester pair. That is a property-data question, not a non-physical paper value |
| Draft verdict on saved results | **partial**: closed at the unit level (the maintainer, 2026-12-08). The only closed whole plant (c03a) uses a stand-in for T-101, so criterion 1 fails. Revisit after BA-CR2's fit |

### Ethylene glycol (Shehata et al. 2024)

| Item | Criterion |
|---|---|
| Engine | **CHEPTA main `abe544f566db0688fee503c587bfe22116044b91`**, built from source: `which.engine.commit` equal to it and `which.engine.local_changes: false`. The library reports "0.6.4", which is not the pin. **Lenient range mode only:** proposal 0033 is refused in strict mode (OUT_OF_RANGE), so the compared run is lenient, with `rangeMode` recorded |
| Method | Wilson for the whole plant. Five pairs estimated by Modified UNIFAC 2.0, listed in the case. Units above ethylene oxide's critical temperature use proposal 0033 (accepted 2026-12-09), with its warning listed |
| Compared | MEG product (side draw) flow 1,113 kmol/h (±2 %) and purity (±0.10 points, mol %); water removed by the three effects 2,885 kmol/h (±5 %); WATER REC (±5 %); dehydration distillate (±5 %); evaporator duty Q1+Q2+Q3 against 17,757 kW (Table 8) and the other Table 8 duties (±10 %) |
| Imposed, not compared | reactor conversions; each effect set by its Table 3 vapour flow; the dehydration tower's condenser duty; MEG column condenser duty, distillate and MEG in the bottoms |
| Not physical (proposed) | Table 3's heavy product (20.43 kmol/h with 0.472 MEG): infeasible by mass balance, since the feed carries 19.94 kmol/h of DEG + TEG. It is compared by balance, not by its printed flow. The text's E-100 duty "4.446 MW" is a typo for Table 8's 44.46 MW: Table 8 is used |
| Verdict | **complete, by the maintainer's rulings of 2026-12-09** (PR #49). **Closed:** criterion 1 is met in run w01-r2, read from CHEPTA's summary: commit abe544f, `local_changes: false`, databank hash 40e86661e135e4f8. **MEG:** the compared column is the side-draw column of the process description (p.8, "withdrawn as a side stream"). Purity is 0.99961 against 0.9977, purer, so met by decision 4. The flow is checked: 1,111.5 kmol/h, −0.13 %. The cause of the higher purity is Lab's 5 kmol/h top stream. **Duties against Table 3's own mass balance (ruling 1):** the chiller E-101 is −1.2 % and E-102 −3.0 % from the paper's states. E-100 is +24.5 % and the reactor −30.5 % because Table 8 disagrees with Table 3: CHEPTA gives stream 3 VF 0.12, and the paper states no phase. The pair is +7.5 % (plant +8.0 %). Ruling 2 accepts these as a problem in the paper, each explained. **The plant run's cooler misses** come from Lab's single-pressure dehydration column (distillate 59.3 °C against 50.7 °C) and from the composition of the EVA_1 vapour. **Purge:** 1 kmol/h, mostly water, labelled a model addition. It changes MEG by 0.0002 %. A closure without it was not tried |

## 3. Questions

**Answered by CHEPTA's coordinator (2026-12-09):** the convergence items (now criterion 1 as written) and the pin
record (full commit, `local_changes: false`, input and databank hashes). It confirmed the method assignments, which
match CHEPTA's decisions. It noted that the tolerances, the "not physical" rule and the stand-in rule are the
maintainer's.

**The maintainer's decisions.** Given in CHEPTA's session and passed on by CHEPTA's coordinator; **confirmed by the
maintainer in Lab's session, 2026-12-09:**
1. **Tolerances are accepted as a starting point.** A quantity outside its tolerance is the start of an
   explanation, not the verdict. Do not loosen the tolerance. Go deeper with the skills (especially
   developing-process-options) and reason it out from the process logic. Possible causes:
   - the paper used another thermodynamic model or other fitted pairs;
   - the paper has a mistake;
   - the difference follows from another one. The maintainer's example: less CO2 dissolved means less gas
     compressed, so the compressor flows and duties must differ a lot.

   Each miss is reported with that reasoning.
2. **The "not physical" rule is accepted, with one addition.** An excluded value leaves the tolerance test but
   stays monitored. It is reported in every comparison, together with the quantities that follow from it and the
   reasoning.
3. **A stand-in for a unit the paper simulates makes the plant partial:** agreed.
4. **A purer product counts as met, if its flow is also checked** (the maintainer, 2026-12-09, in Lab's session). A
   main product purer than the paper's meets the purity item. Its flow must then also be within tolerance. In every
   plant, a product flow much smaller than the paper's is a sign of a problem elsewhere: for example, some of the
   high-purity product is lost into another stream. Find where the product went before accepting the purity.

**The questions as they were asked:**
1. Are the default tolerances acceptable? They are ±2 % product flow, ±0.10 points purity, ±5 % other streams,
   ±10 % major duties and ±3 K.
2. Do you accept the "not physical" rule and the two proposed rulings: methanol's 18.5 % CO2, and ethylene glycol's
   heavy product?
3. Do you agree that a stand-in for a paper-simulated unit makes a plant partial?
