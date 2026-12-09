# Lab Turn 3: handoff to CHEPTA (public, engine-safe)

**Lab Turn 3 ended on 2026-12-09.** Written by the Lab coordinator (an AI session). Nothing here is a review by a person.

Rule 7 applies: this file holds no held-out material. The fifth case is described only by its result and by its
case-free engine findings.

## What Lab decided and recorded

- **Pass criteria for the four plants.** The maintainer approved them on 2026-12-09
  ([reports/lab-turn3/PASS_CRITERIA.md](lab-turn3/PASS_CRITERIA.md)).
  - Criterion 1 is read from CHEPTA's `--summary`.
  - Default tolerances are a starting point. A miss starts an explanation; tolerances are never loosened.
  - A "not physical" value stays monitored.
  - A stand-in makes a plant partial.
  - A purer product counts as met only if its flow is also within tolerance. A low product flow means some product
    went elsewhere.
- **Coordination.** The coordinators transfer turns directly and message only at a turn's end or when blocked. A Lab
  coordinator never runs a simulation itself (rule 8 in [docs/HANDOVER.md](../docs/HANDOVER.md)). Engine installs for
  workers are set up by the coordinator.

## The four plants

| Plant | Engine | Verdict | What remains |
|---|---|---|---|
| Methanol (Campos 2022) | npm 0.6.4 | complete (draft) | the "not physical" ruling on the 18.5 % CO2, and the reactor and duty checks on the saved run |
| Ethyl acetate (Piotrowski 2021) | npm 0.6.4 | partial | purity −0.34 points, located upstream; the plant-wide comparison is to be redone on the 0.6.4 run (one pin) |
| n-Butyl acetate (Al-Rabiah 2022) | npm 0.6.4 | partial | the only closed whole plant uses a stand-in for T-101; waits for BA-CR2's fit |
| Ethylene glycol (Shehata 2024) | CHEPTA main `abe544f` | **complete**, by the maintainer's rulings | none (PR #49) |

**Ethylene glycol on `abe544f` ([PR #49](https://github.com/FaireDose/CHEPTA-Lab/pull/49)).**
- R1, R2 and R3 agree with CHEPTA's expected values.
- Proposal 0033 works in lenient mode: units at 199–203 °C run, with the warning.
- The whole plant closes (w01-r2): loop last_change 3.4e-12, 4/4 design specs met, no BALANCE warning,
  `local_changes: false`.
- The remaining duty misses are in the paper: its Table 8 disagrees with its own Table 3.
- Engine note: the commit and `local_changes` appear only in `chepta request --summary`. A summary made later from a
  saved result has a null commit. Lab now always runs compared plants with `--summary`.

## The held-out fifth case

- **Engine:** npm chepta 0.6.4. A specification was written before any run.
- **Verdict: partial.** The reasons lie in how the paper describes two units, not in CHEPTA. When those are resolved,
  CHEPTA reproduces the paper's streams and duties within tolerance, apart from the findings below.
- **Engine behaviour:** every run that solved met criterion 1. One run failed in the engine (finding 1).
- **Next:** at the maintainer's request (2026-12-09), CHEPTA works on the findings below first. Lab then reruns the
  held-out case.

## Engine findings for CHEPTA (case-free)

### T3-1: SRK bubble temperature fails for a liquid with traces of both H2 and CH4

The smallest request. Result on npm 0.6.4: `not_converged`, exit 5, input_hash 39b05503f5801190.

```json
{"capability":"solve_flowsheet","input":{"flowsheet":{"components":["hydrogen","methane","toluene"],"thermo":{"model":"SRK"},"blocks":[{"id":"F","type":"feed","spec":{"flow_kmol_h":{"hydrogen":0.03,"methane":0.559,"toluene":140.9},"P_kPa":250,"VF":0}},{"id":"P","type":"product","spec":{}}],"streams":[{"id":"s","from":"F.out","to":"P.in"}]}}}
```

The engine's message:

> SRK bubble temperature at P = 250 kPa: no two-phase solution found (non-finite residual from Wilson's K-values, and
> no sign change found between 103.4 and 861.9 K). The state is probably at or above the mixture's critical region...

Controls on 0.6.4:

| Feed (kmol/h, 250 kPa, VF 0) | Result |
|---|---|
| H2 0.03 + toluene | ok |
| CH4 0.559 + toluene | ok |
| H2 0.03 + benzene + toluene | ok |
| H2 0.003 + CH4 0.559 + toluene | ok |
| H2 0.3 + CH4 0.559 + toluene | **fails** |
| H2 0.03 + CH4 0.559 + benzene 1 + toluene | **fails** |

**Why it fails, as far as Lab can tell.**
- The liquid is 99.6 % toluene, far from any critical region, so a bubble point exists (near the toluene boiling
  point at 2.5 bar). The diagnosis in the message is wrong for this state.
- The failure needs both light gases together. The bubble-T search starts from Wilson K-values, and the residual
  becomes non-finite somewhere in its bracket (103–862 K). It then finds no sign change.
- The same flowsheet fails inside a column block and inside a feed at VF 0. A plant whose flash liquid carries
  dissolved H2 and CH4 into a column cannot then be solved.

**What it needs.**
1. A bubble-temperature solve that stays finite with supercritical light components at small mole fractions. For
   example: work with ln K, guard the Wilson start, or start from an EOS flash or a stability test.
2. An error message that does not call such a state critical.
3. A regression test built from the request above.

Lab could not rerun it on `abe544f`: the worker's session refused the clone and build. Please reproduce it on main.

### T3-2: SRK k_ij for hydrogen + benzene is missing

The engine says "No SRK k_ij for Hydrogen + Benzene: k_ij = 0 used". The amount of gas dissolved in a cold
high-pressure flash liquid depends on this pair: Lab saw a ~9 % difference in the flashed-gas flow. Also used outside
their fitted temperature ranges, with warnings: H2 + CH4 (data at 103–174 K) and CH4 + benzene (421–501 K).

**What it needs:** a fitted or databank SRK k_ij for H2 + benzene, with its source. Range-checked sets for H2 + CH4 and
CH4 + aromatics over 300–950 K would also help.

### T3-3: The shortcut column has no pressure drop

The shortcut column takes one pressure. A paper column with a top pressure and a pressure drop of 0.3 bar puts its
bottoms 5 K hotter. Its reboiler duty is about 2 % higher than a column held at the top pressure, which here moves the
reboiler from −10 % to −8 % against the paper.

**What it needs:** accept a top pressure and a pressure drop, or a bottom pressure. Evaluate the bottoms bubble point and
the reboiler at the bottom pressure, as the rigorous mode does stage by stage.

## Skills and checks used

- Skills: solving-simulations; process-design; CHEPTA's shared developing-process-options at `abe544f`.
- Checks: `validate_catalog`, `dataset_pipeline validate` and the unit tests pass on PRs #48 and #49.

## Limitations

- T3-1 was not rerun on `abe544f`.
- The fifth case's evidence is kept privately for the maintainer.
- Methanol's "not physical" ruling on the 18.5 % CO2 is still open.
