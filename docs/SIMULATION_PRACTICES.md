# Simulation practices for every case

Every worker that runs a plant or a unit in CHEPTA follows this page. The coordinator puts it in every case task and
checks the report against it (the maintainer, 2026-11-20: "you will be responsible to guide the workers to use this
skill of simulation practices").

AI sessions reach this page through the solving-simulations skill (`.claude/skills/solving-simulations/`).

It was drawn from the ethyl acetate plant, which the maintainer worked through with a worker on 2026-11-13 and 14. The
details and the runs that show each point are in
[cases/ethyl-acetate-piotrowski-2021/CONVERGENCE_PRACTICES.md](../cases/ethyl-acetate-piotrowski-2021/CONVERGENCE_PRACTICES.md).
**M** marks the maintainer's own advice.

## The principle

**The paper's settings belong to the paper's thermodynamics (M, 2026-11-19).** The authors chose a condenser
temperature, an approach temperature, a reflux ratio or a distillate flow with their own property model and simulator.
CHEPTA's model is slightly different, so the same setting can fail, or can converge to a different purity. So:

- **Match what matters**: product purities and recoveries, the limits the paper states, and the mass and energy
  balance. The paper's setting itself is a starting point, not a target.
- **The plant must converge, even with small deviations from the paper's tables (M, 2026-11-13).** Purities at the
  column ends matter more than flows.
- **Scan each setting around the paper's value** to find where CHEPTA converges and where it meets the targets. Take
  the smallest change that works.
- **Record every adjustment** in the case's adjustment table (below): the paper's value, ours, the size of the change,
  why, and the runs. An adjustment is never hidden and never presented as the paper's value.
- **A small adjustment that works is not a CHEPTA bug.** A capability request goes to CHEPTA only when no setting near
  the paper's works, or when CHEPTA's answer contradicts itself. Its message must contain one small input file,
  CHEPTA's exact outcome and what CHEPTA should have done.

## The maintainer's rules of 2026-11-27

**A. No plant starts with a chemical or a property missing.** Before the first run, list every component of the
plant and check that the pinned CHEPTA has it, with the properties and pair parameters the chosen method needs, over
the plant's temperatures and pressures. Report what is missing (component, property or pair, where it is needed) and
where open data could come from. Do not start the plant until the list is complete or the maintainer accepts a
stated substitute. A pair parameter may be estimated by a predictive method CHEPTA offers (for example Modified
UNIFAC 2.0), with CHEPTA's warning recorded; a missing component may not.

**B. Build the plant one unit at a time, in CHEPTA, from the feed.**
1. Choose where to start: the fresh feed, the reactor inlet or a pre-treatment step. Test which start works best
   and say why.
2. Add one unit, run it, check its mass balance (and energy balance where comparable), then add the next.
3. Where a unit fails: find a workaround that gets to the next unit, then find out why it failed. Where a workaround
   works, record what was wrong. Where none works, find out why before going on.
4. Close each recycle when the build reaches it: when a unit sends a stream back to an earlier unit and the
   flowsheet then continues, solve that recycle first, if it can be solved, before adding the units after it. Then
   check the full plant.
5. A different order is allowed when it is faster, but the report explains to the maintainer how and why it was done.

**C. Know why each choice was made.** For every choice that is new to Lab (a compressor's discharge pressure, an
extraction solvent and its temperature, a column pressure), record why the paper made it: from the paper's text,
from other literature, or from what the simulation shows a few units further on (for example, a better absorbent that
spoils a later separation, or a higher pressure that costs energy without benefit). Add it to the knowledge base as a
design row.

**D. A purity close to the specification may be enough.** When CHEPTA reaches close to the paper's purity (for
example 99.97 or 99.86 % against 99.999 %), find what the product is used for in the real world: the paper should say
what the factory is for. Grades differ: analytical, a simple application, or the feed of a further reaction each
accept different purities. Then look up what that use accepts: literature, standards or suppliers' datasheets for
that chemical and grade. The same for water and waste streams: can they still be treated downstream?
If the value is accepted, do not chase the last digits; record the source of the acceptance. Judge flow rates as well
as purities.

**E. Keep the thermodynamics simple.** The authors' method is not binding: choose the method that suits the
chemicals in CHEPTA, with the reason. Use one method for the whole plant. Different methods in different sections
cause problems where the sections join. A separate method is allowed for a distillation column or another unit
where CHEPTA accepts a unit-level property method, when it clearly improves that unit; record why. A second method is
also allowed for a single-unit comparison.

**F. For every capability request, judge whether it is likely to be solved.** Say whether the problem is a defect
CHEPTA can fix, a limit of the method itself, or unclear, and what alternative route exists in CHEPTA today (another
method, a predictive estimate, a different specification). Recommend whether Lab waits for the fix or takes the
alternative.

**G. Look for flows that blow up.** After every run that closes a loop, compare every stream's flow with the
paper's. A flow 10 or 100 times larger is probably a mistake, and that equipment could not be sized: find the cause
before going on. Report flows that are much smaller too, with the reason.

**H. Report how long each run took** (CHEPTA's `run.timing`), and flag runs that are slow or run out of time.

## The steps

### 1. Each unit alone

1. **Audit the paper around the unit** on a common flow, composition and energy basis. Include stoichiometric production or consumption for reacting species, or check conserved elements.
2. **Run each unit on the paper’s inlet streams.** Keep the source settings for the first attempt. If the connected unit fails later, replay its actual inlet as well. A recycle can change the inlet phase and composition.
3. **Scan the unit's settings around the paper's values (M):**
   - condenser temperature;
   - reflux ratio;
   - distillate or bottoms flow;
   - purity;
   - exchanger approach;
   - flash temperature and pressure;
   - the number of stages if the paper gives a range.
   Note where it converges, where it meets the paper's purity or limit, and where it fails.
4. **Test the paper's own thermodynamic statements in CHEPTA:**
   - an azeotrope;
   - a solubility;
   - a trend the authors describe.
   This separates a property difference (adjust the setting) from a balance that cannot work in either model.
5. **Allow every phase that can form** (two liquids: `phases: "VLL"`). Bring a stream that must be liquid to
   the required phase only when conditioning is physically justified. Record any added heater or cooler, its duty and the resulting change to the source flowsheet.

### 2. Specifying the whole plant

6. **Count the plant's degrees of freedom, not only each unit's.** Do not fix both a feed and every outlet. Fix one
   flow inside the recycle and let an outlet follow only when that choice supplies a missing independent specification. Write down which flow or other result is then free.
7. **Bound the target component flow.** Its flow in net product cannot exceed its fresh-feed input plus net production after accounting for other exits. A total product stream can also contain impurities.
8. **Specify columns by outlet purity where CHEPTA converges; else by a flow tuned to reach that purity (M).**
9. **Check the key component's balance around any column whose purity falls short.** Also check an excess reactant
   with no exit of its own: it builds up in the loop and sets the product purity. Check the feed ratio before tuning
   columns.

### 3. The recycle loop

10. **Choose tears that break every cycle.** On 0.6.2 CHEPTA selects a set automatically if none are marked. Mark streams explicitly when the published states give better guesses. The five marked tears in the ester case are one worked example. [CHEPTA 0.6.2, flowsheet solver](https://github.com/FaireDose/CHEPTA/blob/v0.6.2/docs/models/flowsheet.md#flowsheet-solver-layer-5)
11. **Broyden (the default) first.** Try direct substitution or Wegstein only if it fails.
12. **Set the tolerance to what the loop can reach. Then tighten it from the saved answer:** a loose tolerance can
    hide a slow build-up. Compare each component's inventory in the recycles between two tolerances.
13. **Save the converged recycle streams as starting values**, and start later runs from them. A start close to the
    answer is worth more than a different solver method.
14. **After convergence, look for blown-up flows:**
    - every stream against the paper's;
    - column internal flows against their feeds;
    - each nonreacting component and each conserved element across the plant boundary, with energy inputs and outputs on a common reference basis.

### Troubleshooting from the observed symptom

| What the agent observes | Next check | Evidence to keep |
|---|---|---|
| The first unit refuses the given feed | Check pressure units and composition basis, then expected phases, parameter coverage and operating range. Inspect an isolated flash or equilibrium point when a missing parameter, extrapolation or material mismatch affects the decision. | Actual inlet, method, parameter warning and unit response. Carlson, “Don’t gamble with physical properties for simulations”, *Chem. Eng. Prog.* 92(10), 35–46 (1996) |
| Units run separately but a section fails | Check connectivity, independent specifications and bounds. Propagate a once-through solution downstream before reconnecting the recycle. Use the first failing inlet to isolate the unit. | Section boundary, guesses, failing inlet and residual if reported. [Lee et al., §4.7](https://doi.org/10.1002/amp2.10095) · [IDAES diagnostics workflow](https://idaes-pse.readthedocs.io/en/stable/explanations/model_diagnostics/index.html) |
| The loop closes but purity drifts when the tolerance is tightened | Inspect the component with the largest change in recycle flow and identify its net exits. In the ester case, tightening from a saved state moved product purity from 99.67 to 99.11 mass %. | Both run IDs, achieved tolerances, component flows and the product verdict. [Ester case, practice 12](../cases/ethyl-acetate-piotrowski-2021/CONVERGENCE_PRACTICES.md) |
| A column converges but misses a target | Check the key component balance and compare stage temperature and composition profiles as well as end products. Check duties where enthalpies and reference states are comparable. | Residual or solver status, balance residuals in engineering units and the target deviation. [Kooijman & Taylor, The ChemSep Book, §§1.2–1.3](https://www.chemsep.org/downloads/docs/book2.pdf) |

Set the allowed adjustment range from the paper, model validity or an explicitly reasoned assumption. Keep mandatory product and operating limits fixed. When scanning a target, record which feasible points bracket it and any intervening failures or phase changes. If no feasible bracket emerges, report the tested range and the unmet target. The [ethyl acetate adjustment history](../cases/ethyl-acetate-piotrowski-2021/README.md) illustrates the distinction between a solvable setting and a feasible product.

### 4. What the case reports

- **The adjustment table** (one row per changed setting):

  | Unit | Setting | Paper | Ours | Change | Why | Runs |
  |---|---|---|---|---|---|---|

- **The comparison** stream by stream at the column ends, the recycles and the products, with the differences.
- **What did not help**, with its runs: it saves the next worker the same attempts.
- **Capability requests**, only those that pass the test above.
- **The case sheet from CHEPTA's own workbench** (drawing, stream table, duties) when the plant closes.

Keep every run, including failures, with CHEPTA's code and message. Never edit old results.

## Lessons from the plants (Turn 1, 2026-12-08)

Methods the four plants support, in the order a run meets them. The wording of each rule (When / Do / Why / Check /
Result, limit, runs) lives once, in the knowledge base; follow the links. All are draft observations until reviewed
([status counts](../dataset/index/lessons-by-topic.md)).

1. **Before tuning a unit inside the loop, give it the paper's own inlet.** If it then reproduces the paper, the gap
   is upstream. Ethyl acetate column 11 gave 99.897 % alone and 99.56 % in the plant, which located the gap in the
   extraction and ethanol balance. Rule: `ethyl-acetate-piotrowski-2021.lesson-purity-gap-located-upstream`
   ([lessons](../dataset/index/plants/ethyl-acetate-piotrowski-2021.md); [brief](plants/ethyl-acetate.md)).
2. **Check a published recycle against measured separator data before tuning toward it.** Methanol's CO2 recovery
   recycle follows from high-pressure solubility; measured data supported CHEPTA's much smaller value. Rule:
   `methanol-co2-campos-2022.lesson-dissolved-co2-sets-co2-recycle-c1` ([lessons](../dataset/index/plants/methanol-co2-campos-2022.md); [brief](plants/methanol.md)).
3. **Choose a column specification by the products it gives at both ends**, among reachable ones, not by its name.
   Rules: `methanol-co2-campos-2022.lesson-column-bottoms-flow-spec`, `…lesson-column-spec-by-purities-063`.
4. **Same split from two formulations, ending on a flat stripping profile, means a physical pinch, not the solver.**
   A purity specification that times out says nothing by itself. Butyl acetate T-101 (b03–b07). Rule:
   `butyl-acetate-al-rabiah-2022.lesson-pinch-not-solver-064` (PR #45; [brief](plants/butyl-acetate.md)).
5. **`feed_stage` follows the order of the inlet streams** (butyl acetate b10–b14, a Lab error caught by the balance).
   Rule: `butyl-acetate-al-rabiah-2022.lesson-feed-stage-order-064`.
6. **Ask for two liquids (`phases: "VLL"`) where a condenser splits**, and only where two liquids are measured or
   predicted (butyl acetate T-102, b15). Rule: `butyl-acetate-al-rabiah-2022.lesson-vll-where-two-liquids-064`.
8. **In a closed loop, give every component an exit before tuning.** A column fixed by a distillate flow that also
   carries other components can leave a product (here water) with no way out: open the tears for one pass and read
   each component's change per pass. Butyl acetate T-102 (e04, e05): fixing its bottoms flow closed the loop. Rule:
   `butyl-acetate-al-rabiah-2022.case-q1-whole-plant-standin-064` (PR #45).
7. **Before claiming a speed-up, rerun the same input on the same machine; converged is not accepted.** Rule:
   `methanol-co2-campos-2022.lesson-fair-speed-comparison` (PR #43 replay).

9. **A drying column with a decanter** (ethyl acetate, 2026-12-22, CHEPTA `73ed65a`;
   [runs](../cases/ethyl-acetate-piotrowski-2021/finishing-column/README.md)).
   - `condenser: "decanter"` separates at the boiling point only. For a cooled decanter use a `"stripper"` with
     `reboiler: "partial"`, a heater to `VF: 0`, a cooler, and a decanter whose ester layer returns to stage 1.
   - The flash drum takes no property sets of its own. If the decanter needs the liquid-liquid sets, use a one-stage
     extraction block, with the condensate split into two halves as feed and solvent.
   - `NO_CONVERGENCE` with "its condensate holds one liquid" in every start usually means too little boil-up. Check it
     with a total condenser and almost no distillate: read whether that condensate would split.
   - Start the loop with a reflux guess on the wet side. A dry guess is refused as `BAD_INPUT`, although the input is valid.
   - Solve the new column alone on the plant's saved stream, choose the setting there, then close the plant from its
     converged streams.
10. **Before calling a closed plant good, check it from its streams, not only from the status:** every unit and every
   component balance, feeds against products, each column's convergence and specifications, and a restart from the
   answer at a ten times tighter tolerance that does not move it.

When the same failure recurs or another adjustment is unlikely to teach anything, use CHEPTA's shared skill
[developing-process-options](https://github.com/FaireDose/CHEPTA/blob/abe544f566db0688fee503c587bfe22116044b91/ai/skills/developing-process-options/SKILL.md)
(linked in Turn 3; see [HANDOVER.md](HANDOVER.md#when-tuning-stops-teaching)).
