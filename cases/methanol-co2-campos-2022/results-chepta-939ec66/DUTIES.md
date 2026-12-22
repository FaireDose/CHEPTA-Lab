# The three duties outside ±10 % in plant-pr-B4581: where they come from (Lab Turn 5, 2026-12-12)

Draft, written by an AI worker session (Claude). **No human review is recorded**, and no AI review has been done yet.
The PASS_CRITERIA verdicts are not edited. The proposals at the end are for the maintainer to decide.
Lacerda de Oliveira Campos et al. 2022, *Processes* 10, 1535 (CC BY 4.0). Paper numbers come from Supplement Tables
S9-S10 ([../streams.json](../streams.json)) and Table S14 / Section E ([../equipment.json](../equipment.json)).

**The problem** ([README.md](README.md), "Items outside tolerance"). In the compared run `plant-pr-B4581` (0.6.4 and
939ec66 alike), three duties miss ±10 % and are not on the excused list: the column reboiler (64.95 against 53.7 MW,
+21.0 %), HE1 (7.85 against 13.6 MW, -42.3 %) and HE2 (7.89 against 11.1 MW, -28.9 %). Decision 1 of PASS_CRITERIA
says to explain each miss from the process logic and never to loosen a tolerance.

**What was run.** 17 **diagnostic** runs, d01-d17, all on CHEPTA main 939ec66: built from source, and every summary
reads `which.engine.commit` 939ec66 with `local_changes: false`. The runs are listed in
[run-manifest.json](run-manifest.json). The compared run was not changed, re-run or tuned. 11 runs ran (ok) and 6 were
refused. The refused runs are kept with their messages (below). The requests are written by
[../duties/build_duty_requests.py](../duties/build_duty_requests.py). Every table below is printed by
[../duties/duties_939ec66.py](../duties/duties_939ec66.py), which reads the saved results. Only differences of
enthalpy are used, because CHEPTA's enthalpy reference differs from Aspen's.

## Step 1. Do the paper's duties agree with the paper's own streams?

Yes, all of them. Step 1 computes each duty from the printed stream states, with CHEPTA used only to calculate
properties (d01: each printed stream given as a feed by flow, composition, T and P, on Peng-Robinson).

| Duty (MW) | Table S14 | From the printed enthalpies (Table S9) | CHEPTA-PR on the printed states (d01) | d01 vs S14 | Plant B4581 | Plant vs S14 |
|---|---:|---:|---:|---:|---:|---:|
| HE1 (3 to 4) | 13.6 | 13.59 | 13.73 | +1.0 % | 7.85 | -42.3 % |
| HE2 hot (6 to 7) | 11.1 | 11.12 | 11.14 | +0.4 % | 7.89 | -28.9 % |
| HE2 cold (35 to 36-REC) | 11.1 | 11.02 | 11.78 | +6.1 % | 7.89 | -28.9 % |
| HE5 cold, the column feed (28 to 29) | 103.3 | 103.32 | 100.35 | -2.9 % | 93.74 | -9.2 % |
| Column net, products - feed (= reboiler - condenser) | -89.9 | -89.89 | -88.48 | +1.6 % | -83.40 | +7.2 % |

The paper's HE1 and HE2 agree with its own streams to within 1 %, and its column balance agrees to within 1.6 %.
So these misses are **not** "the paper's duty is inconsistent with its streams". **CHEPTA's streams differ.** One
small side result: on Peng-Robinson the printed HE2 cold side (70 bar recycle gas) takes 11.78 MW, 0.64 MW more than
the hot side gives. The paper's own printed enthalpies close HE2 to within 1 %. This is a difference of property
model in the high-pressure gas, not a mistake in the paper.

## HE2 (-28.9 %): follows from the smaller CO2 recycle. Explained.

| | MW | kmol/h through the hot side (stream 6) | MJ/kmol |
|---|---:|---:|---:|
| Paper, printed | 11.12 | 7,333 | 5.460 |
| Paper's states on CHEPTA-PR (d01) | 11.14 | 7,333 | 5.471 |
| Plant B4581 | 7.89 | 5,218 | 5.443 |

The duty per mole agrees with the paper's to within 0.3 %. The plant's flow is 0.712 of the paper's, and its duty is
0.709 of the paper's. HE2 cools the CP2 outlet from about 160 C to 45 C. In both runs stream 7 hardly condenses (vapour
fraction 0.985 on the paper's state, 0.998 in the plant), so the duty scales with the flow. The flow is smaller
because 39-REC is smaller (394 against 2,786 kmol/h). 39-REC is already excused: less CO2 dissolves in the
high-pressure flash liquid 24 (3.41 against 18.55 mol %), so less CO2 desorbs in FLASH4 and is recycled (stream 37:
363 against 2,548 kmol/h).

## HE1 (-42.3 %): follows from the same cause, plus a hotter CP1 outlet. Explained.

HE1 cools the CP1 outlet (stream 3) to 30 C. On the paper's state (d01, d08), stream 3 reaches its dew point at
43.64 C, and at 30 C its vapour fraction is 0.9665: 255 kmol/h of methanol and water condense (the paper's FLASH1
liquid 40 is 276 kmol/h). The plant's stream 3 holds 1.22 mol % methanol against the paper's 6.36 %, so its dew point
is 25.53 C, below 30 C. Nothing condenses, and HE1 only cools vapour.

| Step (CHEPTA-PR), MW | |
|---|---:|
| The paper's HE1 on its own states (d01) | 13.73 |
| of which vapour cooling, 155.3 C to the dew point 43.6 C | 9.75 |
| of which below the dew point (condensing 255 kmol/h, and cooling to 30 C) | 3.99 |
| Smaller flow on the vapour part (5,218 against 7,610 kmol/h) | -3.06 |
| No condensation (stream 2 has less methanol) | -3.99 |
| Longer vapour cooling range (162.7 to 30 C, 132.7 K, against 111.7 K) | +1.26 |
| Leaves (the plant's own: 7.85) | 7.94 |

The flow and the missing condensation both follow from the smaller 39-REC. 39-REC carries 64 kmol/h of methanol
against the paper's 484 kmol/h, because the column's vapour distillate 32 and FLASH4's vapour 37 are small when
little CO2 reaches them. The +1.26 MW works the other way. CP1 alone on the paper's own stream 2 (d07) gives 164.5 C
and 11.58 MW at CHEPTA's default isentropic efficiency of 0.75. The paper reports 155.3 C and 10.93 MW from its
printed enthalpies. So the paper's compressor is more efficient than 0.75. The paper does not print its efficiency;
the case README, "Compressors", records this. This settles the "leftover" noted in the replay README (the 162.7 C
against 155.3 C): it raises CHEPTA's HE1 and is not the cause of the shortfall. The last 0.09 MW is not traced.

## Column reboiler (+21.0 %): mostly the property model, part the dissolved CO2. Explained, but not by the follow-from rule alone.

The reboiler is not a state difference. It closes the column's energy balance: reboiler = condenser + (products -
feed). The condenser (148.36 against 143.6 MW, +3.3 %) and the net heat (-83.40 against -89.9 MW, +7.2 %) are each
within ±10 %. Their difference, 64.95 MW, is a small number taken from two large ones, so it carries both errors
amplified: 21 %.

**(a) The feed carries less heat per mole.** In both runs HE5 heats the column feed to the same temperature (82.76 C
against 82.9 C), but CHEPTA's feed is less vaporised (vapour fraction 0.812, against 0.8635 for the paper's state on
CHEPTA-PR). The column alone on the plant's own stream 29 (d03) gives the plant's reboiler exactly (64.95 MW). With the
same feed carrying the paper's heat per mole from stream 28 (39.52 MJ/kmol, Table S9; d04), the reboiler is 58.03 MW
(+8.1 %). Where that difference of 2.72 MJ/kmol (6.92 MW) comes from (d08: feeds heated from 30 C to 82.9 C at 100 kPa
on CHEPTA-PR):

| Step | MJ/kmol | Change | MW at 9,170 kmol/h | Cause |
|---|---:|---:|---:|---|
| Paper, printed (Aspen, NRTL2) | 39.520 | | | |
| CHEPTA-PR, the paper's composition | 38.382 | -1.138 | -2.90 | property model (PR against NRTL2) |
| ... with CO2 lowered to the plant's 0.24 mol % | 38.019 | -0.363 | -0.92 | less dissolved CO2 (follows from) |
| CHEPTA-PR, the plant's composition | 37.170 | -0.849 | -2.16 | less methanol in 28 (follows from, below) |
| The plant, 30 C to 82.76 C | 36.803 | -0.368 | -0.94 | HE5's outlet 0.14 K lower: HE5's 2 K approach, imposed and excused |

Stream 28 holds 4,560.9 kmol/h of methanol in the plant against 4,709.9 in the paper. The difference is the methanol
of the vapour distillate that the paper recycles: stream 32 is 289 kmol/h with 182.0 of methanol and 106.7 of CO2,
against 38.6 kmol/h with 23.8 and 14.7 in the plant. That methanol comes back through 39-REC and the FLASH1 and FLASH2
liquids (40 and 42) into 26 and 28. The vapour distillate scales with the CO2 that reaches the column (120.9 against
22.2 kmol/h in 28). So this step follows from the dissolved CO2, like the CO2 step above it.

**(b) The column's own enthalpies.** CHEPTA's NRTL refuses CO2 (no CO2 + methanol or CO2 + water pairs: d02, d06, d09,
d10 refused with missing_data). So the effect of the column's method was measured on methanol + water only, with a
total condenser: d12 and d13, with the plant's vapour + liquid condenser, were refused because without CO2 there is
no vapour distillate. The feed is the paper's methanol and water flows, heated from 30 C by the paper's 39.52 MJ/kmol.

| Run | Column method | Reboiler MW | vs 53.7 | Condenser MW | vs 143.6 | Bottoms T |
|---|---|---:|---:|---:|---:|---:|
| d17 | PR (the plant's) | 58.34 | +8.6 % | 148.47 | +3.4 % | 101.02 C |
| d16 | NRTL (CHEPTA's databank pair) | 55.39 | +3.1 % | 141.56 | -1.4 % | 99.58 C |

The bottoms temperature on NRTL is the paper's kettle temperature (99.6 C, Supplement p.11). On PR it is 1.4 K above,
in this run and in the plant (101.02 C). Changing PR to NRTL in the column lowers the condenser by 6.9 MW and the
reboiler by 2.95 MW. The same comparison with the paper's 29 at 82.9 C (d15, d14) gives the same 2.95 MW. PR's
condensing heat per mole of top vapour in the plant is 39.0 MJ/kmol, against 37.15 for the paper (143.6 MW over 3 x
4,542 + 289 kmol/h). This agrees with the condenser difference.

**The budget of the +11.25 MW** (steps are not exactly additive):

| Cause | MW | Kind |
|---|---:|---|
| Less CO2 and less recycled methanol in the feed (a) | 3.08 | follows from the excused dissolved-CO2 difference |
| HE5's outlet 0.14 K lower (a) | 0.94 | follows from HE5's imposed 2 K approach (excused) |
| Feed enthalpy, PR against NRTL2 (a) | 2.90 | property model |
| Column enthalpies, PR against NRTL (b, measured on methanol + water) | 2.95 | property model |
| Not traced | about 1.4 | within the tolerance; the condenser and the column's other differences |

So about 4.0 MW (36 %) follows from the excused cause, and about 5.9 MW (52 %) from the property model: Peng-Robinson
in the column and for the feed, against the paper's NRTL2. Decision 1 lists "another thermodynamic model" as a
possible cause. Without the property-model part the reboiler would be 64.95 - 5.85 = 59.1 MW (+10.1 %). Without the
follow-from part it would be 64.95 - 4.02 = 60.9 MW (+13.4 %). Neither part alone brings the reboiler within ±10 %.

**What is ruled out.** The paper is not inconsistent: its column balance closes to within 1.6 % on CHEPTA-PR. The
reflux is the paper's own (ratio 2). The reboiler is not a column solver artefact: the column alone (d03) reproduces
the plant exactly. It is not the feed temperature: HE5's outlet is the paper's to within 0.14 K. It is not the vapour
distillate's size alone: the paper's whole stream 29 on PR (d05, d11) gives 59.4 MW, +10.6 to +10.7 %.

**Not tested**: the column with an activity model and CO2. That needs NRTL (or Henry's law) parameters for CO2 +
methanol and CO2 + water, given as user data with a source; CHEPTA's databank has none. Aspen's NRTL2 parameters are
not printed in the paper.

## Proposals (for the maintainer; PASS_CRITERIA not edited)

1. **HE2: add it to the list of quantities that follow from the dissolved CO2.** Its duty per mole is the paper's to
   within 0.3 %, and the duty scales with the recycled flow.
2. **HE1: add it to the same list.** From the paper's 13.73 MW to the plant's 7.85 MW (both on CHEPTA-PR), the
   smaller 39-REC removes 7.05 MW: 3.06 MW of flow and 3.99 MW of condensation that does not happen. A +1.26 MW
   offset goes the other way, from the compressor efficiency, which the paper does not print. 0.09 MW is not traced.
3. **Reboiler: do not put it on the follow-from list.** Only about a third of its +21 % follows from the dissolved
   CO2. Proposed: record it as "outside ±10 %, explained: property model (PR in the column against the paper's NRTL2,
   about 5.9 MW) plus the dissolved-CO2 difference (about 4.0 MW)". The tolerance stays as written, and the item
   stays outside it. Its two parts, the condenser (+3.3 %) and the net column heat (+7.2 %), are within ±10 %.
   Whether "explained by the property model" counts as meeting criterion 2 is the maintainer's decision. To test it
   directly, CO2 + methanol and CO2 + water NRTL pairs with a source would let the column run on an activity model.
   That would be a data task for Lab, not a CHEPTA capability request: CHEPTA accepts user pairs.

## The runs

| Run | What it is | Outcome |
|---|---|---|
| d01-paper-states-pr | 19 printed streams as feeds, PR (property calculation only) | ok |
| d02-paper-states-nrtl | the same on NRTL | refused, missing_data (no NRTL pairs with CO2, H2, CO, N2) |
| d03-column-plant29 | the column alone on the plant's 29 (P, h) | ok: 64.95 MW, the plant's |
| d04-column-plant29-paper-preheat | the same composition, h28 + 39.52 MJ/kmol | ok: 58.03 MW |
| d05-column-paper29-pr | the column alone on the paper's 29 | ok: 59.42 MW |
| d06-column-paper29-nrtl | the same, column method NRTL | refused, missing_data |
| d07-cp1-paper2 | CP1 alone on the paper's stream 2 | ok: 164.5 C |
| d08-feed-composition-and-dew | stream-28 compositions at 30 and 82.9 C; dew points of stream 3 | ok |
| d09, d10 | the column on CO2 + methanol + water, NRTL | refused, missing_data (CO2 + methanol, CO2 + water) |
| d11-column-paper29-3comp-pr | the column on the paper's 29, three components, PR | ok: 59.43 MW |
| d12, d13 | methanol + water, the plant's condenser at 53 C, NRTL and PR | refused, invalid_input (no vapour distillate without CO2) |
| d14, d15 | methanol + water, total condenser, the paper's 29 at 82.9 C, NRTL and PR | ok: 59.61, 62.56 MW |
| d16, d17 | methanol + water, total condenser, the paper's preheat, NRTL and PR | ok: 55.39, 58.34 MW |

Every run's command, timing and hashes are in [run-manifest.json](run-manifest.json). CHEPTA's warnings, including
the PR k_ij sets outside their range and the CO2 + CO k_ij = 0, are kept in each summary and output, unchanged. The
NRTL column runs keep CHEPTA's note that the column's method differs from the flowsheet's: the enthalpy flow is kept
at the boundary and the temperature is found by a P-H flash.

## Full tables (printed by ../duties/duties_939ec66.py)

### Table A. The paper's duties from its own stream states

| Duty (MW) | Table S14 | From printed enthalpies (Table S9) | CHEPTA-PR on the printed states (d01) | d01 vs S14 | Plant B4581 | Plant vs S14 |
|---|---:|---:|---:|---:|---:|---:|
| HE1 (3 to 4) | 13.6 | 13.59 | 13.73 | +1.0 % | 7.85 | -42.3 % |
| HE2 hot (6 to 7) | 11.1 | 11.12 | 11.14 | +0.4 % | 7.89 | -28.9 % |
| HE2 cold (35 to 36-REC) | 11.1 | 11.02 | 11.78 | +6.1 % | 7.89 | -28.9 % |
| HE5 cold (28 to 29) | 103.3 | 103.32 | 100.35 | -2.9 % | 93.74 | -9.2 % |
| Column net, products - feed (= reboiler - condenser) | -89.9 | -89.89 | -88.48 | +1.6 % | -83.40 | +7.2 % |
| Column reboiler | 53.7 | not printed | not a state difference | | 64.95 | +21.0 % |
| Column condenser | 143.6 | not printed | not a state difference | | 148.36 | +3.3 % |

### Table B. Vapour fractions (CHEPTA-PR; the paper prints none)

| Stream | Paper's state (d01) | Plant B4581 |
|---|---:|---:|
| 3 | 1.0000 at 155.3 C | 1.0000 at 162.67 C |
| 4 | 0.9665 at 30.0 C | 1.0000 at 30.00 C |
| 6 | 1.0000 at 158.6 C | 1.0000 at 169.44 C |
| 7 | 0.9846 at 45.0 C | 0.9983 at 45.00 C |
| 28 | 0.0120 at 30.0 C | 0.0000 at 30.00 C |
| 29 | 0.8635 at 82.9 C | 0.8121 at 82.76 C |
| 31-MEOH | 0.0040 at 53.0 C | 0.0000 at 53.00 C |
| 32 | 0.9705 at 53.0 C | 1.0000 at 53.00 C |

### Table C. HE1 split at the dew point (d08: dew points at 412 kPa)

Paper's stream 3 (7610 kmol/h): dew point 43.64 C; vapour cooling 155.3 C to the dew point 9.75 MW; dew point to 30 C (VF 0.9665, 255 kmol/h condensed) 3.99 MW.
Plant's stream 3 (5218 kmol/h, 162.7 C): dew point 25.53 C, below HE1's 30 C, so HE1 only cools vapour: 7.85 MW.
Steps from the paper's 13.73 MW (CHEPTA-PR): smaller flow on the vapour part -3.06; no condensation -3.99; longer vapour range (132.7 K against 111.7 K) +1.26; leaves 7.94 MW against the plant's 7.85.
CP1 alone on the paper's stream 2 (d07, efficiency 0.75): outlet 164.5 C, 11.58 MW, against the paper's 155.3 C and 10.93 MW (printed enthalpies).

### Table D. HE2 per mole

- paper (printed): 11.12 MW over 7333 kmol/h = 5.460 MJ/kmol
- paper (CHEPTA-PR, d01): 11.14 MW over 7333 kmol/h = 5.471 MJ/kmol
- plant: 7.89 MW over 5218 kmol/h = 5.443 MJ/kmol
- flow ratio plant/paper 0.712; duty ratio 0.709

### Table E. Heat added to the column feed per mole, 28 to 29 (MJ/kmol)

| Step | MJ/kmol | Change | MW at the plant's 9,170 kmol/h |
|---|---:|---:|---:|
| Paper, printed (Aspen, NRTL2) | 39.520 |  |  |
| CHEPTA-PR, paper's composition, 30 to 82.9 C (d08 PA) | 38.382 | -1.138 | -2.90 |
| CHEPTA-PR, paper's composition with CO2 at the plant's 0.24 % (d08 PAlowCO2) | 38.019 | -0.363 | -0.92 |
| CHEPTA-PR, plant's composition, 30 to 82.9 C (d08 PL) | 37.170 | -0.849 | -2.16 |
| Plant B4581 (HE5, 30 to 82.76 C) | 36.803 | -0.368 | -0.94 |

VF at 82.9 C (CHEPTA-PR): paper's composition 0.8635, with CO2 lowered 0.8424, plant's composition 0.8209; plant's 29 at 82.76 C 0.8121.
Stream 28 methanol and CO2 (kmol/h): paper 4709.9, 120.9; plant 4560.9, 22.2. Vapour distillate 32 (kmol/h total, methanol, CO2): paper 289, 182.0, 106.7; plant 38.6, 23.8, 14.7.

### Table F. The column alone (diagnostics; the column specification is the plant's)

| Run | Feed | Feed VF | Feed h, J/mol | Reboiler MW | vs 53.7 | Condenser MW | vs 143.6 | Net (reb - cond) MW | Vapour distillate kmol/h |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| plant-pr-B4581 | the plant (compared run) | 0.8121 | -5593.8 | 64.95 | +21.0 % | 148.36 | +3.3 % | -83.40 | 38.6 |
| d03-column-plant29 | plant's 29 (P, h) | 0.8121 | -5593.8 | 64.95 | +21.0 % | 148.36 | +3.3 % | -83.40 | 38.6 |
| d04-column-plant29-paper-preheat | plant's 29 composition, h28 + the paper's 39.52 MJ/kmol | 0.8769 | -2876.5 | 58.03 | +8.1 % | 148.36 | +3.3 % | -90.33 | 38.5 |
| d05-column-paper29-pr | paper's 29 (flow, composition, 82.9 C, 1 bar) | 0.8635 | -3461.6 | 59.42 | +10.6 % | 147.75 | +2.9 % | -88.33 | 298.3 |

d02-paper-states-nrtl: missing_data (No NRTL parameters for: Carbon dioxide + Hydrogen; Carbon dioxide + Carbon monoxide; Carbon dioxide + Methanol; Carbon dioxide + Water; Carbon dioxide + Nitroge...)

d06-column-paper29-nrtl: missing_data (Column COLUMN: its own property method (NRTL): No NRTL parameters for: Carbon dioxide + Hydrogen; Carbon dioxide + Carbon monoxide; Carbon dioxide + Methanol; C...)

### Table G. The column's own method (methanol + water, or CO2 + methanol + water; diagnostics)

| Run | Components, condenser | Column method | Feed | Feed VF (PR) | Reboiler MW | vs 53.7 | Condenser MW | vs 143.6 | Bottoms T, C |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| d11-column-paper29-3comp-pr | CO2, MeOH, H2O; plant's (V+L at 53 C) | PR | paper's 29 at 82.9 C | 0.8634 | 59.43 | +10.7 % | 147.77 | +2.9 % | 101.02 |
| d15-column-paper29-meoh-water-total-pr | MeOH, H2O; total | PR | paper's 29 at 82.9 C | 0.8372 | 62.56 | +16.5 % | 148.47 | +3.4 % | 101.02 |
| d14-column-paper29-meoh-water-total-nrtl | MeOH, H2O; total | NRTL | paper's 29 at 82.9 C | 0.8372 | 59.61 | +11.0 % | 141.56 | -1.4 % | 99.58 |
| d17-column-meoh-water-paper-preheat-total-pr | MeOH, H2O; total | PR | 30 C + the paper's 39.52 MJ/kmol | 0.8763 | 58.34 | +8.6 % | 148.47 | +3.4 % | 101.02 |
| d16-column-meoh-water-paper-preheat-total-nrtl | MeOH, H2O; total | NRTL | 30 C + the paper's 39.52 MJ/kmol | 0.8763 | 55.39 | +3.1 % | 141.56 | -1.4 % | 99.58 |

Refused (kept): d02-paper-states-nrtl: missing_data, No NRTL parameters for: Carbon dioxide + Hydrogen; Carbon dioxide + Carbon monoxide; Carbon dioxide + Methanol...; d06-column-paper29-nrtl: missing_data, Column COLUMN: its own property method (NRTL): No NRTL parameters for: Carbon dioxide + Hydrogen; Carbon dioxi...; d09-column-plant29-3comp-nrtl: missing_data, Column COLUMN: its own property method (NRTL): No NRTL parameters for: Carbon dioxide + Methanol; Carbon dioxi...; d10-column-paper29-3comp-nrtl: missing_data, Column COLUMN: its own property method (NRTL): No NRTL parameters for: Carbon dioxide + Methanol; Carbon dioxi...; d12-column-paper29-meoh-water-nrtl: invalid_input, Column COLUMN: with a condenser temperature of 326.1 K the vapour + liquid condenser has no vapour distillate ...; d13-column-paper29-meoh-water-pr: invalid_input, Column COLUMN: with a condenser temperature of 326.1 K the vapour + liquid condenser has no vapour distillate ...
