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

## L1. An SRK flash refuses one point of a vapour + two liquids region that it solves on both sides

- **Input:** [probes/results-chepta-0.6.4/vll-srk-340K-200kPa.request.json](probes/results-chepta-0.6.4/vll-srk-340K-200kPa.request.json):
  water 40, n-hexane 40, nitrogen 20 kmol/h, SRK (classical rule), a flash at 340 K and 200 kPa.
- **Outcome:** `not_converged`, `NO_CONVERGENCE`: "Flash drum FL: SRK flash at 340.00 K and 200.000 kPa: the feed is
  not stable as one phase (tangent-plane distance -3.4733), but no stable split into two or three phases was found."
  `error.details.z` is [0.6596, 0.3399, 0.0005] (water, n-hexane, nitrogen): not the feed, so the test that fails is
  on a phase of an intermediate split.
- **Evidence the answer exists:** the same feed on SRK gives vapour + liquid 1 + liquid 2 at 338 K (vapour 0.4389,
  hexane-rich liquid 0.2188, water 0.3422) and at 342 K (0.5313, 0.1451, 0.3235), also at 320, 335 and 345 K and at
  340 K and 500 kPa; the feed 30/50/20 at 340 K and 200 kPa also solves. PR at 340 K and 200 kPa gives vapour 0.4923,
  liquid 1 0.1790, liquid 2 0.3287 (runs in probes/results-chepta-0.6.4/, all 0.03 to 0.04 s).
- **Expected:** the three-phase answer, between those at 338 and 342 K, as release 0.6.4 states for SRK (#286,
  decision 2026-12-02-06).
- **Rule F:** a defect (one point inside a region the same code solves; same method), likely to be fixed.
  Alternative today: PR, or a temperature a few K away. No Lab case uses SRK now. Recommendation: do not wait.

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
