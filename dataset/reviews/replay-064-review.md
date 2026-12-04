# Review: Lab's replay on chepta 0.6.4 (PR #43)

**AI full check (Claude, Anthropic; a review session separate from the builder's and the coordinator's; 2026-12-04).**
This is not a person's check. **Person spot check: pending** (items at the end). The model identifier is left out of
this file under the session's rule against model identifiers in pushed files; the coordinating session has it.

Branch reviewed: `claude/lab-064-replay` at f016a7c (builder's content at faff3ad, then a merge of `origin/main`).
Scope: reports/replay-chepta-0.6.4.md and its folder (CAPABILITY_REQUESTS.md W1 and L1, probes, workbench),
cases/*/results-chepta-0.6.4/, scripts/replay_chepta.py, the pin (package.json, package-lock.json, data/upstream.json,
data/archive/package-lock-chepta-0.6.3.json), the 5 knowledge-base rows and dataset/index/outcomes.lock.json. Nothing
in the PR was changed.

Counts: **1 major, 5 minor, 3 nit.** The engine results themselves reproduce exactly; the findings are about what the
text concludes from them.

## How it was checked

- `npm ci` on the branch: `chepta --version` 0.6.4. Re-run in the review session's scratch folder (not committed),
  from the committed request files, `chepta request --time-ms 3000000 --summary`, on 4 cores with up to 2 runs at once:

  | Run | Committed | Re-run | Agreement |
  |---|---|---|---|
  | plant-pr-B4581 (PR) | ok, 57 it., 507 s | ok, 57 it., 531 s | every component flow of all 45 streams identical (max rel. diff 0) |
  | plant-mhv1-B4581 (PR + MHV1) | ok, 51 it., 942 s | ok, 51 it., 963 s | identical (max rel. diff 0) |
  | mini-tp-cp3-300K-7000kPa-mhv1 (M8) | liquid 1 0.997813, liquid 2 0.002187 | the same | identical |
  | col-mhv1-BF0.48672 (M9) | ok, 17.0 s | ok, 16.7 s | identical |
  | col-mhv1-recMeOH0.96115 (M9) | ok, 162 s | ok, 168 s | identical |

- Read with my own scripts: every 0.6.4 output in the methanol folder against the table (31-MEOH, 30-WATER, 24, 32,
  39-REC, 36-REC, duties, `loops[].safeguards`, `run.timing`), the 0.6.3 and 0.6.2 baselines, the six M9 columns
  (recovery, ratio and B/F recomputed from stream flows), the seven M7 units (outlet T, energy balance), the ethyl
  acetate replays against 415da41 and 0.6.2, and rule G against `streams.json` (Table S9).
- CHEPTA's tag v0.6.4 cloned read-only (commit 53769a545f39..., as the PR says): docs/DECISIONS.md, decisions
  2026-12-01-04 (M9), 2026-12-02-02 (workbench), 2026-12-02-03 (bounded step), 2026-12-03-01 and 2026-12-04-02
  (release), src/ui/flowsheet-view.js, src/ui/app.js, src/runtime/envelope.js, worker.js, browser-worker.js.
- `chepta section --verify` for MIXER1 + CP1 of plant-mhv1: "verified: 4 stream(s) ...", and the section request
  written is identical to the committed one (0 differences).
- Extra runs, not in the PR: col-mhv1-ratioB0.00015 with `--time-ms 60000`; the L1 feed on SRK and PR on a 16 x 6 grid
  (336-342 K, 190-210 kPa).
- `git diff origin/main...`: the only modified files are package.json, package-lock.json, data/upstream.json,
  outcomes.lock.json, the two record files and the generated index; everything else is added. No file in any
  results-chepta-0.6.3, -0.6.2 or -main-415da41 folder, no case README, CAPABILITY_REQUESTS.md or
  CONVERGENCE_PRACTICES.md and nothing under docs/ is touched by the builder's commits. The 4 + 1 record rows are
  additions only (no existing row changed); outcomes.lock.json has no removed line.
- `python scripts/validate_catalog.py` (Catalogue OK: 45 sources), `python scripts/dataset_pipeline.py validate`
  (`"valid": true`), `python -m unittest discover -s tests` (127 tests, OK), `python scripts/kb.py check`
  (`"index": "current"`, 2 disputed sets): all pass.
- Not done: the workbench (browser) tests were not repeated; their files and CHEPTA's code were read. The ethyl
  acetate rule G (−1.4 % to +12 %) was not recomputed. The ethyl acetate and plant-vl-boilup runs were not re-run.

## Findings

### 1. Major: L1 is not "one point", and PR is not a safe alternative

- **Where:** CAPABILITY_REQUESTS.md L1 (title, "Evidence", "Rule F"); report table row "EOS flashes" and the
  capability table.
- **Evidence:** the committed failure reproduces (SRK, 340 K, 200 kPa: `NO_CONVERGENCE`, tangent-plane distance
  −3.4733). On a grid of 96 points (T 336, 337, 338, 338.5, 339, 339.5, 339.9, 339.95, 340, 340.05, 340.1, 340.2,
  340.5, 341, 341.5, 342 K x P 190, 198, 200, 202, 205, 210 kPa) the same feed fails at **28 of 96 points on SRK and
  32 of 96 on PR**, scattered with solved points between them (SRK fails at 337, 339.95, 340.1, 340.2, 341.5 K at
  200 kPa and at 198, 205, 210 kPa at 340 K; PR fails at 339 K / 200 kPa with the same message, and at 340 K / 202 kPa).
  The PR point the report cites (340 K, 200 kPa) happens to solve.
- **Effect:** CHEPTA would receive a request that describes an isolated SRK point; the defect is a three-phase EOS
  flash that fails on about a third of the points inside a vapour + two liquids region, for both methods. The
  alternative "PR, or a temperature a few K away" can fail as well.
- **Fix:** rewrite L1 with the grid (both methods), keep the 340 K SRK and 339 K PR inputs as the reduced cases; rule F:
  still a defect (neighbours solve with the same code), likely fixable, but not small. Alternative today: retry a
  failed point at a slightly different T or P (in the grid, solved points lie between the failed ones, often 0.05 to
  0.5 K away) and check the answer is continuous with its neighbours. No Lab case uses an EOS three-phase flash, so "do not wait" stands. The table
  verdict "partly" stands, with "both PR and SRK" in place of "SRK".

### 2. Minor: the doubled iteration count is a 30-pass Jacobian, not the bounded step

- **Where:** report table, PR plant row ("Twice the iterations: at iteration 3 the new bound ... shortened a Broyden
  step to 0.062"); results README; the same counts in the plant-mhv1 row and KB row `plant-mhv1-064`.
- **Evidence:** plant-pr-B4581 on 0.6.4 `value.loops[0].safeguards`: iteration 3 bounded (fraction 0.0620), iteration
  19 rejected ("the change grew from 2.34e-3 to 4.55e-2"), iteration 55 "Jacobian (30 passes)" ("the change has not
  halved in 8 iterations (best 3.35e-4)"); `run.timing.loops[0].passes`: 25 passes, then one entry with
  `jacobian_passes: 30` (104.8 s), then 2 passes. So 57 = 27 loop passes + 30 finite-difference passes; 0.6.3 had 28
  passes and no Jacobian (no `safeguards` key). Same pattern: plant-mhv1 51 = 21 + 30 (Jacobian at 48),
  plant-mhv1-B4581 51 = 21 + 30, plant-vl-boilup 57 = 27 + 30. The ethyl acetate plant had its 20-pass Jacobian already
  on 415da41 (34 iterations both).
- **Effect:** the answer is unchanged (finding verified, max rel. diff 3.1e-5 against 0.6.3 over all component flows,
  31-MEOH 4549.391 kmol/h at 99.7172 % on both). But the stated cause is only the start of the path; the count doubles
  because Broyden stalled and the solver built a Jacobian. The bounded step plausibly sent the path there; that is
  not shown.
- **Fix:** "57 counted iterations: 27 passes and a 30-pass Jacobian after Broyden stalled (iteration 55); the step
  bounded at iteration 3 and the rejection at 19 changed the path." Same wording for the PR + MHV1 counts.

### 3. Minor: "shorter time" for the PR plant mixes machines

- **Where:** report table, PR plant row ("same answer, shorter time", 750 → 507 s).
- **Evidence:** the 0.6.3 time is from another machine (the report says so in "How"). On 0.6.4 the 30 Jacobian passes
  take 3.5 s each (column hot-started), while 0.6.3's late passes took 10-45 s; the re-run here took 531 s.
- **Fix:** say the time is not comparable across machines, or re-run 0.6.3's request on this machine before claiming
  a speed-up. Rule H otherwise met: every run has `run.timing`, and the upper-bound caveat (shared cores, a browser)
  is stated.

### 4. Minor: plant-vl-boilup "better" compares with 415da41, not 0.6.3

- **Where:** report table, plant-vl-boilup row.
- **Evidence:** CHEPTA decision 2026-12-01-04 reran Lab's request on b6598a5 (= v0.6.3): ok, 29 iterations, distillate
  4547.33 kmol/h (38.76 vapour), bottoms 4620.72; it "closed as converging, not as fixed here". Lab's 0.6.4 result:
  31-MEOH 4508.57 + 32 38.76 = 4547.33, 30-WATER 4620.72: the same answer, in 57 iterations (finding 2). The quote
  "about 3 min" is from decision 2026-12-03-01 about the release replay's closed PR + MHV1 plant (224 s), not about
  plant-vl-boilup (297 s in CHEPTA's decision).
- **Fix:** verdict "same as 0.6.3 (per CHEPTA's run, not Lab's), better than 415da41"; drop or re-attribute the quote.

### 5. Minor: plant-mhv1-B4581 takes three times as long as plant-mhv1, without a word why

- **Where:** report table, new-variant row (942 s); rule H asks to flag slow runs.
- **Evidence:** same loop path and iteration count (51) as plant-mhv1 (328 s), but COLUMN takes 668 s of 942 s
  (plant-mhv1: 55 s); the re-run gave 963 s with COLUMN 683 s. The bottoms-flow specification on PR + MHV1 inside the
  loop is what is slow.
- **Fix:** name the cause in the row and the KB (no KB row covers this run).

### 6. Minor: the save-and-reopen evidence is narrower than "comes back the same" reads

- **Where:** report section "Save and reopen", first row.
- **Evidence:** `results.flowsheet` is written only from a solve that is current in memory and is never read back
  (CHEPTA src/ui/app.js `currentProject`; src/ui/project.js header). So B (P1 opened in a fresh page, 33 s, saved) is a
  real recomputation, identical to A's P1 except `saved_at`: that supports the claim. A's P2 (reopened in the same
  page, 3 s) reuses the page's cached solve (src/ui/flowsheet-view.js, `f.cache?.key !== key`), so it is not evidence
  of recomputation. The script's status capture is empty in every log ("solve wait 23 s:  | footer: Ready to solve."),
  so completion was inferred from the results being present. Both plants started from converged tear values, so the
  reopen was tested at the answer only (because of W1). The "1.1e-7 relative" for methanol is against 0.6.3's CLI
  result, not 0.6.4's.
- **Fix:** say the recomputation evidence is B, from converged starts; drop A's P2 as evidence of recalculation.
- **W1 itself is a real defect:** at v0.6.4, flowsheet-view.js line 216 sends `{capability, input}` without `limits`;
  envelope.js line 16 `LIMIT_DEFAULTS = { time_ms: 60000 }`; the worker applies it. Decision 2026-12-02-02 documents
  the Method page's "Time limit" (`solver.timeLimit_s`) as the user's control, which cannot act beyond 60 s. The rule F
  judgement (small, likely fixed; use the command line or converged starts) is sound. The browser test was not
  repeated by this review.

### 7. Nit: M9 "claim met" should say the replay ran with 1800 s

- **Evidence:** all six columns reproduce the report's numbers (e.g. recovery 0.96115: 31-MEOH 4556.2 kmol/h at
  99.358 %; ratio 1.5e-4: 30-WATER 99.985 %, 31-MEOH 99.830 %; 0.965: 93.83 %). The 1.5e-4 column takes 349 s, still
  over Lab's 0.6.3 limit of 300 s (CHEPTA says so: 398 s). The other half of CHEPTA's answer, a best point on a
  time-out, was not tested by the PR; this review ran it with `--time-ms 60000`: `OUT_OF_TIME` with
  `error.details.best` (ratio reached 2.11e-5 at distillate 5353.29 kmol/h, 2 columns, 20.3 s). The claim is met.
- **Fix:** one sentence with the limit used and the best-point check.

### 8. Nit: ethyl acetate "identical, every stream within 1e-14" is too strong

- **Evidence:** plant62 against 0.6.2: largest relative difference in a component flow 1.0e-9 (acetic acid in S16,
  1.8e-5 kmol/h); dist260 against 415da41: 2.2e-5 (acetic acid in S19, 1.3e-4 kmol/h). Products and recycles agree to
  the printed digits; "same answer" stands.

### 9. Nit: stale reporting note, and KB gaps

- results-chepta-0.6.4/run-manifest.json (both cases; written by scripts/replay_chepta.py) says
  "which.engine.commit ... is the caller's (Lab's) HEAD"; on 0.6.4 it is `null`, as the report says.
- No KB row records plant-pr-B4581 on 0.6.4 (same answer, stall then Jacobian), plant-vl-boilup on 0.6.4,
  plant-mhv1-B4581 or the L1 probes. The five rows present follow kb.py's conventions (draft, keyed, `symptom` set,
  `run_ids` existing, engine chepta@0.6.4).

### Checked and found right

- Pin: package.json `0.6.4`; package-lock integrity sha512-ck8s2lI3... equal in data/upstream.json; tag v0.6.4 =
  53769a5 (clone); the archived lock equals main's 0.6.3 lock byte for byte; 0.6.3 moved to `history`.
- M7: all seven ok; outlets MIXER1 300.001 K (PR 0.6.2 298.042), VALVE1 281.025 K (278.111), MIXER4 291.947 K
  (291.995); energy balances within 1.8e-8 kW; 0.6.3 baselines `NO_CONVERGENCE` "no physical root" as stated.
- M8: two liquids, the water-rich liquid 2 (87.6 % water) 0.219 % of the feed; PR one liquid; 0.6.3 `PHASE_SPLIT`.
- Bounded steps: recorded as `"action": "bounded"` with fraction and flows (CO2 in 39-REC −474 kmol/h where the pass gave
  324); ethyl acetate `negligibleNegative` 7 passes, largest 2.35e-8 kmol/h.
- Rule G: PR plant largest ratio to Table S9 1.025 (35, 33, 44-PURGE); smallest 40/41 0, 42/43 0.044, 32 0.133,
  39-REC/37/38/45 0.142; PR + MHV1 largest 1.011, 39-REC 0.113, 32 0.054. As the report says (the CO2 path 0.04-0.14).
- plant-mhv1-B4581: 31-MEOH 4557.13 kmol/h at 99.613 % methanol, 0.2235 % water, 0.163 % CO2; 30-WATER 99.994 %;
  24 CO2 2.371 %; 39-REC 316.0; column 80.3 MW: as stated.

## For the person's spot check (2-3 items)

1. **Largest effect on the results: the PR plant gives the same answer on 0.6.4** (the case's current result). Open
   cases/methanol-co2-campos-2022/results-chepta-0.6.4/plant-pr-B4581.summary.json and the 0.6.3 one: 31-MEOH
   4549.39 kmol/h at 99.717 % methanol and 30-WATER 4581.0 kmol/h at 99.9996 % water on both.
2. **Least sure: L1 (finding 1).** Run the two reduced cases with `npx chepta request <file> --summary`:
   reports/replay-chepta-0.6.4/probes/results-chepta-0.6.4/vll-srk-340K-200kPa.request.json (SRK fails), and the
   vll-pr-340K-200kPa request with `"T_K":340` changed to `"T_K":339` in both places (PR fails too). If PR at 339 K
   solves for you, finding 1 is wrong.
3. **At random (drawn from the 14 table rows): M7, MIXER1 alone on PR + MHV1.** In
   results-chepta-0.6.4/u-mixer1-mhv1.output.json the outlet `out-out` is 300.00 K (0.6.3: refused, "no physical root
   at 84.23 K").

## Follow-up check (2026-12-04)

**AI follow-up check (Claude, Anthropic; the same review session; 2026-12-04).** Not a person's check.

Checked the builder's commit 5437511 ("fix the AI review's findings 1-9") against 05a5fa4.

- **Finding 1 (L1): fixed.** CAPABILITY_REQUESTS.md L1 now covers both methods, the 96-point grid per method
  (probes/grid/grid.json, vll_grid.py), a PR reduced case and a new rule F judgement ("PR is not a safe
  alternative"). Re-run here: `vll-pr-339K-200kPa.request.json` gives `NO_CONVERGENCE`, tangent-plane distance
  −3.6778, `details.z` [0.6469, 0.3526, 0.0005], as committed. Two grid points chosen from the table match it: SRK
  338.5 K / 198 kPa and PR 341 K / 205 kPa both fail. The table's SRK and PR rows at 200 kPa and at 340 K / 339 K match
  my own grid point for point. The claim that no 0.6.4 methanol plant stream has a second liquid is right: no stream
  in the five plant-*.output.json files has a `liquid 2` phase.
- **Finding 2 (iterations): fixed** in the report, the results README and KB rows: 57 = 27 passes + 30-pass Jacobian
  (PR plant, plant-vl-boilup), 51 = 21 + 30 (PR + MHV1). The bounded step is no longer given as the cause.
- **Findings 3 to 5: fixed.** No speed-up is claimed from different machines (PR plant, ethyl acetate). plant-vl-boilup
  is "same as 0.6.3 (by CHEPTA's run), better than 415da41", and the quote is gone. plant-mhv1-B4581 is flagged as
  slow (COLUMN 668 of 942 s).
- **Finding 6: fixed.** The save-and-reopen row now rests on B, from converged starts, and says why A's P2 is not
  evidence of recalculation.
- **Findings 7 to 9: fixed.** The M9 limit is given as 2400 s, which matches the manifest (`--time-ms 2400000`).
  **Correction to my finding 7:** I wrote 1800 s, which was wrong. The best-point check is credited to this review.
  The ethyl acetate agreement is given as 1e-9 and 2.2e-5. `reporting_note` is corrected in the runner and both
  manifests. Three KB rows were added (plant-closed-pr-064, plant-vl-boilup-064, plant-mhv1-bottoms-4581-064), with
  numbers that agree with the outputs. The PR + MHV1 row's iteration text was corrected.
- **No new errors found.** The record file's existing rows are unchanged except `plant-mhv1-064`, a draft row of this
  same PR whose text was corrected (its outcome is unchanged). outcomes.lock.json has additions only. The run manifests
  change only in `reporting_note`, and the probes manifest gains the 339 K run. No result file of 0.6.3, 0.6.2 or
  415da41, no case README, CONVERGENCE_PRACTICES.md and nothing under docs/ is touched. Checks on 5437511:
  `validate_catalog.py` (Catalogue OK: 46 sources), `dataset_pipeline.py validate` (`"valid": true`), unittest (OK),
  `kb.py check` (`"index": "current"`).
- **Nit, not blocking:** the probes manifest's earlier entries keep the old `runner_sha256`, while the runner script
  changed (one line, the note). Old entries record the runner of their day, so this is acceptable.
- **Suggestion for L1, not a finding:** a smaller input isolates the failing step. The intermediate liquid of the
  error (water 66, n-hexane 34 kmol/h) flashed alone at 340 K and 200 kPa on SRK solves with nitrogen 0, 0.0001, 0.01,
  0.046 (vapour fraction 0.0000), 0.2, 1, 3 and 10 kmol/h. It fails with nitrogen 0.001 kmol/h. The water-rich
  liquid there is above 0.999999 water. So the failure is where a vapour is just appearing and one liquid is almost
  pure: a hint for CHEPTA about the cause (extreme K-values with a phase fraction near zero).

**Verdict: findings 1 to 9 are fixed as stated, and no new error was found.** The person's spot check is still pending.

**Final spot-check items (kept, item 2 updated):**
1. Largest effect: the PR plant gives the same answer on 0.6.3 and 0.6.4 (plant-pr-B4581.summary.json in
   results-chepta-0.6.3/ and results-chepta-0.6.4/: 31-MEOH 4549.39 kmol/h at 99.717 %, 30-WATER 4581.0 kmol/h at
   99.9996 %).
2. Least sure: L1. Run `npx chepta request reports/replay-chepta-0.6.4/probes/results-chepta-0.6.4/vll-pr-339K-200kPa.request.json --summary`
   and the vll-srk-340K-200kPa request in the same folder: both should end `not_converged`. If either solves for you,
   L1 is wrong.
3. Random: M7, MIXER1 alone on PR + MHV1 (results-chepta-0.6.4/u-mixer1-mhv1.output.json, outlet 300.00 K; 0.6.3
   refused it).
