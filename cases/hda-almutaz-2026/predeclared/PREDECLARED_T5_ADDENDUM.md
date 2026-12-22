# Fifth case, Lab Turn 5 rerun: addendum to PREDECLARED.md (PRIVATE)

Written 2026-12-12 by the Lab coordinator, before any run on the new engine. PREDECLARED.md (sha256 6f290990...5371a)
still applies, with the changes below. Rule 7 is unchanged.

1. Engine: CHEPTA main 939ec66ed8aee1511ba4358d4d9aacce5b1e7cd0, built from source. Record
   reproduction.engine_commit (or which.engine.commit) and local_changes false. The library reports 0.6.4.
2. Item 6: the shortcut column at P_kPa 250 with dP_kPa 30. This is the paper's own 0.3 bar drop (Table S1), and the
   engine now offers it. Everything else in item 6 is unchanged.
3. Thermodynamics: SRK with CHEPTA's own k_ij at 939ec66 (the new H2 + benzene, H2 + toluene and CH4 + benzene sets),
   not tuned. Record every range note.
4. Item 5 runs, in this order:
   - A. As predeclared: a flash with a design spec, CH4 in the column feed = 0.01 kmol/h.
   - B. The fallback: no vessel, the 18-heater outlet straight to the column, total condenser.
   - B2. Only if B is refused because gases reach a total condenser: a partial condenser, then the product cooler to
     38 C at 230 kPa, then a flash that sends the gas to the fuel gas. This is a labelled Lab addition.
5. Item 8 is unchanged: the fresh gas keeps the 286:15 ratio.
6. Post-hoc readings from Turn 3 are rerun ONLY as labelled explanations. They are never the verdict run:
   - the stabiliser as a component separator;
   - fresh CH4 held at 15.0;
   - 100 membrane cells.
7. Compared quantities, tolerances and the verdict rule: unchanged. Run the same cases: conventional; membrane at
   5 bar; 10 bar as the secondary.
8. Engine check, case-free: the T3-1 reduced request on 939ec66, as given and by the T + VF route. Report the result
   and the message.
