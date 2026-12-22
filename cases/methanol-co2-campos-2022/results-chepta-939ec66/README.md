# The one-step methanol plant replayed on CHEPTA main 939ec66 (Lab Turn 5, 2026-12-12)

Draft, written by an AI worker session (Claude Sonnet 5.5). **No human review is recorded**; nothing here is a person's check
and the PASS_CRITERIA verdicts are not edited. Lacerda de Oliveira Campos et al. 2022, *Processes* 10, 1535 (CC BY 4.0).

**Why.** CHEPTA's Turn 4 (main 939ec66) changed EOS flashes at vapour fraction 0 and 1 (#308) and holds a k_ij outside its
range at the end value, joined over 10 K (#310). CHEPTA said the methanol plant on Peng-Robinson would move slightly. This
replay asks whether the compared run `plant-pr-B4581` (chepta 0.6.4) still gives the same verdict. No tuning, no new request.

## The run

| | chepta 0.6.4 (npm) | CHEPTA main 939ec66 (this replay) |
|---|---|---|
| Request | results-chepta-0.6.4/plant-pr-B4581.request.json | copied byte for byte, sha256 44f551fe...908f (the manifest records the source path and hash) |
| Engine, read from the summary | library 0.6.4, commit null | commit `939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0`, `local_changes: false` (built from source: git clone, checkout, `npm ci`, `npm run build`) |
| input_hash, databank_hash | 9f0bf35e6a062a2b, 79438428d2ffa8e6 | 9f0bf35e6a062a2b, 79438428d2ffa8e6 (the same input and databank) |
| Method, range mode | PR with CHEPTA's k_ij, lenient, 8 range extrapolations | the same; 8 extrapolations |
| Outcome | ok, done | ok, done |
| Loop (tears 19, 35, 26, 28, 39-REC) | 57 counted iterations, last_change 7.2e-9 | 52 counted iterations, last_change 8.85e-8 |
| solver.tolerance | 1e-7 (the case's documented adjustment; the default is 1e-8) | 1e-7, the same request |
| Balance | material 8.8e-6 kmol/h, no BALANCE warning | material 4.5e-3 kmol/h (limit 1.93), energy 4.2e-3 kW, `balance.warnings` null: no BALANCE warning |
| Column | converged, 2 iterations | converged, 2 iterations |
| CHEPTA timing | 507.3 s | 341.9 s (wall 342.2 s; a different machine from the 0.6.4 run, so not a speed comparison) |

Criterion 1 (closed) is met on 939ec66, read from CHEPTA's summary. The tear stops closer to its 1e-7 tolerance than before
(8.85e-8 against 7.2e-9): it is within the tolerance, and the closure rests on the case's documented loosened tolerance in
both runs. No stand-in. The warnings of the 0.6.4 run (extrapolated or missing k_ij pairs, CO2 + CO k_ij = 0, the PR note for
a polar liquid) are listed in the summary and unchanged in kind.

## Compared items (PASS_CRITERIA, methanol row)

Paper: Supplement Tables S9-S10 ([streams.json](streams.json)) and Table S14 ([equipment.json](equipment.json)); duties marked
"derived" are computed from the printed stream enthalpies (the enthalpy reference of CHEPTA differs from Aspen, so only
differences of enthalpy are used). 31-MEOH flow and purity and 30-WATER purity are predicted; 30-WATER flow is imposed.

| Item | Paper | 0.6.4 | 939ec66 | Tolerance | Within on 939ec66 | Within on 0.6.4 |
|---|---:|---:|---:|---|---|---|
| 31-MEOH flow, kmol/h | 4,542 | 4,549.39 (+0.16 %) | 4,550.48 (+0.19 %) | ±2 % | within | within |
| 31-MEOH purity, mol % | 99.667 | 99.717 (+0.050) | 99.706 (+0.039) | ±0.10 points | within | within |
| 30-WATER purity, mol % | 99.985 | 100.000 (+0.015) | 100.000 (+0.015) | ±0.10 points | within | within |
| 30-WATER flow (imposed, not compared) | 4,581 | 4,581 | 4,581 | n/a | n/a | n/a |
| Reactor outlet 16 and 18 total, kmol/h | 32,021 | 31,697.6 (-1.01 %) | 31,642.1 (-1.18 %) | ±5 % | within | within |
| Reactor outlet, largest component deviation (H2) | 19,267 | 18,893.6 (-1.94 %) | 18,852.2 (-2.15 %) | ±5 % | within (all six components) | within |
| Reactor outlet T, C | 247.9 | 247.96 | 247.96 | ±3 K | within | within |
| Reactor duty (heat removed, each of two), MW | 35.03 (derived, coolant 54W to 55W) | 35.28 (+0.7 %) | 35.29 (+0.8 %) | ±10 % | within | within |
| Column condenser, MW | 143.6 (Table S14) | 148.32 (+3.3 %) | 148.36 (+3.3 %) | ±10 % | within | within |
| **Column reboiler, MW** | 53.7 (Table S14) | 64.98 (+21.0 %) | 64.95 (+21.0 %) | ±10 % | **outside** | **outside** |
| HE3, MW | 5.6 | 6.05 (+7.9 %) | 6.04 (+7.9 %) | ±10 % | within | within |
| **HE1, MW** | 13.6 | 7.85 (-42.3 %) | 7.85 (-42.3 %) | ±10 % | **outside** (not excused) | **outside** |
| **HE2, MW** | 11.1 | 7.89 (-28.9 %) | 7.89 (-28.9 %) | ±10 % | **outside** (not excused) | **outside** |
| CPH2 (H2 compressor), MW | 11.94 (derived) | 12.94 (+8.4 %) | 12.94 (+8.4 %) | ±10 % | within | within |
| CP-REC, MW | 0.57 (derived) | 0.521 (-9.0 %) | 0.520 (-9.1 %) | ±10 % | within | within |
| 39-REC, kmol/h (excused) | 2,786 | 394.4 (-85.8 %) | 394.3 (-85.8 %) | explained | excused | excused |
| CP1, CP2, CP3, MW (excused) | 10.93, 10.61, 10.81 (derived) | 7.90, 7.87, 7.75 | 7.90, 7.87, 7.75 | explained | excused | excused |
| HE4, HE5, HE6, HE7, MW (excused) | 105.5, 103.3, 5.0, 24.2 | 114.09, 93.68, 1.20, 28.72 | 113.88, 93.75, 1.20, 28.65 | explained | excused (HE5 imposed by a 2 K approach) | excused |

The monitored excused quantity (decision 2): the CO2 in the high-pressure flash liquid, stream 24, is 3.413 mol % in the 0.6.4
run and 3.412 mol % on 939ec66, against the paper's 18.5 % (stream 24, Table S9); the direction and the reasoning of the
case README (CHEPTA's lower value is supported by measured CO2 solubility in methanol + water) are unchanged.

### What the replay changed

Every compared quantity stays on the same side of its tolerance as on 0.6.4. The largest changes:

| Quantity | 0.6.4 | 939ec66 | Change |
|---|---:|---:|---:|
| Water in 31-MEOH, mol % | 0.1176 | 0.1287 | +0.0112 points (31-MEOH purity 99.717 to 99.706) |
| 31-MEOH flow, kmol/h | 4,549.39 | 4,550.48 | +0.024 % |
| Reactor outlet H2, CO2 flows | 18,893.6; 5,745.4 | 18,852.2; 5,732.7 | -0.22 % each |
| Reactor outlet CO | 563.3 | 561.6 | -0.30 % |
| HE7 | 28.718 MW | 28.654 MW | -0.22 % |
| HE4 | 114.086 MW | 113.877 MW | -0.18 % |
| CP-REC | 0.521 MW | 0.520 MW | -0.21 % |
| HE5 (imposed 2 K approach) | 93.68 MW | 93.75 MW | +0.07 % |
| Column reboiler | 64.979 MW | 64.954 MW | -0.04 % |

Every other compared item moved by 0.03 % or less (HE1, HE2, HE3, HE6, CP1-CP3, CPH2, reactor duty, condenser, 30-WATER). "Slightly",
as CHEPTA said. The product water content moves by 9.5 % of itself, but it
is 0.01 points of purity.

## Items outside tolerance, with the reasoning (decision 1)

These were "to be confirmed from the saved run" in PASS_CRITERIA. The confirmation, from the 0.6.4 run and the replay alike:
three compared duties that are neither within ±10 % nor in the excused list.

- **HE2 (-28.9 %).** HE2 exchanges the CP2 outlet (stream 6 to 7) with the recycle gas (35 to 36-REC). CHEPTA's stream 6 is
  5,218 kmol/h against the paper's 7,333 (ratio 0.712) and the duty ratio is 0.711 (7.89 against 11.12 MW from the paper's own
  enthalpies; Table S14 prints 11.1). So HE2 is proportional to the CO2 stream that CHEPTA recycles less of; it follows
  from the same cause as the excused 39-REC and CP1-CP3 (the dissolved-CO2 difference). It is not in the written list of
  quantities that follow from it. **Proposal:** add HE2 (and HE1, below) to that list.
- **HE1 (-42.3 %).** The same stream (CP1 outlet, 5,218 against 7,610 kmol/h, ratio 0.686) explains most of it (the duty
  ratio is 0.577), and the remainder is unexplained here: CHEPTA's CP1 outlet is 162.7 C against the paper's 155.3 C,
  and the paper's derived duty (13.59 MW from streams 3 and 4) agrees with Table S14 (13.6). Proposed as following from the
  CO2 flow; the leftover is not tested.
- **Column reboiler (+21.0 %).** The reflux ratio is the paper's own (2, Supplement p.11), the condenser agrees (+3.3 %), and
  the column's net heat agrees to 7 %: CHEPTA -83.4 MW against the paper's -89.9 MW (from the printed enthalpies; equal to
  Table S14's 53.7 - 143.6). So the miss is in how the net heat divides between the reboiler and the condenser. Candidates, **not
  tested**: CHEPTA's 30-WATER leaves at 101.0 C at 100 kPa against the paper's 99.6 C kettle (Peng-Robinson for the
  column against the paper's NRTL2); CHEPTA's feed 29 is 9,170 kmol/h against 9,412 (-2.6 %) and 0.24 mol % CO2
  against 1.285 %; and the vapour fraction of the feed (0.81 in CHEPTA). This one has no accepted explanation.
  The column is not part of the excused list.

**Consequence for the verdict (for the maintainer, not decided here).** On the items as written, methanol meets criterion 1 and
the product, water, reactor-outlet, reactor-duty, condenser, HE3, CPH2 and CP-REC checks (criteria 3 and 4 are unchanged by the replay: the same request, so the same imposed quantities and adjustment table; not re-audited here), but **criterion 2 is not met
without a ruling on the three duties above**: HE1 and HE2 can be put in the follow-from list on the evidence above; the
reboiler cannot until its +21 % is explained. The "complete" draft verdict therefore rests on that, and it is the same
on 0.6.4 and on 939ec66: Turn 4 did not change it.

**Follow-up (2026-12-12):** the three duties outside ±10 % are traced in [DUTIES.md](DUTIES.md) (diagnostic runs d01-d17 in this folder; the compared run is unchanged).

## Files

[run-manifest.json](run-manifest.json) (command, engine, source request sha256, exit code, timing),
`plant-pr-B4581.request.json` (byte-identical copy), `.output.json`, `.summary.json`, `.stderr.txt`, and
`comparison-939ec66.json` from [../compare_939ec66.py](../compare_939ec66.py) (reads both result folders; prints the tables
below). Runner: [../../../scripts/replay_chepta.py](../../../scripts/replay_chepta.py) with `--engine-dir` and `--engine-commit`
(added for source builds; it refuses a clone that is not at the stated commit or has local changes).

## Full tables (printed by compare_939ec66.py)

| Item | Paper | 0.6.4 | 939ec66 | Dev. 0.6.4 | Dev. 939ec66 | Change | Tolerance |
|---|---:|---:|---:|---:|---:|---:|---|
| 31-MEOH flow (kmol/h) | 4542.000 | 4549.391 | 4550.484 | 0.16 % | 0.19 % | 0.024 % | ±2 % |
| 31-MEOH purity (mol % methanol) | 99.667 | 99.717 | 99.706 | 0.050 | 0.039 | -0.0112 | ±0.10 points |
| 30-WATER flow (kmol/h) | 4581.000 | 4581.000 | 4581.000 | -0.00 % | -0.00 % | 0.000 % | imposed |
| 30-WATER purity (mol % water) | 99.985 | 100.000 | 100.000 | 0.015 | 0.015 | -0.0000 | ±0.10 points |
| reactor outlet 16 total (kmol/h) | 32021.000 | 31697.635 | 31642.099 | -1.01 % | -1.18 % | -0.175 % | ±5 % |
| reactor outlet 16 CO2 (kmol/h) | 5717.350 | 5745.448 | 5732.705 | 0.49 % | 0.27 % | -0.222 % | ±5 % |
| reactor outlet 16 H2 (kmol/h) | 19267.036 | 18893.645 | 18852.182 | -1.94 % | -2.15 % | -0.219 % | ±5 % |
| reactor outlet 16 CO (kmol/h) | 565.171 | 563.304 | 561.620 | -0.33 % | -0.63 % | -0.299 % | ±5 % |
| reactor outlet 16 CH3OH (kmol/h) | 2374.357 | 2376.695 | 2376.825 | 0.10 % | 0.10 % | 0.005 % | ±5 % |
| reactor outlet 16 H2O (kmol/h) | 2288.541 | 2309.543 | 2309.767 | 0.92 % | 0.93 % | 0.010 % | ±5 % |
| reactor outlet 16 N2 (kmol/h) | 1808.226 | 1808.999 | 1808.999 | 0.04 % | 0.04 % | -0.000 % | ±5 % |
| reactor outlet 16 T (°C) | 247.900 | 247.960 | 247.958 | 0.060 | 0.058 | -0.0019 | ±3 K |
| reactor outlet 18 total (kmol/h) | 32021.000 | 31697.635 | 31642.099 | -1.01 % | -1.18 % | -0.175 % | ±5 % |
| reactor outlet 18 CO2 (kmol/h) | 5717.350 | 5745.448 | 5732.705 | 0.49 % | 0.27 % | -0.222 % | ±5 % |
| reactor outlet 18 H2 (kmol/h) | 19267.036 | 18893.645 | 18852.182 | -1.94 % | -2.15 % | -0.219 % | ±5 % |
| reactor outlet 18 CO (kmol/h) | 565.171 | 563.304 | 561.620 | -0.33 % | -0.63 % | -0.299 % | ±5 % |
| reactor outlet 18 CH3OH (kmol/h) | 2374.357 | 2376.695 | 2376.825 | 0.10 % | 0.10 % | 0.005 % | ±5 % |
| reactor outlet 18 H2O (kmol/h) | 2288.541 | 2309.543 | 2309.767 | 0.92 % | 0.93 % | 0.010 % | ±5 % |
| reactor outlet 18 N2 (kmol/h) | 1808.226 | 1808.999 | 1808.999 | 0.04 % | 0.04 % | -0.000 % | ±5 % |
| reactor outlet 18 T (°C) | 247.900 | 247.960 | 247.958 | 0.060 | 0.058 | -0.0019 | ±3 K |
| 39-REC total (kmol/h) [excused] | 2786.000 | 394.377 | 394.338 | -85.84 % | -85.85 % | -0.010 % | explained |

| Duty (MW) | Paper | 0.6.4 | 939ec66 | Dev. 0.6.4 | Dev. 939ec66 | Change | Paper source |
|---|---:|---:|---:|---:|---:|---:|---|
| REACTOR1 | 35.03 | 35.282 | 35.292 | 0.7 % | 0.8 % | 0.027 % | derived from printed enthalpies (coolant heat gain 54W to 55W) |
| REACTOR2 | 35.03 | 35.282 | 35.292 | 0.7 % | 0.8 % | 0.027 % | derived from printed enthalpies (coolant heat gain 54W to 55W) |
| COLUMN-reboiler | 53.70 | 64.979 | 64.954 | 21.0 % | 21.0 % | -0.039 % | equipment.json COLUMN |
| COLUMN-condenser | 143.60 | 148.320 | 148.358 | 3.3 % | 3.3 % | 0.026 % | equipment.json COLUMN |
| HE1 | 13.60 | 7.847 | 7.847 | -42.3 % | -42.3 % | -0.001 % | Table S14 |
| HE2 | 11.10 | 7.890 | 7.890 | -28.9 % | -28.9 % | -0.002 % | Table S14 |
| HE3 | 5.60 | 6.045 | 6.044 | 7.9 % | 7.9 % | -0.016 % | Table S14 |
| CPH2 | 11.94 | 12.941 | 12.941 | 8.4 % | 8.4 % | 0.000 % | derived from printed enthalpies (coolant heat gain 54W to 55W) |
| CPREC | 0.57 | 0.521 | 0.520 | -9.0 % | -9.1 % | -0.208 % | derived from printed enthalpies (coolant heat gain 54W to 55W) |
| CP1 [excused] | 10.93 | 7.897 | 7.896 | -27.7 % | -27.7 % | -0.001 % | derived from printed enthalpies (coolant heat gain 54W to 55W) |
| CP2 [excused] | 10.61 | 7.868 | 7.867 | -25.9 % | -25.9 % | -0.002 % | derived from printed enthalpies (coolant heat gain 54W to 55W) |
| CP3 [excused] | 10.81 | 7.753 | 7.752 | -28.3 % | -28.3 % | -0.013 % | derived from printed enthalpies (coolant heat gain 54W to 55W) |
| HE4 [excused] | 105.50 | 114.086 | 113.877 | 8.1 % | 7.9 % | -0.183 % | Table S14 |
| HE5 [excused] | 103.30 | 93.681 | 93.745 | -9.3 % | -9.2 % | 0.069 % | Table S14 |
| HE6 [excused] | 5.00 | 1.201 | 1.201 | -76.0 % | -76.0 % | -0.021 % | Table S14 |
| HE7 [excused] | 24.20 | 28.718 | 28.654 | 18.7 % | 18.4 % | -0.221 % | Table S14 |

