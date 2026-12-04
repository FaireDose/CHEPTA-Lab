# Review of PR #40: n-butyl acetate plant (Al-Rabiah et al. 2022), dataset-table stage

**AI full check (Claude Opus 5.5, 2026-12-01).** I am a separate AI review session, started by Lab's coordinator
(session_01FPbeWUJu4MrkqCuGX3UKYB). I did not build this case and I changed none of its files. This is not a person's
check. The person's spot check (end of this note) is still to do, and only the maintainer records it.

Reviewed: branch `claude/lab-butyl-acetate` at commit `246a211`: `cases/butyl-acetate-al-rabiah-2022/` (streams.json,
equipment.json, audit_balances.py, balance-results.json, STREAM_AUDIT.md, record.json, README.md, DATASET_TABLE.md,
CHEPTA_COMPONENT_REQUEST.md), the 10 decision rows of `dataset/records/butyl-acetate-al-rabiah-2022.json` (the
`informed_by` of the 6 plan rows), and the 4 proposed rows in `data/ISSUES_AND_ROUTES.md`. No CHEPTA run was made in
the PR and none was made in this review.

**Result:** 1 major, 3 minor, 6 nits. Table 7 is transcribed without error, and the material audit, the derived duties,
the product composition, the operating hours and the rule A table all reproduce. The major finding concerns how
the V-101 energy disagreement is read. The arithmetic is right, but which stream is wrong is not, and that changes
what the first run should compare.

## What was checked, and how

- **Source.** I downloaded the paper (https://mdpi-res.com/d_attachment/processes/processes-10-01801/article_deploy/processes-10-01801.pdf)
  into `raw_papers/review-ba-paper2/` (git-ignored, not committed). Its sha256 `9e9ccb94…0167e33` is the builder's.
  The text comes from `pdftotext` (with and without `-layout`), and I read page 11 (Figure 11, Figure 12) as an image at 110 dpi. I read the paper as
  evidence only.
- **Table 7 (p.14), all 14 streams.** T, P, enthalpy, vapour fraction, mass flow and the 5 component flows in
  `streams.json` all agree with the paper (14/14, no differences). **Table 6 (p.12):** 1:1, 363 K, 284 kPa, 41 m3 and
  Amberlyst-15 all agree. **Text pp.11-12:** RPlug, "~70%", 69.8 % at "~2.5 m", 304 kPa from P-102, 29 stages, "recycled
  to the extractive distillation column (T-101)" and "Equations (17)–(19)" (the paper numbers its equations only up to 15) are all
  confirmed. Eqs. 13-15 (p.10) and ΔH = −29.312 kJ/mol (p.4) also agree.
- **Figure 11.** The labels agree: "100 kmol/h" for both feeds, "85,7 kmol/h", "0.375 kmol/h", "440 kmol/h", "99.0% BuAc",
  "100 km/h", and two pumps named P-102. Solvent 9 enters T-102, 13 goes to E-102 and 14 to M-101. T-101 has a reflux drum and pump.
  **Figure 12:** the legend has BuOH blue and BuAc orange, but the orange curve falls from about 143 and the purple
  rises to 100. The axis runs to 14 m. All of this is as the builder says.
- **Material audit.** I checked every block by hand from Table 7, and every one closes to 0.0 kmol/h. The extent is 99.9 kmol/h,
  the conversion 99.9/143.1 = 69.81 %, and the ratio 143.1/142.7 = 1.0028. Rerunning `audit_balances.py` against chepta 0.6.3's
  components.json leaves `git status` clean.
- **Energy audit.** I recomputed every row. V-101 gives +9060. The 1+2 → 3 row gives 0 (−18,158 − 13,054 = −31,212 exactly). T-101 gives
  +2692, E-101 −998, M-101 +6143, and the 8+13 → 9 row 0 (−54 − 55,592 = −55,646 exactly). T-102 gives −3246, T-103 +1245, E-102
  −6143 and the plant +8827 kW. The molar enthalpies of streams 1, 2, 7, 10 and 14 (−647.9, −469.5, −521.8, −279.7, −505.2 kJ/mol) and the reference
  liquids built from chepta 0.6.3 (ideal-gas formation enthalpy from components.json) all reproduce. So does the reactor-section estimate −205 kW
  (−31,138 − (−12,769 − 9,104 − 9,060)). The 813 kW of heat of reaction is 99.9 × 29.31 / 3.6.
- **Product and hours.** Stream 7 is 99.42 wt % ester, 0.514 wt % acid and 0.064 wt % butanol. The hours are 92,500 / 11.604 t/h = 7971 h/yr,
  41,668 MWh / 5208 kW = 8001 h, and 218,729 / 8000 = 27.34 MW. All are reproduced.
- **Rule D source.** I downloaded Eastman 56-12 into `raw_papers/review-ba-eastman/` (not committed). Its sha256 is `c10ec356…`, the same as
  in data/sources.json. It gives n-butyl acetate 99.50 % MIN, acid as acetic 0.0100 % MAX, water 0.0500 % MAX and iBuOH + BuOH
  0.25 % MAX, all as quoted. 0.514 / 0.0100 = 51 (about 50 with the ±0.05 kmol/h rounding of the 1.0 kmol/h acid), so "52 times"
  is a fair figure.
- **Rule A.** I ran `npm pack chepta@0.6.3` in a scratch folder and read components.json, binaries.json and known-issues.json. All 5 components are present. The NRTL
  tiers are exactly as tabled: 4 fitted, 3 databank and 3 with no pair (acid + butanol, acid + diol, ester + diol), and UNIQUAC has the same coverage. The liquid
  heat-capacity limits are as stated (bdo 283.15-353.15 K, butanol to 390.81 K, acid to 400 K). The known-issues entry for
  NRTL diol + water (two liquids at 273.15-323.15 K, measured as one) and the 1.64 K AAD of `fitted-lladosa2008`
  are quoted correctly. The data sources (Chang 2005, Lladosa 2008, Yang 2016 at 70.0 kPa) agree.
- **Rule C and rule D statements.** Each has the locator it claims. These are author-stated: the catalyst (p.1, p.10), the
  butanol-water azeotrope at 91.6 °C and 23.5 % (p.3), Shen et al. and the diol (p.3), and the 304 kPa reason for the MR route (p.7). The uses on p.1 are as quoted.
  The "unresolved" labels are fair: I found no reason in the paper for 363 K, 284 kPa, the absence of a decanter, the solvent cooling
  or the column pressures.
- **Tools.** `python scripts/validate_catalog.py` reports "Catalogue OK: 46 sources, 8 candidate families; 0 accepted training
  examples" (exit 0). `python scripts/dataset_pipeline.py validate` gives `"valid": true` (exit 0; 348 decisions, 42 evidence).
  `python -m unittest discover -s tests` ran 127 tests, OK. `python scripts/kb.py check` gives
  `{"rows_by_kind": {"case-decision": 187, "design-rule": 127, "simulation-rule": 34}, "disputed_sets": 2, "index": "current"}` (exit 0).
- **Not checked.** I did not read Figures 13-15 (the 370-375 K peak and the feed stage 13-14 read from Figure 15). I did not check the
  passage hashes in `build_kb_rows.py` against the PDF text, compare the 11 evidence blocks' wording line by line, or go through
  record.json's `comparisons_declared` beyond the README summary.

## Findings

### Major

**M1. The V-101 energy disagreement is attributed to the wrong stream. Stream 3 is consistent; the fresh-feed rows 1
and 2 carry the extra enthalpy.** This affects README "What the audit found" bullets 1 and 3 and the "Energy balances" row,
STREAM_AUDIT.md ("stream 3 (= 1 + 2 in enthalpy) … inherit the error"), DATASET_TABLE.md §3 row "Energy at V-101" and
disagreement 1. The same test the builder applies to streams 4, 7, 10 and 14 also passes for stream 3. I used CHEPTA 0.6.3's
liquid reference (butanol −327.4, acid −455.6, ester −528.8 kJ/mol). Stream 3 (143.1 / 142.7 / 0.9 kmol/h) at 298 K gives
**−31,206 kW, against −31,212 printed**: a 6 kW difference at the printed 298.2 K, where no sensible heat is needed. So stream
3's enthalpy is right for its composition and temperature. It is not "the fresh feeds' alone". The fresh feeds at the
same reference sum to −21,873 kW, and the printed rows 1 + 2 sum to −31,212. So rows 1 and 2 together hold about −9,340 kW too much, close
to the recycle's −9,060 kW. It looks as if rows 1 and 2 were made to add up to stream 3 (that the sum is exact is consistent with this).
Recycle 12 also looks plausible: −9,333 kW at 298 K against −9,060 printed at 393.6 K. The one real V-101 disagreement is
this: with consistent feeds, H3 − (H1ref + H2ref + H12) = **−279 kW**. A mixer that delivers stream 3 at 298.2 K must
therefore remove about 280 kW, or the printed 298.2 K is too low for an adiabatic mix. The builder's −205 kW reactor-section estimate
already implies this split (+74 kW for 3→4 and −279 kW for V-101). The reading changes the first run. Stream 3's printed
enthalpy and temperature can be a comparison target if V-101 is given a duty or an outlet temperature, but rows 1 and 2 cannot.
**Fix:** merge disagreements 1 and 3 into one: "fresh-feed enthalpies (rows 1, 2) about −9,340 kW too negative together,
about the recycle's enthalpy; stream 3 agrees with its composition at 298.2 K (−31,206 against −31,212 kW); V-101 then
removes about 280 kW, or stream 3's 298.2 K is not an adiabatic mix". Correct DATASET_TABLE §3 and the README's
one-look row to match, and say in `plan-energy-checks` that stream 3 (not 1 and 2) is a valid comparison.

### Minor

**m1. Missed disagreement: stream 4 is beyond the equilibrium of the paper's own kinetics.** Stream 4's mass-action
quotient is (100.8 × 99.9) / (43.2 × 42.8) = **5.45**. Eqs. 14-15 give kF/kB = exp(−1.010 + 951.4/T) = 5.0 at 363.3 K. Since
Δn = 0, the concentration basis does not change this. From stream 3's composition, K = 5.0 gives an equilibrium extent of 98.6 kmol/h, or
**68.9 %**. The membrane model's K = 3.51 (Eq. 4) gives 65.0 %. Table 7's 69.8 % (extent 99.9) is therefore slightly past
equilibrium for Eq. 13 at 363 K, even though the text calls the RPlug result the "maximum … ~70%". **Fix:** add this as disagreement
13. In run step 5 and in the `plan-reactor-kinetic-then-imposed` note, expect the kinetic variant to stop near 68.9 %
(extent about 98.6). If it does, that is the paper's kinetics and not a CHEPTA failure, so do not tune it towards 69.8 %. This is Lab's
arithmetic and is labelled derived.

**m2. The T-102 net duty (−3,246 kW) depends on the hot stream 9.** It is listed as a derived duty in the README, the
STREAM_AUDIT and DATASET_TABLE. It is computed with stream 9 at 507 K, the very stream M1/disagreement 2 says is
inconsistent. With the cooled solvent as drawn (8 + 14: −61,789 kW), T-102's net is **+2,897 kW**. The plan's recommended
case (cooled solvent, open question 2) must use that figure. **Fix:** give both figures, and say which matches which solvent
temperature, wherever T-102's net is quoted.

**m3. Two of the 12 "disagreements" are not contradictions.** No. 6: Table 6's 284 kPa is the reactor
*feed*, and 304 kPa is after P-102 *downstream* of the reactor. Nothing conflicts; only P-101's outlet is missing (a gap).
No. 10: a vapour distillate (vapour fraction 1) from a partial condenser with a reflux drum and reflux pump, as drawn, is a
normal arrangement. **Fix:** move both to "not printed / to decide". The remaining 9 (nos. 2, 4, 5, 7, 8, 9, 11, 12,
and 1/3 merged and re-read as in M1) are confirmed from the paper. With m1 added, the list has 10 real disagreements plus
2 gaps.

### Nits

- **n1.** M-101: 8 + 13 reproduces stream 9's *enthalpy* exactly. Its molar enthalpy (−455.0 kJ/mol) equals stream 13's
  (−454.9 at 512.2 K), so the matching *temperature* would be about 512 K, not the printed 507.0 K. The "uncooled"
  reading explains the enthalpy but not quite the temperature. Mention it in disagreement 2.
- **n2.** CHEPTA_COMPONENT_REQUEST.md says for n-butyl-acetate "all records cover 444.9 K, the hottest stream holding
  it". Stream 11 (462.6 K) holds 0.9 kmol/h of ester, and its liquid heat-capacity record ends at 461.7 K. This is a 0.9 K
  extrapolation of a trace and does not matter, but the sentence is wrong.
- **n3.** Eastman 56-12 does not say whether its "%" is by mass (it gives GC and titration methods). The comparison in wt % is
  reasonable, but it is Lab's reading. Mark it as an assumption in rule D.
- **n4.** The row id `plan-reactor-kinetic-then-imposed` says the opposite of its title and content (conversion reactor
  first, kinetic as a variant). Renaming it now, before anything cites it, is cheap.
- **n5.** `informed_by` for `plan-ester-column-purity-spec`: `al-rabiah-2022.butanol-ester-split-at-pressure` is
  rated "yes". The builder's own rule C table labels that reason "author-stated for the other route", so "partly" is
  fairer. The other 25 ratings on the 6 plan rows are fair as planning judgements. The single "no" (Jankovic, dilute feed)
  is correct: stream 5 is 54 mol % water.
- **n6.** The register row `sep-alcohol-water-azeotrope-heavy-solvent` calls the butanol-water azeotrope
  "heterogeneous". The paper does not say this. The claim is true and is supported by chepta 0.6.3's known-issues (two liquids
  measured, 27 articles), so cite that in the row's locators.

### What holds

The transcription of Table 7, Table 6 and Figure 11 has no error. The material balances, M-101's energy finding, the fresh-feed
enthalpy anomaly (its size), the derived E-101 and E-102 duties, the product composition, the rule D comparison and the rule A
table are correct. Simulated, derived and assumed quantities are labelled throughout, and I found no invented value. The 4
register rows are fair drafts once M1 and m1 are carried into them (`plant-solvent-recycle-hot-bottoms` is unaffected; the
reaction row's "one pass stops near 70 %" should note m1). The pending maintainer decision on whether
`rxn-butanol-esterification-fixed-bed` and `rxn-esterification-equilibrium-limited` are the same row is correctly left open.

## Selected for the person's spot check (2-3 items)

1. **Largest effect: M1, stream 3.** Table 7 p.14: is H3 = −31,212 kW consistent with 143.1 butanol, 142.7 acid
   and 0.9 ester kmol/h at 298.2 K, using −327.4 / −455.6 / −528.8 kJ/mol (giving −31,206 kW)? And do rows 1 + 2 rather than stream 3
   carry the extra ≈ −9,340 kW?
2. **Least sure: m1, the kinetic equilibrium.** p.10 Eqs. 14-15: is kF/kB at 363 K about 5.0, and is stream 4's
   quotient 5.45 above it? (This depends on reading the rate law as concentration-based and the constants as printed.)
3. **Random:** chepta 0.6.3 `components.json`, bdo `liquidHeatCapacity` range 283.15-353.15 K (rule A table, the
   plant's largest extrapolation, used to 512.2 K).

Record when done: "person spot check (items, date)". If any item is wrong, the case goes back for a full recheck
(AGENTS.md).

## Follow-up by the builder (2026-12-01)

Written by the session that built the case, not by the reviewer. Every finding was accepted. `audit_balances.py` now
computes the reviewer's figures itself (stream 3 against the reference, rows 1 + 2 excess, V-101 with consistent feeds,
T-102 both ways, the kinetic quotient and equilibrium), and they reproduce: -31,206 against -31,212 kW, -9,339 kW,
-279 kW, +2,897 kW, quotient 5.446 against kF/kB 5.007 at 363 K, equilibrium extent 98.63 kmol/h (68.92 %).

| Finding | Status | Where |
|---|---|---|
| M1 stream 3 consistent, rows 1 + 2 carry ≈ -9,340 kW | fixed | README one-look row, audit bullets, disagreement 1 (old 1 and 3 merged); STREAM_AUDIT; DATASET_TABLE §3; record.json (stream 3 a comparison target, rows 1 and 2 not); `ev-recycles` limit and `plan-energy-checks`; sources.json limitation |
| m1 stream 4 past the kinetics' equilibrium | fixed | disagreement 10; STREAM_AUDIT section; run plan step 5 and DATASET_TABLE question 4 (stop near 68.9 %, not tuned); `ev-reactor` limit, `plan-reactor-imposed-then-kinetic`; register row `rxn-butanol-esterification-fixed-bed` |
| m2 T-102 net both ways | fixed | README, STREAM_AUDIT, DATASET_TABLE units table, record.json comparison, `plan-energy-checks` |
| m3 two "disagreements" are gaps | fixed | moved to "Not printed, to decide" (P-101 outlet; T-101 partial condenser); now 10 disagreements and 2 gaps |
| n1 stream 9 temperature | fixed | disagreement 2 and the audit note (enthalpy explained, temperature near 512 K, not 507.0 K) |
| n2 ester heat capacity to 461.7 K | fixed | CHEPTA_COMPONENT_REQUEST.md and the README rule A table |
| n3 Eastman "%" basis | fixed | marked as Lab's assumption in README rule D, DATASET_TABLE and `ev-product-grade` |
| n4 row id | fixed | renamed `plan-reactor-imposed-then-kinetic` (unmerged row rewritten in place; lock entries rebuilt from main's lock) |
| n5 informed_by rating | fixed | `butanol-ester-split-at-pressure` now "partly" |
| n6 heterogeneous azeotrope | fixed | register row locators cite chepta 0.6.3 known-issues/two-liquids |

Checks after the fixes: validate_catalog, dataset_pipeline validate, unittest (127, OK), kb.py check (index current).
