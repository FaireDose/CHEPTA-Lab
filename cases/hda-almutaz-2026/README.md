# HDA of toluene with membrane hydrogen recovery (Almutaz & Al-Rabiah 2026)

## In one look

| | |
|---|---|
| Source | Almutaz, M.I.; Al-Rabiah, A.A. "Improving Hydrogen Recovery in the Toluene Hydrodealkylation Process for Benzene Production through Membrane Technology", *Processes* 14(23) 3786, doi:10.3390/pr14233786, CC BY 4.0; Supplementary File S1 (Tables S1-S5). Copies in `source/` (see `source/SOURCE.md`) |
| What the paper simulated | CHEMCAD 8.2, SRK: conventional HDA plant (Fig. 1) and the retrofit with a Copolymer IV hollow-fibre membrane on the high-pressure flash vapour (Fig. 5); permeate at 3-15 bar; a two-stage cascade |
| Simulated here | conventional plant and the 5-bar membrane plant, each as one closed CHEPTA flowsheet (feeds, pump, heater, furnace, adiabatic conversion reactor, cooler, two flashes, the heated drum after them (called "stabiliser" in Lab's files), compressor(s), shortcut column, membrane, fuel-gas header); 10 bar as a secondary |
| Engine | Turn 7: CHEPTA main `73ed65a2c46416a53b86f3cba59f10456d488d5a`. Turn 5: `939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0`. Both built from source (`local_changes: false`; the library reports 0.6.4). Method SRK with CHEPTA's own k_ij |
| Specification | `predeclared/PREDECLARED.md` amended by `predeclared/PREDECLARED_T5_ADDENDUM.md`, fixed before any run; fingerprints checked (`sha256sum -c predeclared/SHA256SUMS`: both OK) |
| Verdict | **PARTIAL** for both cases, unchanged by Turn 7 ([COMPARISON.md](COMPARISON.md)). Both plants close (criterion 1); misses come from two choices of Lab's: the strict methane target set for the drum after the second flash (0.01 kmol/h; the paper prints no setting) and the fresh-gas rule. Post-hoc readings (ideal separator in place of the drum, fresh CH4 15.0) bring every quantity within tolerance except the small H2 residual in the 5-bar fuel gas |
| Engine findings | CR-2 (`73ed65a`): the rigorous column refuses a condenser temperature as impossible when the distillate is below 1 % of the feed. CR-1 (`939ec66`; reported fixed by CHEPTA #312, #313, not rerun here): the shortcut column refuses a partial condenser when the distillate holds dissolved H2/CH4 (case-free request kept). T3-1 now solves on `939ec66` (bubble T 283.83 K, inside the k_ij join) |
| Maintainer's decisions (2026-12-22, PR #53) | (1) the stabiliser is modelled as industry does it: a stabiliser column; (2) fresh methane is held at 15.0 kmol/h in the membrane cases (a feed specification from the paper's mass balance; no thermodynamic parameter involved); (3) CR-1 goes to CHEPTA (sent 2026-12-12). Written into `predeclared/PREDECLARED_T7_ADDENDUM.md` before any run |
| Correction (2026-12-22) | Fig. 1 shows a heated, unnamed drum here, not a column; "stabiliser" is Lab's word. The stabiliser column of Turn 7 is therefore **Lab's addition**, and the paper-reproduction verdict stays partial whatever it gives (the maintainer: "Run labelled column"). `predeclared/PREDECLARED_T7_AMENDMENT.md` |
| With Lab's column (Turn 7, 2026-12-22, CHEPTA `73ed65a`) | a small stabiliser column, **Lab's addition**, replaces the drum (reflux ratio 0.5, the smallest of 0.5, 1, 2, 5 that leaves at most 0.01 kmol/h methane). Conventional: all 16 quantities within tolerance; 5 bar: all but the small H2 residual in the fuel gas (+9.0 %); 10 bar (secondary): all 15. Benzene lost at the column top 0.053 kmol/h, 0.05 % of that made. This does not change the reproduction verdict |
| Drum map (2026-12-22, from the saved Turn 5 runs) | drum at 90, 110, 115 °C: benzene product −0.07, −0.95, −2.00 % but purity −0.38, −0.19, −0.13 points (limit ±0.10). A milder drum keeps the benzene and leaves methane in the product; no drum temperature run met both limits ([COMPARISON.md](COMPARISON.md#drum-map-what-the-drum-does-at-other-temperatures)) |
| Reviewed? | **no**: built by AI sessions (Lab Turn 5, 2026-12-12; Turn 7, 2026-12-22); no AI review session and no person's spot check yet. Tasks draft |

## Files

| File | What |
|---|---|
| `source/` | paper text, Figs 1 and 5, Supplementary S1 PDF (evidence only) |
| `predeclared/` | the specification fixed before the runs, with its fingerprints (not edited) |
| `streams.json` | Table S2 (14 conventional streams), Table S3 (membrane cases) and the main-text values, each with its locator, original units and Lab's balance audit |
| `equipment.json` | Table S1 basis and units, Table 1 (Copolymer IV), Table S4 duties, Table S5 membrane geometry, with locators |
| `chepta-939ec66/model.py` | the request builder (every paper number carries its table and stream) |
| `chepta-939ec66/run.py` | the runner: `chepta request --summary --out X.output.json X.request.json > X.summary.json`, every run kept |
| `chepta-939ec66/steps_*.py` | the runs: `steps_c` conventional, `steps_m` membrane, `steps_d` diagnostic, `steps_e` engine checks |
| `chepta-939ec66/compare.py`, `summarize.py`, `show.py` | the comparison against PREDECLARED's tables and tolerances; `results/comparison.json` |
| `chepta-939ec66/drum_map.py` | prints the drum map from the saved outputs |
| `chepta-939ec66/results/` | 37 runs: request, output, summary (and stderr where any); `runs.json` with outcome, code, engine commit, hashes, time |
| `chepta-73ed65a/` | Turn 7: `model.py` (the Turn 5 plant with Lab's column), `run.py`, `steps_*.py` (`a` column alone, `b` bridge, `c` reflux scan, `m` membrane, `n` stages), `cmp7.py` and `tables.py` (comparison), `results/` (30 runs, 7 failed, `runs.json`, `comparison.json`) |
| [COMPARISON.md](COMPARISON.md) | verdict, tables, explanations, Turn 3 comparison, adjustment table, range notes, engine findings |

## Model in brief (stream numbers are the paper's)

Toluene (1) and the column bottoms (11) are mixed and pumped to 25.8 bar (2); fresh gas (3: 286 H2 + 15 CH4) and the
recycle gas (5) join it; the heater (to 4: 225 °C) and the furnace (to 6: 600 °C) feed the adiabatic reactor at 24 bar
with part of the recycle gas (7); toluene conversion 0.75 (imposed). The effluent (9) is cooled to 38 °C and flashed at
23.9 bar. Conventional: the vapour (8) is split, 801.5/1101 compressed to 25.5 bar and split again into 5 and 7, the
rest purged to the fuel gas (16). Membrane case: all of 8 goes through the pretreatment (an ideal separator: aromatics
to the column, 28), the membrane (4000 m², 700/5.38 GPU, counter-current, 50 cells, permeate 5 or 10 bar), the added
compressor to 23.9 bar and the existing one to 25.5 bar; the retentate (29) goes to the fuel gas; the fresh gas is set
by a design specification on the reactor-inlet H2/toluene ratio. The flash liquid is let down to 2.8 bar and flashed
(17 to the fuel gas); the liquid (18) is heated and flashed in the drum (vapour to the fuel gas) and fed (10) to the shortcut
column (2.5 bar top, 0.3 bar drop, benzene 0.99, toluene 0.011428 to the distillate, R/Rmin 1.3); the distillate is
cooled to 38 °C at 2.3 bar (15, benzene product).

Imposed, not compared: conversion 0.75, the splitter fractions (conventional), the column's key recoveries and R/Rmin,
the stream temperatures and pressures listed in `equipment.json`, the membrane area and permeances. Compared: the
quantities of PREDECLARED's tables (COMPARISON.md).

## Process-design note

The case shows a choice a designer must make explicitly: methane dissolved in the low-pressure flash liquid either
leaves before a total-condenser benzene column or ends in the benzene. A single heated drum trades one for the other:
at 90 °C it loses 0.1 % of the benzene made and leaves 0.40 kmol/h methane in the product; to leave only 0.01 kmol/h it
loses 25 %. A stabiliser column avoids the trade (a partial condenser with a vent may too; not run): Turn 7's
small column (Lab's addition) loses 0.05 % and leaves practically no methane, for 271 kW of reboiler duty, of which about 226 kW is saved
in the benzene column's reboiler (2361 kW with the ideal separator, 2135 kW with the column). Not yet added to `data/ISSUES_AND_ROUTES.md` or to `dataset/records/` in this turn.
