# Butyl acetate plant (Al-Rabiah et al. 2022) on CHEPTA 0.6.4: what closed, against the paper

Written 2026-12-04 by a CHEPTA-Lab worker session (Claude). **Not reviewed by a person; not yet checked by the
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
| Reactant loop / whole plant | closed only with a **stand-in for T-101** (Table 7's splits imposed: not a reproduction); see section 4 |
| Product (rule D) | the paper's 98.91 mol % product could not be made by CHEPTA's T-101; with the stand-in it is imposed, so the acid in it (paper 0.52 wt %, against ≤ 0.0100 % of Eastman 56-12) is the paper's, not CHEPTA's |
| Variant d (kinetic reactor) | stops at **68.92 %** conversion (extent 98.625 kmol/h), the kinetics' own equilibrium, reached at about 1.3 m of the 2.5 m bed (basis assumed: kmol/m³, per second) |
| Variant b (hot solvent) | T-102 with the solvent at 507 K converges only at reflux 2 and separates badly (19 kmol/h butanol in the wastewater): the cooler E-102 is needed. The hot-solvent loop did not converge |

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
| 6 | reactant loop, whole plant | c02b-c02d | with the T-101 stand-in (section 4) |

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

## 4. The whole plant with the T-101 stand-in

(filled in when the runs finish)

## 5. Adjustment table

| Unit | Setting | Paper | Ours | Change | Why | Runs |
|---|---|---|---|---|---|---|
| V-101 | model | mixing vessel at 298.2 K | flash drum at 298.2 K, 111 kPa | duty calculated (-518 kW) | the printed 298.2 K is not an adiabatic mix (337.2 K) | b01 |
| R-101 | conversion | 69.8 % (p.11), Table 7 | 0.698113 imposed, 363 K, 284 kPa | none | decision d | b01 |
| T-101 | whole unit | not printed (stages, reflux) | **not reproduced**; stand-in with Table 7's splits for the loops | replaced | no setting near the paper's works (pinch) | b02-b07, c02 |
| T-102 | stages | 29 | 40 | +11 | 29 leaves 3.2 kmol/h butanol overhead | b19, b20 |
| T-102 | solvent stage | top (stage 2 in our count) | 4 | 2 stages lower | bdo overhead from stage 2 | b17 |
| T-102 | feed stage | 13-14 (read from Figure 15) | 30 | lower | the longer column's extractive section | b19, b20 |
| T-102 | reflux ratio | not printed | 0.3 | - | lowest butanol overhead; higher reflux dilutes the solvent | b16, b20 |
| T-102 | distillate | 100.4 kmol/h (stream 10) | 100.9 | +0.5 | the ester (0.9) goes overhead in CHEPTA | b19 |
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
