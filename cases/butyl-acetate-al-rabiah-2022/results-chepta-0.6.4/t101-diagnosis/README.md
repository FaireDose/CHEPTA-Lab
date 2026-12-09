# T-101 diagnosis runs (chepta 0.6.4)

These are the evidence for [../../T101_DIAGNOSIS.md](../../T101_DIAGNOSIS.md). They were run by the Lab coordinator
(an AI session) on 2026-12-08 and are not reviewed by a person. The scripts are kept as they were run: their absolute
paths point at the session's scratch area and the npm install of chepta 0.6.4. To rerun one, change `SRC`/`base` and
the `chepta` binary path.

**Labels.** *Diagnostic*: a property changed on purpose to locate a cause; not a property claim and not a result of the
paper's case. *Modified copy*: chepta 0.6.4 with one line changed in `src/thermo/system.js`:
`const useAssoc = cfg.association !== false && !process.env.LAB_NO_DIMER;`. Run with `LAB_NO_DIMER=1`, it switches off
the acetic acid vapour dimer. Flowsheets cannot do that today (engine request BA-CR3).

## pairs/ (base: T-101, 80 stages, feed stage 20, reflux 6, 324 kPa, bottoms 101 kmol/h)

`run.py` builds each request from `b04-diag-…-N80-fs20-R6.0-B101.request.json`. It sets the named pairs to an ideal
NRTL pair (`b_ij = b_ji = 0`) through `user_data.pairs`, and drops the fitted butanol + water set when that pair is
included.

| Run | Engine | Pairs taken as ideal | Ester overhead (kmol/h) |
|---|---|---|---:|
| x00-as-chepta | 0.6.4 | none | 47.12 |
| x01 | 0.6.4 | acid + butanol | 24.99 |
| x02 | 0.6.4 | + butanol + ester | 15.51 |
| x03 | 0.6.4 | acid + butanol, ester + water | 12.06 |
| x04 | 0.6.4 | acid + butanol, butanol + water | 24.99 |
| x05, w1 | 0.6.4 | acid + ester (x05 also acid + butanol) | 26.90 |
| x06 | 0.6.4 | all six | 26.90 |
| w2, w3 | 0.6.4 | acid pairs (+ ester + water) | 26.90 |
| y00 | modified copy, dimer off | none | 28.57 |
| y01 | modified copy | acid + butanol | 21.94 |
| y03 | modified copy | acid + butanol, ester + water | 11.03 |
| y06 | modified copy | all six | 0.22 |
| d-w1 | modified copy | acid + ester | 1.67 |
| z-real-*pair* | modified copy | every pair **except** the one named | acid+ester 8.59 · ester+water 4.57 · butanol+ester 1.18 · acid+butanol 0.72 · butanol+water 0.22 · acid+water 0.14 |

## pressure-and-splits/ (stock 0.6.4, CHEPTA's own properties unless the run says MODUNIFAC2)

`run2.py` handles T-101 runs (pressure P, bottoms B, `phases`, model). `run3.py` handles the second (acid/ester)
column with a liquid feed at its bubble point (`VF: 0`), a total condenser and 40 stages, feed stage 20 and reflux 3
unless named.

| Run | What changes | Result |
|---|---|---|
| a-P324/P405/P506-B101 | pressure 3.24 / 4.05 / 5.06 bar | ester overhead 47.1 / 41.9 / 36.5 |
| v-P324-B101-VLL | two liquids allowed on stages | identical to a-P324 |
| u-P324-B101-MODUNIFAC2 | Mod. UNIFAC 2.0 | ester overhead 23.4; bottom acid 23.6, butanol 0 |
| u-P506-B101-MODUNIFAC2 | Mod. UNIFAC 2.0, 5 bar | `PHASE_SPLIT` on stage 1 |
| uv-P506-B101-MODUNIFAC2-VLL | same with VLL | `BAD_INPUT` "mole fraction 1 is not a number (got null)" |
| s-P324/P405/P506-B144 | bottoms 144 (butanol + ester asked) | acid + ester go down, butanol about 26 up with water, ester about 16 up |
| s-P324-B144-N80-R10 | reflux 10 | same as s-P324-B144 |
| su-P324-B144-MODUNIFAC2 | bottoms 144, Mod. UNIFAC 2.0 | top butanol 41.3, ester 1.5; bottom acid 42.8, ester 99.3, butanol 1.9 |
| t2-unifacfeed-* | second column on su's bottom | acid left in ester 18.5 (40/3), 8.9 (60/8), 8.3 (80/15), 9.6 (80/15, 3.24 bar), 28.5 (Mod. UNIFAC 2.0) |
| t2-nobutanol-* | second column, butanol removed from feed | 18.2 (40/3, 1 atm), 18.2 (40/3, 3.24 bar), **1.65 (80/15, 1 atm)** |
| t2-nrtlfeed-P324-B83 | second column on s-P324-B144's bottom | pinched (acid 22.6 and butanol 8.9 in the bottom) |

## azeotropes/

| File | What |
|---|---|
| `az.mjs` → `az.txt`, `az.json` | pure boiling points, binary azeotropes of the three organic pairs, ternary acid + butanol + ester azeotropes; 1.013, 3.04, 4.0, 5.0 bar; NRTL with dimer (CHEPTA), NRTL without dimer (engine-internal `association: false`, diagnostic), Mod. UNIFAC 2.0; the source of each NRTL pair |
| `scan.mjs` → `scan.txt` | ternary azeotropes on a grid of starts at 1.013–7 bar, and the point of the triangle where the three volatilities are closest to equal |
| `ae.mjs` → `acid-ester-alpha.txt` | relative volatility of acid to ester across composition |
| `kb.mjs` | K values at the paper's bottom, at CHEPTA's pinch and at 5 % acid |
| `screen.md`, `screen.json` | the reusable screen `scripts/azeotrope_screen.mjs` on this mixture: NRTL and Mod. UNIFAC 2.0, 1.013 / 3.04 / 4.05 / 5.06 bar, the ester as heavy product; it also places the two-liquid azeotropes (butanol + water 93.3 °C, ester + water 91.0 °C at 1 atm) |

These call engine-internal functions (`createSystem`, `bubbleT`, `findAzeotrope`, `binaryAzeotropes`,
`ternaryAzeotropes`) of chepta 0.6.4 directly.
