# The ethyl acetate plant on chepta 0.6.4 (replay, 2026-12-04)

Lab's replay of the current closed plant on its new pin `chepta@0.6.4` (npm; tag v0.6.4 = commit 53769a5). The
request files are copied unchanged from earlier folders (source and sha256 in run-manifest.json); runner
[../../../scripts/replay_chepta.py](../../../scripts/replay_chepta.py). Report and table:
[../../../reports/replay-chepta-0.6.4.md](../../../reports/replay-chepta-0.6.4.md). The case README is sealed and
unchanged. Draft, AI session. AI full check: dataset/reviews/replay-064-review.md (findings fixed 2026-12-04); person spot check pending. Earlier times were measured on other machines.

| Run | Replay of | Earlier | 0.6.4 | Time |
|---|---|---|---|---|
| new-plant-dsinit-dist260 (current closed plant) | results-chepta-main-415da41 (CHEPTA main, not a release) | ok, 34 iterations, 2776 s; product 16 99.561 % ester | ok, 34 iterations, the same streams (product 12,484.6 kg/h, 99.5607 % ester, 0.3992 % water, 0.0401 % ethanol; largest relative difference in a component flow 2.2e-5, a trace of acetic acid) | 122 s |
| plant62-best-init1e-4-tol1e-5 (settled plant) | results-chepta-0.6.2 | ok, 1 iteration, 57 s; 99.109 % | ok, 1 iteration, the same (component flows within 1e-9) | 29 s |

Rule G (strategy S2, Table A2): every stream within −1.4 % to +12 % of the paper; +12 % is column 11's distillate,
260 kmol/h on purpose. SCDS15 was not respecified (outside this task).
