# CHEPTA-Lab

**What this is.** We take processes from published papers, rebuild them in the simulator
[CHEPTA](https://github.com/FaireDose/CHEPTA), and record honestly what CHEPTA reproduces, what differs and what
CHEPTA cannot do yet. From those checked cases we write questions with checked answers: a dataset to test, and maybe
later to teach, an AI assistant that uses CHEPTA.

**Read first:** [How it works, in plain words](docs/HOW_IT_WORKS.md). **Plant decisions:** [Start here](docs/README.md#start-here--plant-decisions).

## Where to find things

```mermaid
flowchart TD
    R["GitHub README: start here"] --> H["Documentation directory"]
    A["Agent instructions and coordinator handover"] --> S["Choose a task skill"]
    H --> S
    H --> C["Plant decisions and case briefs"]
    H --> G["General lessons from all simulations"]
    S --> B["Building cases: sources and comparisons"]
    S --> V["Solving simulations: models and recycles"]
    S --> P["Process design: grade and equipment"]
    V --> O["Shared options skill when tuning stalls"]
    P --> O
    C --> E["Case records: runs, adjustments and review"]
    E --> G
    G --> T["Simulation and design practice guides"]
    T --> S
```

| Box in the diagram | Open |
|---|---|
| Documentation directory | [docs/README.md](docs/README.md), the one maintained directory of instructions, cases, rules and decisions |
| Agent instructions and coordinator handover | [AGENTS.md](AGENTS.md); [docs/HANDOVER.md](docs/HANDOVER.md) for the current turn, engine pin and worker brief; people: [docs/HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md) |
| Building cases | [.claude/skills/building-cases/SKILL.md](.claude/skills/building-cases/SKILL.md) |
| Solving simulations | [.claude/skills/solving-simulations/SKILL.md](.claude/skills/solving-simulations/SKILL.md) |
| Process design | [.claude/skills/process-design/SKILL.md](.claude/skills/process-design/SKILL.md) |
| Shared options skill when tuning stalls | CHEPTA's [developing-process-options](https://github.com/FaireDose/CHEPTA/blob/abe544f566db0688fee503c587bfe22116044b91/ai/skills/developing-process-options/SKILL.md), at CHEPTA main `abe544f` (linked in Turn 3) |
| Plant decisions and case briefs | [Start here: plant decisions](docs/README.md#start-here--plant-decisions), one brief per plant in [docs/plants/](docs/plants/) |
| Case records | [cases/README.md](cases/README.md), then `cases/<case>/` (tables, comparison, adjustments, saved runs) and its review in [dataset/reviews/](dataset/reviews/) |
| General lessons from all simulations | [Rules in plain words](dataset/index/rules-readable.md) (topic pages), [lessons across the plants by topic](dataset/index/lessons-by-topic.md), [problem index](dataset/index/problems.md) for lookup by symptom; structured evidence in [dataset/records/](dataset/records/) |
| Simulation and design practice guides | [docs/SIMULATION_PRACTICES.md](docs/SIMULATION_PRACTICES.md), [docs/PROCESS_DESIGN.md](docs/PROCESS_DESIGN.md), [data/ISSUES_AND_ROUTES.md](data/ISSUES_AND_ROUTES.md) |

## Where things stand (2026-12-08, Lab Turn 1 of 0.6.4 → 0.7)

- **Methanol from CO2 (Campos et al. 2022): accepted** for comparison with the paper (the maintainer, 2026-12-08).
- **Ethyl acetate (Piotrowski & Kubica 2021): released** (the maintainer, 2026-12-22) with a finishing column that Lab added: 99.94 %. The paper's own flowsheet gives 99.56 % against 99.90 %; that gap is upstream of the product column.
- **n-Butyl acetate (Al-Rabiah 2022):** close at the unit level (recommended); the first column is not reproducible in CHEPTA; one whole-plant loop check with a labelled stand-in closed.
- **Ethylene glycol (Shehata et al. 2024):** Table 3 baseline reproduced unit by unit on chepta 0.6.4; the plant does not close yet and depends on engine work.
- Each plant's decision in plain words: [docs/plants/](docs/plants/). Every case with its review state: [cases/README.md](cases/README.md).
- **Dataset:** questions with answers are drafts; **0 accepted** (accepted means reviewed) ([dataset/](dataset/README.md)).

## Folders

| Folder | What is in it |
|---|---|
| [cases/](cases/README.md) | One folder per process or unit studied: its inputs, CHEPTA's outputs, the comparison with the paper, and a study record (the case's lab notebook page) |
| [dataset/](dataset/README.md) | The questions with checked answers, and the tools that check and export them |
| [data/](data/README.md) | The list of papers (with access and licence), the candidate processes, the CHEPTA version Lab uses |
| [docs/](docs/README.md) | How it works, the simulation practices, the process design method, the plant choice, the coordinator's handover; earlier plans in docs/reference/ |
| [.claude/skills/](.claude/skills/) | Three short guides for AI sessions (solving simulations, building cases, process design), each pointing to the detailed files |
| `scripts/`, `tests/` | The checking programs and their tests |
| [AGENTS.md](AGENTS.md) | The rules for anyone (person or AI) working here |

## The CHEPTA version Lab uses

`chepta@0.6.4` from npm (tag v0.6.4, commit 53769a5), fixed in [package.json](package.json); details in
[data/upstream.json](data/upstream.json). The pin moves to main with pull request #43 (the 0.6.4 replay), after the
person's spot check; this page is stacked on it. Until then main runs 0.6.3 and every 0.6.4 run is labelled
branch-pinned. Older runs keep the version they were made with. Checks of CHEPTA's unreleased code (for
example commit 415da41) sit in their own `results-chepta-main-<commit>/` folders and never replace a case's result.

## Checks

```bash
python scripts/validate_catalog.py          # the list of papers and processes is consistent
python scripts/dataset_pipeline.py validate # dataset items and study records are complete and unchanged
python -m unittest discover -s tests        # the checking programs work
```

Passing these checks means the files are consistent. It does not mean a number is right: that needs a person to
compare it with its source.

## Licences

Code: MIT ([LICENSE](LICENSE)). The dataset licence is not decided yet. Papers keep their own terms; see
[docs/LICENSING.md](docs/LICENSING.md). Security: [SECURITY.md](SECURITY.md).
