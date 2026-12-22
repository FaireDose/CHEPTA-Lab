# Release-candidate replay of the four plants on CHEPTA 73ed65a: no plant regressed

Draft, written by an AI worker session on 2026-12-22 (Lab Turn 7). **No human review is recorded.** Each plant's compared
request was replayed unchanged, with no tuning, on CHEPTA `73ed65a2c46416a53b86f3cba59f10456d488d5a` built from source
(`local_changes: false`), and compared with its saved result on `939ec66`.

| Plant | Run | Criterion 1 | Numbers that moved (> 1e-6 relative) | Compared quantity crossing a tolerance | Recorded verdict | Table |
|---|---|---|---|---|---|---|
| Butyl acetate | h03-plant-t101ratios-t102wrec0.999 | holds | none of 3,248 | none | released, unchanged | [README](../../cases/butyl-acetate-al-rabiah-2022/results-chepta-73ed65a/README.md) |
| Methanol | plant-pr-B4581 | holds | none of 14,806 | none | complete, unchanged | [README](../../cases/methanol-co2-campos-2022/results-chepta-73ed65a/README.md) |
| Ethylene glycol | w01-plant-p03-nocap-r2 (+ x02, u01) | holds | none | none | complete by the rulings, unchanged | [README](../../cases/ethylene-glycol-shehata-2024/chepta-abe544f/results-chepta-73ed65a/README.md) |
| Ethyl acetate | new-plant-dsinit-dist260 | holds | 55, all trace acid or solver residuals | none | partial, unchanged | [README](../../cases/ethyl-acetate-piotrowski-2021/results-chepta-73ed65a/README.md) |

Input and databank hashes of every compared run are the same as on 939ec66.

## The CHEPTA changes since 939ec66 against these plants

- **Shortcut column** (partial condenser; q and volatilities with dissolved gases; #312, #313): none of the four compared
  requests has a shortcut column, so **this replay does not test those changes**. All their columns are rigorous.
- **Rigorous columns with more light gas** (#314): none of the plants' columns is a much-gas case. Its commit `b77bf2b` is
  where ethyl acetate's trace-level differences start (checked by building the commits between).

## The one movement, and its reduced request

[reduced/trace-loop.request.json](reduced/trace-loop.request.json): one rigorous column (ethanol, water, ethyl acetate,
1e-4 kmol/h acetic acid; a water mass-fraction specification in the bottoms) with half its distillate recycled. It uses
round made-up feed numbers. 939ec66 and 73ed65a both return `ok` in 6 iterations; 8 numbers differ, all energy residuals
and balances near zero (below 1e-4 kW). `cfaed43` matches 939ec66 and `b77bf2b` matches 73ed65a. The same column alone,
without the recycle, is identical on both, so it shows with a start from the previous answer. It does not show the trace
flow differences of the plant, only the residual ones. No capability request is proposed.

## How it was compared

[diff_replay.py](diff_replay.py) compares every number of two saved outputs (relative > 1e-6 and absolute > 1e-9, so
differences of trace values below 1e-9 are not listed); each case folder keeps its full diff. The compared quantities
were recomputed with each case's existing comparison script on the new outputs.

**Builds beyond the brief:** to attribute the movement, 939ec66, f070aee, 64437f0, 5d41206, cfaed43, b77bf2b and
9a34e07 were also built (`npm ci` once, then `npm run build`) in a second scratch clone outside the repository. Nothing
was refused.

**Not checked:** a person's review; physical accuracy (this is a comparison of two engine commits); any shortcut-column
behaviour; run times (the runs shared a 4-core machine).
