# Lab's replay of CHEPTA 0.6.4 (2026-12-04)

What this is: Lab reran, on its own machine, the runs that failed or were slow on CHEPTA 0.6.3 (and the two plants Lab
uses), with the request files unchanged, on the released CHEPTA 0.6.4. It checks what CHEPTA's release says it fixed.
Draft, written by an AI session (CHEPTA-Lab worker, 2026-12-04). **AI full check:** a separate Claude review session, 2026-12-04 ([dataset/reviews/replay-064-review.md](../dataset/reviews/replay-064-review.md)); its findings 1 to 9 are fixed in this version (the builder, 2026-12-04). **Person spot check: pending.**

- **Engine:** `chepta@0.6.4` from npm, now Lab's pin (package.json, package-lock.json integrity sha512-ck8s2lI3...,
  data/upstream.json; the 0.6.3 lock is kept at data/archive/package-lock-chepta-0.6.3.json). The GitHub tag v0.6.4 is
  commit 53769a545f3960a5b9a390d2559c931db3257468; a clone of the tag builds a `dist/chepta.js` identical byte for byte
  to the npm package's. Every result records `which.engine.library` 0.6.4; its `commit` field is now `null` (on 0.6.3
  it showed Lab's own commit: that reporting note is answered).
- **How:** [scripts/replay_chepta.py](../scripts/replay_chepta.py) copies each earlier request file unchanged into
  `cases/<case>/results-chepta-0.6.4/` and runs `chepta request --time-ms N --summary`. The manifest of each folder
  gives the source file and its sha256, CHEPTA's run id, `run.timing` and the wall time. CHEPTA's code was not changed.
- **Run times:** from `run.timing.total_s`. The machine has 4 cores and ran up to three CHEPTA runs and a browser at
  once, so the times are upper bounds. The 0.6.3 and earlier times were measured on other machines: a time difference
  between versions is not evidence of a speed-up unless both runs were made on the same machine.
- **Kinds of numbers:** CHEPTA's are simulated; the papers' are simulated (Aspen Plus); differences are derived.

## The table

Judged on a product flow and purity, a trace composition, and an upstream recycle flow or a duty (not only on
"converged"). Better / same / worse is about CHEPTA's answer for the same input.

| Case | 0.6.3 or earlier result | 0.6.4 result | Time on 0.6.4 | Verdict |
|---|---|---|---|---|
| **M7**, P-H flash on PR + MHV1, H2 + CO2 + water at 33 C, 100 kPa, no duty (mini-ph-H2-CO2-H2O-mhv1) | 0.6.3: `NO_CONVERGENCE`, "PR: no physical root at 31.36 K" | ok: outlet 306.15 K (33.00 C), the inlet's temperature; duty 0 | 0.03 s | **better** (claim met) |
| M7 on the paper's inlets: MIXER1, MIXER4, VALVE1, HE4, HE5 (2 K approach), HE6 alone on PR + MHV1 | 0.6.3: all six `NO_CONVERGENCE` ("no physical root" at 40 to 84 K) | all six ok, energy balance closed within 2e-8 kW. MIXER1 out 300.00 K (PR on 0.6.2: 298.04 K), VALVE1 281.02 K (278.11 K), MIXER4 291.95 K (291.995 K) | 0.06 to 1.9 s | **better** |
| **M8**, T-P flash on PR + MHV1 at 300 K, 7000 kPa, 98.2 % CO2 (mini-tp-cp3-300K-7000kPa-mhv1) | 0.6.3: `PHASE_SPLIT`, "may split into two liquids, which is not supported" | ok: **liquid 1 99.781 %** of the feed and **liquid 2 0.219 %** (water-rich), no vapour; as CHEPTA's own reference (99.78 / 0.22 %). PR still gives one liquid | 0.05 s | **better** (claim met: the method predicts two liquids, and now returns them) |
| **M9**, the methanol column alone, PR + MHV1, specified by a ratio to the feed, a recovery or a component ratio (six runs) | 0.6.3: all six `OUT_OF_TIME` at 300 s (0.485 at 1200 s), no best point | all six ok at the value asked. Bottoms/feed 0.485: 4564.8 kmol/h; 0.48672: 4581.0 kmol/h (= the flow run, 99.9924 % water); methanol recovery 0.96115 (paper): 31-MEOH 4556.2 kmol/h at **99.358 %** methanol, 0.476 % water; recovery 0.965: 31-MEOH 93.83 % methanol (reachable, not a useful product); bottoms methanol/water 1.5e-4 (paper): 30-WATER **99.985 % water**, the paper's value, 31-MEOH 99.830 %; 5e-4: 99.950 % | 17 s (0.48672), 47 s (0.485), 94 s, 162 s, 211 s, 349 s (1.5e-4) | **better** (claim met). Run with a limit of 2400 s; the 1.5e-4 column (349 s) would still exceed Lab's 0.6.3 limit of 300 s. The other half of CHEPTA's answer, a best point on a time-out, was checked by the AI reviewer, not by Lab (1.5e-4 with 60 s: `OUT_OF_TIME` with `error.details.best`). The bottoms-flow run, for comparison: 16 s (0.6.3: 21 s on another machine), same streams |
| **plant-vl-boilup**, the closed methanol plant on PR with the column's boil-up ratio 1.17155 | Lab's last run: main 415da41, `NO_CONVERGENCE` in the column (15 s). Not rerun by Lab on 0.6.3; CHEPTA's own run on b6598a5 (= v0.6.3, decision 2026-12-01-04): ok, 29 iterations, distillate 4547.33 kmol/h (38.76 vapour), bottoms 4620.72 | ok, 57 counted iterations (27 loop passes and a 30-pass Jacobian, see the PR plant row). 31-MEOH 4508.57 + vapour 32 38.76 = 4547.33 kmol/h, 30-WATER 4620.72 kmol/h: the same answer as CHEPTA's 0.6.3 run. 31-MEOH at 99.835 %; 30-WATER at **99.245 % water** (0.755 % methanol); 39-REC 394.8 kmol/h; column duty 83.2 MW | 239 s | **same as 0.6.3** (by CHEPTA's run, not Lab's), **better than 415da41**. CHEPTA's decisions (2026-12-01-04, 2026-12-02-05) give 152 to 311 s for it on CHEPTA's machines; the "about 3 min" of the release notes is about a different run (the release replay's PR + MHV1 plant), so it is not quoted here. The boil-up ratio misses the water purity; the bottoms flow stays the specification of the current result |
| **Methanol plant on PR (k_ij)**, the current result plant-pr-B4581 | 0.6.3: ok, 28 iterations, 750 s; 31-MEOH 4549.4 kmol/h at 99.717 %, 30-WATER 4581 kmol/h at 99.9996 % | ok, **57 iterations**; the same answer to the printed digits: 31-MEOH 4549.39 kmol/h at 99.717 % methanol, 0.165 % CO2; 30-WATER 4581.0 at 99.9996 %; 39-REC 394.38 kmol/h; 36-REC 52,794.5 (0.6.3: 52,794.6); column 83.34 MW, reactors 35.28 MW each | 507 s | **same** answer (largest relative difference in a component flow 3.1e-5, per the AI reviewer). The times are not comparable: 750 s was measured on another machine (the reviewer's rerun here: 531 s). **57 counted iterations = 27 loop passes + a 30-pass Jacobian**: Broyden stalled ("the change has not halved in 8 iterations") and the solver built a finite-difference Jacobian at iteration 55. The step bounded at iteration 3 (fraction 0.062) and a rejected step at iteration 19 changed the path; whether they caused the stall is not shown. 0.6.3 took 28 passes and no Jacobian |
| **Methanol plant on PR + MHV1** (capability check only; PR stays the plant's method), plant-mhv1: reboiler 374.0 K | 0.6.3: `NO_CONVERGENCE` at MIXER1 (125 s); from warm tears `PHASE_SPLIT` at CP3 (2244 s) | ok, **51 iterations** (CHEPTA: 51 iterations, 323 s). 31-MEOH 4541.9 kmol/h at 99.835 %; 30-WATER 4596.2 at 99.884 % water; separator liquid 24: CO2 **2.371 %** (the unit alone: 2.35 %; measured basis about 2 %; PR 3.41 %); 39-REC 316.1 kmol/h (PR 394.4) | 328 s | **better** (claim met). 51 counted iterations = 21 loop passes + a 30-pass Jacobian (iteration 48), after bounded steps at iterations 3 and 16 and rejected steps at 8 and 17. From the warm tears (plant-mhv1-warm): ok, 25 loop passes, no Jacobian, 276 s, the same streams |
| PR + MHV1 plant with the current specification, bottoms 4581 kmol/h (plant-mhv1-B4581, a new variant, not a replay) | not run before | ok, 51 iterations. 31-MEOH 4557.1 kmol/h at **99.613 %** methanol, 0.224 % water, 0.163 % CO2 (paper 4542 at 99.667 %); 30-WATER 4581.0 at **99.994 %** water (paper 99.985 %); 24 CO2 2.371 %; 39-REC 316.0 kmol/h; column duty 80.3 MW; rule G: largest ratio to the paper 1.01 | 942 s (ran alone): **slow**, 668 s of it in COLUMN (plant-mhv1, reboiler temperature: 55 s). Same path as plant-mhv1: 21 loop passes + a 30-pass Jacobian | **new**: PR + MHV1 now closes the plant with the current specification too; the column by its bottoms flow on PR + MHV1 inside the loop is what is slow |
| **Ethyl acetate plant**, current closed plant new-plant-dsinit-dist260 (column 11 distillate 260 kmol/h, ethanol feed 6,506.23 kg/h) | last result on CHEPTA main 415da41 (not a release): ok, 34 iterations, **2776 s**; product 16: 12,484.6 kg/h, 99.561 % ester, 0.399 % water, 0.040 % ethanol | ok, 34 iterations; **identical**: product 16 12,484.6 kg/h at 99.5607 % ester, 0.3992 % water, 0.0401 % ethanol; wastewater 25 99.990 % water; recycle 21 443.80 kmol/h (rel. difference 4e-8); column 11 condenser -2326.4 kW, column 15 +3180.0 kW. Largest relative difference in a component flow 2.2e-5 (acetic acid in S19, 1.3e-4 kmol/h) | **122 s** | **same** answer. 2776 s was measured on another machine, so no speed-up is claimed from it, though the difference (23 times) is far larger than machine differences seen elsewhere (750 against 531 s) |
| Ethyl acetate settled plant on 0.6.2 (plant62-best-init1e-4-tol1e-5) | 0.6.2: ok, 1 iteration, 57 s; product 99.109 % | ok, 1 iteration; the same answer (total stream flows within 1e-14; largest relative difference in a component flow 1.0e-9, acetic acid in S16, 1.8e-5 kmol/h) | 29 s (57 s on another machine) | **same** |
| **Recycle steps stay non-negative** (#285 era, decision 2026-12-02-03) | 0.6.3: negative steps were set to zero without a record | in plant-pr-B4581, plant-mhv1 and plant-vl-boilup a step is reported as `"action": "bounded"`, with the fraction and every flow that would have gone negative (for example CO2 in 39-REC -474 kmol/h where the pass gave 324); the ethyl acetate plant reports `negligibleNegative` (7 passes, largest 2.3e-8 kmol/h) | | **claim met**: bounded, reported, not silent |
| **EOS flashes give vapour + liquid 1 + liquid 2** (#286) | 0.6.3: refused (`PHASE_SPLIT`) | Lab's own probe, water 40 + n-hexane 40 + nitrogen 20 kmol/h, on a grid of 96 points (336-342 K, 190-210 kPa) per method: every solved point is vapour + liquid 1 + liquid 2 (for example PR at 340 K, 200 kPa: vapour 0.4923, liquid 1 0.1790, liquid 2 0.3287, with CHEPTA's warning that the classical rule is unreliable for two liquids); **both PR and SRK fail at scattered points**, SRK at 28 of 96, PR at 32 of 96 (`NO_CONVERGENCE`) | 0.03 s each | **partly**: request L1 (first written as one SRK point; corrected after the AI review) |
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
| Streams (the solved stream table: flow, T, P, VF, enthalpy, component flows) | **yes, from converged starts only.** The evidence is B: P1 opened in a fresh page, solved again there (from the converged tear values the file carries) and saved, identical to A's P1 except `saved_at`, and the same as the command line within 1e-13 (ethyl acetate, 0.6.2's result) and 1.1e-7 relative (methanol, 0.6.3's result). A's P2 (reopened in the same page) reused the page's cached solve, so it is not evidence of a recalculation. `results.flowsheet` is a record only: it is never read back. The script's status line was empty; completion was inferred from the results being in the saved file. A reopen from the paper's start was not tested (request W1) | B-*/P1 against A-*/P1 |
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
| L1 | PR and SRK flashes fail at scattered points (28 and 32 of 96) inside a vapour + two liquids region (water + n-hexane + nitrogen, 336-342 K, 190-210 kPa) | defect, likely fixable, not small | avoid relying on an EOS three-phase flash there; retry a failed point at a slightly different T or P and check continuity with its neighbours. PR is not a safe alternative | do not wait: no Lab case is affected today (no second liquid in the methanol plants; ethyl acetate uses UNIQUAC) |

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
- The L1 probes are not in the knowledge base: kb.py takes run ids only from `cases/<case>/<results folder>/`, and the
  probes belong to no case. They are kept in replay-chepta-0.6.4/probes/.

## Changes after the AI review (2026-12-04)

The review ([dataset/reviews/replay-064-review.md](../dataset/reviews/replay-064-review.md)) found 1 major, 5 minor
and 3 nit problems in the text; the engine results themselves reproduced. Fixed by the builder:

1. L1 rewritten with a grid of 96 points per method (Lab's rerun of the reviewer's grid, same counts: SRK fails at 28,
   PR at 32), both methods, a new PR reduced case (339 K, 200 kPa) and a new rule F judgement.
2. The iteration counts explained: 30 of the counted iterations are a finite-difference Jacobian built when Broyden
   stalled (PR plant, plant-vl-boilup, PR + MHV1 plants); the bounded step is no longer given as the cause.
3. No speed-up claimed from times measured on different machines.
4. plant-vl-boilup: same as CHEPTA's own 0.6.3 run, better than 415da41; the "about 3 min" quote removed.
5. plant-mhv1-B4581 flagged as slow, with its cause (the column, 668 of 942 s).
6. The save-and-reopen claim narrowed to its evidence (B, a fresh page, from converged starts).
7. to 9. The M9 time limit (2400 s) and the reviewer's best-point check; the ethyl acetate agreement given as 1e-9
   and 2.2e-5 in component flows; the manifests' reporting note corrected; knowledge-base rows added for the PR
   plant, plant-vl-boilup and plant-mhv1-B4581 on 0.6.4, and the PR + MHV1 row's iteration count corrected.

