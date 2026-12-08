# Handoff at the maintainer's hold (2026-12-08)

> **Superseded (2026-12-08, later the same day):** the maintainer lifted the hold for Lab and decided Q1-Q4; the
> whole plant closed with the stand-in in run c03a. See COMPARISON.md section 4. Kept as written below.

Work stopped on the maintainer's instruction, relayed by the coordinator (2026-12-08 11:34 UTC). No run was started
after it; run c02e had already returned. Everything is committed and pushed to `claude/lab-butyl-acetate-plant`.
**No pull request was opened, and no report was sent.** Written by the worker session (Claude); nothing here has been
reviewed.

## Last run and its state

- **c02e-plant-standin-buoh100.931** (chepta 0.6.4, commit 53769a5): the whole plant with the T-101 stand-in and fresh
  butanol 100.931 kmol/h, direct substitution, tolerance 1e-5. **Not converged** at pass 24: "Component separator
  T101SPLIT: Liquid-liquid split at 363.01 K: the K-values did not converge in 500 steps (near a plait point?)". In the
  last accepted pass the tear streams lost 0.0164 kmol/h of acid. Kept in `results-chepta-0.6.4/` with its row in
  `runs.json`.
- Earlier whole-plant runs, all kept, none converged: c02b (direct, 80 passes, still converging linearly at 1.2e-3);
  c02c (Broyden, T-103 failed at pass 76, about 30 min); c02d (direct, 400 passes, the acid accumulated +0.96 kmol/h a
  pass, T-102 failed at pass 271, 811 s).

## What is done

- Rule A/E on 0.6.4: `results-chepta-0.6.4/RULE_A_E.md`.
- Unit by unit (b01-b22), the solvent loop closed and balanced (c01d, 33 s), the kinetic reactor variant (d01: 68.92 %)
  and the hot-solvent variant (d02, d03: poor separation).
- `COMPARISON.md`: complete except **section 4 (whole plant)**, which still reads "filled in when the runs finish". Its
  "In one look" table says the whole plant closed only with the stand-in; **that is not yet true** (no whole-plant run
  converged) and must be corrected before anyone relies on it.
- Knowledge base: 8 draft rows (`build_kb_rows_0_6_4.py`); `kb.py check`, `validate_catalog.py`, the pipeline
  validator and the 127 tests passed on 2026-12-04 (before the c02c-c02e runs were added; those runs changed no
  records).
- README updated (stage, findings, files).

## Unfinished

1. The whole plant (reactant loop) with the T-101 stand-in has not converged.
2. COMPARISON.md section 4 and its "In one look" row; the adjustment table lacks the fresh-butanol change (c02e).
3. The pull request to main (template in `.github/pull_request_template.md`) and the report to the coordinator.
4. The capability requests CR1 (VF flash refused) and CR2 (acid + butanol pair) are written in COMPARISON.md section 7
   but were not sent to anyone.

## The next step I would have taken

Avoid the outlet flash that failed: put the stand-in's 6/5 heaters before the separator rather than after it, or
replace `T101SPLIT` + heaters with heaters at the printed states only (the separator's outlets are flashed at the inlet
state, 363 K, where the acid-rich mixture fails to split). Rerun from c01d's guesses with fresh butanol 100.931 and
direct substitution. If it closes: compare with Table 7 (`python3 compare.py <run> --md`), rule G on every stream, fill
section 4, then open the PR.

## Open questions for the maintainer

1. **T-101 cannot be reproduced in CHEPTA** (a pinch in every setting; ester-water heteroazeotrope and the estimated
   acid + butanol pair). Is a whole plant with a labelled Table 7 stand-in for T-101 worth closing at all, or should the
   case stop at the reactor, T-102/T-103 and the solvent loop? Recommendation: close it once as a labelled loop check
   (it tests the recycle and the acid balance), and treat a real reproduction as a design variant (a decanter on an
   ester-water-butanol top).
2. Accept T-102 with 40 stages (the paper's 29), solvent on stage 4, reflux 0.3? Recommendation: accept; record as an
   adjustment.
3. Fresh butanol raised from 100.1 to 100.931 kmol/h to offset CHEPTA's extra butanol loss in the wastewater (0.931
   against 0.1): acceptable as an adjustment? Recommendation: yes; the alternative is a design specification on the
   acid in recycle 12, which failed with Broyden in the solvent loop.
4. Send CR1 and CR2 to CHEPTA? Recommendation: yes; take today's alternatives (T-P flashes; the estimated pair) and do
   not wait.
