# Lab's replay of CHEPTA 0.6.4 (2026-12-04)

What this is: Lab reran, on its own machine, the runs that failed or were slow on CHEPTA 0.6.3 (and the two plants Lab
uses), with the request files unchanged, on the released CHEPTA 0.6.4. It checks what CHEPTA's release says it fixed.
Draft, written by an AI session (CHEPTA-Lab worker, 2026-12-04). **No AI review and no person's check yet.**

- **Engine:** `chepta@0.6.4` from npm, now Lab's pin (package.json, package-lock.json integrity sha512-ck8s2lI3...,
  data/upstream.json; the 0.6.3 lock is kept at data/archive/package-lock-chepta-0.6.3.json). The GitHub tag v0.6.4 is
  commit 53769a545f3960a5b9a390d2559c931db3257468; a clone of the tag builds a `dist/chepta.js` identical byte for byte
  to the npm package's. Every result records `which.engine.library` 0.6.4; its `commit` field is now `null` (on 0.6.3
  it showed Lab's own commit: that reporting note is answered).
- **How:** [scripts/replay_chepta.py](../scripts/replay_chepta.py) copies each earlier request file unchanged into
  `cases/<case>/results-chepta-0.6.4/` and runs `chepta request --time-ms N --summary`. The manifest of each folder
  gives the source file and its sha256, CHEPTA's run id, `run.timing` and the wall time. CHEPTA's code was not changed.
- **Run times:** from `run.timing.total_s`. The machine has 4 cores and ran up to three CHEPTA runs and a browser at
  once, so the times are upper bounds; the 0.6.3 times were measured on another machine.
- **Kinds of numbers:** CHEPTA's are simulated; the papers' are simulated (Aspen Plus); differences are derived.

## The table

Judged on a product flow and purity, a trace composition, and an upstream recycle flow or a duty (not only on
"converged"). Better / same / worse is about CHEPTA's answer for the same input.

| Case | 0.6.3 or earlier result | 0.6.4 result | Time on 0.6.4 | Verdict |
|---|---|---|---|---|
| **M7**, P-H flash on PR + MHV1, H2 + CO2 + water at 33 C, 100 kPa, no duty (mini-ph-H2-CO2-H2O-mhv1) | 0.6.3: `NO_CONVERGENCE`, "PR: no physical root at 31.36 K" | ok: outlet 306.15 K (33.00 C), the inlet's temperature; duty 0 | 0.03 s | **better** (claim met) |
| M7 on the paper's inlets: MIXER1, MIXER4, VALVE1, HE4, HE5 (2 K approach), HE6 alone on PR + MHV1 | 0.6.3: all six `NO_CONVERGENCE` ("no physical root" at 40 to 84 K) | all six ok, energy balance closed within 2e-8 kW. MIXER1 out 300.00 K (PR on 0.6.2: 298.04 K), VALVE1 281.02 K (278.11 K), MIXER4 291.95 K (291.995 K) | 0.06 to 1.9 s | **better** |
| **M8**, T-P flash on PR + MHV1 at 300 K, 7000 kPa, 98.2 % CO2 (mini-tp-cp3-300K-7000kPa-mhv1) | 0.6.3: `PHASE_SPLIT`, "may split into two liquids, which is not supported" | ok: **liquid 1 99.781 %** of the feed and **liquid 2 0.219 %** (water-rich), no vapour; as CHEPTA's own reference (99.78 / 0.22 %). PR still gives one liquid | 0.05 s | **better** (claim met: the method predicts two liquids, and now returns them) |
| **M9**, the methanol column alone, PR + MHV1, specified by a ratio to the feed, a recovery or a component ratio (six runs) | 0.6.3: all six `OUT_OF_TIME` at 300 s (0.485 at 1200 s), no best point | all six ok at the value asked. Bottoms/feed 0.485: 4564.8 kmol/h; 0.48672: 4581.0 kmol/h (= the flow run, 99.9924 % water); methanol recovery 0.96115 (paper): 31-MEOH 4556.2 kmol/h at **99.358 %** methanol, 0.476 % water; recovery 0.965: 31-MEOH 93.83 % methanol (reachable, not a useful product); bottoms methanol/water 1.5e-4 (paper): 30-WATER **99.985 % water**, the paper's value, 31-MEOH 99.830 %; 5e-4: 99.950 % | 17 s (0.48672), 47 s (0.485), 94 s, 162 s, 211 s, 349 s (1.5e-4) | **better** (claim met). The bottoms-flow run, for comparison: 16 s (0.6.3: 21 s), same streams |
| **plant-vl-boilup**, the closed methanol plant on PR with the column's boil-up ratio 1.17155 | main 415da41: `NO_CONVERGENCE` in the column (15 s). Not rerun by Lab on 0.6.3 (CHEPTA reports it ok on b6598a5) | ok, 57 loop iterations. 31-MEOH 4508.6 kmol/h at 99.835 %; 30-WATER 4620.7 kmol/h at **99.245 % water** (0.755 % methanol); 39-REC 394.8 kmol/h; column duty 83.2 MW | 239 s | **better** (closes, claim met: "about 3 min"). The boil-up ratio misses the water purity; the bottoms flow stays the specification of the current result |
| **Methanol plant on PR (k_ij)**, the current result plant-pr-B4581 | 0.6.3: ok, 28 iterations, 750 s; 31-MEOH 4549.4 kmol/h at 99.717 %, 30-WATER 4581 kmol/h at 99.9996 % | ok, **57 iterations**; the same answer to the printed digits: 31-MEOH 4549.39 kmol/h at 99.717 % methanol, 0.165 % CO2; 30-WATER 4581.0 at 99.9996 %; 39-REC 394.38 kmol/h; 36-REC 52,794.5 (0.6.3: 52,794.6); column 83.34 MW, reactors 35.28 MW each | 507 s | **same** answer, shorter time. Twice the iterations: at iteration 3 the new bound on the recycle step (below) shortened a Broyden step to 0.062 of its length |
| **Methanol plant on PR + MHV1** (capability check only; PR stays the plant's method), plant-mhv1: reboiler 374.0 K | 0.6.3: `NO_CONVERGENCE` at MIXER1 (125 s); from warm tears `PHASE_SPLIT` at CP3 (2244 s) | ok, **51 iterations** (CHEPTA: 51 iterations, 323 s). 31-MEOH 4541.9 kmol/h at 99.835 %; 30-WATER 4596.2 at 99.884 % water; separator liquid 24: CO2 **2.371 %** (the unit alone: 2.35 %; measured basis about 2 %; PR 3.41 %); 39-REC 316.1 kmol/h (PR 394.4) | 328 s | **better** (claim met). From the warm tears (plant-mhv1-warm): ok, 25 iterations, 276 s, the same streams |
| PR + MHV1 plant with the current specification, bottoms 4581 kmol/h (plant-mhv1-B4581, a new variant, not a replay) | not run before | ok, 51 iterations. 31-MEOH 4557.1 kmol/h at **99.613 %** methanol, 0.224 % water, 0.163 % CO2 (paper 4542 at 99.667 %); 30-WATER 4581.0 at **99.994 %** water (paper 99.985 %); 24 CO2 2.371 %; 39-REC 316.0 kmol/h; column duty 80.3 MW; rule G: largest ratio to the paper 1.01 | 942 s (ran alone) | **new**: PR + MHV1 now closes the plant with the current specification too |
| **Ethyl acetate plant**, current closed plant new-plant-dsinit-dist260 (column 11 distillate 260 kmol/h, ethanol feed 6,506.23 kg/h) | last result on CHEPTA main 415da41 (not a release): ok, 34 iterations, **2776 s**; product 16: 12,484.6 kg/h, 99.561 % ester, 0.399 % water, 0.040 % ethanol | ok, 34 iterations; **identical**: product 16 12,484.6 kg/h at 99.5607 % ester, 0.3992 % water, 0.0401 % ethanol; wastewater 25 99.990 % water; recycle 21 443.80 kmol/h (rel. difference 4e-8); column 11 condenser -2326.4 kW, column 15 +3180.0 kW | **122 s** | **same** answer, 23 times faster |
| Ethyl acetate settled plant on 0.6.2 (plant62-best-init1e-4-tol1e-5) | 0.6.2: ok, 1 iteration, 57 s; product 99.109 % | ok, 1 iteration; identical (every stream within 1e-14) | 29 s | **same** |
| **Recycle steps stay non-negative** (#285 era, decision 2026-12-02-03) | 0.6.3: negative steps were set to zero without a record | in plant-pr-B4581, plant-mhv1 and plant-vl-boilup a step is reported as `"action": "bounded"`, with the fraction and every flow that would have gone negative (for example CO2 in 39-REC -474 kmol/h where the pass gave 324); the ethyl acetate plant reports `negligibleNegative` (7 passes, largest 2.3e-8 kmol/h) | | **claim met**: bounded, reported, not silent |
| **EOS flashes give vapour + liquid 1 + liquid 2** (#286) | 0.6.3: refused (`PHASE_SPLIT`) | Lab's own probe, water 40 + n-hexane 40 + nitrogen 20 kmol/h: PR at 340 K, 200 kPa gives vapour 0.4923, liquid 1 0.1790, liquid 2 0.3287 (with CHEPTA's warning that the classical rule is unreliable for two liquids). **SRK fails at 340 K, 200 kPa** (`NO_CONVERGENCE`) but solves at 320, 335, 338, 342, 345 K and at 500 kPa | 0.03 s each | **partly**: request L1 |
| `chepta section --verify` (new) | | the column of plant-pr-B4581, and MIXER1 + CP1 of plant-mhv1, cut out and replayed: "verified: 4 stream(s) and the duties of the chosen blocks match the plant's result" | | works |

**Is the plant's answer right, beyond "converged"?** Rule G (every stream against the paper, after each closed loop):
- **Methanol plants:** no stream is larger than the paper's (largest ratio 1.03). The streams much smaller than the
  paper's are the same on 0.6.2, 0.6.3 and 0.6.4: the CO2 recovery path, 39-REC 394 against 2786 kmol/h (0.14),
  37 and 38 (0.14), purge 45 (0.14), the knock-out liquids 42 and 43 (0.04) and 40 and 41 (zero; stream 4 enters
  FLASH1 as vapour at 30 C and 412 kPa), and the vapour distillate 32 (39 against 289, 0.13). Their cause is the CO2
  dissolved in the separator liquid 24 (CHEPTA 3.4 %, paper 18.5 %, measured basis about 2 %;
  results-chepta-0.6.3/README.md). On PR + MHV1 the same streams are smaller still (39-REC 0.11, 32 0.05), as the
  smaller CO2 in 24 (2.37 %) predicts.
- **Ethyl acetate plant (strategy S2, Table A2, mass flows):** every stream within −1.4 % to +12 % of the paper; the
  +12 % is column 11's distillate (streams 14, 15), raised on purpose to 260 kmol/h (paper 230.4) for a drier product.

## Save and reopen in the workbench

The maintainer asked whether project files keep the whole work. Tested in CHEPTA's own workbench at tag v0.6.4
(Chromium, headless, driven by Playwright; Project, Open a file, then Save). Each plant was opened from a project file
made from Lab's request (format 13), saved (P1), opened again and saved (P2); and P1 was opened in a fresh page, solved
and saved again. Files and screenshots: [replay-chepta-0.6.4/workbench/](replay-chepta-0.6.4/workbench/README.md).

| What | Comes back the same? | Evidence |
|---|---|---|
| Streams (the solved stream table: flow, T, P, VF, enthalpy, component flows) | **yes**, kept in the file as a record (`results.flowsheet`) and recalculated on opening; the fresh page gave the same numbers as the first, and the same as the command line within 1e-13 (ethyl acetate) and 1.1e-7 relative (methanol, against 0.6.3's result) | A-*/P1 vs B-*/P1: only `saved_at` differs |
| Unit settings (every block's spec), reactions | **yes**, unchanged | P0 → P1 → P2 |
| Property method | **yes**. The file gains `"vapour": "ideal"` next to `"model": "PR"`, a default that does not apply to an equation of state | |
| Component names | **yes**, written as CHEPTA's ids ("ethyl acetate" becomes "ethyl-acetate") | |
| Tear streams and their starting values | **yes**, unchanged. The converged tears are not written back as new starting values: a reopened plant starts from the values the file had | |
| Design specifications (the ethyl acetate ethanol specification) | **yes**, unchanged | D-etacds |
| Solver settings (tolerance, iterations, the time limit) | **yes**, kept; but the workbench does not use the time limit beyond 60 s (request W1) | |
| Column profiles | **not kept** in the file: they are recalculated on opening (CHEPTA keeps each column's last answer in memory only, its decision 2026-12-02-02). Same answer here, since the streams match | |
| Layout (block positions, labels) | **yes** when the file has them (C-etacxy). Lab's files have none, and the workbench then draws all blocks on top of each other | A-meohw/P0-solved.png |
| Format | written in the lowest format that holds the plant (methanol 11, ethyl acetate 9, with a design specification 10) | |

**What blocked part of the test:** the workbench stops any solve after 60 s (request W1). The methanol plant from the
paper's start (750 s on the command line) and the ethyl acetate plant from the 415da41 start therefore stopped at
60 s in the browser; the save and reopen of the solved plants was done from starts at a converged answer (methanol:
the 0.6.3 result's tears; ethyl acetate: the settled 0.6.2 plant), which solve in the workbench in 25 to 35 s.

## Capability requests

Full text, inputs and rule F judgements in [replay-chepta-0.6.4/CAPABILITY_REQUESTS.md](replay-chepta-0.6.4/CAPABILITY_REQUESTS.md).

| # | Request | Kind (rule F) | Alternative today | Wait or take it |
|---|---|---|---|---|
| W1 | The workbench stops every solve at 60 s; the project's time limit and the message's advice do not change that | defect of the workbench, likely fixed | the command line, or open the plant from converged starting values | take the alternative |
| L1 | SRK refuses one point (340 K, 200 kPa, water + n-hexane + nitrogen) of a vapour + two liquids region that it solves at 338 and 342 K | defect, likely fixed | PR, or a temperature a few K away | do not wait (no Lab case uses SRK) |

The 0.6.3 requests M7, M8 and M9 are answered on 0.6.4 (table). No other request is open from this replay.

## What was not done or not checked

- Only the runs listed were replayed; the other cases and the other 0.6.3 runs were not rerun on 0.6.4.
- The case READMEs and CONVERGENCE_PRACTICES.md are unchanged (sealed); the new results have their own README in
  each `results-chepta-0.6.4/` folder.
- The ethyl acetate column SCDS15 was not respecified (outside this task).
- The run times were measured with other runs on the same 4 cores; they are upper bounds and not a benchmark.
- The workbench was driven headless; the browser's own Save dialog was turned off so that Save downloads the file
  (the workbench's own fallback). Moving blocks by hand in the drawing was not tested.
- The PR three-phase answer (water + hexane + nitrogen) was not compared with measured data; CHEPTA itself warns that
  the classical rule is not reliable for the compositions of two liquids.
