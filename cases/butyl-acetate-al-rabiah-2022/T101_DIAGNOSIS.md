# T-101, the ester column: why CHEPTA cannot make the paper's split (plain-language diagnosis)

Written by the Lab coordinator (an AI session) on 2026-12-08, after the maintainer's questions on the azeotropes.
**Not reviewed by a person.** All runs use chepta 0.6.4 from npm. The runs and scripts are in
[results-chepta-0.6.4/t101-diagnosis/](results-chepta-0.6.4/t101-diagnosis/README.md). Runs marked **diagnostic**
change a property on purpose to locate the cause; they are not property claims and not results of the paper's case.

This page does not change the case's disposition, which is "close at the unit level". It explains the failure and
shows where a working design could come from.

> **Update, 2026-12-12 (Lab Turn 5, CHEPTA 939ec66; a worker session, not reviewed by a person).** CHEPTA now fits
> acetic acid + 1-butanol to Grob 2004 (`fitted-grob2004`, BA-CR2). With it the acid + butanol azeotrope boils 3.4 K
> below the ester at 1 atm and 8.4 K below at 324 kPa. The ternary azeotropes are gone, and the near-pinch at 3 bar
> loosens from 0.8 % to 8 %. **T-101 now reaches the paper's split** with the dimer on, at 80 stages and reflux 13.8
> (at least 60 stages are needed). The whole plant closes without the stand-in. This page is kept as it was written
> for 0.6.4. What changed, and which of its causes remain, is in [COMPARISON.md, section 8](COMPARISON.md) and
> [results-chepta-939ec66/](results-chepta-939ec66/README.md).

## 1. What the column should do

The reactor makes a hot liquid with four components. T-101 should send the ester out of its bottom and everything
else overhead.

```mermaid
flowchart LR
  F["Feed, stream 4<br/>butanol 43.2 · acid 42.8<br/>ester 100.8 · water 99.9 kmol/h<br/>304 kPa"] --> T101["T-101<br/>324 kPa at the bottom"]
  T101 -->|"top, stream 5 (vapour)<br/>butanol 43.1 · acid 41.8<br/>ester 0.9 · water 99.9"| T102["to T-102"]
  T101 -->|"bottom, stream 6: the product<br/>ester 99.9 · acid 1.0 · butanol 0.1<br/>171.8 °C"| P["product"]
```

CHEPTA's best tested answer (80 stages, reflux 6, 324 kPa, bottoms 101 kmol/h) is very different:

| Bottom (product) | Paper | CHEPTA as it is |
|---|---:|---:|
| ester, kmol/h | 99.9 | 53.7 |
| acetic acid, kmol/h | 1.0 | 33.1 |
| n-butanol, kmol/h | 0.1 | 14.2 |
| ester lost overhead, kmol/h | 0.9 | 47.1 |

The failure is that **acid and butanol stay in the bottom**. Because the bottom flow is fixed at 101 kmol/h, the
ester they displace goes overhead.

## 2. The boiling points: why "the ester is the heaviest" is not enough

Pure boiling points in CHEPTA (°C):

| Pressure | water | n-butanol | acetic acid | n-butyl acetate |
|---|---:|---:|---:|---:|
| 1.013 bar | 100.0 | 117.6 | 117.8 | 125.9 |
| 3.04 bar | 134.0 | 152.2 | 157.4 | 167.3 |
| 4.0 bar | 143.6 | 162.3 | 168.7 | 179.1 |
| 5.0 bar | 151.8 | 171.0 | 178.3 | 189.0 |

On pure boiling points alone, the ester (8 to 11 °C above the acid) should be easy to take as the bottom product. The
trouble is the mixtures.

## 3. The azeotropes, as CHEPTA computes them

An **azeotrope** is a mixture that boils as if it were one substance: its vapour has the same composition as its
liquid, so distillation cannot pass through it. A **maximum-boiling** azeotrope boils *hotter* than either of its
components, which happens when the two attract each other, as acid and alcohol do. Such a mixture behaves like an
extra heavy component, and in a column heavy things go to the bottom.

```mermaid
flowchart TB
  A["acid + butanol attract each other"] --> B["maximum-boiling azeotrope:<br/>126.0 °C at 1 atm, above the ester's 125.9 °C"]
  B --> C["with some ester: a ternary azeotrope,<br/>126.2 °C at 1 atm, the hottest point of all"]
  C --> D["at 1 atm a column's bottom heads to that mixture,<br/>not to pure ester"]
  B --> E["at 3 bar the azeotrope falls 5 °C below the ester<br/>and the ternary ones vanish, but just barely"]
  E --> F["all three components have nearly equal volatility<br/>in a region the column passes through: a pinch"]
```

**What CHEPTA predicts** (scripts `azeotropes/az.mjs` and `scan.mjs`; "dimer" is acetic acid's pairing in the
vapour, which CHEPTA models by default):

| Pressure | Acid + butanol (maximum-boiling) | Acid + butanol + ester (inside the triangle) | Ester |
|---|---|---|---:|
| 1.013 bar | **126.0 °C**, 52 % acid | **126.2 °C** (acid 0.50, butanol 0.37, ester 0.13), the hottest point of the mixture; a second (saddle) one at 124.6 °C (acid 0.21, butanol 0.09, ester 0.70) | 125.9 °C |
| 2.0 bar | n/a | 148.4 °C and 148.0 °C, still there | n/a |
| 2.5 bar | n/a | 156.5 °C and 156.3 °C, still there | n/a |
| 3.04 bar | 162.4 °C, 57 % acid | **none**, but near acid 0.42, butanol 0.20, ester 0.38 the three volatilities differ by only 0.5 % | 167.3 °C |
| 4.0 bar | 172.9 °C | none; closest to equal volatility 1.7 % | 179.1 °C |
| 5.0 bar | 182.0 °C | none; closest 2.8 % | 189.0 °C |

The other binary azeotropes in CHEPTA: butanol + ester, minimum-boiling, 116.6 °C at 1 atm (78 % butanol) and
152.0 °C at 3.04 bar (89 % butanol); butanol + water and ester + water, both with two liquid layers. There is no
acid + ester azeotrope with CHEPTA's fitted pair.

**With the acid dimer switched off**, the acid + butanol azeotrope is at **120.9 °C** and the two ternary ones at
**120.6 and 121.0 °C** at 1 atm. This matches the "about 120 °C" ternary azeotrope the maintainer recalls. Without
the dimer the ternary azeotropes disappear above about 2 bar, and a near-acid-corner one appears from about 4 bar. The
dimer is not switchable in a flowsheet, so this result comes from an engine-internal option (`association: false`),
labelled diagnostic.

**With Modified UNIFAC 2.0 for every pair** the picture is similar: acid + butanol 126.3 °C, a ternary 125.5 °C at
1 atm, and a ternary near the acid + butanol edge up to 3.24 bar. It also invents an acid + ester maximum-boiling
azeotrope (128.0 °C, 27 % acid), which the measured data CHEPTA's NRTL pair is fitted to do not show.

Where each NRTL pair comes from in CHEPTA:

| Pair | Source in CHEPTA |
|---|---|
| butanol + ester | fitted to 19 T-x-y points, Lladosa et al. 2008, 101.3 kPa |
| butanol + water | fitted to 15 bubble temperatures, Lladosa et al. 2008, 101.3 kPa |
| acid + ester | fitted to 19 T-x-y points, Lladosa et al. 2008, 101.3 kPa |
| acid + water | fitted to 18 T-x-y points, Chang et al. 2005, 101.33 kPa |
| ester + water | ChemSep databank |
| **acid + butanol** | **no data: estimated from Modified UNIFAC 2.0** (the pair reacts while being measured) |

So the azeotrope at the centre of the problem rests on the one pair CHEPTA had to estimate. Every pair was fitted at
1 atm and is used at 3 bar.

**Literature on the azeotrope.** A classification of ternary systems from the University of Alicante lists
butanol–acetic acid–butyl acetate as "one maximum-boiling binary azeotrope and one minimum-boiling one" (acid +
butanol and butanol + ester), with no ternary azeotrope. This supports the acid + butanol azeotrope, but not the
ternary one ([RUA, 2001](https://rua.ua.es/dspace/bitstream/10045/125564/1/art_3D_LLV_2001_RUA.pdf)). Open leads for measured data,
not yet read: Lladosa et al., J. Chem. Eng. Data 53 (2008), doi 10.1021/je700411p (the four-component system at
101.3 kPa); Muñoz & Krähenbühl, J. Chem. Eng. Data 46 (2001), doi 10.1021/je000033u (26.65 and 53.33 kPa). Both are
named in BA-CR2. The 120 °C ternary figure was not found in an open source.

## 4. What the paper says about these azeotropes

Al-Rabiah 2022 (MDPI, CC BY):

- It discusses **butanol + water** (two liquids; azeotrope at 23.5 % butanol, 91.6 °C; its Figure 2).
- It discusses **butanol + ester** (its Figure 9, at 101 kPa). It says separation "is possible at 304 kPa, but it
  requires a large number of stages", which is why T-101 runs at 3 bar.
- It uses NRTL in Aspen Plus "to determine VLLE".
- It **does not mention** the acid + butanol azeotrope, any ternary azeotrope, the ester + water two-liquid region or
  the acid dimer. It does not give T-101's number of stages.

So the paper does not show that it handled these azeotropes. Its split is consistent with a property set in which
acid + butanol has no strong maximum-boiling azeotrope and the acid is not paired in the vapour. The
simulator's defaults are the likely source, but this is a hypothesis: the paper does not list its parameters.

**Tao, Malone & Doherty 2003** ("Synthesis of azeotropic distillation systems with recycles", Ind. Eng. Chem. Res.
42, 1783, [doi:10.1021/ie0205041](https://doi.org/10.1021/ie0205041)) is not open access. It is not in Unpaywall,
OpenAlex or CORE, and UMass's repository page has no PDF. This session has no library login, so the full text was
not read. Its **supporting information is free**
([ACS figshare, CC BY-NC 4.0](https://acs.figshare.com/articles/journal_contribution/Synthesis_of_Azeotropic_Distillation_Systems_with_Recycles/3627612)).
It holds the stream tables for a water / butanol / acetic acid / butyl acetate example (feed 0.6 / 0.1 / 0.1 / 0.2,
no reaction; its Figures 9–13). In every variant:

- one column takes a stream holding water, butanol, acid and ester, and gives **pure ester** as one product, with
  water, butanol and acid together in the other;
- later columns separate **butanol from acid**, in some variants as two acid products. This is how one handles an
  acid + butanol azeotrope, by a second pressure or a recycle.

Without the main text we cannot see their property model, pressures or column designs. Getting the main text would
tell us whether their pure-ester column relies on an acid + butanol model like CHEPTA's. If the maintainer has
library access, the PDF is the next thing to read.

## 5. The tests, and what each one shows

### 5a. Pairs switched to ideal (diagnostic)

80 stages, reflux 6, 324 kPa, bottoms 101 kmol/h. The figure is ester lost overhead (paper 0.9 kmol/h).

| Change | Ester overhead | Acid in bottom | Butanol in bottom |
|---|---:|---:|---:|
| CHEPTA as it is (x00) | 47.1 | 33.1 | 14.2 |
| acid + butanol ideal: no azeotrope (x01) | 25.0 | 22.8 | 2.4 |
| … and butanol + ester ideal (x02) | 15.5 | 10.3 | 5.4 |
| … and ester + water ideal (x03) | 12.1 | 11.7 | 0.5 |
| acid + ester ideal only, dimer on (w1) | 26.9 | 27.1 | 0.0 |
| dimer off (y00, modified copy) | 28.6 | 16.5 | 12.3 |
| dimer off and acid + ester ideal (d-w1, modified copy) | **1.7** | 1.9 | 0.0 |
| dimer off, every pair ideal except butanol + water (y06, modified copy) | **0.2** | 0.4 | 0.0 |

Removing the acid + butanol azeotrope halves the loss (47 → 25) and frees most of the butanol (14.2 → 2.4). It is
a major cause, but not the only one. The paper's split appears only when the acid's vapour dimer is also off and
the acid + ester pair is ideal. Earlier Lab text said the acid + butanol pair was "not the main cause"; this page
corrects that to "one of three causes, the largest single one".

### 5b. Higher pressure

Same column; only the pressure changes (runs `a-P…`).

| Column pressure | Ester overhead | Acid in bottom | Butanol in bottom |
|---|---:|---:|---:|
| 3.24 bar | 47.1 | 33.1 | 14.2 |
| 4.05 bar | 41.9 | 30.1 | 11.9 |
| 5.06 bar | 36.5 | 26.9 | 9.8 |

Pressure helps in the direction the maintainer expected: the near-azeotrope region loosens (0.5 % → 1.7 % → 2.8 %),
but slowly. At 5 bar a third of the ester is still lost.

### 5c. Two liquids on the stages (phase split)

With "look for two liquids on the stages" (`phases: "VLL"`) at 3.24 bar the answer is identical: no stage holds two
liquids, because the water leaves the top as vapour. Two liquids do form once the top vapour is condensed. With
Modified UNIFAC 2.0 at 5 bar, CHEPTA refuses the plain run because a second liquid would form on the top stage (a
water-rich and an ester-rich layer: `PHASE_SPLIT`, run `u-P506-B101-MODUNIFAC2`). Rerun with `phases: "VLL"`, as the
message advises, it stops with `BAD_INPUT`: "Vapour composition: mole fraction 1 is not a number (got null)" (run
`uv-P506-B101-MODUNIFAC2-VLL`). That looks like an engine defect. It is recorded here, not filed; it does not change
the diagnosis.

### 5d. Modified UNIFAC 2.0 for every pair

At 3.24 bar, bottoms 101: all the butanol goes up (0.0 in the bottom), but 23.6 kmol/h acid stays down and 23.4
kmol/h ester goes up. Without the dimer-and-acid-ester effects, the butanol is no longer trapped.

### 5e. Butanol and ester to the bottom (bottoms 144 kmol/h)

The maintainer's suggestion was butanol + ester in the bottom, water + acid overhead. **CHEPTA does the opposite with
the acid and the butanol.** Acid is heavier than butanol (157 against 152 °C at 3 bar) and bound to it, so with a
144 kmol/h bottom the acid goes down entirely and the butanol goes up with the water:

| Run | Top: butanol / acid / ester / water | Bottom: butanol / acid / ester |
|---|---|---|
| NRTL, 3.24 bar | 25.7 / 0.0 / 17.1 / 99.9 | 17.6 / 42.8 / 83.7 |
| NRTL, 4.05 bar | 26.3 / 0.0 / 16.4 / 99.9 | 16.9 / 42.8 / 84.4 |
| NRTL, 5.06 bar | 26.9 / 0.1 / 15.8 / 99.9 | 16.3 / 42.7 / 85.0 |
| NRTL, 3.24 bar, reflux 10 | 25.7 / 0.0 / 17.1 / 99.9 | 17.5 / 42.8 / 83.7 |
| Mod. UNIFAC 2.0, 3.24 bar | **41.3 / 0.0 / 1.5 / 99.9** | **1.9 / 42.8 / 99.3** |

The natural split is **water + butanol overhead, acid + ester in the bottom**. With Modified UNIFAC 2.0 it is nearly
clean. With CHEPTA's NRTL, ester still goes up with the water: the ester + water pair, from a databank, carries it.

### 5f. A second column: ester from acid

The bottom of 5e (Mod. UNIFAC 2.0 case: butanol 1.92, acid 42.8, ester 99.28) is fed to a second column; bottom 99.3
kmol/h. CHEPTA's NRTL is used, with the dimer on.

| Second column | Acid left in the ester |
|---|---:|
| 40 stages, reflux 3, 1 atm | 18.5 |
| 60 stages, reflux 8, 1 atm | 8.9 |
| 80 stages, reflux 15, 1 atm | 8.3 |
| 80 stages, reflux 15, 3.24 bar | 9.6 |
| **same feed without the 1.92 butanol**, 80 stages, reflux 15, 1 atm | **1.65** (ester 97.6 in the bottom) |
| same feed, Mod. UNIFAC 2.0, 40 stages, reflux 3, 1 atm | 28.5 (its acid + ester azeotrope) |

**This is the maintainer's point, measured.** Without butanol the acid and the ester separate (volatility ratio
1.15–1.43, no azeotrope), close to the paper's 1.0 kmol/h acid. Just 1.9 kmol/h of butanol holds 6–7 kmol/h more
acid in the bottom: the hot acid + butanol (+ ester) mixture of section 3. At 1 atm that mixture boils hotter than the
ester itself.

## 6. Conclusion and what would design a working column

1. **Causes, by size.** First, the acid + butanol maximum-boiling azeotrope and the ternary azeotropes it makes.
   Second, the acid's vapour dimer. Third, the acid + ester and ester + water pairs. Each fitted pair is fitted at
   1 atm, and acid + butanol is estimated. The paper's simulator very likely saw a milder acid + butanol pair and
   no dimer.
2. **For CHEPTA to reproduce the paper**: a measured acid + butanol pair (BA-CR2) and an option to switch off the
   vapour dimer (BA-CR3) would let us test that hypothesis directly. Neither alone suffices (section 5a).
3. **For a design that works in CHEPTA's own physics** (a design variant, not the paper's case):
   - column 1 at 3–5 bar takes water + all the butanol overhead, then a decanter splits the condensed top;
   - column 2 takes ester from acid at the bottom. It works only if column 1 leaves almost no butanol in its bottom
     (5f).

   This is a separate study, to be predeclared before running.
4. **Check first next time.** For any plant, before designing columns, list every binary and ternary azeotrope at
   the operating pressures and compare their boiling points with the product's. This is now a Lab method:
   `scripts/azeotrope_screen.mjs`, described in
   [PROCESS_DESIGN.md](../../docs/PROCESS_DESIGN.md#screen-the-azeotropes-and-boiling-points-at-several-pressures-before-any-distillation-column)
   and required by the process-design and solving-simulations skills. Its output on this mixture:
   [screen.md](results-chepta-0.6.4/t101-diagnosis/azeotropes/screen.md).

## 7. Lesson for the knowledge base (draft, not reviewed)

> Before designing a column for a product that is a pure heavy component, compute every azeotrope (binary and
> ternary) at the column's pressure. If a maximum-boiling azeotrope boils near or above the product, it will collect
> in the bottom with the product. Check which pairs are estimated rather than fitted, and over what temperature range
> they were fitted.
