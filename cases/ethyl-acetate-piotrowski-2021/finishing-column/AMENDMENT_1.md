# Amendment 1: a normal condenser and a separate, cooled decanter

Lab Turn 7, 2026-12-22. Written by the Lab coordinator (an AI session). Not reviewed by a person. It wins over
[PREDECLARED.md](PREDECLARED.md) where the two differ.

**Written after the first scan was seen, so it is a design change, not a prediction.** The column alone with CHEPTA's
built-in decanter gave 99.602 mass % at boil-up 0.7 and 99.863 % at 1.0 (water 0.358 and 0.097 %; reboiler 928 and
1,291 kW) and did not converge at 0.2 to 0.5. No point met the limits. The maintainer then suggested "a normal condenser and a
decanter".

**Why it should help.** The built-in decanter works at the condensate's boiling point, about 70 °C, where the ester layer
holds about 19 to 20 mol % water, nearly as much as the top vapour brings. Almost all the water returns with the reflux. A
colder ester layer holds less, so more water leaves per pass.

## The new main design

| Item | Value |
|---|---|
| Column | 10 theoretical stages, reboiler included, no condenser stage (a reboiled stripper); 100 kPa |
| Top vapour | an ordinary total condenser, the condensate cooled to **40 °C** (cooling water) |
| Decanter | separate, 40 °C, 100 kPa, with the property sets of the plant's extractor |
| Ester layer | all of it back to the column's top stage |
| Water layer | to column 15, mixed with extract 20 before HTXR19 |
| Feed | stream 16 on the top stage |
| Boil-up ratio | scan 0.5, 0.7, 1.0, 1.3, 1.6 |

The product limits and the choice rule do not change: the smallest boil-up with at least 99.90 mass % ethyl acetate and at most 0.03 mass % water.
If none meets them, report and stop.

## Order

1. The new design alone (column, condenser, decanter, reflux loop) on stream 16: the scan and the choice.
2. The built-in decanter at 1.3 and 1.6, as the comparison between a boiling and a cooled decanter. All earlier runs are kept.
3. The closed plant with the chosen new design; the not-integrated fallback as before.
4. Sensitivities, column alone at the chosen boil-up, no verdict: decanter at 25 and 60 °C; the default property set in the
   decanter instead of the extractor's; 6, 15 and 20 stages.

Step 4 of PREDECLARED.md is now the main design. "To report" stands, with the cooler's duty included, the decanter sized
for the cooled condensate, and the ethanol at the column's top and in both layers.
