# Butyl acetate plant (Al-Rabiah et al. 2022) on CHEPTA 0.6.4: what closed, against the paper

Written 2026-12-04 by a CHEPTA-Lab worker session (Claude); section 4, the corrections and the 2026-12-08 decisions added on 2026-12-08 by another worker session (Claude). **Not reviewed by a person; not yet checked by the
separate AI reviewer.** CHEPTA 0.6.4 from npm, tag v0.6.4, commit 53769a545f3960a5b9a390d2559c931db3257468 (the
package's `src/` is identical to the tag's). Every run is kept in [results-chepta-0.6.4/](results-chepta-0.6.4/)
(request, output, and a row in `runs.json` with CHEPTA's version, commit and run time); failures are kept too.
Scripts: `run_chepta_0.6.4.py` (runner), `model.py`, `steps_0_props.py`, `steps_b_build.py`, `steps_c_loops.py`,
`steps_d_variants.py`, `compare.py`, `summarize.py`, `profile.py`.

## In one look

| | Result |
|---|---|
| Rule A on 0.6.4 | all 5 components present; NRTL: 6 pairs fitted, 1 databank, 3 estimated (Modified UNIFAC 2.0, warned in every result). The water + 1,4-butanediol false liquid split is gone ([RULE_A_E.md](results-chepta-0.6.4/RULE_A_E.md)) |
| Method (rule E) | NRTL for the whole plant, ideal vapour with the acid dimer; butanol + water `fitted-lladosa2008` |
| Reactor (decision d) | conversion imposed, 69.81 %: stream 4 equals Table 7 (by construction); V-101 removes 518 kW, R-101 takes 810 kW at 363 K |
| **T-101 (ester column)** | **cannot make the paper's split in CHEPTA at any setting tried** (20-80 stages, reflux 0.3-6, 101-500 kPa, NRTL and UNIQUAC): the column pinches with about half the ester in the top. Reason: in CHEPTA's thermodynamics water carries the ester up (ester-water heteroazeotrope), and the estimated acid + butanol pair adds a maximum-boiling azeotrope. Not a CHEPTA defect; a property disagreement with the paper's Aspen model |
| T-102 (extractive) | works on the paper's stream 5, but needs **40 stages** (paper 29), solvent on stage 4 (paper: top), low reflux 0.3 and two liquids on the stages. Wastewater 0.982 water (paper 0.995, tolerance ±0.003: outside): the 0.9 ester goes up with the water |
| T-103 (solvent recovery) | 20 stages, reflux 2 (not printed): solvent 511.8 K (paper 512.2), recycle 84.87 kmol/h (paper 85.7, within 5 %) |
| Solvent loop | **closed and balanced** (run c01d, 33 s) |
| Reactant loop / whole plant | **closed once, with a labelled stand-in for T-101** (Table 7's split fractions imposed: not a reproduction), run c03a (2026-12-08, 191 passes, 699 s), after T-102 was given its bottoms flow instead of its distillate. The closed loop proves only the chosen balance: it settles with the acid built up in the recycle (72.3 against 41.8 kmol/h) and the product at 78.5 kmol/h ester (paper 99.9); see section 4 |
| Product (rule D) | the paper's 98.91 mol % product could not be made by CHEPTA's T-101. With the stand-in the split fractions are imposed, so the product's acid follows the paper's fractions and the acid the loop holds: c03a gives 97.10 mol % ester, 2.72 mol % acid (1.42 wt %; paper 0.52 wt %; Eastman 56-12 allows 0.0100 %). Neither is CHEPTA's prediction of T-101 |
| Variant d (kinetic reactor) | stops at **68.92 %** conversion (extent 98.625 kmol/h), the kinetics' own equilibrium, reached at about 1.3 m of the 2.5 m bed (basis assumed: kmol/m³, per second) |
| Variant b (hot solvent) | T-102 with the solvent at 507 K converges only at reflux 2 and separates badly (19 kmol/h butanol in the wastewater): the cooler E-102 is needed. The hot-solvent loop did not converge |

*Correction (2026-12-08, worker session):* until this date the whole-plant row above said the plant had closed with the stand-in. That was wrong: no whole-plant run had converged (c02b-c02e). This branch never reached main, so the row is corrected in place; the first converged whole-plant run is c03a (section 4).

## 1. Unit by unit (rule B)

Start: the reactor inlet, with fresh feeds 1 and 2 and the paper's recycle 12 as a fixed feed (plan, record.json). The
reactor is imposed, so every unit after it gets the paper's flows.

| Step | Unit | Runs | Result |
|---|---|---|---|
| 0 | property checks | p00-p11 | see RULE_A_E.md; added during the build: p08 (acid + butanol maximum-boiling azeotrope at 324 kPa, x(acid) about 0.6, 437.9 K), p09 (diagnostic: the pair ideal), p10 (ester + water heteroazeotrope at 101.325 kPa between 364 and 365 K, vapour x(ester) 0.29), p11 (bdo raises α water/butanol to 1.6-2.1) |
| 1 | V-101, P-101, R-101, P-102 | b01 | balances to 1e-13 kmol/h; stream 3 at the printed 298.2 K needs V-101 to remove 518 kW (adiabatic mix: 337.2 K, run b01-…-V101adiabatic); R-101 duty +810 kW; stream 4 = Table 7 |
| 2 | T-101 | b02-b07 | **failed** (below) |
| 3 | T-102 | b10-b20 | worked after adjustments (below), on the paper's stream 5 (rule B.3 workaround) |
| 4 | T-103 | b21, b22 | worked |
| 5 | E-102, M-101, solvent loop | c01-c01d | closed |
| 6 | reactant loop, whole plant | c02b-c02e, e01-e05, c03a | with the T-101 stand-in: c02b-c02e not converged; c03a closed (section 4) |

### T-101: why it fails (rule B.3: work around, then find out why)

- With the paper's purity and recovery as specifications the column ran out of 600 s (b02; best bottoms ester 0.579).
- With the reflux ratio and the bottoms flow (101.0 kmol/h) it converges in seconds, but every case (20-60 stages, any
  feed stage, reflux 0.3-6) ends at the same bottoms: about 15 butanol, 34 acid, 52 ester kmol/h at 439.6 K (b03, b05).
  The stage profile is flat over the whole stripping section: a pinch at a fixed composition, not a tuning problem.
- Pressure 101-500 kPa moves it only slightly (b06: 37-57 ester in the bottoms). UNIQUAC is worse (b07: 44).
- **Cause 1, the estimated pair:** acid + butanol, estimated from Modified UNIFAC 2.0, gives a maximum-boiling
  azeotrope (p08), and with the ester a saddle where the stripping section stops. Diagnostic (b04, user data, not a
  claim about the pair): with the pair ideal the stripping section separates.
- **Cause 2, the ester-water heteroazeotrope:** even with the pair ideal and 80 stages, reflux 6, 25 of 100.8 ester go
  up (b04). At the paper's own top composition (stream 5) CHEPTA gives K(ester) 0.65 > K(acid) 0.51 (p05-s5-dew): the
  water drags the ester up and the acid down, the opposite of the split the paper prints. Industrial butyl acetate
  processes typically take the ester-water-butanol heteroazeotrope overhead to a decanter (Lab's understanding, not
  checked against a source in this task).
- Verdict: a disagreement between CHEPTA's thermodynamics and the paper's Aspen model, not a CHEPTA defect. No setting
  near the paper's works, so the plant was continued with the paper's stream 5 and 6 (rule B.3) and, for the closed
  loops, with a labelled stand-in.

### T-102: what it needed

| Setting | Runs | Effect |
|---|---|---|
| feed stages | b10-b14 | **Lab's error**: the `feed_stage` list follows the order of the inlet streams; the solvent entered stage 14 and stream 5 stage 2. These runs are kept but not used |
| two liquids (`phases: "VLL"`) | b15 | without it CHEPTA refuses (PHASE_SPLIT: butanol + water split in the condenser) |
| reflux | b16 | 0.3-0.7 best; 2-5 worse (more reflux dilutes the solvent: 3.7-9.3 butanol overhead) |
| solvent stage | b17 | stage 2 sends 1.15 bdo overhead; stage 4 none |
| distillate | b17-b19 | 104 forces 3.2 butanol up; 100.9 (water + ester + 0.1 butanol) |
| stages | b19, b20 | 29: 3.2 butanol overhead; 40: 0.93; 50: 0.72; 60: 0.49 |
| solvent flow | b14, b18 | 900 or 700 kmol/h changed nothing |

## 2. The closed solvent loop (run c01d, 33 s) against Table 7

| Stream | T paper / CHEPTA (K) | kmol/h paper / CHEPTA | Components, paper / CHEPTA (kmol/h) |
|---|---|---|---|
| 5 (fixed feed) | 411.1 / 411.1 | 185.7 / 185.70 | as printed |
| 8 make-up | 298.2 / 298.2 | 0.4 / 0.07 | bdo (fixed at CHEPTA's losses) |
| 9 solvent in | 507.0 / 303.2 | 440.3 / 440.02 | bdo 440.3 / 439.972; acid 0 / 0.044 |
| 10 wastewater | 373.1 / 373.2 | 100.4 / 100.90 | BuOH 0.1 / 0.931; acid 0 / 0.002; BuAc 0 / 0.899; W 99.9 / 99.067; bdo 0.4 / 0.001 |
| 11 T-102 bottoms | 462.6 / 476.2 | 525.6 / 524.82 | BuOH 43 / 42.169; acid 41.8 / 41.841; BuAc 0.9 / 0.001; W 0 / 0.833; bdo 439.9 / 439.971 |
| 12 recycle | 393.6 / 408.0 | 85.7 / 84.87 | BuOH 43 / 42.169; acid 41.8 / 41.797; BuAc 0.9 / 0.001; W 0 / 0.833; bdo 0 / 0.065 |
| 13 solvent out | 512.2 / 511.8 | 439.9 / 439.95 | bdo 439.9 / 439.906; acid 0 / 0.044 |
| 14 cooled | 303.2 / 303.2 | 439.9 / 439.95 | as 13 |

Stream 9 is printed hot (507 K), the cooled solvent is what the drawing shows (decision b). Stream 12 is printed 14 K
below its bubble point (subcooled; CHEPTA's distillate leaves at its bubble point, 408.0 K). No flow is 10 times larger
or smaller than the paper's (rule G); the make-up is 0.07 against 0.4 because CHEPTA loses only 0.001 bdo in the
wastewater (the paper 0.4).

| Declared comparison (tolerances of 2026-11-27) | Paper | CHEPTA | Difference | Tolerance | Verdict |
|---|---:|---:|---:|---|---|
| wastewater 10, water mole fraction | 0.9950 | 0.9818 | -0.0132 | ±0.003 | outside |
| recycle 12, total kmol/h | 85.70 | 84.87 | -0.83 | 5 % | within |
| bottoms 11, T (K) | 462.6 | 476.2 | +13.6 | 5 K | outside |
| bottoms 13, T (K) | 512.2 | 511.8 | -0.4 | 5 K | within |
| E-102 duty (kW; paper derived) | -6143 | -5911 | +232 (3.8 %) | 10 % | within |
| T-102 net duty (kW; paper derived, cooled solvent) | +2897 | +3242 | +345 (11.9 %) | not declared | - |
| T-103 net duty (kW; paper derived) | +1245 | +802 | -443 | not declared | - |

Why the two misses: the wastewater carries the 0.9 ester (CHEPTA's ester-water heteroazeotrope; the paper sends it to
the bottoms) and 0.93 butanol (40 stages; 60 would give 0.49). Stream 11's temperature is a property difference:
CHEPTA's bubble point of the paper's own stream 11 is already 475.9 K (p07-s11-bubble), 13 K above the paper.

## 3. Duties and run times (rule H)

*2026-12-08:* 12 runs added (e01-e05 with the e02 scan, c03a); c03a is the slowest converged run (698.8 s, 191 passes). Every row in `runs.json` has its time.


All runs and times: `results-chepta-0.6.4/runs.json` (`elapsed_ms`, `timing`). 182 runs were kept before section 4
(155 ok, 14 not converged, 10 refused as unsupported, 1 out of time, 1 invalid input, 1 stopped by Lab). Slow ones:

| Run | Time | Note |
|---|---|---|
| b02-t101-N20-fs10-P324 | 600 s, out of time | purity + recovery specification on T-101 (the pinch) |
| d03-t102-hot-R1.0 | 526 s, not converged | hot solvent |
| c01-solvent-loop-g14 | 337 s, not converged | Broyden + design specification on the make-up |
| b14-…-N45-fs30-S900 | 205 s | T-102 with twice the solvent (feeds on swapped stages) |
| b22-t103-…-xbdo0.9999 | 122 s | T-103 with a purity specification (outer loop) |
| typical unit runs | T-101 1-35 s, T-102 20-60 s, T-103 1-12 s, flashes 0.1-0.3 s | |

## 4. The whole plant with the T-101 stand-in (maintainer's Q1, 2026-12-08)

Every run here: chepta 0.6.4, branch-pinned (main moves to 0.6.4 when PR #43 merges); scripts `steps_c_loops.py`
(c02b-c02e) and `steps_e_bounded.py` (e01-e05, c03a). The maintainer allowed at most **two** whole-plant attempts with
the labelled stand-in, from the c01d guesses. **One was used (c03a). It converged.** The second was not run, for the
reason given at the end of this section.

### The flowsheet in ordinary words

Fresh acid and fresh butanol join the recycled acid and butanol, react over the resin (R-101, conversion imposed), and
the reactor outlet goes to the first column, T-101. CHEPTA cannot reproduce T-101 (section 1), so in the closed plant
T-101 is a **stand-in**: a black box that sends each component to the top or the bottom in the proportions of Table 7
(streams 5 and 6), puts both cuts at their printed temperatures and pressures, and computes no phase equilibrium. Its top
(water, acid, butanol) goes to the extractive column T-102, where cold 1,4-butanediol holds the butanol and acid while
the water leaves overhead as wastewater. T-103 boils the solvent off the butanol and acid; the solvent is cooled and
returned to T-102, and the acid and butanol return to the reactor. So there are two loops, joined at T-102: the
reactants (tear 12) and the solvent (tear 14).

### What failed first, and why (c02b-c02e: none converged)

- **The drift was a specification, not the solver.** In c02b-c02e T-102's distillate was fixed at 100.9 kmol/h (the
  value that suited the paper's stream 5 in c01d). In CHEPTA that distillate also carries 0.90 ester and 0.93 butanol,
  so it takes only about 99.07 kmol/h of the 99.9 kmol/h water the reaction makes. The other 0.83 kmol/h has no exit:
  the stand-in sends all water to its top and T-103 returns it in stream 12. One pass with both tears opened shows it
  (e04: stream 12 gains +0.82 kmol/h water per pass; c02e's own report: +0.817 kmol/h per pass for 23 passes). With the
  distillate fixed the closed plant has no steady state.
- **The separator's outlet flash (c02e).** CHEPTA's component separator leaves its outlets at the inlet's temperature
  and pressure unless `outlets` gives them. c02e therefore flashed both cuts at the reactor outlet's 363 K before the
  heaters, and at pass 24 the water-rich cut's liquid-liquid split failed ("near a plait point?"). A failed loop
  returns no streams, so the exact inlet could not be captured. The failure was **not reproduced** on reconstructed
  inlets (recycle 12's water raised by 0 to 40 kmol/h, runs e01, e02-*). It was **removed** by giving the separator's
  outlets the printed states of 5 (411.1 K, 284 kPa) and 6 (444.9 K, 324 kPa) and deleting the two heaters (e03: the
  same inlet passes). **Lost:** no state at 363 K is computed for the cuts; they are never real streams, since the
  stand-in already bypasses T-101's phase equilibrium. At the printed states CHEPTA finds stream 6 all vapour (VF 1;
  paper: liquid; CHEPTA's bubble point of the paper's 6 is 443.0 K, p07) and stream 5 partly condensed (VF 0.30 in
  c03a; paper: vapour).
- **The fix.** T-102 is given its bottoms flow (524.82 kmol/h, c01d's) instead of its distillate, as was done for T-103
  in c01d: the distillate then takes whatever water the reaction makes. One open pass with this specification (e05)
  changed every component of the tears by at most 0.03 kmol/h.

### Attempt 1: c03a (converged)

Settings: the stand-in with printed outlet states; T-102 40 stages, solvent on 4, feed on 30, reflux 0.3, **bottoms
524.82 kmol/h**; T-103 bottoms 439.95 kmol/h; make-up 0.07 kmol/h; fresh butanol 100.931 kmol/h (Q3); direct
substitution, tolerance 1e-5; tears 12 and 14 guessed from c01d. Converged in **191 passes, 698.8 s**. Plant balance
within CHEPTA's limit (largest component residual 0.0034 kmol/h bdo, limit 0.0202; energy 0.02 kW). No warnings in the
result.

**Acid inventory, pass by pass** (CHEPTA 0.6.4 reports no per-pass tear composition; what is available): stream 12
starts at 41.80 kmol/h acid (c01d); the first open pass changes it by -0.002 (e05); CHEPTA's loop warning at pass 31
reports the tears gaining 0.0235 kmol/h acid (and losing 0.0211 water) per pass, nearly steady for 30 passes; at pass
74, bdo draining at 0.10 kmol/h per pass; the converged stream 12 holds **72.28 kmol/h acid**. The acid rose by about
30 kmol/h over the run and then settled. Why: with both bottoms flows fixed, the recycle's total is fixed (84.87 kmol/h),
butanol is consumed and lost in the wastewater, and the acid fills the space. The fixed T-103 bottoms also keep 8.18
kmol/h acid in the circulating solvent in place of bdo (431.8 kmol/h bdo against 440.3).

**Imposed and predicted.** Imposed: fresh feeds, the reactor's conversion (0.698113 of the butanol fed to it), the
stand-in's split fractions and outlet states, every column's stage count, feed stages, reflux and one flow, the
make-up, E-101 and E-102 outlet temperatures. Predicted by CHEPTA: the loop's compositions and flows, T-102 and T-103
separations, column temperatures and every duty. Because the reactor converts a fixed fraction and the stand-in splits
fixed fractions, the reactor and T-101 results are consequences of the recycle, not tests of those units.

Streams against Table 7 (`python3 compare.py c03a-plant-standin-printed-B524.82`; model minus paper, kmol/h):

| Stream | Paper T / CHEPTA (K) | Paper / CHEPTA total | Butanol | Acid | Ester | Water | bdo |
|---|---|---|---|---|---|---|---|
| 2 fresh butanol | 298.2 / 298.2 | 100.1 / 100.93 (+0.83, imposed Q3) | +0.83 | | | | |
| 3 reactor feed | 298.2 / 298.2 | 286.7 / 286.70 | 143.1 / 113.45 (-29.65) | 142.7 / 173.18 (+30.48) | 0.9 / 0.00 (-0.90) | 0 / 0 | 0 / 0.07 |
| 4 reactor outlet | 363.3 / 363.0 | 286.7 / 286.70 | 43.2 / 34.25 (-8.95) | 42.8 / 93.98 (+51.18) | 100.8 / 79.20 (-21.60) | 99.9 / 79.20 (-20.70) | 0 / 0.07 |
| 5 T-101 top (stand-in) | 411.1 / 411.1 | 185.7 / 205.86 (+20.16) | 43.1 / 34.17 (-8.93) | 41.8 / 91.78 (+49.98) | 0.9 / 0.71 (-0.19) | 99.9 / 79.20 (-20.70) | 0 / 0 |
| 7 product | 308.2 / 308.2 | 101.0 / 80.84 (-20.16) | 0.1 / 0.079 (-0.02) | 1.0 / 2.196 (+1.20) | 99.9 / 78.49 (-21.41) | 0 / 0 | 0 / 0.072 |
| 9 solvent in | 507.0 / 303.2 (cooled, decision b) | 440.3 / 440.02 | 0 / 0.002 | 0 / 8.17 (+8.17) | | | 440.3 / 431.84 (-8.46) |
| 10 wastewater | 373.1 / 378.8 (+5.7) | 100.4 / 121.06 (+20.66) | 0.1 / 21.65 (+21.55) | 0 / 19.50 (+19.50) | 0 / 0.71 | 99.9 / 79.20 (-20.70) | 0.4 / 0.001 |
| 11 T-102 bottoms | 462.6 / 482.1 (+19.5) | 525.6 / 524.82 (imposed) | 43.0 / 12.52 (-30.48) | 41.8 / 80.46 (+38.66) | 0.9 / 0.00 | 0 / 0 | 439.9 / 431.84 |
| 12 recycle | 393.6 / 405.5 (+11.9) | 85.7 / 84.87 (-0.83) | 43.0 / 12.52 (-30.48) | 41.8 / 72.28 (+30.48) | 0.9 / 0.00 | 0 / 0 | 0 / 0.072 |
| 13 solvent out | 512.2 / 509.0 (-3.2) | 439.9 / 439.95 (imposed) | 0 / 0.002 | 0 / 8.18 | | | 439.9 / 431.77 (-8.13) |

Rule G: no stream is 10 times larger or smaller than the paper's. The largest relative deviations are the wastewater's
butanol (0.1 to 21.65) and acid (0 to 19.50) and the recycle's butanol (43.0 to 12.52).

Declared comparisons (tolerances of 2026-11-27):

| Comparison | Paper | CHEPTA (c03a) | Difference | Tolerance | Verdict |
|---|---:|---:|---:|---|---|
| product 7, ester mole fraction | 0.9891 | 0.9710 | -0.0181 | ±0.002 | outside |
| product 7, ester flow, kmol/h | 99.90 | 78.49 | -21.41 (-21.4 %) | 1 % | outside |
| wastewater 10, water mole fraction | 0.9950 | 0.6542 | -0.3408 | ±0.003 | outside |
| recycle 12, total kmol/h | 85.70 | 84.87 | -0.83 | 5 % | within (set by the two bottoms flows) |
| bottoms 6, T (K) | 444.9 | 444.9 | 0 | 5 K | imposed, not a comparison |
| bottoms 11, T (K) | 462.6 | 482.1 | +19.5 | 5 K | outside |
| bottoms 13, T (K) | 512.2 | 509.0 | -3.2 | 5 K | within |
| T-101 top 5, butanol / acid / water (kmol/h) | 43.1 / 41.8 / 99.9 | 34.17 / 91.78 / 79.20 | -8.93 / +49.98 / -20.70 | 2 % or 0.5 | outside (follow from the recycle; split imposed) |
| E-101 duty (kW; paper derived) | -998 | -1540 | -542 (54 %) | 10 % | outside (stream 6 is vapour at its printed state in CHEPTA) |
| E-102 duty (kW; paper derived) | -6143 | -5781 | +362 (5.9 %) | 10 % | within |

Purity basis and impurities: product 7 is 97.10 mol % (98.44 wt %) ester; impurities 2.72 mol % acetic acid (1.42 wt
%), 0.10 mol % butanol, 0.09 mol % bdo, no water. The paper: 98.91 mol %, acid 0.52 wt %. The wastewater is 65.42 mol %
water with 17.88 mol % butanol, 16.11 mol % acid and 0.58 mol % ester.

Equipment loads (kW; CHEPTA; heat in positive): V-101 -514.9; R-101 +797.0; stand-in (energy closure of the black box,
not a column duty) +2248.4; E-101 -1540.2; T-102 condenser -1765.9, reboiler +6227.1 (net +4461.2; paper derived
+2897 with cooled solvent); T-103 condenser -1964.7, reboiler +2522.0 (net +557.3; paper derived +1245); E-102 -5781.2.
Reaction extent 79.20 kmol/h (paper 99.9).

**What c03a shows, and what it does not.** It shows that the plant's recycles and specifications can close in CHEPTA
once every component has an exit, and that the solvent loop then holds acid in the circulating solvent. It does not
show that CHEPTA reproduces the plant: T-101 is imposed, and **the closed stand-in loop proves only the chosen
balance**. With both bottoms flows fixed, the loop settles where the acid fills the recycle: less butanol reaches the
reactor (113.45 against 143.1), less reacts (79.20 against 99.9), and T-102, fed 91.8 kmol/h acid instead of 41.8,
loses butanol and acid in its wastewater. Another choice of flows would give another steady state.

### Why there is no second attempt

The second attempt would only pick another closing balance (for example the T-102 bottoms chosen so that the wastewater
flow equals the paper's). It would still impose T-101's split and could not test T-101 or the reactor, so it cannot
change the disposition: the case stands on the unit results (reactor, T-102, T-103), the closed solvent loop (c01d),
and one closed stand-in plant (c03a) as a loop check. Stopped here, on the maintainer's "stop earlier" condition.

### Evidence statement on T-101 (kept, 2026-12-08)

The saved runs support a simulated pinch in the tested region: the ester-water heteroazeotrope, with the estimated
acid + butanol pair adding a saddle; with that pair made ideal (b04) the column still sends 25 of 100.8 kmol/h ester
overhead. Independent mixture data could revise its physical interpretation.

### Maintainer's decisions of 2026-12-08 (recorded here, relayed by the coordinator)

- Q1: allowed, bounded: at most two whole-plant attempts with the labelled stand-in. Used: one (c03a, converged).
- Q2: T-102 with 40 stages (paper 29), solvent on stage 4, reflux 0.3 **accepted** as documented adjustments (section 5).
- Q3: fresh butanol 100.931 kmol/h (paper 100.1) **accepted** as a documented adjustment (section 5).
- Q4: CR1 and CR2 become two separate public reduced requests: [CAPABILITY_REQUESTS.md](CAPABILITY_REQUESTS.md) (BA-CR1,
  BA-CR2). Not sent by the worker; the coordinator forwards them through the maintainer.
- The inverted design (ester and water overhead to a decanter) is a labelled design variant only, recorded in the
  case's knowledge-base rows (`butyl-acetate-al-rabiah-2022.design-variant-inverted-ester-column`); not run.

## 5. Adjustment table

| Unit | Setting | Paper | Ours | Change | Why | Runs |
|---|---|---|---|---|---|---|
| V-101 | model | mixing vessel at 298.2 K | flash drum at 298.2 K, 111 kPa | duty calculated (-518 kW) | the printed 298.2 K is not an adiabatic mix (337.2 K) | b01 |
| R-101 | conversion | 69.8 % (p.11), Table 7 | 0.698113 imposed, 363 K, 284 kPa | none | decision d | b01 |
| T-101 | whole unit | not printed (stages, reflux) | **not reproduced**; stand-in with Table 7's split fractions for the closed plant, its two cuts set at the printed states of 5 and 6 by the separator's `outlets` (no heaters) | replaced | no setting near the paper's works (pinch); the outlet states avoid c02e's flash at 363 K | b02-b07, c02b-c02e, e03, c03a |
| T-102 | stages | 29 | 40 | +11 | 29 leaves 3.2 kmol/h butanol overhead | b19, b20 
| T-102 | solvent stage | top (stage 2 in our count) | 4 | 2 stages lower | bdo overhead from stage 2; **accepted 2026-12-08 (Q2)** | b17 |
| T-102 | feed stage | 13-14 (read from Figure 15) | 30 | lower | the longer column's extractive section | b19, b20 |
| T-102 | reflux ratio | not printed | 0.3 | - | lowest butanol overhead; higher reflux dilutes the solvent; **accepted 2026-12-08 (Q2)** | b16, b20 |
| T-102 | distillate | 100.4 kmol/h (stream 10) | 100.9 | +0.5 | the ester (0.9) goes overhead in CHEPTA | b19 |
| T-102 | flow specification in the closed plant | - | bottoms 524.82 kmol/h (c01d's) instead of distillate 100.9 | changed | with the distillate fixed, 0.83 kmol/h of the water made had no exit (e04: +0.82 kmol/h a pass; c02e +0.817) | c02e, e04, e05, c03a |
| Fresh butanol | stream 2 | 100.1 kmol/h | 100.931 | +0.831 | offsets CHEPTA's larger butanol loss in wastewater 10 (0.931 against 0.1, c01d); **accepted by the maintainer 2026-12-08 (Q3)** | c02e, c03a |
| T-102 | phases | VLLE (p.2) | `phases: "VLL"` | - | refused otherwise (two liquids in the condenser) | b15 |
| T-102, T-103 | pressure | 111/142 and 132/142 kPa | 142 kPa (one pressure) | top pressures not modelled | CHEPTA's column has one pressure; the bottoms' was kept for the reboiler temperature | all |
| T-101 | pressure (scans) | 284/324 kPa | 324 kPa base; 101-500 scanned | - | same reason | b05, b06 |
| T-103 | stages, feed, reflux | not printed | 20, 8, 2.0 | - | acid in the solvent 0.046 kmol/h | b21 |
| T-103 | flow specification | - | bottoms 439.95 kmol/h | - | with the distillate fixed the acid accumulated (c01b BALANCE warning) | c01b, c01d |
| M-101 | make-up | 0.4 kmol/h (stream 8) | 0.07 fixed | -0.33 | CHEPTA's bdo losses; a design specification on stream 9 failed with Broyden | c01-g14, c01d |
| Solvent loop | pressures, pumps | 121-142 kPa | all at 142 kPa, no pumps | - | one column pressure | c01d |
| Loop solver | method | - | direct substitution, tolerance 1e-5 | - | Broyden + design specification failed (c01-g14) | c01b, c01d |

## 6. What did not help

| Tried | Runs | Outcome |
|---|---|---|
| T-101 with purity and recovery specifications | b02 | out of time (600 s) |
| T-101: more stages (to 60), any feed stage, reflux up to 6 | b03, b05 | the same pinch |
| T-101 at 101-500 kPa | b06 | the same pinch, slightly better at 500 kPa |
| T-101 with UNIQUAC | b07 | worse |
| T-101 with acid + butanol ideal (diagnostic) | b04 | better but still 25 of 100.8 ester overhead |
| T-102 with phases VL | b10, b11, b15 | refused, PHASE_SPLIT in the condenser |
| T-102 with more reflux | b13, b16 | worse |
| T-102 with more solvent | b14, b18 | no change |
| T-102 water purity specification (0.99502) | b12 | refused: more than the feed can give with D 100.4 (correct refusal) |
| Solvent loop without a tear guess | c01 | T-102 refused (no solvent) |
| Solvent loop with Broyden and the make-up design specification | c01-g14 | T-102 failed at pass 8 (337 s) |
| Solvent loop with T-103's distillate fixed | c01b | converged but acid accumulated (CHEPTA's BALANCE warning: not a steady state) |
| Hot solvent (507 K) | d02, d03 | loop failed; T-102 alone only at reflux 2, poor |

## 7. Capability requests (rule F)

*2026-12-08 (maintainer's Q4):* CR1 and CR2 are now two separate public reduced requests, BA-CR1 and BA-CR2, each with operation, conditions, smallest input, expected and observed result, decision needed and today's alternative: [CAPABILITY_REQUESTS.md](CAPABILITY_REQUESTS.md). Not sent by the worker. The text below is the earlier draft, kept.

**CR1. Vapour-fraction flash refused in two cases where the state exists.** CHEPTA 0.6.4 (commit 53769a5).
- Case A: 1-butanol 0.235 + water 0.765, NRTL (`fitted-lladosa2008`), P 101.325 kPa, VF 0.0001. Response:
  `NO_CONVERGENCE` "Flash drum D: NRTL flash at 101.325 kPa, VF = 0.0001: the result jumps across the specification at
  366.4202 K and 101.325 kPa, and no three-phase state explains the jump." Expected: the heteroazeotropic bubble point,
  vapour + two liquids at 366.42 K. Evidence: T-P flashes at 366.42 K give two liquids (0.0216 / 0.4898) and at
  366.6 K vapour 0.2343 (runs p03b); the same refusal for x 0.05, 0.1, 0.3 (p03) and for the 0.77:0.23 mixture at
  142 kPa (p11).
- Case B: Table 7 stream 3 (143.1 butanol, 142.7 acid, 0.9 ester), T 363 K, VF 0.0001. Response: `NO_CONVERGENCE`
  "Flash drum D: Flash at 363.00 K and 25.5131 kPa: the K-values did not converge in 500 steps." Expected: the bubble
  pressure, between 20 and 30 kPa (T-P flashes p06b: vapour at 20 kPa, liquid at 30 kPa).
- Small cases: `results-chepta-0.6.4/capability-requests/cr1-vf-flash-heteroazeotrope.section.json` and
  `cr1b-vf-flash-stream3-363K.section.json`, written by `chepta section --boundaries` (a `--verify` replay needs a
  converged result, which these failures do not have); running each reproduces the refusal (`*.section.result.json`).
- Rule F: **likely a defect CHEPTA can fix** (the T-P flashes find the states; case A is a known three-phase bubble
  point). Alternative today: T-P flashes around the point, as Lab did. **Recommendation: take the alternative; send
  the request, no need to wait.**

**CR2. Acetic acid + 1-butanol: fit the NRTL (and UNIQUAC) pair to open data.** Today the pair is estimated from
Modified UNIFAC 2.0 and gives a maximum-boiling azeotrope (x(acid) about 0.6, 437.9 K at 324 kPa, runs p08) that
pinches T-101 (b03, b05). Open leads: the NIST ThermoML Archive lists Lladosa et al., J. Chem. Eng. Data 53 (2008),
doi 10.1021/je700411p (acid + butan-1-ol at 101.3 kPa, measured with a catalyst; CHEPTA already fits two other pairs
of that article) and Muñoz & Krähenbühl, J. Chem. Eng. Data 46 (2001), doi 10.1021/je000033u (26.65 and 53.33 kPa).
Neither was read in this task. Rule F: **a data gap, likely solvable** (CHEPTA's normal fitting path), but **it will not
by itself make the paper's T-101 work** (with the pair ideal the ester still goes up with the water, b04). Alternative
today: user data (`user_data.pairs`), which Lab used only for a diagnostic. **Recommendation: send it (it affects T-101,
T-103 and the recycle), do not wait for it.**

No request for T-101 itself: no evidence of a CHEPTA defect (balances close, the refusals are documented), and the
disagreement with the paper is in the thermodynamics.

## 8. CHEPTA 939ec66: the fitted acid + butanol pair, and the plant without the stand-in (Lab Turn 5, 2026-12-12)

Added by a CHEPTA-Lab worker session (Claude) on 2026-12-12. **Not reviewed by a person; not yet checked by a separate
AI reviewer.** Engine: CHEPTA commit `939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0`, built from source. The library still
reports "0.6.4", and every run has `local_changes: false`. Acetic acid + 1-butanol is `fitted-grob2004` (CHEPTA
BA-CR2), the default. Every run, the screen, the T-101 scan, T-102 alone, the plant runs and the H^E check are in
[results-chepta-939ec66/](results-chepta-939ec66/README.md), with `runs.json` (commit, `input_hash`,
`databank_hash`). The sections above stay as they were run on 0.6.4.

### In one look

| | Result on 939ec66 |
|---|---|
| Azeotrope screen | acid + butanol azeotrope 122.5 °C at 1 atm (0.6.4: 126.0, above the ester), 161.6 °C at 324 kPa (ester 170.0). The ternary azeotropes at 1 atm are gone, and at 304–324 kPa the three volatilities are 7.7–8.0 % apart (0.6.4: 0.8 %). No flag at the column pressures |
| T-101 alone, paper's inlet | **reaches the paper's split** with the paper's purity and recovery as specifications from 60 stages up: 80 stages, feed 40, reflux 13.78 gives bottoms 0.00 / 1.10 / 99.90 (butanol / acid / ester) and top 43.20 / 41.70 / 0.90 / water 99.90 (paper: 0.1 / 1.0 / 99.9 and 43.1 / 41.8 / 0.9 / 99.9, Table 7 streams 6 and 5). At 20 and 40 stages the paper's specifications run out of time, as b02 did on 0.6.4 |
| Why it needs that much reflux | the column's middle sits at the acid + butanol azeotrope composition (x(acid) 0.63 on an acid + butanol basis), where acid and butanol are only 10–17 % more volatile than the ester; at the top, water carries ester up (ester + water pair) |
| Whole plant without the stand-in | **closed** (h03, 40 passes, 809 s): T-101 rigorous by reflux 13.78 and boil-up ratio 29.34; T-102 by water recovery 0.999 in place of c03a's fixed bottoms. Criterion 1 holds |
| Against the pass criteria | product flow and purity **within**; wastewater water fraction, recycle 12 and T-103's net duty **outside**: **partial on criterion 2**, no longer on criterion 1 |
| H^E sign issue | T-101's net duty moves by ≤ 25 kW (under 1 %) and its condenser and reboiler by about 1 %. It matters more at V-101, where acid and butanol mix cold (up to about 89 kW of −473 kW) |

### The whole plant (h03) against the approved pass criteria

Criterion 1 is read from CHEPTA's summary (`h03-plant-t101ratios-t102wrec0.999.summary.json`; `compare_939ec66.py`):
`outcome: ok`, `status: done`. The loop over tears 12 and 14 took 40 passes, with last change 8.56e-6 ≤ tolerance
1e-5, the c03a solver tolerance, a documented adjustment of 0.6.4. The balance has no `BALANCE` warning: material
6.9e-4 kmol/h, limit 0.0202 at `balance_tolerance` 1e-4. T-101, T-102 and T-103 converged, T-102's one
specification is met, and there is no stand-in. Warnings that do not block are listed in the summary: range
extrapolations (heat capacities of butanol, acid and diol above their ranges; 1-butanol + water used above its data's
389 K) and estimated pairs (acid + diol, ester + diol).

| Quantity (pass criteria, butyl acetate row) | Paper (Table 7, p.14) | CHEPTA h03 | Deviation | Tolerance | Within |
|---|---:|---:|---:|---|---|
| product stream 6/7 flow, kmol/h | 101.0 | 100.07 | −0.92 % | ±2 % | yes |
| product ester purity, mol % | 98.91 | 98.89 | −0.02 points | ±0.10 points | yes |
| acid in the product, wt % | 0.51 | 0.54 | +0.02 points | no tolerance set (reported) | — |
| wastewater 10 water, mole fraction | 0.995 | 0.981 | −0.014 | ±0.005 | **no** |
| recycle 12, kmol/h | 85.7 | 80.37 | −6.2 % | ±5 % | **no** |
| (recycle 12: butanol / acid, kmol/h) | 43.0 / 41.8 | 42.11 / 38.08 | −2.1 % / −8.9 % | (shown) | |
| E-101 duty, kW (derived from Table 7) | −998 | −958 | −4.0 % | ±10 % | yes |
| E-102 duty, kW (derived) | −6143 | −5911 | −3.8 % | ±10 % | yes |
| T-101 net duty, kW (derived) | +2692 | +2829 | +5.1 % | ±10 % | yes |
| T-102 net duty, kW (derived, cooled solvent) | +2897 | +3061 | +5.7 % | ±10 % | yes |
| T-103 net duty, kW (derived) | +1245 | +823 | −33.9 % | ±10 % | **no** |

Streams (kmol/h: butanol / acid / ester / water / diol; paper first, Table 7):

| Stream | Paper | CHEPTA h03 |
|---|---|---|
| 4, T-101 feed | 43.2 / 42.8 / 100.8 / 99.9 / 0, 363.3 K | 43.18 / 39.12 / 99.86 / 99.96 / 0.07, 363.0 K |
| 5, T-101 top | 43.1 / 41.8 / 0.9 / 99.9 / 0, 411.1 K | 43.18 / 38.09 / 0.90 / 99.96 / 0, 414.5 K (one column pressure, 324 kPa) |
| 6, product | 0.1 / 1.0 / 99.9 / 0 / 0, 444.9 K | 0.003 / 1.04 / 98.97 / 0 / 0.07, 443.0 K |
| 10, wastewater | 0.1 / 0 / 0 / 99.9 / 0.4 | 1.07 / 0.004 / 0.89 / 99.86 / 0.001 |
| 12, recycle | 43.0 / 41.8 / 0.9 / 0 / 0, 393.6 K | 42.11 / 38.08 / 0.001 / 0.10 / 0.07, 405.8 K |
| 14, solvent | 0 / 0 / 0 / 0 / 439.9 | 0 / 0.06 / 0 / 0 / 439.89 |

Rule G: every flow is of the paper's size except two minor ones. Butanol in the wastewater is 1.07 against 0.1
kmol/h (11 times). The 0.9 kmol/h ester leaves in the wastewater instead of the recycle. Both are what CHEPTA's T-102
already did on 0.6.4 (c01d: 0.931 butanol; the fresh-butanol adjustment of 2026-12-08 offsets it).

**The misses, explained (no tolerance was loosened):**

- **Wastewater water 0.981 (−0.014).** T-102 sends 1.07 kmol/h butanol and the 0.89 ester overhead with the water.
  This is the same T-102 result as on 0.6.4 (b20: 0.982 on the paper's stream 5; c01d). It does not come from T-101,
  whose top matches the paper's stream 5 except the acid. The ester + water two-liquid region carries the ester to
  the top.
- **Recycle 12, −6.2 % (acid −8.9 %).** Acid leaves the plant only with the product, so the reactant loop holds as
  much acid as makes T-101's bottoms carry the fresh-acid excess. That excess is 100.9 − 99.86 reacted = 1.04 kmol/h:
  the conversion is imposed, and the butanol lost to the wastewater lowers the extent. At T-101's reflux and boil-up
  ratios, CHEPTA's equilibrium reaches that point with 38.1 kmol/h acid in the recycle, against the paper's 41.8. A
  T-101 set to strip the product's acid more sharply would raise it. The recycle is therefore a consequence of T-101's
  split and the imposed reactor, not an independent test. (h02, with the paper's purity and recovery imposed on
  T-101, is reported below.)
- **T-103 net duty −34 %.** This predates the T-101 change. On 0.6.4 the closed solvent loop on near-paper flows gave
  802 kW (c01d), and here it is 823 kW. CHEPTA's T-102 bottoms (stream 11) leave at 476.1 K against the paper's
  462.6 K, at the same 142 kPa and with nearly the same composition: CHEPTA puts that diol-rich mixture's bubble point
  hotter (the cause was not investigated further). So T-103's feed brings more heat, and its reboiler needs less. As a sensible-heat estimate (Lab's, derived): 520 kmol/h × 13.5 K × about
  0.25 kJ/(mol K) ≈ 490 kW, the size of the 422 kW gap.

**Imposed, not compared (criterion 3):** reactor conversion 0.698113 (stream 4 follows the recycle); fresh butanol
100.931 kmol/h; T-102 water recovery to the distillate 0.999 (from Table 7 streams 10 and 5; it fixes the
wastewater's water flow, not its water fraction); T-103 bottoms 439.95 kmol/h; make-up 0.07 kmol/h. T-101's
reflux 13.78 and boil-up 29.34 are not paper values (the paper prints none). They are the ratios at which T-101
alone meets the paper's split (g06), so the product's purity and flow in h03 are predictions of the plant around
them, not imposed values.

**Not compared but worth the maintainer's eye: steam.** T-101 needs a 27.7 MW reboiler at 80 stages (22.1 MW at 100,
19.6 MW at 120, alone). The four reboilers total 35.5 MW. The case's audit derives 27.3 MW of steam for the whole plant from
the paper's Table 10 at 8000 h/yr (README, "What the audit found"). That is a derived figure, and "major duties" in the
approved criteria are the derived net duties, so it is not scored. It says CHEPTA's T-101 split is far harder than the
paper's simulator found it, consistent with the paper's milder property set (T101_DIAGNOSIS, section 4).

### h01 and h02

- **h01** (T-101 on the paper's purity and recovery; T-102 on c03a's bottoms 524.82): **not converged** in 400 passes
  (803 s). The tears drift steadily by −0.084 kmol/h acid and +0.084 water per pass. With the rigorous T-101, T-102's
  fixed bottoms takes water into the recycle (k01: 0.61 kmol/h on the paper's stream 5), and because the total is
  fixed, acid leaves in the wastewater instead. This is the same kind of drift as c02b–c02e (section 4), now from the
  other end of the flow balance. Hence T-102's water recovery in h02 and h03.
- **h02** (T-101 on the paper's purity and recovery; T-102 on water recovery 0.999): **not converged** in 400 passes (1227 s). The tears gain 0.025 kmol/h acid per pass, steady
  for 397 passes. Lab's reading (derived, not a CHEPTA statement): with the paper's purity (0.989109) and ester
  recovery (0.991071) imposed, the product's impurity flow is fixed at about 98.97 / 0.989109 − 98.97 ≈ 1.09 kmol/h.
  In CHEPTA the diol make-up (0.07 kmol/h) leaves with the product (h03: 0.069), so about 1.02 kmol/h is left for the
  acid, below the 1.04 kmol/h fresh-acid excess. The acid then has no full exit and accumulates, at about the rate
  CHEPTA reports. The paper's own product carries no diol. Imposing the paper's purity is therefore over-specified in
  CHEPTA's plant, and h03 sets T-101 by ratios instead.

### Adjustments added on 939ec66 (to section 5)

| Unit | Setting | Paper | Ours | Change | Why | Runs |
|---|---|---|---|---|---|---|
| T-101 | stages, feed stage | not printed | 80, 40 (rigorous; replaces the stand-in) | — | the paper's split needs at least 60 stages in CHEPTA (20 and 40 run out of time); 80 is the smallest tested that keeps reflux below 15. Smallest change: 60 met it at reflux 31.7 | g01, g06 |
| T-101 | reflux and boil-up ratio (plant) | not printed | 13.78 and 29.34 | — | the ratios at which T-101 alone meets the paper's purity and recovery (g06, g07); used in the plant so the product is predicted, not imposed | g06, g07, h03 |
| T-102 | flow specification | — | water recovery to the distillate 0.999 instead of bottoms 524.82 kmol/h | changed | with the rigorous T-101 the fixed bottoms let water into the recycle and the loop drifted (h01; k01) | k01–k03, h01–h03 |

The T-101 stand-in row of section 5 no longer applies to the 939ec66 plant. It stays for the 0.6.4 runs (c03a).

### What the 0.6.4 diagnosis now says (T101_DIAGNOSIS.md)

Section 6's cause 1, the estimated acid + butanol azeotrope, is removed by the fitted pair. Making the fitted pair
ideal now makes T-101 worse (g05: ester overhead 16.2 → 25.0 at 80/20/R6). Cause 2, the acid dimer, could not be tested;
flowsheets still cannot switch it off (BA-CR3). The column now separates with the dimer on, so BA-CR3 is not needed
for T-101. Cause 3 remains at low reflux: the ester + water databank pair carries ester up (ideal: 16.2 → 6.9). It is
overcome by the 80-stage, reflux-13.8 column.
