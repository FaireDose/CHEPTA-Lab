# HDA, Lab Turn 7: amendment to PREDECLARED_T7_ADDENDUM.md

Written 2026-12-22 by the Lab coordinator, before any run of the addendum or of this amendment. Where they differ, this
file wins. It follows the maintainer's go-ahead of 2026-12-22 ("Run labelled column"), given after the coordinator
explained what the paper shows and recommended the smallest reflux that works.

1. **Correction: what the paper has.** The addendum calls the column "the model of the paper's stabiliser". That is wrong.
   - Fig. 1 shows a heater and an unnamed drum after the second flash. The drum's gas goes to the fuel gas and its
     liquid to the benzene column. It has no condenser, no reboiler and no reflux.
   - The word "stabiliser" is Lab's. The main text and S1 do not mention the vessel and print no setting for it.
   - Table S2 shows 0.0 methane in the benzene product. The authors probably used an ideal separator (Lab's inference).
2. **Label and verdict.** The stabiliser column is **Lab's addition to the paper's flowsheet**, a process improvement.
   - The paper-reproduction verdict stays **partial** whatever this run gives. Its explanation is the ideal separator
     (Turn 5 post-hoc runs p01, p11, p12, p21, p22).
   - The run is still compared with every quantity and tolerance of PREDECLARED.md, and reported as "with Lab's column".
3. **Engine:** CHEPTA main `73ed65a2c46416a53b86f3cba59f10456d488d5a`, built from source. First replay `c04` and `m01`
   unchanged from 939ec66, as the bridge.
4. **Specifications of the column** (these replace specifications 1 and 2 of the addendum's item 2):
   - condenser temperature 38 C (311.15 K, `condenser_T_K`), partial condenser, vapour distillate to the fuel gas;
   - reflux ratio: run 0.5, 1, 2 and 5 on the conventional plant. Use the smallest that leaves **at most**
     0.01 kmol/h of methane in the bottoms. This is a limit, not an equality.
   - Use the same reflux ratio in the membrane cases and check the limit there. If it is exceeded, take the next value.
   - If none of the four meets the limit, stop and report. Do not add values.
   - Unchanged: 10 theoretical stages, feed on stage 4, feed at 80 C, 280 kPa, no pressure drop; 6, 8, 12 and 15
     stages as the sensitivity.
5. **Report in addition:** the benzene lost at the top of the column, in kmol/h and as a share of the benzene made, next to
   the losses in the purge and in the second flash gas; the column's condenser and reboiler duties; the methane in the
   benzene product.
6. Everything else in the addendum is unchanged: fresh methane held at 15.0 kmol/h in the membrane cases, 50 membrane
   cells with 100 as a sensitivity, and the 10 bar case as the secondary.
