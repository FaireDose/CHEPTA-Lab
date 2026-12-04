# Made before the maintainer's decision: not valid under rule A, not results

**Every file in this folder was made on 2026-11-27, before the maintainer decided (relayed by Lab's coordinating
session the same day) that triethylene glycol (TEG) is for CHEPTA to add, and that Lab must not define it as its own
user component. Under rule A (docs/SIMULATION_PRACTICES.md) no plant run starts while a component is missing from
CHEPTA. These runs used TEG as a Lab user component, so they are not valid under rule A.** They are kept because Lab
never deletes a run, failed or finished. They are **not results**: no number from them is a plant result, a comparison
with the paper, an outcome or a lesson, and nothing from them is recorded in the knowledge base. Their one use is as
background for CHEPTA's coordinator, through ../CHEPTA_COMPONENT_REQUEST.md, which says where each item comes from.

Engine: chepta 0.6.3 (npm). Method used in the runs: Wilson with CHEPTA's pairs and the user data in
property-data/plant-user-data.json (TEG from ChemSep v8.3, plus Lab's two Wilson fits). The scripts were written
for the case folder and are kept as they were run; their relative paths (to node_modules and streams.json) assume
the case folder, so they do not run from here, by design.

| Item | Files |
|---|---|
| 49 runs, each a request, its output (and stderr if any); the manifest with CHEPTA's run timing | results-chepta-0.6.3/ (runs.json) |
| How the requests were built | model.py, steps_a_units.py, steps_b_evap.py, steps_c_columns.py, steps_d_plant.py, run_chepta_0.6.3.py |
| Readers of the outputs | summarize.py, compare.py (writes *.comparison.json), design_checks.mjs (design-checks.json) |
| TEG as a Lab user component (not to be used) | property-data/teg-user-data.json, build_teg_user_data.py, plant-user-data.json, build_plant_user_data.py |
| Pair checks and Lab's Wilson fits run with that user data | property-data/check_properties.mjs, check-properties-chepta-0.6.3.json, fit_pairs.mjs, fitted-wilson-pairs.json |

Two runs were stopped by Lab with no output: c01-deh-P20-fs5 (its specification had already failed in
c01-deh-P20-fs9) and d12-plant-mk-balance (stopped while running on the STOP).

What the runs met, only as hints for the next run task after CHEPTA has TEG (each to be redone, not reused):

- CHEPTA 0.6.3 refuses a liquid with ethylene oxide above its critical temperature, 468.92 K (runs a05-e100-to-200C,
  a06-reactor-199C). This does not depend on TEG; it is in ../CHEPTA_COMPONENT_REQUEST.md, item 3.
- A P + VF flash and a saturated-liquid feed bracket the temperature up to 775 K; TEG's ChemSep vapour-pressure
  equation is not rising there and is refused above its critical temperature (runs a01, b01). This depends on how
  CHEPTA will store TEG's vapour pressure: request item 1.
- The splitter refuses any flowsheet with a user component ("Unknown component user:triethylene-glycol", run d07);
  the component separator accepts it. Only matters for user components.
- A rigorous column with a side draw whose rate is free is refused on its restart in a recycle loop (run
  d02-e105-closed-r2: "a side draw whose rate is found among the MESH equations takes a product specification").
  Does not depend on TEG; to be reproduced on CHEPTA's own components before any request is filed.
- The closed water loop has no exit that depends on the loop's water inventory (every water exit is set by a purity
  or a fixed rate), so a fixed make-up drifts and a design spec on the make-up has nothing to act on (d05, d06, d09,
  d11). A specification question for the next run task, not a CHEPTA defect.
