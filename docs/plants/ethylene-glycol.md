# Ethylene glycol (Shehata et al. 2024, direct hydration): Table 3 baseline; 75 % water removal as a sensitivity

**Status (2026-12-08, Turn 1 in progress).** Before Turn 1 there was no valid run: work stopped at rule A on chepta
0.6.3 because triethylene glycol (TEG) was missing. chepta 0.6.4 adds TEG; Lab is verifying it and its property
range. The 49 earlier runs that used TEG as local user data are quarantined and void. The case record owns the
result: [cases/ethylene-glycol-shehata-2024/](../../cases/ethylene-glycol-shehata-2024/README.md).

## The plant in ordinary words

Ethylene oxide and a large excess of water react to monoethylene glycol (MEG), with diethylene and triethylene glycol
(DEG, TEG) as by-products. The dilute reactor outlet (stream 4) enters the **first** of three evaporators at falling
pressure (1600, 804.5, 400 kPa); the concentrated liquid (stream 1) leaves the **third** and feeds a vacuum
dehydration tower, then a vacuum MEG column that separates MEG from DEG + TEG. Water from the evaporators and from the
dehydration tower is combined (WATER REC), chilled, pumped and recycled to the reactor.

## The boundary (the maintainer, 2026-12-08)

- **Table 3 is the reproducible baseline.** The three effects remove about **2,885 of 9,683 kmol/h water (29.8 %)**.
- The text's "about 75 %" is a **sensitivity case**, run only if informative and only after the baseline; it does not
  hold up the baseline disposition.
- Keep **section** water removal (the three effects) apart from the **total** water recycled (WATER REC, which also
  collects the dehydration tower's water).
- Utilities: compare the evaporators with the text's 17.8 MW (= Q1 + Q2 + Q3 = 17,757 kW from Table 8; heat passed
  between effects is not purchased steam twice) and every duty with **Table 8**.
- Earlier decisions (2026-12-01): units the paper runs at 199–203 C run at 195 C (below ethylene oxide's critical
  temperature in CHEPTA), recorded as an adjustment; Wilson for the whole plant.

## Turn 1 work

Rule A on 0.6.4 (TEG present, its property sources and range), then the Table 3 baseline unit by unit, then the plant
if supported. At an unsupported condition the case records the missing evidence and what remains usable.

**Turn 1 outcome:** filled in when the worker reports (see [reports/lab-turn1-handoff.md](../../reports/lab-turn1-handoff.md)).

## Evidence, one link deeper

- [Case README](../../cases/ethylene-glycol-shehata-2024/README.md), [stream audit](../../cases/ethylene-glycol-shehata-2024/STREAM_AUDIT.md),
  [dataset table](../../cases/ethylene-glycol-shehata-2024/DATASET_TABLE.md)
- Review of the dataset table: [eg-dataset-table-review.md](../../dataset/reviews/eg-dataset-table-review.md)
- Plant lessons: [run log page](../../dataset/index/plants/ethylene-glycol-shehata-2024.md)
