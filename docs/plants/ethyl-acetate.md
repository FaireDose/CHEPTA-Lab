# Ethyl acetate (Piotrowski & Kubica 2021, design S2): released (2026-12-22); 99.94 % with Lab's finishing column, 99.56 % with the paper's own flowsheet

**Decision (the maintainer, 2026-12-22): released**, on the condition that the plant with the new column converges, its
recycles work and its mass balance closes. All three were checked from the saved streams (PR #59).

| Product 16 on CHEPTA `73ed65a` (mass %) | Paper | Paper's flowsheet in CHEPTA | With Lab's finishing column | Limit |
|---|---:|---:|---:|---:|
| Ethyl acetate | 99.90 | 99.561 | **99.941** | ≥ 99.90 |
| Water | 0.07 | 0.399 | **0.019** | ≤ 0.03 |
| Ethanol | 0.02 | 0.0401 | 0.0402 | < 0.04 (just over) |
| Flow, kg/h | 12,434 | 12,485 | 12,437 | ±2 % |

**The solution.** Column 11's bottom product feeds a small new column: 10 theoretical stages, its own reboiler (1.66 MW),
an ordinary condenser, a cooler to 40 °C and a separate decanter of about 2 to 3 m³. The ester layer returns to the
column; the water layer (56 kg/h) goes to column 15, which recovers its ester. Details, sizes and sensitivities:
[finishing-column/README.md](../../cases/ethyl-acetate-piotrowski-2021/finishing-column/README.md).

**It is Lab's addition, not the paper's.** The paper comparison below is unchanged.

**A finishing column is not always wanted** (the maintainer, 2026-12-22): it is more capital cost, "and maybe the column
before can handle it". Here column 11's own settings were scanned first and did not reach the limit:
- distillate 250 to 260 kmol/h gave 99.52 to 99.56 %, and above about 260 the loop does not converge;
- 36 to 38 stages gave about +0.01 point;
- extraction at 20 °C instead of 27 °C, which dries column 11's feed, gave 99.666 % (0.6.2, not rerun).

**Not tried, and worth trying before buying the column:** a decanter on column 11's own top stream, so its water leaves
instead of returning to the extractor. That stream holds about 4.5 % ethanol, which may stop the two layers from forming.
Costs were not compared.

**Earlier decision (2026-12-08), before the release: investigation closed.** The paper-reproduction verdict is issued now; the 99.90 % chase is
parked; no commercial redesign or grade campaign is commissioned. A closed investigation is not a fully reproduced
plant. The case record owns the result: [cases/ethyl-acetate-piotrowski-2021/](../../cases/ethyl-acetate-piotrowski-2021/README.md).

## The plant in ordinary words

Ethanol and acetic acid react to ethyl acetate and water in a reactor-evaporator. The vapour is stripped of acid and
condensed to an ester–ethanol–water azeotrope. Water washes most of the ethanol out of it (the extractor). The washed
ester (the raffinate) feeds the product column, **column 11**, whose bottom is the product, **stream 16**; its top
returns to the plant. Column 15 strips the wash water, and wastewater 25 leaves. Five recycles connect it all.

## What CHEPTA gives against the paper

Comparator: run `new-plant-dsinit-dist260`, chepta 0.6.4 (identical to CHEPTA main 415da41; replay in PR #43,
branch-pinned). Product purity basis: mass %.

| Product 16 (mass %) | Paper | CHEPTA 0.6.4 (dist260) | Deviation | Best settled variant (99.666) |
|---|---:|---:|---:|---:|
| Ethyl acetate | 99.90 | 99.5607 | −0.34 points | 99.666 |
| Water | 0.07 | 0.3992 | +0.33 points | 0.296 |
| Ethanol | 0.02 | 0.0401 | +0.02 points | 0.038 |
| Acetic acid | 0.01 | ≈ 0.000008 | −0.01 points | ≈ 0 |

The best settled variant (extraction at 20 C, fresh ethanol 6,506 kg/h) ran on chepta 0.6.2 and main 415da41 and was
**not rerun on 0.6.4**.

Plant-wide, compared run (`new-plant-dsinit-dist260`, the same on 0.6.4 and CHEPTA main `939ec66`; PR #55,
corrected 2026-12-22 as the maintainer accepted):
- streams: 22 of 28 within ±5 %; S12 and S13 +6.8 %, S21 +5.1 %; S14 and S15 +12.2 % follow the imposed distillate
  (excused);
- product 12,485 against 12,434 kg/h (+0.41 %) at 99.5607 mass %;
- reactor +12.3 % (conversion imposed; more ethanol circulates and is boiled; +8.0 % in a saved run at distillate 240 kmol/h);
- column 11 condenser +12.2 % and reboiler −13.5 % (follow the imposed distillate, excused);
- column 15 condenser +14.4 %, reboiler +5.7 %.

The earlier figures (−1.2 to +6.5 %, product +0.9 %) came from the settled 0.6.2 plant at 99.109 % and are history.

**Imposed:** the reactor conversion (from the paper); splitter flows 26 and 23; column 11's reflux ratio 3 and
distillate 260 kmol/h; column 15 on its bottoms purity; feeds at 15 C; the ethanol feed (trimmed by hand or a design
specification). **Predicted:** everything else above.

**Conversion and selectivity are inputs, not results.** The acid conversion per pass (77.0 %) is the paper's, and the model
has one reaction, so no by-products. The ester made and recovered agrees: 12,430 against 12,422 kg/h, none in the wastewater.

**Why more ethanol circulates.** The feeds bring about 0.15 kmol/h more ethanol than reacts, and it can leave only with the
product and the wastewater. It builds up until enough leaves, so a few kg/h of feed move the whole loop. The paper's own
table leaves about 9.5 kg/h (0.2 kmol/h) of ethanol unaccounted for, so its circulation is not a firm target.

## Where the gap is: upstream, not in the product column

- Column 11 **alone**, fed the paper's own stream 13 (0.01 % acid, product 140.5 kmol/h), gives **99.897 % ester and
  0.066 % water**: the paper's 99.90 and 0.07 %.
- In the closed plant more ethanol circulates than in the paper (azeotrope 8: 11.6 against 8.5 % ethanol). That
  leaves a wetter raffinate (5.05 against 4.70 % water), which overloads column 11 with water. Its distillate leaves
  at the water azeotrope, so only more distillate removes water, and above about 250–260 kmol/h column 11 does not
  converge in the loop.
- So the shortfall is a property and model difference in the extraction and ethanol balance, not a column-11 setting.

Already tried (do not repeat): column 11 at reflux 3 and 4; distillate 240–280 kmol/h; product 140–141.5 kmol/h;
36 and 38 stages (+0.01 point); ethanol feed 6,500–6,506 kg/h; extractor temperature and water-to-feed ratio; 3 and
4 extractor stages; a design specification on the ethanol feed and on purity (out of time after 3 h).

## Grade screen (engineering context only)

Limits as quoted in the maintainer's brief from a supplier's urethane-grade specification; Lab has not opened that
document or its test methods.

| Mass % | Paper | CHEPTA 0.6.4 | Best settled | Screen |
|---|---:|---:|---:|---:|
| Ethyl acetate | 99.90 | 99.5607 | 99.666 | ≥ 99.70 |
| Water | 0.07 | 0.3992 | 0.296 | ≤ 0.03 |
| Ethanol | 0.02 | 0.0401 | 0.038 | ≤ 0.04 |
| Acid | 0.01 | ≈ 0.000008 | ≈ 0 | ≤ 0.005 as acetic acid |

The paper's own printed product fails the water and acidity screens. A **water-only drying estimate** (unreviewed;
assumes negligible ester loss) brings the best variant to about 99.93 % ester and 0.038 % ethanol, passing; the
0.6.4 product would end at about 0.0403 % ethanol, just over the limit. A dryer needs a credible equipment,
water-loading, ester-loss and regeneration basis before it is more than an idea.

## What could reopen it

Measured extraction (tie-line) data at the raffinate conditions, which would say whether CHEPTA's wetter raffinate or
the paper's is right; or a defined product use (a named grade) that would make the grade question real.

## Evidence, one link deeper

- [Case README](../../cases/ethyl-acetate-piotrowski-2021/README.md) (disposition and the K5 correction at the top),
  [convergence practices with every run](../../cases/ethyl-acetate-piotrowski-2021/CONVERGENCE_PRACTICES.md)
- Raw runs: [0.6.4 replay](../../cases/ethyl-acetate-piotrowski-2021/results-chepta-0.6.4/README.md),
  [0.6.2](../../cases/ethyl-acetate-piotrowski-2021/results-chepta-0.6.2/), [main 415da41](../../cases/ethyl-acetate-piotrowski-2021/results-chepta-main-415da41/)
- Reviews: [backfill plants](../../dataset/reviews/backfill-plants-review.md),
  [backfill corrections](../../dataset/reviews/backfill-corrections-review.md) (the 99.666 % best result),
  [replay](../../dataset/reviews/replay-064-review.md)

## Lessons promoted to the general collection

[Plant lessons page](../../dataset/index/plants/ethyl-acetate-piotrowski-2021.md); across plants:
[lessons by topic](../../dataset/index/lessons-by-topic.md). Kept from this plant: localise a purity gap by feeding the
unit its published inlet (it located this gap upstream); judge a product against a named grade impurity by impurity,
with its test-method limitation.
