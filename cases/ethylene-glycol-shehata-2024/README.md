# Ethylene glycol by direct hydration of ethylene oxide (Shehata, Nady & Gad 2024): prepared for CHEPTA

| In one look | |
|---|---|
| Decision | **Complete by the maintainer's rulings, confirmed by the maintainer on 2026-12-23** ([brief](../../docs/plants/ethylene-glycol.md)). It replaces the draft verdict "partial" in the "Simulated" row, which was written before decision 4 (a purer product counts when its flow is within tolerance) |
| Paper | Shehata, Nady, Gad, Shoaib & Bhran 2024, *Sci. Rep.* 14, 28375, doi 10.1038/s41598-024-77713-y (CC BY 4.0, p.19). The **direct hydration plant** (Fig. 5, Table 3); the paper's ethylene carbonate route and ethylene oxidation section are outside this case |
| Plant | 21 blocks on Fig. 5 plus three adjust blocks: two mixers, feed/product exchanger E-105, feed heater E-100, hydration reactor, three valves and evaporators (1600, 804.5, 400 kPa) each with a vapour cooler, vacuum dehydration column (15 trays, 15/20 kPa), vacuum MEG column (26 trays, 12.5/13 kPa), water mixer, chiller, two pumps, one recycle. 1160 kmol/h EO and 1130 kmol/h water in; 1113 kmol/h MEG (0.9977) and 20.43 kmol/h DEG + TEG out; 9870 kmol/h of water recycled |
| Transcribed | the 14 streams of Table 3 (mass t/yr, kmol/h, 8 mole fractions) and the T and P printed on Fig. 5 for 30 streams in [streams.json](streams.json); every block, connection, setting of Table 1 and p.8, and the 15 energy streams of Table 8 in [equipment.json](equipment.json); each value with its locator and as printed |
| Paper's own balances | **close within rounding except in three places**: the water recycle (11 is 3 kmol/h above WATER REC), and so the plant's water (+3.5 kmol/h); the MEG column, whose feed has no water (0.0) while its products carry 0.0023 (2.6 kmol/h). Two streams' mole fractions do not sum to 1 (MEG Column FEED 0.9978, DEG+TEG 1.0023). Everything else, reactor atoms included, closes ([STREAM_AUDIT.md](STREAM_AUDIT.md)) |
| Text against tables | 11 disagreements kept (below), among them the feed heater (4.446 MW in the text, 44,462.57 kW in Table 8), the evaporators' share of the water (75 % in the text, 29.8 % from Table 3) and the reactor selectivity (85/15 in Table 1, 98/2 from Table 3) |
| Simulated | **CHEPTA main abe544f (built from source; reports 0.6.4), 2026-12-09: plant closed** on the first attempt (w01, 54 s; pin read from the summary of its rerun w01-r2), no 195 C cap (proposal 0033); R1-R3 agree with CHEPTA's coordinator. Compared run: w01-r2 (MEG as a side stream, as the text p.8 says). Draft verdict after the maintainer's rulings: **partial**, on the MEG purity (+0.19 points, purer than the paper's, from Lab's 5 kmol/h top stream); E-100 and reactor duties are explained from the paper's own balance (+24.5 / +30.5 %, the pair +7.5 %); chiller and E-102 within ±10 % from the paper's states. See "Stage on CHEPTA main abe544f" below. Earlier: chepta 0.6.4 (2026-12-08), Table 3 baseline unit by unit, plant not closed in 4 attempts. The 0.6.3 runs in before-rule-a-stop/ stay quarantined and void |
| For the maintainer | [DATASET_TABLE.md](DATASET_TABLE.md): one page with streams, units, what is known and missing, the planned blocks and method, open questions |
| Reviewed | AI full check (Claude Opus 5.5, 2026-11-27): [dataset/reviews/eg-dataset-table-review.md](../../dataset/reviews/eg-dataset-table-review.md), 2 major, 8 minor, 7 nits, fixed or answered in its "Follow-up by the builder". **Person spot check: not yet** (the maintainer records it). Draft, written by an AI session on 2026-11-27 |

The paper's numbers are an Aspen HYSYS 11 simulation ("glycol package", conversion reactors; Table 1, p.3), not
measurements: agreement with CHEPTA, later, will be two models agreeing.

## Stage on CHEPTA main abe544f (2026-12-09): plant closed, draft verdict partial

Written by an AI worker session (Claude Opus 5.5), 2026-12-09, Lab Turn 3. **Every run: CHEPTA main
`abe544f566db0688fee503c587bfe22116044b91`, built from source (the library reports "0.6.4"; not an npm release)**,
Wilson for the whole plant. Draft: no person has checked it, no human review is recorded. Runs, failures included,
with CHEPTA's code, message, time and the commit: [chepta-abe544f/results/runs.json](chepta-abe544f/results/runs.json);
builders in [chepta-abe544f/](chepta-abe544f/) (`run.py`, `steps_q.py`, `steps_u.py`, `steps_w.py`; the 0.6.4
`model.py` and `steps_*.py` are imported unchanged). Details and every number: [COMPARISON.md](COMPARISON.md), its
abe544f section.

| Date | Who | Decision |
|---|---|---|
| 2026-12-09 | CHEPTA (relayed by the coordinator) | proposal 0033 accepted: a dilute supercritical component in an activity-model liquid, T up to 1.2 Tc, at most 0.05 summed mole fraction. Lab's 195 C cap is lifted |

- **R1-R3** (the reduced requests, unchanged): all `ok` and as CHEPTA's coordinator expected (R1 422.686 K; R2 VF
  0.104, x_EO 0.0452 with the 0033 warning; R3 in 30.9 s, side draw 1,113.02, bottoms 20.09 kmol/h). **a03 and a05**
  now `ok` (x_EO 0.0446 and 0.0155, 0033 warning).
- **Units at the paper's temperatures:** E-100 to 200 C 55.6 MW (+25 % against Table 8), reactor at 199 C -42.9 MW
  (+30.5 %); their sum +9.3 %. CHEPTA puts 12 % of stream 3 (EO-rich) in the vapour, about 15.7 MW that E-100 pays and
  the reactor returns (Lab's estimate); a liquid stream 3 at 200 C is outside 0033's bound (x_EO 0.109; run u05,
  refused). The three effects at the paper's pressures: 199.63 / 174.40 / 148.70 C, **duty 18,100 kW against 17,757
  (+1.9 %)**, water removed 2,875 against 2,885 kmol/h. Dehydration tower and MEG column unchanged from 0.6.4 (replays
  identical).
- **Plant closed** (w01, 54.3 s): 0.6.4's p03 formulation without the cap; tear residual 3.4e-12, all four design specs
  met, balance 3e-8 kmol/h. MEG 1,111.54 kmol/h (-0.13 %), 0.99961 mol (99.949 wt %); water removed -0.36 %; WATER REC
  +0.04 %; dehydration distillate -0.01 %; evaporators +1.9 %; tower reboiler +0.4 %, MEG reboiler +0.6 %.
- **Sensitivity, Fig. 5's MEG column (MEG as distillate)**: w02 failed on Lab's make-up start value (exit 5, the loop
  draining water); w03, with the start value from the water balance, **closed** (48.6 s): MEG 1,113.63 kmol/h (+0.06 %),
  0.9977 mol (+0.003 points).
- **Draft verdict against the draft pass criteria, first version: partial**, before the maintainer's rulings: E-100
  +25 %, Q-100 +31 %, E-101 +14 %, E-102 -10.4 %; w01's MEG purity +0.19 points.
- **The maintainer's rulings (2026-12-09)** and their results (COMPARISON.md, "The maintainer's rulings"):
  - **Duties from the paper's own balance** (run x02, CHEPTA as a property calculator):
    - E-100 is +24.5 % and the reactor +30.5 % from Table 3's own states, against +25.0 % and +31.0 % in the plant;
      the pair is +7.5 %. The gap sits at stream 3, which CHEPTA finds 12.15 % vapour at 200 C and 3480 kPa.
      Neither Table 3 nor Fig. 5 gives its phase.
    - From the paper's states the chiller is -16,450 kW against 16,645 (1.2 % less heat removed) and E-102 is
      -8,096 against 8,348 (3.0 % less), both within ±10 %. The plant's misses follow from the one-pressure
      dehydration column (distillate 8.6 K warmer) and CHEPTA's EVA_1 vapour.
  - **MEG column as the text defines it** ("withdrawn as a side stream", p.8): the compared run is **w01 (w01-r2)**
    and no rerun is needed. Its purity is +0.19 points over the paper's, from Lab's top stream; w03 stays a
    sensitivity run.
  - **The 1 kmol/h purge** is a model addition: water 0.98 kmol/h, 0.09 % of the make-up; MEG 0.0002 %. No
    no-purge closure was tried.
- **Draft verdict after the rulings: partial.** Closed. The item that fails is the MEG purity (+0.19 points); the
  tolerance is not loosened. The duty explanations hold if the maintainer counts w01's purity (purer than the paper's,
  on grade) as "met".
- No unit stopped the plant: **no new engine request.**

## Stage on chepta 0.6.4 (2026-12-08): rule A met, Table 3 baseline unit by unit, plant not closed (3 attempts)

Written by an AI worker session (Claude Opus 5.5), 2026-12-08. **Every run: chepta 0.6.4, branch-pinned (stacked on
PR #43)** (npm `chepta@0.6.4`, tag v0.6.4, commit 53769a5), Wilson for the whole plant. Draft: no person has checked
it, no human review is recorded. Runs, failures included, with CHEPTA's code, message and time:
[chepta-0.6.4/results/runs.json](chepta-0.6.4/results/runs.json); the request builders are
[chepta-0.6.4/](chepta-0.6.4/) (`model.py`, `steps_*.py`, `run.py`). The 49 runs in
[before-rule-a-stop/](before-rule-a-stop/README.md) stay **quarantined and void**; no number from them is used here.

**Decisions recorded for this stage**

| Date | Who | Decision |
|---|---|---|
| 2026-12-08 | the maintainer | Boundary: stream 4 feeds the first effect; stream 1 leaves the third effect to the dehydration tower; WATER REC also collects the dehydration water. **Table 3 is the baseline**: the three effects remove about 2,885 of 9,683 kmol/h water (29.8 %). The text's "about 75 %" is a sensitivity case, only after the baseline (not run here) |
| 2026-12-01 | the maintainer | Units the paper runs at 199-203 C run at 195 C (below EO's critical temperature in CHEPTA), as an adjustment; Wilson for the whole plant |
| 2026-12-08 | the coordinator, relaying | Evaporator duty compared with 17.8 MW = Q1+Q2+Q3 (17,757 kW, Table 8), heat passed between effects not counted twice; heat integration and costing are 0.8 work |

### The plant in plain words

Fresh ethylene oxide and recycled water (about 9 mol water per mol oxide) are mixed, pumped to 3.5 MPa, warmed against
the MEG product and heated to reaction temperature. In the reactor nearly all the oxide reacts: mostly with water to
MEG, a little with MEG to DEG and with DEG to TEG; the large water excess keeps the heavy glycols down. The reactor
outlet (stream 4: 88 % water) then loses part of its water in **three evaporator effects** at falling pressure (1600,
804.5, 400 kPa): each is a valve and a heated flash, and each vapour is cooled. They remove 29.8 % of the water
(Table 3). The remaining 86 % water solution (stream 1) goes to a **vacuum dehydration tower** (15-20 kPa) that
boils off the rest of the water overhead and leaves crude glycol (98 % MEG) at the bottom. A second **vacuum MEG
column** (12.5-13 kPa) separates the MEG product from a heavy DEG + TEG stream; MEG is drawn as a side stream so that
the little water left leaves in a small top stream. All the water (the effects' condensed vapours, the dehydration
distillate, the MEG column's top) is mixed (WATER REC), chilled, pumped and sent back to the reactor; a make-up
replaces the water the reaction consumes.

### Results (details in [COMPARISON.md](COMPARISON.md); rule A in [RULE_A.md](RULE_A.md); requests in [CHEPTA_REQUESTS_0.6.4.md](CHEPTA_REQUESTS_0.6.4.md))

- **Rule A met**: TEG is a released component of 0.6.4; every pair exists (5 fitted or databank, 5 estimated by
  Modified UNIFAC 2.0); no unit stopped by TEG's data.
- **Reactor**: stream 4 reproduced (conversions imposed from Table 3's extents, so by construction); duty -40.5 MW
  predicted vs Q-100 -32.9 MW.
- **Feed heater**: 51.8 MW predicted (to 195 C) vs 44.46 MW (Table 8) and 4.446 MW (text): supports Table 8.
- **Three effects**: matched by their vapour flows; water removed 2,875 vs 2,885 kmol/h (29.7 vs 29.8 %);
  EVA_2 174.43 C (paper 175), EVA_3 148.71 C (150), EVA_1 at 195 C needs 1453 kPa (paper 202.8 C, 1600 kPa).
  **Duty 19,336 kW vs 17,757 kW (+8.9 %).** Dissolved EO sets most of the vapour (limiting case c01-c04).
- **Dehydration tower**: streams reproduced (distillate 6801 vs 6802 kmol/h; bottoms 149.3 vs 149 C); at the paper's
  condenser duty the reboiler is 94,772 vs 94,108 kW (+0.7 %).
- **MEG column**: MEG as a side draw: 1107.99 vs 1113 kmol/h (-0.45 %), 99.951 wt % MEG, 0.004 wt % water, 0.045 wt %
  DEG (meets polyester grade; the paper's own product does not on water); reboiler 21,017 vs 20,870 kW (+0.7 %).
  Table 3's heavy product (20.43 kmol/h with 0.472 MEG) is infeasible by mass balance (h01, h04).
- **Plant: not closed** (stop condition: at most 3 whole-plant attempts). Water loop closed with one tear (11),
  a splitter fixing 11 at 9870 kmol/h, the make-up by design spec (purge 1 kmol/h), the effects by design specs on
  their vapours. The loop was converging (tear change 2.8e-3 then 3.4e-4 per pass) when a column failed:
  - p01 (Broyden) and p02 (direct substitution), identical: the **dehydration tower** (bottoms fixed 1133 kmol/h +
    the paper's condenser duty) did not converge at iteration 3. Same failure without acceleration, so not the guess.
    The loop's net change per pass (MEG +3.36, water -3.34 kmol/h) shows why: with the tower's bottoms and the MEG
    side draw both at fixed rates, the MEG made (about 1111.6 kmol/h net, Table 3 extents) has fixed exits (about
    1108) and accumulates in the water recycle. A specification error of Lab's, not CHEPTA's.
  - p03 (rates freed: tower by reflux 0.3304 + water 0.0020 in bottoms; MEG column with its side-draw rate free): the
    **MEG column** was refused at iteration 2: "a side draw whose rate is found among the MESH equations takes a
    product specification". Reduced (r01, r02): inside a loop the side-draw rate's search is bracketed to 80 % of the
    feed and misses the answer (97 %, found alone in h07): **request R3**.
  - **p04** (the coordinator's decision, 2026-12-08, exactly one further run: the formulation recommended after p03,
    avoiding both the specification error and R3): p03's tower (free bottoms) with p01's MEG column (side draw fixed,
    heavy free). Failed on the first pass in the **MEG column**: its bubble-point start met EO above its critical
    temperature (469.03 K; request R2) and both continuations stopped. Not tuned further.
  - **Disposition:** Table 3 baseline reproduced unit by unit; plant not closed on 0.6.4; R3 and the reformulation
    recorded. The 75 % sensitivity case was not run.

### Adjustment table

| Unit | Setting | Paper | Ours | Change | Why | Runs |
|---|---|---|---|---|---|---|
| Fresh EO | state | 149.6 C, 3534 kPa (bubble point) | 149.5 C, 3534 kPa | -0.1 K, given by T | a P + VF = 0 feed is refused when a glycol is listed (request R1); CHEPTA's bubble temperature is 149.54 C | a01, reduced/r1-control-eo-only |
| E-100, reactor | outlet T | 200 / 199 C | 195 C | -5 / -4 K | the maintainer's cap (2026-12-01): EO's critical temperature 195.77 C | a02-a05 |
| E-100, reactor | pressure | 3450 to 3480 kPa | 3450 kPa in the plant (3480 alone) | -30 kPa | a heater does not raise pressure | a02, p01 |
| Reactor | model | conversion reactor (Table 1) | conversion reactor, extents from Table 3 imposed as series conversions | none | Table 1's 85/15 selectivity disagrees with Table 3 (98/2); Table 3 is the baseline | a04 |
| EVA_1 | P, T | 1600 kPa, 202.8 C | **1452.6 kPa**, 195 C | -147 kPa | the cap; P set by a design spec on the paper's vapour (810 kmol/h) | b01, d01, e01, e04 |
| EVA_2 | T | 175 C | **174.43 C** | -0.57 K | design spec on the vapour (1203 kmol/h); P + VF refused at 804.5 kPa (R1) | b03, b04, d02, e02, e04 |
| EVA_3 | T | 150 C | **148.71 C** | -1.29 K | design spec on the vapour (1052 kmol/h) | b05, b06, e04 |
| E-104 | outlet P | 895 kPa | 804.5 kPa | -90.5 kPa | outlet kept at the effect's pressure (a cooler) | e04 |
| Dehydration tower | trays, pressure | 15 trays, 15 / 20 kPa | 17 equilibrium stages, 20 kPa | one pressure | a CHEPTA column has no pressure drop; 20 kPa (reboiler) kept, 15 kPa checked | f01, f02 |
| Dehydration tower | feed stage | not printed | 5 | - | 5, 9, 13 give the same products; 5 is fastest | f01 |
| Dehydration tower | specifications | not printed | unit: bottoms 1133 + water 0.0023; plant: bottoms 1133 + the paper's condenser duty 107,392.75 kW | - | the separation first; the paper's duty reproduces its reboiler within 0.7 % | f01, g01, g02 |
| MEG column | trays, pressure | 26 trays, 12.5 / 13 kPa | 28 stages, 13 kPa | one pressure | as above | h06, h07 |
| MEG column | draw | side draw (text p.8; the maintainer) | liquid side draw on stage 4 + distillate 5 kmol/h | - | the side draw sends the water overhead | h07 |
| MEG column | specifications | heavy 20.43 kmol/h with 0.472 MEG | heavy rate free; MEG 0.472 in heavy + condenser 21,513.56 kW (unit); side rate 1107.99 + D 5 + condenser (plant) | heavy -0.31 kmol/h | 20.43 with 0.472 MEG is infeasible (DEG + TEG fed = 19.94 kmol/h) | h01, h04, h06, h07 |
| E-105 | exchanger | feed / product exchanger | open: a heater (cold side to 41.12 C) and a cooler (hot side to 34.65 C) | not coupled | keeps one recycle loop; duties compared | p01-p04 |
| Water loop | recycle and make-up | 11 = 9870 kmol/h, make-up 1130 | splitter fixes 11 at 9870, make-up by design spec, purge 1 kmol/h | +1 kmol/h purge | the loop's water needs an exit that depends on its inventory; Table 3's own water balance is 3.5 kmol/h off (audit) | p01-p04 |
| Fresh EO | state (abe544f) | 149.6 C, 3534 kPa | 149.5 C kept in the plant | -0.1 K | R1 is fixed (a01 on abe544f: 149.54 C by P + VF); the T-given feed kept so w01 differs from p03 only by the cap | a01 (abe544f), w01 |
| E-100, reactor | outlet T (abe544f) | 200 / 199 C | **200 / 199 C** | none | cap lifted (proposal 0033) | a03, u01, w01-w03 |
| EVA_1 | P, T (abe544f) | 1600 kPa, 202.8 C | **1600 kPa, 199.63-199.66 C** | -3.1 K | the paper's P; T by the design spec on vapour 7 (810 kmol/h), as for EVA_2 and EVA_3 | u02-u04, w01-w03 |
| EVA_2, EVA_3 | T (abe544f) | 175, 150 C | 174.42-174.44, 148.73-148.75 C | -0.6, -1.3 K | design specs on vapours 16, 18 | u04, w01-w03 |
| MEG column | layout (abe544f) | MEG at the top (Fig. 5) / side stream (p.8) | w01: side draw free + top 5 kmol/h (the maintainer's choice); w03: MEG as distillate (Fig. 5) | - | w01's purity +0.19 points; w03 tests the paper's | w01, w03 |
| Water loop | make-up start value (abe544f) | - | 1132.5 (w01, w02); 1134.6 (w03) | start value only | w02 drained at 1132.5 when the MEG takes the water | w02, w03 |

## Why this plant

Process 3' of [docs/NEXT_PLANTS.md](../../docs/NEXT_PLANTS.md), approved by the maintainer on 2026-11-13 in place of
ethanol to ethylene / diethyl ether. It brings what the two closed plants lack: heavy side products from consecutive
reactions, a multiple-effect evaporator train, vacuum columns with a heat-sensitive product, and a large liquid
recycle. Its mixture overlaps no register row yet; four new rows are added (below).

## Flowsheet (Fig. 5, p.10; Table 1, p.3; text pp.6 and 8)

| Block | Type as drawn | In | Out | Settings printed |
|---|---|---|---|---|
| MIX-102, MIX-100 | mixers | WATER MKUP + 11; Water FEED + Ethylene Oxid | Water FEED; 2 | none |
| E-105 | feed/product exchanger | 2 (cold), 21 (hot) | 22, MEG To Storage | outlets 41.12 C and 34.65 C (Fig. 5); no duty |
| E-100 | feed heater | 22 | 3 (*200 C, *3480 kPa) | 44,462.57 kW (Table 8); "4.446 MW" (p.8) |
| Hydration Reactor | conversion reactor, vapour (10) and liquid (4) outlets | 3 | 10 (0 kmol/h), 4 | 85/15 MEG/(DEG+TEG) selectivity (Table 1); plug flow 77.8 m x 0.55 m, 199 C, 3480 kPa, 3 min, "endothermic" (p.8); Q-100 -32,917.29 kW (Table 8) |
| VLV-100, EVA_1, E-102 | valve, evaporator, vapour cooler | 4 | 5 (liquid), 17 (cooled vapour 7) | 1600 kPa; Q1 8,879.99 kW; "First Effect" 8,348.11 kW |
| VLV-101, EVA_2, E-104 | same | 5 | 6, 20 | 804.5 kPa; Q2 3,839.25 kW; "Second Effect" 12,793.01 kW |
| VLV-102, EVA_3, E-103 | same | 6 | 1, 19 | 400 kPa; Q3 5,037.75 kW; "Third Effect" 11,709.60 kW |
| ADJ-1, ADJ-2, ADJ-3 | HYSYS adjust blocks | - | - | targets not printed |
| Dehydration Tower | column, condenser + reboiler | 1 | Water Rec 5 (50.74 C, 15 kPa), MEG Column FEED (149 C, 20 kPa) | 15 sieve trays, 15/20 kPa (Table 1); "85 mm Hg" (p.8); 107,392.75 / 94,108.24 kW |
| Purification Tower | column, condenser + reboiler | MEG Column FEED | MEG (136.7 C, 12.5 kPa), DEG+TEG (190 C, 13 kPa) | 26 sieve trays, 12.5/13 kPa (Table 1); MEG "as a side stream" (p.8); 21,513.56 / 20,870.47 kW |
| P-101 | pump | MEG | 21 (*1900 kPa) | 47.13 kW |
| MIX-101, E-101, P-100, RCY-1 | water mixer, chiller, pump, recycle | 10, 17, 20, 19, Water Rec 5 | WATER REC, 12 (0.7706 C, 10 kPa), 13 (*3500 kPa), 11 | Q-104 16,645.27 kW; Q-105 231.27 kW |

`*` is kept as printed on Fig. 5 (Lab reads it as HYSYS's mark of a specified value). Connections are Lab's reading of
the drawing; equipment.json holds every setting with its locator.

## What the audit found ([STREAM_AUDIT.md](STREAM_AUDIT.md), [balance-results.json](balance-results.json))

Run `python cases/ethylene-glycol-shehata-2024/audit_balances.py` from the repository root (no third-party packages).
Tolerances are the sums of the rounding bounds of the printed digits (stream 4 is printed "1.10e+004", ±50 kmol/h).

- **Reactor** (with the mixers and feed exchangers, whose streams are not in Table 3): total -0.005 kmol/h, C -0.51,
  H -0.52, O -0.005 kmol/h; extents 1131.39 (Eq. 5), 19.8 (Eq. 6), 8.8 (Eq. 7) kmol/h; EO conversion per pass 87.2 %
  (all derived).
- **Evaporators and dehydration column:** the tops are not printed; by difference 810, 1203, 1052 and 6802 kmol/h
  (from the printed totals; 810.0, 1203.9, 1051.9, 6803.7 from the component flows), none negative beyond rounding.
  A weak check: stream 4's ±50 kmol/h is about ±6 % of EVA_1's vapour. Their sum against WATER REC closes for every component (largest MEG -1.03 kmol/h,
  tolerance 6.7).
- **Water recycle** (WATER REC to 11): **+3.0 kmol/h of water, tolerance 1.0: does not close** (HYSYS's recycle
  tolerance).
- **MEG column:** total +0.43 kmol/h (within 1.0), DEG and TEG close; **water +2.61 kmol/h, tolerance 0.11: does not
  close** (feed 0.0, products 0.0023). The feed's fractions sum to 0.9978 and the heavy product's to 1.0023: the
  missing 0.0022 in the feed and the extra 0.0023 in DEG+TEG look like the same water, misplaced (Lab's reading, not a
  correction).
- **Plant:** atoms close (C -0.38, H +6.2, O +3.3 kmol/h within 4.9, 13.0, 4.6); **water +3.48 kmol/h against 0.72:
  does not close**, the recycle's 3 kmol/h carried through. Mass 626,000 in, 626,470 t/yr out (+0.075 %).
- **Hours per year:** every stream's printed mass and moles give 8755-8768 h/yr: Table 3 uses 8760 h/yr (derived).

### The paper's text against its tables (kept, not fixed)

| # | Item | Table or figure | Text |
|---|---|---|---|
| 1 | Feed heater duty | 44,462.57 kW (Table 8) | 4.446 MW (p.8) |
| 2 | Water removed by the evaporators | 29.8 % of stream 4's water (derived from Table 3) | about 75 % (p.8) |
| 3 | Reactor selectivity | 98.2 % of the glycols formed are MEG, 96.5 wt % (derived from Table 3); p.13's "96 wt% yield of MEG" agrees | 85 / 15 (Table 1) |
| 4 | Reactor model | conversion reactor (Table 1), vessel icon on Fig. 5 | plug flow reactor 77.8 m x 0.55 m (p.8) |
| 5 | Dehydration column pressure | 15 / 20 kPa (Table 1, Fig. 5) | 85 mm Hg = 11.33 kPa (p.8, converted) |
| 6 | MEG draw | MEG at the condenser pressure 12.5 kPa, no other top product on Fig. 5 | side stream (p.8) |
| 7 | Heavy product temperature | DEG+TEG 190 C (Fig. 5) | MEG column below 170 C (p.8) |
| 8 | Water to EO (approximate, a soft disagreement) | 8.13 (all water / all EO at the reactor inlet), 8.35 (recycle water / fresh EO), 9.32 (all water / fresh EO, close to a nominal 10:1), derived | 10:1 (pp.6, 8) |
| 9 | Heat of reaction | Q-100 -32,917.29 kW; the paper's own total (the signed sum of Table 8 is 322,961.68 kW, the text's 323 MW, p.14) treats it as heat removed | "endothermic" (p.8); the knowledge-base record shehata-2024-meg-routes already notes this sentence disagrees with the usual chemistry |
| 10 | Heating of the water section | Q1 + Q2 + Q3 + DEH REQ Q = 111.87 MW (derived); 219.258 MW only with the condenser DEH CON Q added | "219.258 MW for heating purposes" (p.14) |
| 11 | Direct minus indirect energy | 323 - 54.7 = 268.3 MW from the text's own totals (p.14, derived) | "279 megawatts" (abstract, p.1) |

Also: feed heated to 200 C on Fig. 5, to 270 C in the block diagram text (p.6); Eq. 7 prints DEG as C4H10O4 and TEG as
C6H14O5 (p.6; the audit's C6H14O4 is Lab's); p.8 names E-105 and E-100 together before the 4.446 MW;
the text says the vapour of each effect heats the next (p.8), but the model has separate heat inputs (Q2 3,839 kW
against the first effect's condenser 8,348 kW); the text names chilled water for E-105 (p.8), Fig. 5 draws process
streams on both sides. Table 8 matches the text where the text names it: the signed total (323 MW), the evaporators
(17.76 MW), the MEG column (20.87 / 21.51 MW).

## Components and property method (written 2026-11-27 for chepta 0.6.2/0.6.3; TEG is now in 0.6.4, see RULE_A.md)

| Paper | CHEPTA | Note |
|---|---|---|
| H2O, EO, MEG, DEG | water, ethylene-oxide, ethylene-glycol, diethylene-glycol | in CHEPTA 0.6.2 (data/vocabulary.json) |
| TEG | **none** | needs user data: molar mass, critical constants and acentric factor, a vapour-pressure correlation valid at 13-20 kPa, ideal-gas heat capacity, liquid density, enthalpy of vaporization and of formation, and NRTL pairs with water, MEG and DEG (or UNIFAC groups). Open sources to check: NIST Chemistry WebBook (CAS 112-27-6), ChemSep v8.3's pure-component databank (CHEPTA already uses it, Artistic License 2.0 as CHEPTA records), open VLE measurements. **No value entered.** Fallback: lump into DEG, declared |
| O2, ethylene, CO2 | left out | 0.0 in every stream of Table 3 |

**Method: NRTL** in every block (activity model, ideal-gas vapour), **Wilson as a variant**. The paper used HYSYS's
glycol package, whose model is not printed. Reason, from chepta 0.6.2's own data files (`components.json`,
`binaries.json` in the npm package of the pin, read without running CHEPTA):

- Water, EO, MEG and DEG are polar, associating liquids with no light gas: an activity model, as CHEPTA's method guide
  (v0.6.2) recommends.
- The plant spans 10-3534 kPa. The feed train, reactor and pumps (3450-3534 kPa) hold liquid only, but **EVA_1 makes
  vapour at 1600 kPa and 202.8 C** with an ideal-gas vapour.
- **EVA_1, the reactor (199 C) and streams 3 and 15 (200, 199.2 C) are above EO's critical temperature** (468.92 K =
  195.77 C in chepta 0.6.2); the method guide's rule 1 says an activity model needs every liquid component below it.
- Pairs in chepta 0.6.2: water + MEG NRTL fitted (Kamihama 2012, 101.3 kPa); DEG + MEG NRTL fitted (Yang 2014, 40 kPa);
  DEG + water NRTL from the ChemSep databank; **EO + water only Wilson** (ChemSep databank); **EO + MEG and EO + DEG
  none**. Under NRTL every EO pair is estimated from Modified UNIFAC 2.0; under Wilson, EO + water is from the databank
  and the EO + glycol pairs are still estimated.
- NRTL stays the main method because it carries the fitted glycol pairs; Wilson is a variant (one liquid; no split is
  expected, Lab's expectation). CPA is not in CHEPTA 0.6.2.
- Fitted pairs are reused, not revalidated (AGENTS.md); data are looked at only for the estimated EO pairs (and TEG) and
  for water + MEG, which is fitted at 101.3 kPa and used at 15-20 kPa (its temperature range to confirm).

**Fresh EO:** given as P = 3534 kPa with liquid fraction 1 (bubble point), T = 149.6 C kept as a comparison only. On
Fig. 5 only the pressure carries the asterisk, and chepta 0.6.2's EO vapour pressure at 149.6 C is 3537.8 kPa (derived),
0.11 % from 3534 kPa: the stream is saturated, so T and P would not fix its phase.

## Status after the maintainer's answers (2026-11-27): stopped at rule A (lifted on chepta 0.6.4, 2026-12-08)

**TEG is missing from chepta 0.6.3 and is for CHEPTA to add** (the maintainer, 2026-11-27). Under rule A no plant run
starts until it is there. The list of what is missing, with values, sources and licences, is
[CHEPTA_COMPONENT_REQUEST.md](CHEPTA_COMPONENT_REQUEST.md); the rule A table is
[property-data/README.md](property-data/README.md). Runs made with TEG as a Lab user component before that decision
are kept in [before-rule-a-stop/](before-rule-a-stop/README.md): **made before the maintainer's decision, not valid
under rule A, not results**; nothing from them is a lesson or an outcome.

### The maintainer's answers, recorded as corrections of this case

| Item | Before (dataset table) | Now (the maintainer, 2026-11-27) |
|---|---|---|
| Table 3 water in the MEG column | an unexplained 2.6 kmol/h | a printing slip: the water (0.0023) belongs to the MEG column feed; Lab records that reading (the feed's fractions then sum to about 1) |
| MEG draw | distillate first (Fig. 5) | **side draw**, as the text p.8 says; the text leads over Fig. 5 |
| Feed heater E-100 | compare 44.46 MW (Table 8) and 4.446 MW (p.8) | give its inlet (22, 41.12 C) and outlet (3, 200 C) and let CHEPTA calculate the duty, then say which printed value it supports |
| Duties | compare | from the mass balance: duties are calculated and reported |
| Water loop | make-up fixed or recycle fixed | fix a recycle flow, let the make-up follow |
| Tolerances (record.json) | proposed | approved: MEG purity +-0.001, flows +-1 %, duties reported |
| EO feed | bubble point at 3534 kPa | follow what the text says about the feed state |
| TEG | user data or lumped | CHEPTA adds it (request file) |
| EO + water | estimate or data | NRTL from literature if found (none found), else the Modified UNIFAC 2.0 estimate is acceptable |
| EO above its critical temperature | first check | a brief check only (request item 3) |
| The four register rows | proposed | approved (data/ISSUES_AND_ROUTES.md) |

### Why the paper made its choices (rule C), from the paper and the literature

| Choice | Reason | Source |
|---|---|---|
| Water to EO about 10:1 (8.35 recycle water / fresh EO, derived) | EO reacts with MEG and DEG as well as with water (Eqs. 6-7), so excess water keeps the heavy glycols down; the price is the water to evaporate (the evaporators and the dehydration column carry 111.87 MW of heating, derived from Table 8) | p.6, p.8; knowledge-base row shehata-2024-meg-routes.direct-hydration-water-excess; Table 8 |
| Reactor at 3480 kPa, 199 C | holds the reacting mixture liquid: water's vapour pressure at 199 C is about 1.5 MPa (IAPWS-IF97, CHEPTA's steam tables) and EO's critical pressure 7.30 MPa (CHEPTA 0.6.3 record); whether the feed (10.9 mol % EO) is all liquid at 3480 kPa is for the run task | Table 1, Fig. 5; property records (Lab's inference) |
| Three evaporators at 1600, 804.5, 400 kPa before the vacuum column | water leaves at pressure, where its vapour is hot enough to heat the next effect (the text p.8), before the rest is distilled under vacuum, where the overhead (about 51 C) cannot be reused | p.8, Fig. 5; knowledge-base row shehata-2024-meg-routes.evaporator-train-before-vacuum-column |
| Vacuum columns (15/20 and 12.5/13 kPa) | glycols are heat sensitive; the text puts the MEG column below 170 C, which the paper's own bottoms (190 C, Fig. 5) exceed | p.8, Table 1, Fig. 5; knowledge-base row shehata-2024-meg-routes.vacuum-glycol-columns |
| MEG as a side draw | the light ends (water, traces of EO) leave in a small overhead stream above the draw, so the product's water stays low; this matters for the product grade below | p.8; Lab's inference |

### Product grade (rule D)

MEG for polyester is the strictest common grade: **purity at least 99.9 wt %, water at most 0.05 wt %, DEG at most
0.05 wt %** (MEGlobal, "Sales specifications: ethylene glycol commercial polyester grade", 1 January 2024, form
001-00018-IH-0508, https://www.meglobal.biz/wp-content/uploads/2024/09/MEGlobal_Spec_EGCP_FINAL-2024.pdf; read
2026-11-27). The paper's MEG product (Table 3: 0.9977 MEG, 0.0023 water, mol) is 99.93 wt % MEG and **0.067 wt %
water** (derived with MW 62.068 and 18.015): it meets the purity but not the polyester-grade water limit. Which grade
the paper aims at (its text names the product's use) was not reread for this note (the PDF is not in the repository);
the run task checks it. A side draw that sends the water overhead is the paper's own means to reach the water limit.

## Run plan for the next task (docs/SIMULATION_PRACTICES.md)

The full plan, fixed inputs, adjustable settings and the comparison criteria declared before the runs are in
[record.json](record.json). In short:

1. Before any unit is compared: see what the pinned CHEPTA does with EO above its critical temperature in the
   reactor, streams 3 and 15 and EVA_1, under NRTL and Wilson, and list each pair's tier (no run in this PR).
2. Each unit alone on the paper's inlets, checking the phase of every specified stream (fresh EO at its bubble
   point): reactor as a conversion reactor with Table 3's extents (no kinetics);
   feed heater on 22 to 3 to see which duty it supports; evaporators as valve + flash, scanning the duty to match
   streams 5, 6, 1; both vacuum columns specified by their outlets (MEG as distillate, as drawn); E-105 by its hot
   outlet.
3. Sections, then the plant: MIX-101's outlet pressure set explicitly and WATER REC's phase checked (probably partly
   vapour: Raoult bubble pressure 17.4 kPa at 48.17 C against 15 kPa printed, derived; E-101 then condenses EO-bearing
   vapour at 10 kPa); tears at 11 and 22, fresh EO fixed, one flow in the water loop fixed and the make-up
   free; Broyden first; per-component tear check; tighten from the saved answer.
4. Compare with the declared criteria; fill the adjustment table below; a capability request only when no setting
   near the paper's works.

### Adjustment table

Superseded: the adjustment table of the 0.6.4 runs is in "Stage on chepta 0.6.4" above.

## Knowledge base

Each planned decision is a row in [dataset/records/ethylene-glycol-shehata-2024.json](../../dataset/records/ethylene-glycol-shehata-2024.json)
with the rules that informed it (`informed_by`, judged at planning: whether they help in CHEPTA is for the run rows):

| Decision | Rules that informed it | Helped (planning) |
|---|---|---|
| NRTL, EO pairs estimated, Wilson variant | pasha-2021 nrtl-uniquac-polar; li-2017 check-built-in-parameters; palomar-2024 validate-predictive-methods; othman-2024 cpa-for-glycol-water | yes, **no** (not triggered; fitted pairs are reused), yes, **no** (CPA not in CHEPTA) |
| TEG as user data or lumped | **none applied** (no row on a component missing from the engine) | - |
| Reactor with extents from Table 3 | ethyl acetate lesson-reactor-conversion-imposed; shehata-2024-meg-routes direct-hydration-water-excess; othman-2024 tubular-reactor-no-backmixing | yes, partly, partly |
| Evaporators as valve + flash | shehata-2024-meg-routes evaporator-train-before-vacuum-column; andreasen-2022 flash-instability-not-solver | partly (its 75 % is not in Table 3), yes |
| Dehydration column by outlets | shehata-2024-meg-routes vacuum-glycol-columns; chen-2018 lower-pressure-of-sensitive-columns; jankovic-2023 vacuum-condenser-needs-chilled-water; ethyl acetate lesson-close-plant-purity-specs; kooijman-taylor column-misses-target | yes, **no** (different trigger; the published pressure is kept), **no** (condenser at 51 C), yes, yes |
| MEG column, MEG as distillate | shehata-2024-meg-routes vacuum-glycol-columns; chen-2018 lower-pressure | partly (its side draw conflicts with Fig. 5; its 170 C is not met by the paper itself), **no** (different trigger) |
| Water loop: tears, one flow fixed, make-up free | larsson-skogestad fix-a-recycle-flow; palomar tear-and-make-up; andreasen recycle-tolerance-per-component; ethyl acetate lesson-product-flow-within-feed and lesson-tighten-tolerance; methanol lesson-tears-break-every-cycle | yes (all) |
| Feed heater duty check | methanol lesson-duty-against-stream-enthalpies | yes |
| E-105 by hot outlet | methanol lesson-feed-effluent-exchanger-approach | partly (liquid both sides) |

Two knowledge-base rows from this paper (shehata-2024-meg-routes) disagree with its own tables: the evaporators'
"about 75 %" (29.8 % from Table 3) and "product glycol drawn from the side" (Fig. 5 shows a distillate); the second
also gives a 170 C limit the paper's own column exceeds (190 C). They are reported, not edited. Register rows added to [data/ISSUES_AND_ROUTES.md](../../data/ISSUES_AND_ROUTES.md):
rxn-ethylene-oxide-hydration-heavy-glycols, sep-water-from-dilute-glycol, sep-glycol-homologues-heat-sensitive,
plant-large-water-recycle. The maintainer approved them on 2026-11-27.

## Files

| File | What |
|---|---|
| [streams.json](streams.json) | Table 3 (14 streams) and Fig. 5's T and P (30 streams), as printed |
| [equipment.json](equipment.json) | Fig. 5 blocks and connections, Table 1, p.6, p.8 and p.13 settings, Table 8 |
| [audit_balances.py](audit_balances.py) | the audit; writes [balance-results.json](balance-results.json) and [STREAM_AUDIT.md](STREAM_AUDIT.md) |
| [RULE_A.md](RULE_A.md) | rule A on chepta 0.6.4: components, property ranges, pairs against every unit |
| [COMPARISON.md](COMPARISON.md) | the Table 3 / Table 8 comparison, unit by unit, chepta 0.6.4 |
| [CHEPTA_REQUESTS_0.6.4.md](CHEPTA_REQUESTS_0.6.4.md) | three reduced requests (R1-R3), written, not sent |
| [chepta-0.6.4/](chepta-0.6.4/) | request builders (`model.py`, `steps_a.py` to `steps_r.py`), runner `run.py`, readers `show.py`, `compare.py`; `results/` every run with `runs.json` (code, message, time); `reduced/` the requests' smallest inputs; `kb_rows.py` the knowledge-base rows |
| [record.json](record.json) | the pre-run case record: boundary, components, method, fixed and adjustable inputs, comparisons declared before runs, run plan. A study record (proposal 0002) needs a run; the first run task writes it |
| [DATASET_TABLE.md](DATASET_TABLE.md) | the one-page dataset table for the maintainer |

PDF not in the repository: sha256 `8bf58295c2e1cb0da811e6c1040917f921dbb1260c6b506dd2f772f8eb86e551`
(www.nature.com, fetched 2026-11-27). Fig. 5 labels were read from the embedded image of page 10 (pdfimages, sha256 in
the knowledge-base block `ethylene-glycol-shehata-2024.blk-fig5`).
