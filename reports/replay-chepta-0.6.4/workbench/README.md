# Save and reopen in CHEPTA's workbench (chepta 0.6.4)

Evidence for [../../replay-chepta-0.6.4.md](../../replay-chepta-0.6.4.md), section "Save and reopen". Draft, AI
session, 2026-12-04.

**Workbench:** tag v0.6.4 of FaireDose/CHEPTA (commit 53769a5), cloned outside this repository, `npm ci`,
`npm run build`, `node scripts/preview.mjs` (a one-file page; its `dist/chepta.js` is identical to the npm package's).
Opened in headless Chromium with Playwright. `tools/roundtrip.js <project> <outdir> [solve wait s]` opens a project
(Project, Open a file), waits while "Solving in the background" shows, saves (Save; the browser's Save dialog removed
so that the workbench downloads the file), opens that file again in the same page and saves again. The page's path is
written in the script (the preview page in the session's scratch folder); change it to rerun. `tools/cmp.py A B`
lists every difference between two project files.

| Folder / file | What |
|---|---|
| `*-P0*.chepta.json` | the project files made by Lab from the request files (format 13, `workbench: {view: "flowsheet"}`). meoh: plant-pr-B4581 from the paper's start; meohw: the same with the tears' guesses at the 0.6.3 converged answer; etac: new-plant-dsinit-dist260; etacs: plant62-best-init1e-4-tol1e-5; etacxy: etacs with block positions and a stream label; etacds: new-plant-ds-ethanol0.0004 (a design specification); `t` adds `solver.timeLimit_s: 3000` |
| A-meohw, A-etacs | P0 opened and solved (about 25 s), saved (P1), reopened in the same page and saved (P2) |
| B-meohw, B-etacs | A's P1 opened in a fresh page, solved and saved: identical to A's P1 except `saved_at` |
| C-etacxy | positions and labels kept |
| D-etacds | the design specification kept |
| E-w1 | request W1: a column with `timeLimit_s: 600` stopped at 60 s (stopped.png) |
| meoh-cold-60s | the methanol plant from the paper's start with `timeLimit_s: 3000`, stopped at 60 s |
| `*.log`, `*/log.txt` | what the script saw |
| tools/meohsum.py, colsum.py, etcmp.py | the small summaries used for the report's table (run from the case folder with result files as arguments) |
