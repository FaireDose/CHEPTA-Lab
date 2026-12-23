# Pass criteria for the four plants

**Status: approved by the maintainer** (decisions 1–4 confirmed in Lab's session on 2026-12-09; recorded
2026-12-12, section 3). Draft history: Written by the Lab coordinator (an AI session) on 2026-12-09, as the first item of Lab Turn 3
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
| Draft verdict on saved results | **complete by the maintainer's decisions on PR #54 (2026-12-22)**: HE1 and HE2 follow from the smaller CO2 recycle 39-REC and are tagged as explained ("i am ok that the HEs are tagged as solved"); the column reboiler stays outside ±10 % (+21.0 %), explained as the property model (about 5.9 MW, PR against the paper's NRTL in the column) plus the dissolved CO2 (about 4.0 MW), with about 1.4 MW not traced, tolerance unchanged, and the maintainer ruled that it meets criterion 2 ("ok, meets"). PR #54, results-chepta-939ec66/DUTIES.md. **Before that: partial until explained** (Lab Turn 5, 2026-12-12, PR #52): the reactor-outlet and duty checks, now done from the saved runs, find three duties outside ±10 % and not excused, on 0.6.4 and on CHEPTA main `939ec66` alike: column reboiler +21.0 %, HE1 −42.3 %, HE2 −28.9 %. Under decision 1 each is to be explained from the process logic. Everything else holds on `939ec66`: product +0.19 % and +0.039 points, water purity +0.015 points, reactor outlets within 2.2 %, the plant closed. **Earlier draft: complete** (product +0.16 % and +0.050 points on 0.6.4; the duty checks were pending) |

### Ethyl acetate (Piotrowski & Kubica 2021, design S2)

| Item | Criterion |
|---|---|
| Engine | chepta 0.6.4 (npm), run `new-plant-dsinit-dist260`; replayed unchanged on CHEPTA main `939ec66` with the same result (largest difference 2.4e-7; PR #55), so the verdict does not depend on the pin |
| Method | UNIQUAC, all six pairs fitted sets |
| Compared | product 16 flow (±2 %) and purity (±0.10 points, mass %); plant streams (±5 %); column and reactor duties (±10 %) |
| Imposed, not compared | reactor conversion; splitter flows 26 and 23; column 11 reflux 3 and distillate 260 kmol/h; column 15 bottoms purity; feeds at 15 C; ethanol feed. Following from the imposed distillate, so excused (the maintainer, 2026-12-22, PR #55): streams S14 and S15 (+12.2 %) and column 11's condenser (+12.2 %) and reboiler (−13.5 %), reported in every comparison |
| Not physical | none proposed. Column 11 alone, on the paper's inlet, gives 99.897 %, so the paper's 99.90 % is consistent at the unit level |
| Draft verdict on saved results | **released by the maintainer's decision (2026-12-22): counts as complete** (section 1). The maintainer's words: "check again that the simulation converges with the new addition and recycles work and mass balances closes. if all good than we release it". The condition was checked from the saved streams (PR #59): every column and the recycle loop converged, a restart at tolerance 1e-6 did not move the plant, 32,456.045 kg/h in and out. **What is released:** the plant with **Lab's finishing column**, 99.941 mass % ester and 0.019 % water at 12,437 kg/h (+0.02 %) on CHEPTA `73ed65a`. The column is Lab's addition, not in the paper. **The paper's own flowsheet still gives 99.561 %**, and the misses below stay reported. The extra ethanol follows from about 0.15 kmol/h fed beyond what reacts, which leaves only with the product and the wastewater; the paper's own table leaves about 0.2 kmol/h of ethanol unaccounted for. In a saved run at distillate 240 kmol/h all 28 streams are within ±5 % and the reactor is +8.0 % (`results-chepta-main-415da41/plant62-settled-ethanol6506`), so most of those misses follow from Lab's choice of 260. **Before the release: partial** (one pin, PR #55; the row's update accepted by the maintainer on 2026-12-22): criterion 1 holds; product flow +0.41 % (within), purity 99.5607 against 99.90 mass % (−0.34 points, outside). No product is lost (decision 4): the ester in the product is +0.06 %, and the excess is water and ethanol. Outside and counted: S12 and S13 +6.83 %, S21 +5.06 %, reactor +12.3 % (unexplained), column 15 condenser +14.4 %. Common cause: more ethanol circulates (S8 +35 %) with fresh ethanol equal. That cause is not isolated; the unchecked candidate is the extraction equilibrium. Tables: cases/ethyl-acetate-piotrowski-2021/results-chepta-939ec66/README.md. It can count as complete only by the maintainer's release decision |

### n-Butyl acetate (Al-Rabiah 2022)

| Item | Criterion |
|---|---|
| Engine | chepta 0.6.4 (npm); Lab Turn 5 draft verdict on CHEPTA commit 939ec66 (library "0.6.4", `local_changes: false`) |
| Method | NRTL, with the acetic acid vapour dimer **on** (the flowsheet cannot switch it off, BA-CR3; CHEPTA's acid pairs were fitted with it on). Fitted and databank sets, and three pairs estimated by Modified UNIFAC 2.0, among them acetic acid + n-butanol (BA-CR2, data task in CHEPTA's next turn). On 939ec66 that pair is fitted to Grob 2004 (`fitted-grob2004`, the default; known issue: wrong sign of H^E against Golikova 2023) |
| Compared | product stream 6 flow (±2 %) and ester purity (±0.10 points, mol %); acid in the product (wt %); wastewater water fraction (±0.005 mole fraction); recycle 12 (±5 %); major duties (±10 %) |
| Imposed, not compared | reactor R-101 (stream 4 equal to Table 7); T-102 bottoms 524.82 kmol/h; fresh butanol 100.931 kmol/h |
| Not physical | none proposed. The T-101 split is not reproducible in CHEPTA: the estimated acid + butanol maximum-boiling azeotrope, the acid dimer and the acid + ester pair. That is a property-data question, not a non-physical paper value. On 939ec66 the split is reproducible (80 stages, reflux 13.78), so no ruling is needed |
| Draft verdict on saved results | **released by the maintainer's decision on PR #51 (2026-12-22): counts as complete** (section 1, "A partial plant counts as complete only by the maintainer's explicit release decision"). The maintainer accepted T-101 at 80 stages with reflux 13.78 and T-102's water-recovery specification ("ok i accept the 80 stages"); the steam figure counts and is reported ("ok"): CHEPTA's four reboilers 35.5 MW against 27.3 MW of steam derived from Table 10 (+30 %), T-101 alone 27.7 MW; release ("can have a release"). The misses below stay reported. **Before that: partial, on criterion 2** (draft, Lab Turn 5, 2026-12-12, CHEPTA 939ec66 with acid + butanol `fitted-grob2004`; a worker session, not reviewed). Criterion 1 now holds without a stand-in: run h03 closed (`ok`, `done`, 40 passes, tears 8.56e-6 ≤ 1e-5, no `BALANCE` warning, all columns converged and specifications met). T-101 is rigorous (80 stages, reflux 13.78, boil-up 29.34, not paper values). Within: product flow −0.92 %, purity −0.02 points (mol %), E-101, E-102, T-101 and T-102 net duties (−4.0 to +5.7 %). Outside: wastewater water 0.981 against 0.995 (±0.005), recycle 12 −6.2 % (±5 %), T-103 net duty −34 % (±10 %), each explained in the case's COMPARISON.md, section 8. Acid in the product 0.54 against 0.51 wt % (no tolerance set). New imposed quantity: T-102 water recovery 0.999. Earlier (0.6.4, 2026-12-08): closed at the unit level; c03a used a stand-in |

### Ethylene glycol (Shehata et al. 2024)

| Item | Criterion |
|---|---|
| Engine | **CHEPTA main `abe544f566db0688fee503c587bfe22116044b91`**, built from source: `which.engine.commit` equal to it and `which.engine.local_changes: false`. The library reports "0.6.4", which is not the pin. **Lenient range mode only:** proposal 0033 is refused in strict mode (OUT_OF_RANGE), so the compared run is lenient, with `rangeMode` recorded |
| Method | Wilson for the whole plant. Five pairs estimated by Modified UNIFAC 2.0, listed in the case. Units above ethylene oxide's critical temperature use proposal 0033 (accepted 2026-12-09), with its warning listed |
| Compared | MEG product (side draw) flow 1,113 kmol/h (±2 %) and purity (±0.10 points, mol %); water removed by the three effects 2,885 kmol/h (±5 %); WATER REC (±5 %); dehydration distillate (±5 %); evaporator duty Q1+Q2+Q3 against 17,757 kW (Table 8) and the other Table 8 duties (±10 %) |
| Imposed, not compared | reactor conversions; each effect set by its Table 3 vapour flow; the dehydration tower's condenser duty; MEG column condenser duty, distillate and MEG in the bottoms |
| Not physical (proposed) | Table 3's heavy product (20.43 kmol/h with 0.472 MEG): infeasible by mass balance, since the feed carries 19.94 kmol/h of DEG + TEG. It is compared by balance, not by its printed flow. The text's E-100 duty "4.446 MW" is a typo for Table 8's 44.46 MW: Table 8 is used |
| Draft verdict | **complete by the maintainer's rulings and decision 4** (recorded 2026-12-12 as an AI coordinator's reading; the maintainer confirmed it on 2026-12-23: "yes, update both records"): w01-r2's MEG purity 0.99961 against 0.9977 is on the purer side and its MEG flow is −0.13 % (within ±2 %), so purity counts as met; with purities met, E-100 and the reactor are accepted as a problem in the paper (explained by stream 3's phase at the paper's own state); the chiller and E-102 are within tolerance from the paper's states (−1.2 %, −3.0 %) and the plant's misses are explained; the purge is a labelled model addition. Replayed unchanged on CHEPTA main `939ec66` (Lab Turn 5, PR #52): every number identical. **Earlier: partial** (PR #49): the whole plant closes on `abe544f`. Criterion 1 is met in runs w01-r2 and w03-r2, read from CHEPTA's summary: commit abe544f, `local_changes: false`, databank hash 40e86661e135e4f8. Products, water and evaporators are within tolerance. Item 2 fails on major duties: E-100 is +25 % and the reactor +31 %, because 12 % of stream 3 is vapour in CHEPTA (the two together are +8-9 %). The chiller E-101 is +14 % and E-102 is −10.4 %. **The maintainer's rulings (2026-12-09, in Lab's session):** (1) E-100 and the reactor are compared against duties computed from Table 3's mass balance, not Table 8's printed values; (2) if the purities are met, larger heat-exchanger duties are accepted as a problem in the paper, each explained; (3) the MEG column compared is the one in the paper's process description (Fig. 5's MEG at the top is probably only the column icon). Still open (Lab recommends yes to all three): E-100 and Q-100 judged as a pair as well as each alone; the chiller's vapour inlet accepted if it follows from the paper's own T and P with CHEPTA's model; the 1 kmol/h purge accepted as a labelled model addition once its cause and effect are shown |

## 3. Questions

**Answered by CHEPTA's coordinator (2026-12-09):** the convergence items (now criterion 1 as written) and the pin
record (full commit, `local_changes: false`, input and databank hashes). It confirmed the method assignments, which
match CHEPTA's decisions. It noted that the tolerances, the "not physical" rule and the stand-in rule are the
maintainer's.

**Maintainer's decisions, given in CHEPTA's session (2026-12-09) and passed on by CHEPTA's coordinator, then
confirmed by the maintainer in Lab's session on 2026-12-09 (decision 4 added there). They apply:**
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
4. **A purer product counts as met only if its flow is also within tolerance** (the maintainer, Lab's session,
   2026-12-09: "ok i accept a purer product but we need to look also at the flowrates. if they are similar ok, but in
   general, in all cases, if this flowrate it is much smaller this can show a problem somewhere else, for example we
   lost some of this product with high purity in another stream"). In every case, a product flow much smaller than
   the paper's is a signal that product is lost elsewhere, and is explained.

**The questions as they were asked:**
1. Are the default tolerances acceptable? They are ±2 % product flow, ±0.10 points purity, ±5 % other streams,
   ±10 % major duties and ±3 K.
2. Do you accept the "not physical" rule and the two proposed rulings: methanol's 18.5 % CO2, and ethylene glycol's
   heavy product?
3. Do you agree that a stand-in for a paper-simulated unit makes a plant partial?
