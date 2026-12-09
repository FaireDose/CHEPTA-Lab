# Two reduced capability requests to CHEPTA (butyl acetate case), written 2026-12-08

On the maintainer's decision Q4 (2026-12-08): CR1 and CR2 of [COMPARISON.md](COMPARISON.md) section 7 become two
separate public requests. **Not sent by this session.** The coordinator forwards them through the maintainer. Engine:
chepta 0.6.4 (tag v0.6.4, commit 53769a545f3960a5b9a390d2559c931db3257468), branch-pinned (main moves to 0.6.4 when
PR #43 merges). No held-out or fifth-case material is used. Written by a CHEPTA-Lab worker session (Claude); not
reviewed by a person.

## BA-CR1: a vapour-fraction flash is refused where the state exists

| | |
|---|---|
| Operation | Flash drum given P and VF (a bubble point), NRTL, ideal vapour with the acetic acid dimer |
| Conditions | Case A: 1-butanol 0.235 + water 0.765 (mole), 101.325 kPa, VF 0.0001, NRTL with the `1-butanol+water` set `fitted-lladosa2008`. Case B: Table 7 stream 3 of Al-Rabiah et al. 2022 (1-butanol 143.1, acetic acid 142.7, n-butyl acetate 0.9 kmol/h), T 363 K, VF 0.0001 |
| Inputs (smallest reproducing files) | Case A: [`cr1-vf-flash-heteroazeotrope.section.json`](results-chepta-0.6.4/capability-requests/cr1-vf-flash-heteroazeotrope.section.json); case B: [`cr1b-vf-flash-stream3-363K.section.json`](results-chepta-0.6.4/capability-requests/cr1b-vf-flash-stream3-363K.section.json). Each is one feed and one flash; `chepta request <file>` reproduces the refusal in about 0.1-0.15 s |
| Expected result | Case A: the heteroazeotropic bubble point, vapour and two liquids near 366.42 K. Case B: the bubble pressure, between 20 and 30 kPa |
| Observed result | Case A: `NO_CONVERGENCE`, "Flash drum D: NRTL flash at 101.325 kPa, VF = 0.0001: the result jumps across the specification at 366.4202 K and 101.325 kPa, and no three-phase state explains the jump." Case B: `NO_CONVERGENCE`, "Flash drum D: Flash at 363.00 K and 25.5131 kPa: the K-values did not converge in 500 steps." |
| Evidence that the state exists | T-P flashes on the same inputs: case A two liquids (0.0216 / 0.4898 butanol) at 366.42 K and vapour (0.2343) at 366.6 K (runs p03b); the same refusal at x 0.05, 0.1, 0.3 (p03) and for the 0.77:0.23 mixture at 142 kPa (p11). Case B vapour at 20 kPa and liquid at 30 kPa (runs p06b) |
| Decision needed | Whether CHEPTA should find a VF (or T-VF) flash state through a three-phase or slow-converging region, or refuse it with the bracketing T-P states named |
| Today's alternative | T-P flashes around the point (what Lab did); no Lab result depends on the VF flash |
| Rule F | Likely solvable (the T-P flashes find the states). Lab does not wait for it |

## BA-CR2: acetic acid + 1-butanol NRTL pair, today estimated by Modified UNIFAC 2.0

| | |
|---|---|
| Operation | Phase equilibrium of acetic acid + 1-butanol (and in every column carrying both: T-101, T-102, T-103 of the case) |
| Conditions | Binary bubble points at 324 kPa, x(acid) 0.05-0.95; NRTL, ideal vapour with the acid dimer |
| Inputs (smallest reproducing file) | [`cr2-acid-butanol-bubble-324kPa-x0.6.request.json`](results-chepta-0.6.4/capability-requests/cr2-acid-butanol-bubble-324kPa-x0.6.request.json) (copy of run p08-acet-1-bu-x0.6): one feed (0.6 acid, 0.4 butanol), flash at 324 kPa, VF 0.0001 |
| Expected result | The pair fitted to measured vapour-liquid equilibrium through CHEPTA's normal fitting path, with its source. Open leads (not read in this task): Lladosa et al., J. Chem. Eng. Data 53 (2008), doi 10.1021/je700411p (101.3 kPa; CHEPTA already fits two other pairs of that article); Muñoz & Krähenbühl, J. Chem. Eng. Data 46 (2001), doi 10.1021/je000033u (26.65 and 53.33 kPa). Whether the measured pair has a maximum-boiling azeotrope is the question the data answer |
| Observed result | Outcome `ok`, with CHEPTA's warning "1-Butanol + Acetic acid: no measured NRTL parameters; estimated from Modified UNIFAC 2.0 (predicted, not data)". The estimate gives a maximum-boiling azeotrope: bubble 437.94 K at x(acid) 0.6 with vapour 0.6106, above 436.73 K at 0.4 and 436.17 K at 0.8 (runs p08). With the pair taken as ideal (diagnostic user data, runs p09): 435.23 K at 0.6, no maximum |
| Decision needed | Whether CHEPTA fits the pair to open data (and to which article), and how it flags the estimate meanwhile |
| Today's alternative | The estimated pair (decision c of 2026-12-01), as in every Lab run; user data (`user_data.pairs`) only for a labelled diagnostic |
| What it will not do | **CR2 alone will not make T-101 reproducible**, but it is the largest single cause (corrected 2026-12-08, [T101_DIAGNOSIS.md](T101_DIAGNOSIS.md)). With the pair ideal (diagnostic x01/b04: 80 stages, reflux 6) the column still sends 25 of 100.8 kmol/h ester overhead, against 47 with the estimate. The rest comes from the acid vapour dimer and the acid + ester and ester + water pairs. CHEPTA's estimate also gives a ternary acid + butanol + ester maximum-boiling azeotrope at 126.2 °C at 1 atm, above the ester's boiling point |
| Rule F | A data gap, likely solvable. Lab does not wait for it |

## BA-CR3: an option to switch off the acetic acid vapour dimer in a flowsheet (added 2026-12-08)

| | |
|---|---|
| Operation | Any flowsheet with acetic acid, activity-model thermo |
| Conditions | T-101 of the case: 80 stages, reflux 6, 324 kPa, bottoms 101 kmol/h, NRTL |
| Inputs | [`t101-diagnosis/pairs/y00-nodimer.request.json`](results-chepta-0.6.4/t101-diagnosis/pairs/y00-nodimer.request.json) and `d-w1-ideal-acid-buac.request.json`, run on a copy of chepta 0.6.4 with the dimer switched off by one line (see that folder's README) |
| Expected result | A labelled thermo option (for example `vapour_association: false`) that a flowsheet can set, with CHEPTA's warning that this is less realistic. It reproduces papers whose simulator did not model the dimer |
| Observed result | Not settable in a flowsheet: `createSystem` takes `association` (default true), but the flowsheet thermo does not pass it. On the modified copy, the dimer off plus acid + ester ideal gives 1.7 kmol/h ester overhead (paper 0.9; CHEPTA as it is 47.1) |
| Decision needed | Whether to expose the option, and how to label results that use it |
| Today's alternative | None in a flowsheet; Lab used a modified copy for labelled diagnostics only |
| Rule F | A small interface change. Lab does not wait for it |
