# Documentation directory

The one maintained directory for finding instructions, cases, rules and decisions. People start with
[HOW_IT_WORKS.md](HOW_IT_WORKS.md); AI sessions start with [AGENTS.md](../AGENTS.md) and the three skills in
[`.claude/skills/`](../.claude/skills/), which link back here. The orientation diagram is on the
[repository's front page](../README.md#where-to-find-things).

## Start here — plant decisions

One readable brief per plant. The case record owns the result and its revisions; the brief explains it, shows the
engine revision and any dated correction beside the result, and links the raw runs one level deeper.

| Plant | Decision (date) | Brief | Case record |
|---|---|---|---|
| Methanol from CO2 and H2 (Campos et al. 2022) | **Accepted** for comparison with the paper (2026-12-08) | [methanol.md](plants/methanol.md) | [cases/methanol-co2-campos-2022](../cases/methanol-co2-campos-2022/README.md) |
| Ethyl acetate, design S2 (Piotrowski & Kubica 2021) | **Released** (2026-12-22): 99.94 % with Lab's finishing column, 99.56 % with the paper's own flowsheet | [ethyl-acetate.md](plants/ethyl-acetate.md) | [cases/ethyl-acetate-piotrowski-2021](../cases/ethyl-acetate-piotrowski-2021/README.md) |
| n-Butyl acetate (Al-Rabiah 2022) | Close at the unit level (recommended); one stand-in loop check closed; T-101 not reproducible in CHEPTA (2026-12-08; PR #45) | [butyl-acetate.md](plants/butyl-acetate.md) | `cases/butyl-acetate-al-rabiah-2022` ([PR #45](https://github.com/FaireDose/CHEPTA-Lab/pull/45) until merged) |
| Ethylene glycol (Shehata et al. 2024) | Table 3 baseline reproduced unit by unit; plant not closed; plant close depends on engine work (2026-12-08; PR #46) | [ethylene-glycol.md](plants/ethylene-glycol.md) | [cases/ethylene-glycol-shehata-2024](../cases/ethylene-glycol-shehata-2024/README.md) |

## Instructions: who does what

| Need | Go to |
|---|---|
| The rules for people and agents | [AGENTS.md](../AGENTS.md) |
| What Lab does, in plain words | [HOW_IT_WORKS.md](HOW_IT_WORKS.md) |
| The current turn, engine pin, worker brief, usage rules | [HANDOVER.md](HANDOVER.md) |
| Build a paper case (sources, transcription, comparisons, pre-run specification) | [building-cases skill](../.claude/skills/building-cases/SKILL.md) |
| Run a unit or plant in CHEPTA (models, recycles, "before you run") | [solving-simulations skill](../.claude/skills/solving-simulations/SKILL.md) |
| Choose a route, a separation, a grade or equipment | [process-design skill](../.claude/skills/process-design/SKILL.md) |
| Tuning has stopped teaching | CHEPTA's shared skill [developing-process-options](https://github.com/FaireDose/CHEPTA/blob/abe544f566db0688fee503c587bfe22116044b91/ai/skills/developing-process-options/SKILL.md) (CHEPTA main `abe544f`, linked in Turn 3) |

## Cases and their evidence

| Need | Go to |
|---|---|
| Every case with its agreement and review state | [cases/README.md](../cases/README.md) |
| One case: tables, comparison, adjustments, saved runs | `cases/<case>/` (README, COMPARISON.md, `results-chepta-<version>/`) |
| Its review | [dataset/reviews/](../dataset/reviews/) |
| Release replays across cases | [reports/](../reports/) |

## General lessons from all simulations

| Need | Go to |
|---|---|
| What we have learned about an operation across plants | [Lessons across the plants, by topic](../dataset/index/lessons-by-topic.md) (property selection, columns, recycles, exchangers, product grades), with reviewed-guidance counts |
| Literature and plant rules by topic | [Rules in plain words](../dataset/index/rules-readable.md) and its topic pages |
| Look up by symptom (no convergence, purity short, wrong phase…) | [Problem index](../dataset/index/problems.md); `python scripts/kb.py query` |
| One plant's lessons and the runs behind them | [dataset/index/plants/](../dataset/index/plants/) |
| The structured evidence behind every line | [dataset/records/](../dataset/records/) (read through `scripts/kb.py`, never whole) |
| Screen azeotropes and boiling points at several pressures before designing a column | `node scripts/azeotrope_screen.mjs` ([method](PROCESS_DESIGN.md#screen-the-azeotropes-and-boiling-points-at-several-pressures-before-any-distillation-column)) |
| Rebuild the generated pages | `python scripts/kb.py index`, then `python scripts/kb.py check` |

How a simulation becomes a general lesson: a saved run becomes a case decision row; when the evidence supports reuse
under stated conditions, a lesson row (When / Do / Why / Check / Result, limit, source, run and review) is added or an
existing one gets the new evidence; the index is regenerated and the practice guide's section links the rule. A
case-specific or uncertain observation stays with its case, labelled with its status. Stable row ids are reused; a
wrong row is corrected by a new row, never edited ([proposal 0003](proposals/0003-knowledge-base.md)).

## Applying a lesson, and the process routes

| Document | What it answers | Skill that points to it |
|---|---|---|
| [SIMULATION_PRACTICES.md](SIMULATION_PRACTICES.md) | How to make a unit or plant converge in CHEPTA and match a paper; the adjustment table; when to file a request | solving-simulations |
| [PROCESS_DESIGN.md](PROCESS_DESIGN.md) | How operations are chosen from the feed, products and constraints; grades and equipment | process-design |
| [data/ISSUES_AND_ROUTES.md](../data/ISSUES_AND_ROUTES.md) | What the cases taught, problem by problem; the routes papers use | process-design |

## Record status, eligible uses and corrections

| Document | What it answers |
|---|---|
| [dataset/README.md](../dataset/README.md) | Dataset files, their status and checks |
| [dataset/PIPELINE.md](../dataset/PIPELINE.md) | How questions are checked, reviewed and exported; release gates; held-out rules |
| [dataset/reviews/](../dataset/reviews/) | AI full checks and the person's spot-check items, per case |
| [LICENSING.md](LICENSING.md) | What may be reused and released |
| [proposals/](proposals/) | 0001 the dataset's structure (partly current), 0002 the study record, 0003 the knowledge base |

## Choosing plants

| Document | What it answers |
|---|---|
| [CANDIDATE_PROCESSES.md](CANDIDATE_PROCESSES.md) | The first four complete plants and the processes screened |
| [NEXT_PLANTS.md](NEXT_PLANTS.md) | Why those plants and papers were chosen (2026-11-13) |

## Engine requests

Requests to CHEPTA go to the maintainer as public reduced examples (operation, conditions, inputs, expected and
observed result, decision needed); each case lists its own. The latest set is in the
[Turn 1 handoff](../reports/lab-turn1-handoff.md).

## History ([reference/](reference/))

Written 2026-10-29 to 11-11. Kept for the record and for the engineering rules the current files cite. Their status
sentences are out of date. Where they disagree with the current files, the current files win.

| Document | What it holds |
|---|---|
| [WHERE_WE_ARE_HEADING.md](reference/WHERE_WE_ARE_HEADING.md) | How CHEPTA and Lab fit together, the path to CHEPTA's P6 goal, decisions D1 to D9 (2026-11-11) |
| [DELIVERY_PLAN.md](reference/DELIVERY_PLAN.md) | Milestones and acceptance rules for a first release |
| [PROJECT_PLAN.md](reference/PROJECT_PLAN.md) | The first goal and principles; "Refinements" (comparing routes on a common basis) is still used |
| [INITIAL_PAPERS.md](reference/INITIAL_PAPERS.md) | The first papers screened, with access and rights |
| [RELATED_WORK_METHODS.md](reference/RELATED_WORK_METHODS.md) | Lessons from four papers on AI and process simulation |
| [CAPABILITY_AUDIT_2026-10-30.md](reference/CAPABILITY_AUDIT_2026-10-30.md) | What CHEPTA could do on 2026-10-30 (superseded by actual runs) |
