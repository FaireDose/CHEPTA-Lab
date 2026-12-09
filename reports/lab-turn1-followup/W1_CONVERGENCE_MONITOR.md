# W1: keep solving while it converges, stop when it diverges

Written by the Lab coordinator (an AI session) on 2026-12-08, on the maintainer's direction: "ok to keep longer than
60 seconds but see if it diverges … if it converges leave it more, if it diverges doesn't make sense". Not reviewed
by a person. Engine-safe: it uses only Lab's own saved runs.

## The problem in ordinary words

The **workbench** is CHEPTA's app that a person opens in a browser to draw a plant and press Solve. Lab's agents use
the command line, where they set the time limit themselves. During the 0.6.4 replay, an agent drove the workbench as
a person would. Every solve stopped at 60 s, even when the saved project allowed longer. A person solving the
methanol plant from the paper's starting point (it needs about 500–750 s) sees it stop at 60 s.

A fixed limit is the wrong question. The right one is whether the solve is still getting closer.

## How to tell converging from diverging

A plant with recycles is solved in **passes**. After each pass CHEPTA measures how much the recycle ("tear") streams
changed: the **error** (CHEPTA keeps it per pass as `history`). When a solve converges, the error shrinks by about the
same factor each pass, for example ×0.7. On a log scale that is a straight line sloping down. The factor `r` is the
slope of that line over the last 16 passes.

```mermaid
flowchart TD
  A["time limit reached (default 60 s)"] --> B{"error below tolerance?"}
  B -- yes --> Z["done"]
  B -- no --> C{"error a number, and less than<br/>1000 × its best so far?"}
  C -- no --> D["STOP: diverging"]
  C -- yes --> E{"r over the last 16 passes"}
  E -- "r < 0.99" --> F["converging: passes left = log(tol/err) / log(r);<br/>keep going if the predicted finish is within the cap (e.g. 30 min); show it"]
  E -- "r > 1.05" --> D
  E -- "in between" --> G["stalled: after 16 such passes, PAUSE and ask the person;<br/>if the change is the same each pass, say a component may be building up"]
  F -- "beyond the cap" --> H["STOP: converging too slowly; show the prediction"]
```

The rule is checked after every pass once the time limit is reached. A first calculation inside one column has no
passes to judge, so it gets one extra period.

This is the classic **dominant-eigenvalue** view of recycle convergence: near the answer, the error of successive
substitution falls by the largest eigenvalue of the loop's Jacobian each pass. The same estimate is used to speed
convergence (Orbach & Crowe 1971, Can. J. Chem. Eng.,
[doi:10.1002/cjce.5450490414](https://doi.org/10.1002/cjce.5450490414); Crowe & Nishio 1975, AIChE J.,
[doi:10.1002/aic.690210314](https://doi.org/10.1002/aic.690210314)).

## Tested on nine saved Lab runs

[w1/monitor.py](w1/monitor.py) implements the rule. [w1/build.py](w1/build.py) replays it on the error histories
of saved runs (histories in [w1/hist.json](w1/hist.json) and the saved outputs; result in [w1/w1data.json](w1/w1data.json); `python -I reports/lab-turn1-followup/w1/build.py` rebuilds it). Two runs were repeated with a pass cap so their histories could be
recorded: `meoh-cap26` and `ba-cap190`.

| Run | What really happened | What the rule does |
|---|---|---|
| Methanol plant (paper start) | converged after 57 iterations, 507 s | keeps going; error ×0.86 per pass; about 56 passes predicted |
| Butyl acetate loop c03a | converged in 191 passes, 699 s | pauses at 229 s (pass 38) as stalled and asks the person. **A false alarm** if stopped: after a flat spell it converged. The acid was building up in the recycle, which the message names |
| Butyl acetate c02c | rose and fell for 45 passes, 1,626 s; then a column failed | stops at 578 s: converging too slowly (×0.92; finish predicted at 3,576 s) |
| Butyl acetate c02d | stuck 270 passes, 811 s; water had no way out of the loop | stops at 297 s: stalled, "a component may have no way out". **That was the real cause** |
| Butyl acetate c02b | stuck 80 passes, 144 s (same cause) | keeps going to the end (×0.98) |
| Butyl acetate c02e | slow drift 23 passes, 114 s; then a flash failed | keeps going to the end (flat, steady change) |
| Methanol section loop | got close (2e-6) but ran out of passes at 50 | keeps going (×0.75; about 7 passes left) |
| Ethyl acetate plant (open) | wandered 112 passes without settling | stops at 160 s: too slow for the cap (finish predicted at 2,420 s) |
| Ethyl acetate plant (warm) | wandered 29 passes; then a column failed | stops at 170 s: too slow (finish predicted at 4,320 s) |

The rule keeps the converging methanol plant going, and stops the runs that never converged after 160–580 s
instead of 290–1,626 s. Its one miss (c03a) is a pause, not a stop. That is why "stalled" pauses and asks rather
than stopping by itself.

## The request, reworded (W1, for the maintainer to forward)

> In the workbench, solve until the project's time limit (default 60 s). At the limit, keep going while the recycle
> error is falling and the predicted finish is within a cap; show the prediction. Stop when the error grows, or when
> the predicted finish is beyond the cap. When the error stays flat for 16 passes, pause and ask the person, and say
> why (for example, a substance building up in the loop). If no pass has finished yet, give it one more period.
