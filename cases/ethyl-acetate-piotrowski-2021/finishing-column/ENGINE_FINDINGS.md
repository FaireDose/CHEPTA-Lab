# Engine finding: a decanter column that cannot form a second liquid gets the wrong advice

CHEPTA `73ed65a2c46416a53b86f3cba59f10456d488d5a`, `local_changes: false`. Draft by an AI session, not reviewed. Not sent to CHEPTA.

**Kind:** the message, not the numbers. The refusal itself looks right.

**What happens.** A distillation column with a decanter (`phases: "VLL"`, light liquid refluxed) is given a boil-up ratio too
low for its condensate to split into two liquids. CHEPTA answers `not_converged`, `NO_CONVERGENCE`. The message ends by
advising "a larger reflux, another product flow", more stages or another feed stage. A decanter column takes no reflux
specification, and the likely cause is not named, although each bubble-point start already reports "its condensate holds
one liquid".

**Evidence that there is nothing to separate.** The same column with a total condenser and 0.001 kmol/h of distillate
(`reduced-total-bu0.5`) converges. Its condensate is one liquid with 15.8 mol % water; the ester layer would need about
19 mol % to split. This shows the cause at total reflux; it is not a proof that no other solution exists.

**Suggested.** When every start's condensate holds one liquid, say that the decanter may have no second liquid at this
specification, and advise a higher boil-up or a total condenser. `docs/models/columns.md` already promises
`NO_CONVERGENCE`, "saying so", for a decanter whose two liquids come out the same.

**Request** ([file](results-chepta-73ed65a/reduced-decanter-bu0.5.request.json)):

```json
{"capability":"solve_flowsheet","input":{"flowsheet":{"components":["water","ethyl acetate"],"thermo":{"model":"UNIQUAC","vapour":"ideal"},"blocks":[{"id":"F16","type":"feed","spec":{"flow_kmol_h":{"water":2,"ethyl acetate":98},"P_kPa":100.0,"VF":0}},{"id":"FIN","type":"column","spec":{"mode":"rigorous","stages":10,"feed_stage":2,"condenser":"decanter","reflux_liquid":"light","P_kPa":100.0,"phases":"VLL","boilup_ratio":0.5}},{"id":"PROD","type":"product"},{"id":"WLAYER","type":"product"}],"streams":[{"id":"S16","from":"F16.out","to":"FIN.in"},{"id":"SPROD","from":"FIN.bottoms","to":"PROD.in"},{"id":"SWL","from":"FIN.distillate","to":"WLAYER.in"}]}}}
```

**Outcome** `not_converged`, exit code 5, code `NO_CONVERGENCE`, message:

> Column FIN: the rigorous column did not converge. Tried: the bubble-point start with a start reflux ratio of 1: its condensate holds one liquid, so it was not used (67 ms); the bubble-point start with a start reflux ratio of 3: its condensate holds one liquid, so it was not used (20 ms); the bubble-point start with a start reflux ratio of 0.5: its condensate holds one liquid, so it was not used (20 ms); the bubble-point start with a start reflux ratio of 2: its condensate holds one liquid, so it was not used (22 ms); the bubble-point start with a start reflux ratio of 5: its condensate holds one liquid, so it was not used (18 ms); Newton from the entrainer start (the top vapour at the heterogeneous azeotrope 0.3144, 0.6856 at 343.6 K, a start reflux ratio of 5.627 by the decanter's lever rule), steps of at most 20 K (12 iterations, 393 ms: the residual fell only from 0.2994 to 0.01165 in 12 iterations); continuation in the relative volatilities (stopped at 0 % of the way, after 1 steps, 23 ms); Newton resumed from where the entrainer start (the top vapour at the heterogeneous azeotrope 0.3144, 0.6856 at 343.6 K, a start reflux ratio of 5.627 by the decanter's lever rule) stopped, without the early stop (16 iterations in all, 275 ms: the residual stopped falling); continuation in the relative volatilities, the mean weighted by the liquid (stopped at 0 % of the way, after 1 steps, 24 ms). Last residuals: material 0.09252 mol/s, equilibrium 0.02021, energy 41.08 W, specifications 0.000125. This does not show that the column has no solution: try other specifications (a larger reflux, another product flow), more stages, or another feed stage.

**Workaround today:** run the total-condenser version first and raise the boil-up until its condensate shows two liquids.
