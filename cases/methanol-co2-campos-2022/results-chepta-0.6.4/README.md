# The one-step methanol plant on chepta 0.6.4 (replay, 2026-12-04)

Lacerda de Oliveira Campos et al. 2022, *Processes* 10, 1535 (CC BY 4.0). Lab's replay of its 0.6.3 findings (M7,
M8, M9), of plant-vl-boilup and of the PR and PR + MHV1 plants on its new pin `chepta@0.6.4` (npm; tag v0.6.4 =
commit 53769a5). Every request file except plant-mhv1-B4581 is copied unchanged from results-chepta-0.6.3/ or
results-chepta-main-415da41/ (source and sha256 in run-manifest.json); runner
[../../../scripts/replay_chepta.py](../../../scripts/replay_chepta.py). Report with the table, run times and rule G:
[../../../reports/replay-chepta-0.6.4.md](../../../reports/replay-chepta-0.6.4.md). The case README and
CAPABILITY_REQUESTS.md are unchanged. Draft, AI session. AI full check: dataset/reviews/replay-064-review.md (findings fixed 2026-12-04); person spot check pending. The manifest's reporting_note was corrected after that review (finding 9).

| Runs | 0.6.3 (or 415da41) | 0.6.4 | Time |
|---|---|---|---|
| mini-ph-H2-CO2-H2O-mhv1 (M7) and its PR control | refused, "no physical root at 31.36 K" | ok, 306.15 K | 0.03 s |
| u-mixer1, u-mixer4, u-valve1, u-he4, u-he5-dTmin2, u-he6 (-mhv1) | all refused (M7) | all ok | 0.06-1.9 s |
| u-flash3-mhv1 | ok | ok, unchanged | 0.03 s |
| mini-tp-cp3-300K-7000kPa-mhv1 (M8) and its PR control | `PHASE_SPLIT` | ok, two liquids (99.781 / 0.219 %) | 0.05 s |
| col-mhv1-BF0.485, -BF0.48672, -recMeOH0.96115, -recMeOH0.965, -ratioB0.00015, -ratioB0.0005 (M9) | `OUT_OF_TIME` | all ok at the asked value | 17-349 s |
| col-mhv1-B4581 | ok, 21 s | ok, same streams | 16 s |
| plant-vl-boilup (from results-chepta-main-415da41) | `NO_CONVERGENCE` on 415da41; ok on 0.6.3 by CHEPTA's own run (b6598a5, 29 iterations), not rerun by Lab | ok, the same answer as CHEPTA's 0.6.3 run; 57 counted iterations (27 passes + a 30-pass Jacobian) | 239 s |
| **plant-pr-B4581 (current result, PR)** | ok, 28 iterations, 750 s (another machine) | ok, the same streams; 57 counted iterations = 27 passes + a 30-pass Jacobian after Broyden stalled (iteration 55) | 507 s |
| plant-mhv1, plant-mhv1-warm (PR + MHV1, reboiler 374.0 K) | refused at MIXER1 / CP3 | ok; 51 counted iterations (21 passes + a 30-pass Jacobian) and 25 passes | 328 s, 276 s |
| plant-mhv1-B4581 (new: PR + MHV1 with the current bottoms 4581 kmol/h; written for 0.6.4, not a replay) | not run | ok, 51 counted iterations (21 passes + a 30-pass Jacobian); 31-MEOH 4557.1 kmol/h at 99.613 %, 30-WATER 4581.0 at 99.994 % | 942 s, slow: 668 s in COLUMN |
| section-COLUMN-from-plant-pr-B4581, section-MIXER1-CP1-from-plant-mhv1 (`chepta section --verify`; the `.request.json` is the section, `.verify.txt` CHEPTA's report) | | verified: the streams and duties match the plant | |

PR (k_ij) remains the plant's method (the maintainer, 2026-11-27); PR + MHV1 is a capability check here.
