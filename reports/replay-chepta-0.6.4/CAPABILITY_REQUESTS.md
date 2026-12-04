# Capability requests from Lab's replay on chepta 0.6.4

Written 2026-12-04 by a CHEPTA-Lab worker session (draft, no human review). Engine: `chepta@0.6.4` from npm (Lab's pin;
tag v0.6.4 = commit 53769a545f3960a5b9a390d2559c931db3257468). Each request has one small input file in this folder.
No held-out evaluation material is in any file here.

## W1. The workbench stops every flowsheet solve at 60 s, whatever the project's own time limit says

- **Input:** [workbench/w1-time-limit.chepta.json](workbench/w1-time-limit.chepta.json): one column (Lab's methanol column,
  PR + MHV1, the paper's feed 29, recovery of methanol in the liquid distillate 0.96115), with
  `flowsheet.solver.timeLimit_s: 600` (the workbench's own "Time limit" field, Method page, Solve settings). On the
  command line the same column converges in 162 s (cases/methanol-co2-campos-2022/results-chepta-0.6.4/col-mhv1-recMeOH0.96115).
- **How:** the workbench of tag v0.6.4 (`npm run build`, then `node scripts/preview.mjs`; its `dist/chepta.js` is
  byte-identical to the npm package's), opened headless in Chromium with Playwright, Project, Open a file.
- **Outcome:** after 60 s, "Stopped at the time limit ... The calculation did not finish within limits.time_ms = 60000 ms,
  and was stopped. Give it more time (limits.time_ms), or make the problem smaller." and, for a plant without a best
  point, "Raise the time limit (Method page, Solve settings), or start the recycles closer to the answer."
  ([workbench/E-w1/stopped.png](workbench/E-w1/stopped.png)). The same for Lab's methanol plant on PR from the paper's
  start with `timeLimit_s: 3000` ([workbench/meoh-cold-60s/P0-solved.png](workbench/meoh-cold-60s/P0-solved.png):
  "the loop ... was at iteration 8 of 200").
- **Why it is a fault:** src/ui/flowsheet-view.js (line 216) sends `{ capability: "solve_flowsheet", input: {...} }`
  with no `limits`, so the worker takes `LIMIT_DEFAULTS.time_ms = 60000` (src/runtime/envelope.js, line 16). The
  project's `solver.timeLimit_s` only limits the solve inside that run, so raising it cannot help, although the
  message tells the user to raise it. A plant that needs more than 60 s cannot be solved in the workbench at all,
  except from a start close to the answer (below).
- **Expected:** the workbench run's `limits.time_ms` follows the flowsheet's `solver.timeLimit_s` (or a setting of
  its own that the message names), and the message names the limit that actually stopped the run.
- **Rule F:** a defect of the workbench, small and likely to be fixed. Alternative today: the command line
  (`chepta request` with `--time-ms`), or open the project with the tear streams' guesses set to a converged answer:
  the methanol plant then solves in the workbench in about 25 s and the ethyl acetate plant in about 25 to 35 s
  (workbench/A-meohw, A-etacs). Recommendation: take the alternative; no Lab work waits for this.

## L1. Equation-of-state flashes (SRK and PR) fail at scattered points inside a vapour + two liquids region

Rewritten 2026-12-04 after the AI review (dataset/reviews/replay-064-review.md, finding 1): the first version
described one SRK point and offered PR as the alternative; a grid shows both methods failing.

- **Reduced inputs (one flash each):**
  [probes/results-chepta-0.6.4/vll-srk-340K-200kPa.request.json](probes/results-chepta-0.6.4/vll-srk-340K-200kPa.request.json)
  (SRK, classical rule) and
  [probes/results-chepta-0.6.4/vll-pr-339K-200kPa.request.json](probes/results-chepta-0.6.4/vll-pr-339K-200kPa.request.json)
  (PR): water 40, n-hexane 40, nitrogen 20 kmol/h, a flash at the feed's T and P.
  A smaller input, from the AI reviewer's follow-up check:
  [probes/results-chepta-0.6.4/vll-srk-340K-200kPa-small.request.json](probes/results-chepta-0.6.4/vll-srk-340K-200kPa-small.request.json):
  water 66, n-hexane 34, nitrogen 0.001 kmol/h (close to the composition in `error.details.z` below), SRK, 340 K,
  200 kPa. Lab reran it on 0.6.4: it fails already at the feed's own flash, "Feed F1: SRK flash at 340.00 K and
  200.000 kPa: the feed is not stable as one phase (tangent-plane distance -3.4708), but no stable split into two or
  three phases was found." (`NO_CONVERGENCE`).
- **Outcome:** `not_converged`, `NO_CONVERGENCE`. SRK at 340 K, 200 kPa: "Flash drum FL: SRK flash at 340.00 K and
  200.000 kPa: the feed is not stable as one phase (tangent-plane distance -3.4733), but no stable split into two or
  three phases was found." PR at 339 K, 200 kPa: the same message with tangent-plane distance -3.6778.
  `error.details.z` is not the feed (SRK [0.6596, 0.3399, 0.0005], PR [0.6469, 0.3526, 0.0005]; water, n-hexane,
  nitrogen): the test that fails is on a phase of an intermediate split.
- **The grid** ([probes/grid/grid.json](probes/grid/grid.json), made by [probes/grid/vll_grid.py](probes/grid/vll_grid.py);
  the reviewer's grid, rerun by Lab with the same counts): the same feed at T 336, 337, 338, 338.5, 339, 339.5, 339.9,
  339.95, 340, 340.05, 340.1, 340.2, 340.5, 341, 341.5, 342 K and P 190, 198, 200, 202, 205, 210 kPa, 96 points per
  method. **SRK fails at 28 of 96 points, PR at 32 of 96**, all with the message above; the failures are scattered,
  with solved points between them (x failed, . solved; columns 190, 198, 200, 202, 205, 210 kPa):

  | T, K | SRK | PR |   | T, K | SRK | PR |
  |---|---|---|---|---|---|---|
  | 336 | `......` | `x.....` |   | 340 | `.xx.xx` | `...x..` |
  | 337 | `..x...` | `..x...` |   | 340.05 | `x.....` | `x.....` |
  | 338 | `......` | `.x..x.` |   | 340.1 | `.xxxxx` | `xx..x.` |
  | 338.5 | `xx.xx.` | `..x...` |   | 340.2 | `..x..x` | `x.....` |
  | 339 | `xx....` | `x.x.x.` |   | 340.5 | `.x...x` | `x.x.x.` |
  | 339.5 | `.x.x..` | `x.xx..` |   | 341 | `x.....` | `....x.` |
  | 339.9 | `......` | `.xx...` |   | 341.5 | `..x...` | `xx...x` |
  | 339.95 | `x.x...` | `.x..xx` |   | 342 | `....x.` | `.xxx..` |

  Every one of the 132 solved points is vapour + liquid 1 + liquid 2, and the answers vary smoothly between
  neighbours (for example SRK at 338 K: vapour 0.4389, hexane-rich liquid 0.2188, water 0.3422; at 342 K: 0.5313,
  0.1451, 0.3235).
- **Expected:** the three-phase answer at every point of the region, as release 0.6.4 states for PR and SRK (#286,
  decision 2026-12-02-06).
- **Rule F:** a defect (the same code solves the neighbouring points, with both methods), likely fixable, but not a
  small one: the failures are frequent (about 30 % of the points) and not confined to one method. **What Lab can do
  meanwhile:** avoid relying on an equation-of-state three-phase flash in this kind of region; where one fails, retry
  at a slightly different T or P (in the grid, solved points lie 0.05 to 0.5 K or 2 to 5 kPa from failed ones) and
  check that the answer is continuous with its neighbours. PR is not a safe alternative. **Lab cases affected:** none
  today. No stream of the 0.6.4 methanol plants (PR and PR + MHV1) has a second liquid, and the ethyl acetate plant
  uses UNIQUAC, not an equation of state. Recommendation: do not wait; report to CHEPTA.

## Notes, not requests

- **The reporting note of 0.6.3 is answered:** on 0.6.4 every summary's `which.engine.commit` is `null` (it named
  Lab's own HEAD on 0.6.3). CHEPTA's version is `which.engine.library` = 0.6.4.
- **Project files and column starts:** the workbench keeps each column's last answer as the next start in memory only,
  not in the project (CHEPTA's decision 2026-12-02-02, src/ui/flowsheet-view.js line 213). A reopened project
  therefore starts its columns from their own starts. In Lab's two plants this gave the same answer (report, section
  "Save and reopen"); it can cost time on a plant whose columns are hard to start.
- **Drawings without positions:** Lab's flowsheets have no `x`, `y` for their blocks; the workbench then draws all
  36 blocks on top of each other (workbench/A-meohw/P0-solved.png). Positions given in the file are kept by save and
  reopen. An automatic layout for a file without positions would help files written by agents (feature, low priority).
