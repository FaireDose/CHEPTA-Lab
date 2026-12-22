---
name: solving-simulations
description: Use before running any unit or plant in CHEPTA for CHEPTA-Lab (a column, a flash, a reactor, a recycle loop, a design specification), and when a run fails, misses a purity or is slow. How to make a flowsheet converge and match a paper, and when to file a capability request.
---

# Solving simulations in CHEPTA

The full practice, with its reasons, is [docs/SIMULATION_PRACTICES.md](../../../docs/SIMULATION_PRACTICES.md). Read it
the first time you run a case. Where everything else is: [docs/README.md](../../../docs/README.md); your plant's
decision and brief: [docs/plants/](../../../docs/plants/); the current turn, pin and worker brief:
[docs/HANDOVER.md](../../../docs/HANDOVER.md).

**Before you run** (the plants taught these; rules and evidence in
[SIMULATION_PRACTICES, "Lessons from the plants"](../../../docs/SIMULATION_PRACTICES.md#lessons-from-the-plants-turn-1-2026-12-08)):
- Start from the last valid result and the case's adjustment table. Search the saved runs for the setting you are
  about to try; if it was scanned, do not repeat it.
- Localise first: run the unit on the paper's own inlet before tuning it inside the loop.
- Before building or tuning a distillation column, run the azeotrope screen on its feed's components at the
  column's pressure and at pressures 1–2 bar above and below (`node scripts/azeotrope_screen.mjs --components … --pressures …
  --models <plant model>,MOD-UNIFAC-2 --heavy|--light <product>`; method in
  [PROCESS_DESIGN](../../../docs/PROCESS_DESIGN.md#screen-the-azeotropes-and-boiling-points-at-several-pressures-before-any-distillation-column)).
  A column that "will not make its split" at every stage count and reflux is usually sitting on a flagged azeotrope
  or near-equal volatility. That is not a solver problem: change the split, the pressure or the sequence, or question
  the estimated pair. Keep the screen's output in the case's results folder.
- Use CHEPTA flashes at stated temperatures and pressures for simple units; name the pressure or duty behind every
  temperature change.
- Track which splits are imposed and which are calculated, which phase returns as reflux, and the first failing
  calculation. `feed_stage` follows the order of the inlet streams.
- Check simple alternatives on fixed feeds before reconnecting a recycle.
- For a column with a cooled decanter, or your own top section, connect a stripper, a condenser, a cooler and a decanter
  as separate units (how, and its known refusals: SIMULATION_PRACTICES, lesson 9). If no start finds two liquids in the
  condensate, raise the boil-up before blaming the solver.
- A closed plant is good only when every unit's and component's balance closes from the saved streams and a restart at a
  tighter tolerance does not move it (lesson 10).
- Label the engine: a run on a version not yet pinned on main is "branch-pinned".
- When the same failure recurs or another adjustment is unlikely to teach anything, stop tuning and follow
  CHEPTA's shared skill [developing-process-options](https://github.com/FaireDose/CHEPTA/blob/abe544f566db0688fee503c587bfe22116044b91/ai/skills/developing-process-options/SKILL.md)
  (at CHEPTA main `abe544f`, linked in Turn 3).

**The principle (the maintainer).** The paper's settings belong to the paper's thermodynamics:
- Match purities, recoveries and the balances. The plant must converge, even with small deviations from the paper.
- Scan each setting around the paper's value, and take the smallest change that works.
- Record every change in the case's adjustment table: unit, setting, paper, ours, change, why, runs.

**The maintainer's rules (2026-11-27; full text in SIMULATION_PRACTICES.md, rules A to H):**
- A. No plant starts until every chemical, property and needed pair parameter is in the pinned CHEPTA. List and report what is missing first. Pairs may be estimated by a CHEPTA predictive method; a missing component may not.
- B. Build one unit at a time from a chosen start (feed, reactor inlet or pre-treatment). Check each unit's mass balance before the next. Work around a failure, then find out why. Close each recycle when the build reaches it. If a unit sends a stream back and the flowsheet then continues, solve that recycle first, if possible, before adding the next units. Explain any other order.
- C. Record why each new design choice was made (paper text, literature, or what later units show).
- D. Near a purity specification, find the product's real use (what the factory is for; grades differ) and what that use accepts (literature, standards, datasheets) before chasing digits. Judge flows too.
- E. One property method for the whole plant, chosen for CHEPTA, not copied from the paper. A column or unit may have its own where CHEPTA allows it and it clearly helps.
- F. For each capability request, judge whether it is likely to be solved and name the alternative available today.
- G. After each closed loop, compare every flow with the paper's: a flow 10 or 100 times larger is probably a mistake.
- H. Report each run's time.

**Run a paper case in this order**

1. Read the engine pin. Declare the boundary, fixed inputs, adjustable settings, target streams, units and tolerances. Check that the release covers the components, phases and parameter ranges.
2. Audit the source balances. Run each unit on the paper’s inlets and settings. Keep the result or refusal as the baseline.
3. Connect the units in sections. Count independent specifications for the plant. Close each cycle with a tear (a stream whose inlet is guessed and recomputed). Use the pinned solver’s automatic selection or supply a tear set with defensible guesses. Start with its default (Broyden on 0.6.2 and later releases unless the release notes say otherwise).
4. When a unit fails, capture its actual inlet from the loop. Reproduce the failure alone. Check phase, units, bounds and specifications before varying a setting inside its justified range. Record the smallest successful adjustment and every failed run.
5. Tighten the recycle tolerance from the saved state. Compare each tear’s component flows, external balances, duties, purity and recovery. Report solve status, target verdicts and agreement with independent evidence separately.
6. Pair a design target with a free variable and justified bounds. On 0.6.2, run a series of explicit requests and keep each result. Flowsheet-wide `designSpecs` is documented on [upstream commit 415da41](https://github.com/FaireDose/CHEPTA/blob/415da41d531cd5b5701d0d13550f98c9888abced/docs/models/flowsheet.md). Label any test of that commit separately from the release.

**When a unit fails or misses a target, look up what is known first** (in this order, never the record files whole):
1. the "Simulation" section of `dataset/index/problems.md`: one line per operation and symptom;
2. `python scripts/kb.py query --operation distillation --symptom no-convergence` (symptoms: `python scripts/kb.py terms`);
3. `python scripts/kb.py show <row id>` for one row.
If a row informed what you tried, add `{"row": <its id>, "helped": "yes|no|partly", "note": ...}` to `keys.informed_by`
of your own case row, never to the rule's row. Add what your case learned as a keyed row with a `symptom`.

**Capability requests.** If no nearby feasible setting works, reduce the issue to one input and include the version, exact response, expected behaviour and evidence. A balance violation or contradiction with a documented contract can demonstrate an implementation problem. A difference from another simulator calls for checking assumptions and property data. Comparison with measurements addresses physical accuracy. [Oberkampf & Trucano, verification and validation benchmarks](https://doi.org/10.1016/j.nucengdes.2007.02.032)

**Keep:** every run, failures included, with CHEPTA's code and message and the CHEPTA version or commit. Never edit
old results.

**Open only when needed:**

| For | Go to |
|---|---|
| A worked example with every run (the ethyl acetate plant) | [cases/ethyl-acetate-piotrowski-2021/CONVERGENCE_PRACTICES.md](../../../cases/ethyl-acetate-piotrowski-2021/CONVERGENCE_PRACTICES.md) |
| What the pinned CHEPTA can do | CHEPTA's docs at the pinned tag (the npm package has none): [v0.6.2/docs](https://github.com/FaireDose/CHEPTA/tree/v0.6.2/docs) (read the same path at the tag of the current pin, v0.6.4 once PR #43 merges), `models/` and `decisions/`; the pin is in [package.json](../../../package.json) |
| What every plant taught, by topic (property selection, columns, recycles, exchangers, grades) | [lessons by topic](../../../dataset/index/lessons-by-topic.md) |
| How a case compares with its paper | a case's README or COMPARISON.md, e.g. [methanol](../../../cases/methanol-co2-campos-2022/README.md) |
| The case sheet (CHEPTA's own drawing and tables) | [docs/HANDOVER.md](../../../docs/HANDOVER.md), queue item 0 |
