# Process design: how operations are chosen, and how the dataset learns it

The method a senior process engineer follows, applied to every case and to every design question in the dataset: from
the feed, the products and the constraints to a short list of physically justified operations, checked by simulation.
What Lab has learned so far, problem by problem, is in [data/ISSUES_AND_ROUTES.md](../data/ISSUES_AND_ROUTES.md); a worked example is
[the ethyl acetate operation reasoning](../dataset/drafts/ethyl-acetate-extraction/OPERATION_REASONING.md).
(Formerly docs/reference/DATASET_DESIGN.md, "How we build the dataset"; moved and renamed 2026-11-20, content unchanged below.)

## How we build the dataset

Agreed design, 2026-10-29. Physical evidence guides operation selection; simulation checks a small justified shortlist. Published flowsheets are worked examples, not automatically optimal answers.

```mermaid
flowchart TD
    P["Papers and supporting data"] --> E["Extract referenced evidence"]
    E --> A["Mixture properties and reaction behaviour"]
    E --> B["Feed conditions and product specifications"]
    E --> C["Published equipment choices and explanations"]
    A --> K["Knowledge records: facts, conditions, limits and sources"]
    B --> K
    C --> K
    K --> T["Task: given this mixture and goal, what should happen next?"]
    T --> D["Choose physically justified operations"]
    D --> S["Connect operations into a feasible process sequence"]
    S --> V["Simulate and check the shortlisted design"]
    V --> R{"Does it meet the specifications?"}
    R -->|"No"| U["Identify the cause or missing evidence"]
    U --> D
    U --> X["Record unresolved data or abstain"]
    R -->|"Yes"| H["Engineering and rights review"]
    H -->|"Approved"| F["Accepted example: inputs, decisions, evidence, calls and results"]
```

## What comes from papers

| Layer | Inputs extracted | Dataset purpose |
|---|---|---|
| Physical evidence | Mixture phase behaviour, azeotropes, volatility, solubility, kinetics, thermal limits, conditions and uncertainty | Establish feasible mechanisms and applicability |
| Engineering decisions | Obstacles, operation purpose, physical mechanism, alternatives and selection criteria | Explain why an operation is suitable |
| Process examples | Feed composition/state, specifications, connectivity, settings and reported results | Reproduce and verify a connected sequence |

Every fact needs a source ID, page/table/equation locator, original units, conditions, evidence type and limitations. Distinguish measurements, author simulations, assumptions and our calculations. Pure-component properties alone do not establish mixture separability. Missing explanations remain unknown; do not invent the authors' rationale.

## Example input and expected output

The model receives feed or reactor-outlet composition/state, product specifications, relevant constraints and optionally requested capacity. It can retrieve applicable evidence and call tools. The target identifies the obstacle, gives a concise physical justification for shortlisted operations, specifies verification calls and interprets their actual results. It can ask for missing information or abstain.

Keep task inputs separate from reviewed target decisions and verification outputs. Do not expose the answer through an input flowsheet when evaluating operation selection. Reproduction tasks may supply that flowsheet explicitly.

## Knowledge-guided design steps

1. Define feed state, products and constraints.
2. Identify the physical obstacle and relevant evidence.
3. Generate a small set of physically justified operations; explain exclusions.
4. Build a feasible process sequence. Connect selected operations so resulting streams meet product specifications and process constraints. Explain each operation's purpose, suitability and remaining work. Recovery, recycle and waste treatment apply only when relevant.
5. Simulate shortlisted sequences, check feasibility, determine settings and equipment requirements, and compare sensitivity. Simulation tests justified choices rather than searching arbitrary combinations.

Label rationales as author-stated, independently-supported, simulation-tested or unresolved-hypothesis. Store supporting references and contrary evidence. Passing a balance does not prove physical accuracy or optimality. Process-wide trade-offs may require reconsidering the reaction section.

## From design basis to a base case

Douglas’s hierarchy orders the decisions that shape a flowsheet. For a new design, keep a record of what is decided at each level and which downstream finding would reopen it. For a paper reproduction, record the authors’ choices first. [Douglas (1985), *AIChE Journal*](https://doi.org/10.1002/aic.690310302) · [Seay, §2.2.1, five design levels](https://etd.auburn.edu/bitstream/handle/10415/1035/Seay_Jeffrey_51.pdf)

| Decision | What to establish before adding detail |
|---|---|
| 1. Mode of operation | Record the throughput or campaign basis and whether batch or continuous operation fits it. Identify which part a steady-state run can represent. |
| 2. Feeds and outlets | Draw the overall boundary. Balance saleable products, by-products and waste at the required purity and recovery. Identify where each impurity leaves. |
| 3. Reaction and recycle | Establish conversion and selectivity on a stated basis. Check how reactant recovery and purge losses change fresh-feed demand and circulating flow. |
| 4. Separation | Use mixture behaviour to shortlist sequences. Include solvent recovery or regeneration when the route needs it. Close material balances before ranking. |
| 5. Heat recovery | Compare heating and cooling loads at their temperature levels. Count heat recovery only where a feasible temperature approach exists. Revisit the sequence if its utility needs make it unattractive. |

## Screen a separation

**First, two questions from the same book** (de Haan & Padding, *Process Technology*, 2nd ed., De Gruyter 2022, Tab. 2.1–2.2 ([publisher preview](https://api.pageplace.de/preview/DT0400.9783110712445_A43234342/preview-9783110712445_A43234342.pdf))):
- **Is the mixture homogeneous or heterogeneous?** A heterogeneous mixture (solid–liquid, gas–solid, gas–liquid, two
  liquids) is split first by a *mechanical* separation, using gravity, centrifugal force or impingement: settlers,
  filters, centrifuges, cyclones, scrubbers. A homogeneous mixture needs a *molecular* separation, between two phases of
  different composition.
- **What creates the second phase?** Either an *energy* separating agent (heat or refrigeration: evaporation,
  distillation, crystallization, drying) or a *mass* separating agent (a solvent, an absorbent, a stripping gas, an
  adsorbent, a membrane). A mass separating agent brings its own recovery step and losses, and the comparison must
  include them.

The book groups molecular separations by the property that differs: volatility, solubility, solubility or melting
point, adsorbability, and permeability. The rows below follow these groups.

Use each row as a candidate mechanism. The last column gives the first discriminating check. Confirm property data and unit coverage in the pinned release before offering a CHEPTA result. de Haan & Padding, *Process Technology*, 2nd ed., De Gruyter 2022, Tab. 2.1–2.2 ([publisher preview](https://api.pageplace.de/preview/DT0400.9783110712445_A43234342/preview-9783110712445_A43234342.pdf))

| Mixture evidence | Candidate | First check for this feed and target |
|---|---|---|
| Vapour and liquid enrich different components | Flash for a single equilibrium contact, distillation for repeated contacts | Check equilibrium compositions at the operating pressure over the path to the target. Compare purity **and** recovery, and identify any intervening azeotrope. [Northwestern, “Separation processes”](https://processdesign.mccormick.northwestern.edu/index.php/Separation_processes) |
| An azeotrope blocks the requested split | Pressure-swing distillation | Compare azeotropic compositions at two feasible pressures. Can streams from the two columns cross the composition limit and meet both product targets? [Abildskov & O’Connell (2015)](https://backend.orbit.dtu.dk/ws/portalfiles/portal/102749656/On_the_Responses_of_Azeotropes.pdf) |
| An azeotrope that splits into two liquids, or an entrainer that makes one | Azeotropic (heterogeneous) distillation with a decanter and entrainer recycle | Check that the overhead vapour condenses into two liquids at the decanter temperature, with tie lines putting the entrainer and the product in different layers. Count entrainer losses and make-up. de Haan & Padding, Tab. 2.1 (azeotropic distillation); the [ethyl acetate case](../cases/ethyl-acetate-piotrowski-2021/README.md) is a worked example |
| A solvent changes the relative volatility of the key pair | Extractive distillation with solvent recovery | Check selectivity along the separation path, solvent carryover and the recovery column. [Gerbaud et al. (2019), review of extractive distillation](https://doi.org/10.1016/j.cherd.2018.09.020) |
| Feed and solvent can form two liquids | Liquid–liquid extraction, followed by recovery where needed | Locate the feed–solvent mixing point. Use tie lines at the operating temperature to check where the solute and valuable product go. Count losses in both phases. [LearnChemE, Hunter–Nash method](https://learncheme.com/quiz-yourself/interactive-self-study-modules/hunter-nash-method-for-liquid-liquid-extraction/hunter-nash-method-for-lle-summary/) |
| A gas component dissolves selectively in a liquid, or a dissolved gas must leave a liquid | Gas absorption; stripping with a gas or steam | Check the solubility (Henry's constant or VLE) at the operating pressure and temperature, the absorbent rate it implies, and how the absorbent is regenerated. de Haan & Padding, Tab. 2.1 |
| One component adsorbs much more strongly on a solid | Adsorption (gas or liquid), with regeneration | Obtain an isotherm for the mixture at the conditions. Check capacity against the load, and how and how often the bed is regenerated. de Haan & Padding, Tab. 2.1 |
| Solubility falls enough on cooling or solvent removal | Crystallization | Use a solubility curve to bound yield and product left in the mother liquor. Identify the solid form and any missing purity evidence. [Northwestern, “Crystallization”](https://processdesign.mccormick.northwestern.edu/index.php/Separation_processes#Crystallization) |
| A membrane selectively transports a component | Membrane separation | Obtain permeability or permeance and selectivity for the relevant mixture and conditions. Compare achievable purity and recovery at the available driving force. de Haan & Padding, Tab. 2.1 |

**Worked decision.** For the ester case, “an azeotrope exists” leaves several routes open. To evaluate water extraction, ask whether the cooled feed plus wash water forms two liquids, how much ethanol reaches the aqueous phase, and how much ester it carries away. Compare final ester recovery and downstream duties at the same product specification. The source reports sensitivity to cooling and extractant circulation. Its conclusion applies to that feed and flowsheet. [Piotrowski & Kubica (2021), §3.3](https://doi.org/10.3390/pr9081425)

**From screening to development.** Compare feasible routes at the same feed, saleable product rate or explicit normalization, impurity limit, recovery and utility basis. Record solvent makeup, waste, utility temperature levels and excluded equipment. Vary the uncertain input most likely to change the ranking. When two inputs plausibly interact, test their combinations. If the ranking reverses, identify the decision-changing datum to measure next. For a capacity change, identify the transfer or equipment constraint that needs a sizing calculation or pilot measurement. [Douglas (1985)](https://doi.org/10.1002/aic.690310302) · [NIST, design of experiments](https://itl.nist.gov/div898/handbook/pmd/section3/pmd31.htm)

## Screen the azeotropes and boiling points at several pressures (before any distillation column)

Added 2026-12-08 at the maintainer's direction, after the butyl acetate ester column. Do this **first**, before
choosing a column sequence, its pressures or its products, and before tuning a column that will not make its split.

**The method**

1. **Run the screen.** Give it every component that reaches the column, the candidate pressures (at least the paper's
   and one or two above and below it, for example 1, 3, 4 and 5 bar) and two property models (the plant's model and
   Modified UNIFAC 2.0 as an independent check):
   `node scripts/azeotrope_screen.mjs --components A,B,C,D --pressures 101.325,304,405,506 --models NRTL,MOD-UNIFAC-2 --heavy PRODUCT`
   (`--light PRODUCT` for a top product, `--sets pair=set` for a named parameter set, `--json` to keep the result).
   It reports, per pressure and model, from the pinned CHEPTA:
   - pure boiling points;
   - every binary azeotrope, with its type: minimum-boiling, maximum-boiling, or heterogeneous (two liquids, found
     with the T-P flash);
   - every ternary azeotrope;
   - for each triple of components, how close the volatilities come to equal;
   - where each pair's parameters come from;
   - flags.
2. **Put the product among the singular points.** In a column the bottom goes to the hottest stable point the feed
   region allows, and the top to the coldest.
   - A **maximum-boiling** azeotrope (binary or ternary) at or above the heavy product's boiling point will collect in
     the bottom with it.
   - A **minimum-boiling** one near or below a light product will leave the top with it.
   - A **heterogeneous** one can be crossed with a decanter.
   - **No azeotrope, but volatilities within 1–2 %** of each other in a region the column crosses: a pinch is still
     likely (a "tangent pinch").
3. **Use pressure.** Follow each azeotrope and near-pinch across the pressures. Pressure is a design variable when
   it moves an azeotrope's composition, makes one vanish, or widens the gap to the product's boiling point. Note the
   utility it costs: higher pressure means a hotter reboiler.
4. **Choose the split and sequence from the map**, not from the paper's settings alone.
   - Which components can leave together (for example water with an alcohol, overhead, then a decanter)?
   - Which pairs must be kept apart (an acid and an alcohol that form a maximum-boiling azeotrope)?
   - Which column must leave almost none of a component, so that the next column works?
5. **Question the data before the design.** A flag that rests on an **estimated** pair (tier "predicted"), or on a pair
   fitted at another pressure, is a hypothesis. Run the screen with the second model. Look for measured data for that
   pair. Test the flag's weight with a labelled diagnostic: the pair made ideal through `user_data`.
6. **Confirm in a column run.** Use the same pressures, and allow two liquids on the stages (`phases: "VLL"`) where a
   heterogeneous azeotrope sits in the column. Keep the screen's output with the case.

**What the screen does not do.**
- Its azeotrope search assumes one liquid. Heterogeneous azeotropes are then found with the T-P flash, but a ternary
  heteroazeotrope may be missed.
- Reactions are not included: reactive azeotropes need a reactive study.
- Its ternary search starts from a grid, so a very narrow azeotrope can be missed.
- For a quaternary mixture, read every triple.

**Worked example: butyl acetate T-101.** The screen at 1 atm with CHEPTA's NRTL gives:
- an acid + n-butanol **maximum-boiling** azeotrope at 126.0 °C, above the ester's 125.9 °C;
- two acid + butanol + ester ternary azeotropes (126.2 and 124.6 °C).

At 3 bar the ternary ones are gone, but the three volatilities stay within 0.8 % of each other. The acid + butanol pair
is the one estimated pair. This explains the column's pinch (acid and butanol held in the bottom). It also points to
the split CHEPTA can make: water + butanol overhead, then ester from acid in a second column with almost no butanol.
See [T101_DIAGNOSIS.md](../cases/butyl-acetate-al-rabiah-2022/T101_DIAGNOSIS.md) and the
[screen output](../cases/butyl-acetate-al-rabiah-2022/results-chepta-0.6.4/t101-diagnosis/azeotropes/screen.md).
For the theory of singular points and distillation regions, see Doherty & Malone, *Conceptual Design of Distillation
Systems* (McGraw-Hill, 2001), the chapters on residue curve maps and azeotropic distillation.

## Capacity and normalization

```mermaid
flowchart TD
    A["Original paper case"] --> B["Keep original flow rate for reproduction"]
    A --> C["Normalized case: composition, ratios and performance per unit feed"]
    C --> D["Learn why operations are suitable"]
    D --> E["Apply to a new task and requested capacity"]
    E --> F["Recalculate equipment size and operating limits"]
```

Declare the normalization basis, units, formula and source for each transformation. For example, 1 kmol of feed is an amount basis, not a flow rate. Conversion and recovery are dimensionless; residence time and specific energy retain their units. Keep original values alongside derived values.

Capacity is not a memorized restriction. It may still affect technology selection and is required for sizing. Do not linearly scale equipment dimensions, heat-transfer performance, pressure drop or economics without justification. New capacity variants need recalculation and remain in the same family split as their parent case.

## Repository workflow and acceptance

Use [the canonical corpus and pipeline](../dataset/PIPELINE.md) for new training tasks. The formal schema links source blocks, evidence, decisions, runs and tasks. Older templates remain research scaffolds; their schema versions are separate from the canonical corpus schema. No record is accepted merely by migration.

First draft prepared: [extraction and feed conditioning](../dataset/drafts/ethyl-acetate-extraction/README.md). Next connect operation decisions to CHEPTA calculations and existing validation. Preserve its published balance discrepancies as qualifications; investigate during reproduction without making them the main learning objective. No new physical claims or accepted targets are created by this design document.

Review provenance, applicable conditions, reasoning and rights before every task release; require actual runs and appropriate comparisons when the target claims calculated results. Explanations and conditional selections can be reviewed without full-process execution. Full process-performance exports remain blocked until their acceptance contract is implemented. Keep paper/process/capacity variants together when splitting data. Evaluate new compositions and specifications, appropriate abstention, and selection rationale—not just agreement with a published equipment list. No training starts with this documentation update.

## Division of responsibility

Reuse CHEPTA property models, parameter provenance and existing validation. Lab checks applicability to components, conditions and required calculation; it does not routinely remeasure or revalidate phase equilibrium. Investigate underlying data only for a concrete missing parameter, range violation or material disagreement. Process-level balance and performance checks still apply.

Literature supplies process reasoning and worked examples. CHEPTA supplies thermodynamic calculations. Reference the engine revision and applicable validation evidence; do not interpret the mere presence of a package as coverage of every mixture.

## Implemented data path

```mermaid
flowchart TD
    S["Versioned source blocks"] --> E["Evidence claims and quantities"]
    E --> D["Engineering decisions"]
    E --> T["Tasks with separate inputs and targets"]
    D --> T
    R["Actual CHEPTA request and response artifacts"] --> T
    T --> G{"Task-specific checks and review"}
    G -->|"Incomplete"| P["Review preview only"]
    G -->|"Approved"| X["Grouped export"]
    X --> A["Training messages"]
    X --> B["Separate evaluation inputs and targets"]
```

The first implementation covers literature explanation, conditional next-operation selection and numerical-benchmark replay. Retrieval indexing, automatic task generation, full-process performance gates and model training remain future work. Known answer-revealing blocks are excluded from selection inputs; human context review is still needed to catch semantic leakage. Both current family groups are deliberately unassigned until a suitable evaluation corpus exists.

## Research-informed handoff and evaluation

Apply [the four-paper methods review](reference/RELATED_WORK_METHODS.md) using existing evidence and decision records. Each operation handoff states its required stream change, supporting physics, applicable conditions, known specifications, unresolved inputs and acceptance result. Keep this engineering description separate from simulator syntax.

Preserve source, proposed and executed flowsheets as distinct states. Inferred settings and simplifications remain explicit; convergence of a modified configuration does not verify the original task. Evaluate reproduction, source extraction and new-design selection separately, allowing physically defensible alternatives in the last track. Review consequential conclusions against their evidence even when tool values are correct.

These are methodology requirements; automated handoffs, change tracking and the expanded evaluation remain to be implemented through the delivery plan.

## Lessons from the plants (Turn 1, 2026-12-08)

Design-side methods the plants support. Each rule's wording lives once in the knowledge base; all are draft
observations or leads until reviewed ([lessons by topic](../dataset/index/lessons-by-topic.md)).

- **Separate a reproduction value from a design requirement.** A paper's printed purity is what its model gave; a
  grade is what a use needs. Name the grade (its owner decides), list each impurity limit with its test method, and
  judge recovery as well as purity. On a quoted urethane-grade screen, the ethyl acetate paper's own product fails on
  water and acidity, while a water-only drying estimate of Lab's best variant passes. Rule (a lead):
  `ethyl-acetate-piotrowski-2021.lesson-grade-screen-named-impurities` ([brief](plants/ethyl-acetate.md)). The
  methanol acidity estimate carries the same test-method limitation ([brief](plants/methanol.md)).
- **Crossing exchanger outlets: specify a minimum approach and record where the duty moves.** Methanol HE5 at 2 K;
  HE7 rose by 4.5 MW. Rule: `methanol-co2-campos-2022.lesson-feed-effluent-exchanger-approach`. Pair each heat
  source with its sink, approach and external utility before calling a duty difference a failure.
- **Section duty against total recycle.** In the ethylene glycol plant the three evaporators remove 2,885 of
  9,683 kmol/h water (29.8 %); the combined recycle also collects the dehydration tower's water. Keep section removal
  and total recycle apart. Rule: `ethylene-glycol-shehata-2024.section-vs-total-water` (PR #46;
  [brief](plants/ethylene-glycol.md)). Where dissolved light gas makes an effect vaporise far more than the paper at
  its temperature, set each effect by its vapour flow (`…effects-set-by-vapour-flow`).
- **A product slightly too wet: ask what the existing column can do before adding a finishing column** (ethyl acetate,
  2026-12-22). A new column always means more capital cost: shell, reboiler, condenser and often a decanter. The
  maintainer: it "is not always desired because it is more capex and maybe the column before can handle it". Work in this
  order, and keep the numbers of each step:
  1. the existing column: distillate or boil-up, reflux, feed stage, stages;
  2. a drier feed to it, for example a colder extraction;
  3. a decanter on its top stream, if the condensate splits, so the water leaves instead of recycling;
  4. only then a finishing column, or a dryer for the last traces. Compare capital and steam with steps 1 to 3.

  In this case steps 1 and 2 were tried (99.56 and 99.67 % against 99.90 %), step 3 was not, and step 4 worked: 99.94 %, for
  1.66 MW and no measurable loss of ester ([brief](plants/ethyl-acetate.md),
  [record](../cases/ethyl-acetate-piotrowski-2021/finishing-column/README.md)).
- **How a column with a decanter dries a product.** Water leaves only as the water layer, and the ester layer returns
  saturated with water.
  - Below a minimum boil-up the condensate is one liquid and no water leaves at all. Here that was between 0.5 and 0.7.
  - Above it, boil-up does most of the work: product water fell from 0.36 to 0.03 % between boil-up 0.7 and 1.3.
  - Cooling the decanter from 70 to 40 °C helped only a little (0.030 to 0.018 % water), but it gives the margin.
  - The decanter is sized by the circulating ester (12.5 m³/h), not by the water (57 L/h): 2 to 3 m³ here.
  - Send the water layer to a column that already strips water, so its dissolved product is recovered.
- **A small excess of one reactant sets the whole recycle.** If the other reactant is used up, the excess leaves only
  with the products, and it builds up until it does. Compare the feeds' molar ratio with the exits before blaming the
  property method, and check whether the paper's own table closes for that component.
- **Look for low-grade heat before adding steam.** A lead, not simulated: the ethyl acetate finishing reboiler (77 °C) could
  take heat from column 15's hot water (99.6 °C), which the model cools with 8.9 MW. Its own condenser (70 to 72 °C) is too cold.
- **A changed flowsheet is a design variant with its own record, never a fix to the reproduction.** The butyl acetate
  decanter (ester and water overhead) is recorded as a variant; it needs measured liquid–liquid tie lines at the
  decanter temperature ([brief](plants/butyl-acetate.md)).
