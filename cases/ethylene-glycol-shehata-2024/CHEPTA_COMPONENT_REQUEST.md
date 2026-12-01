# Component request to CHEPTA: what the ethylene glycol plant needs that chepta 0.6.3 lacks

From CHEPTA-Lab (case cases/ethylene-glycol-shehata-2024: Shehata, Nady, Gad et al., *Sci. Rep.* 14, 28375, 2024),
written by an AI session on 2026-11-27/28 for CHEPTA's coordinator. Draft; not checked by a person. Lab adds none of
this as its own data (the maintainer, 2026-11-27: CHEPTA owns its components). Every number below is copied from the
named source with its locator; Lab's arithmetic is marked **derived**. Sources are evidence: CHEPTA's own data rules
(docs/DATA_RULES.md there) decide what to take.

Plant range: 0.8 to 203 C (274 to 476 K), 10 to 3534 kPa. TEG is a heavy by-product (0.08 mol % of the reactor
outlet; 44 mol % of the heavy product, 20.43 kmol/h, Table 3); it meets the vacuum columns at 13 to 20 kPa, about 420
to 465 K.

## 1. Triethylene glycol (TEG): the missing component

Identity: triethylene glycol, 2,2'-(ethylenedioxy)diethanol, HOCH2CH2OCH2CH2OCH2CH2OH, C6H14O4, CAS 112-27-6.

### 1.1 Values from the ChemSep v8.3 pure-component database (the chain CHEPTA already uses for DEG)

Source: Kooijman and Taylor, ChemSep v8.3 pure-component database, chemsep1.xml (2021), compound "Triethylene
glycol", LibraryIndex 1203; **Artistic License 2.0** (header of the file). Copy read: the one distributed with DWSIM,
https://github.com/DanWBR/dwsim, DWSIM.Thermodynamics/Assets/Databases/chemsep1.xml (branch windows, fetched
2026-11-27). ChemSep units as printed; ChemSep equation numbers (101, 105, 106 are the DIPPR forms CHEPTA evaluates;
16 is ChemSep's Y = A + exp(B/T + C + D T + E T^2)).

| Property | ChemSep value or coefficients | Units | Range (K) |
|---|---|---|---|
| Molecular weight | 150.173 | kg/kmol | |
| Critical temperature, pressure, volume, Zc | 769.5; 3,320,000; 0.443; 0.23 | K; Pa; m3/kmol; - | |
| Acentric factor | 0.755952 | - | |
| Normal boiling point | 561.5 | K | |
| Melting point = triple point | 265.95 (triple-point pressure 0.000327262 Pa) | K | |
| Vapour pressure, eq. 101 | A -148.0973, B -1446.895, C 26.95817, D -2.66538e-05, E 2 | Pa | 265.95-769.5 |
| Liquid density, eq. 105 | A 0.60697, B 0.26444, C 769.5, D 0.24805 | kmol/m3 | 265.95-769.5 |
| Heat of vaporization, eq. 106 | A 1.392895e8, B 1.422819, C -1.625802, D 1.207667, E -0.563316 | J/kmol | 265.95-769.5 |
| Liquid heat capacity, eq. 16 | A 234210, B -89.741, C 10.328, D 0.0058089, E -3.0565e-06 | J/kmol/K | 265.79-666.48 |
| Ideal-gas heat capacity, eq. 16 | A 88442, B -417.2, C 12.845, D 0.00037163, E -1.3999e-07 | J/kmol/K | 265.95-1500 |
| Liquid viscosity, eq. 101 | A -354.9911, B 16471.68, C 54.55389, D -0.0481353, E 1 | Pa s | 265.95-769.5 |
| Vapour viscosity, eq. 102 | A 8.2508e-08, B 0.8077, C 134.01, D -6653.4 | Pa s | 265.8-1000 |
| Liquid thermal conductivity, eq. 16 | A -0.089806, B 0.43077, C -1.6802, D 0.0024003, E -3.3612e-06 | W/m/K | 265.95-666.48 |
| Vapour thermal conductivity, eq. 102 | A 4.8035e-06, B 1.4025, C 164.43, D 15114 | W/m/K | 199.82-1000 |
| Surface tension, eq. 16 | A -0.053881, B -24.705, C -1.9439, D -0.00084717, E -3.9189e-07 | N/m | 293.15-548.15 |
| IG heat and Gibbs energy of formation (298.15 K) | -7.251e8; -4.86e8 | J/kmol | |
| IG absolute entropy | 556,500 | J/kmol/K | |
| Heat of fusion at the melting point | 1.82e7 | J/kmol | |
| UNIQUAC r, q | 6.5342, 6.12 | - | |
| Modified UNIFAC (Dortmund) groups | three groups, counts 4, 2, 2 (ChemSep's group numbers 4, 2, 2... as listed under ModifiedUnifac) | - | |

Notes for CHEPTA:

- **The eq. 101 vapour pressure stops rising before Tc**: d ln P/dT changes sign near 735 K (derived from the
  coefficients). In chepta 0.6.3, with these coefficients as a user record, a P + VF flash of the evaporator and a
  saturated-liquid feed were refused, because the temperature bracket reaches 775 K, where the continuation above
  Tc is refused (Lab's runs before the stop, folder before-rule-a-stop, runs a01 and b01; not results). DEG's record
  ends at 0.95 Tc for the same kind of reason (CHEPTA's own note in components.json). A range ending near 0.95 Tc
  (731 K), or a vapour pressure fitted on the measured data below, would avoid it.
- **Modified UNIFAC 2.0 groups**: Lab's assignment from the structure is 4 CH2 (subgroup 2), 2 OH (P) (subgroup 14),
  2 CH2O (subgroup 25), following CHEPTA's own DEG (3 CH2, 2 OH (P), 1 CH2O); its atoms close against C6H14O4. To be
  checked against DDBST's published assignment as CHEPTA does.
- Heat of reaction: the plant forms TEG by EO + DEG -> TEG (Eq. 7, p.6). With ChemSep's IG heats of formation the
  reaction heat is -725.1 - (-546.4) - (-52.63) = -126.07 kJ/mol, ideal gas, 298.15 K (derived; DEG and EO values as in
  CHEPTA 0.6.3's components.json).

### 1.2 Independent open data to check or fit the records against

| Property | Data | Source and locator | Licence |
|---|---|---|---|
| Vapour pressure | 480.39 K 10.0 kPa; 500.97 K 20.0 kPa; 524.64 K 40.0 kPa | Yang, Sun, Qin, Feng et al., J. Chem. Eng. Data 59 (2014) 1273-1280, doi:10.1021/je401020e; NIST TRC ThermoML Archive, data set 11 | NIST open licence (https://www.nist.gov/open/license) |
| Vapour pressure (ebulliometry) | 535.65 K 53.33 kPa; 543.87 K 66.66; 551.33 K 79.99; 559.01 K 95.99 | Fluid Phase Equilib. (2015), doi:10.1016/j.fluid.2015.07.030 ("Experimental isobaric VLE at sub-atmospheric and local atmospheric pressures ... water + triethylene glycol"); ThermoML data set 1 | NIST open licence |
| Vapour pressure | Antoine log10(P/bar) = 6.7568 - 3715.222/(T - 1.299), 387-551.4 K (Stull 1947) | NIST Chemistry WebBook, SRD 69, TEG (C112276), phase-change data | free to read |
| Normal boiling point | 545 F at 760 mmHg (558.15 K) | NOAA CAMEO Chemicals, triethylene glycol (NTP, 1992), https://cameochemicals.noaa.gov/chemical/9148 | US government |
| Heat of vaporization | 72.2 (440 K), 68.5 (480 K), 64.6 (520 K), 60.8 (560 K) kJ/mol, +-0.3-0.5 | NIST WebBook: Steele, Chirico et al. 2002 (ebulliometry, 442-562 K) | free to read |
| Liquid density | 1120.7 kg/m3 at 298.15 K | Yang et al. 2014, ThermoML data set 9 | NIST open licence |
| Liquid density | 1123.12, 1119.01, 1114.79, 1110.81, 1106.70 kg/m3 at 293.15-313.15 K (5 K steps), 95.99 kPa | Fluid Phase Equilib. 2015, ThermoML data set 0 | NIST open licence |
| Liquid heat capacity | 327.6 J/mol/K (298 K; 273-533 K measured); 333.7 J/mol/K (298 K) | NIST WebBook: Stephens and Tamplin, J. Chem. Eng. Data 24 (1979) 81; Zaripov 1982 | free to read |
| Critical constants | Tc 797 K (Nikitin, Pavlov et al. 1995), 713 K (Stephens and Tamplin 1979); Pc 33.0 bar | NIST WebBook | free to read |

What Lab saw when it evaluated the ChemSep coefficients in chepta 0.6.3 before the stop (for orientation only;
folder before-rule-a-stop/property-data/check-properties-chepta-0.6.3.json): vapour pressure -1.5 to +4.4 % from Yang
2014 and +5.4 to +6.3 % from the 2015 set; normal boiling point 558.96 K; heat of vaporization -0.7 to -3.2 % from
Steele 2002; density -0.12 % at 298.15 K; liquid heat capacity +1.2 / -0.6 % at 298.15 K.

Searched and not usable: manufacturers' data sheets with TEG property tables (Dow, MEGlobal, Shell): none could be
read openly (a Union Carbide booklet is on scribd, not read); DDBST: TEG only in the paid service.

## 2. Pairs with TEG

| Pair | What exists | Source and locator | Licence |
|---|---|---|---|
| water + TEG | 51 T-x points at 50, 70 and 100 kPa | Chouireb et al., "Measurement and modeling of isobaric VLE of water + glycols", J. Chem. Eng. Data 63 (2018) 2394-2401, doi:10.1021/acs.jced.7b00945; ThermoML data set 5 | NIST open licence |
| water + TEG | T-x-y at 53.33, 66.66, 79.99, 95.99 kPa (60 points with the pure ends) | Fluid Phase Equilib. 2015, doi:10.1016/j.fluid.2015.07.030; ThermoML data sets 6 (T) and 7 (y) | NIST open licence |
| water + TEG | 18 T-x-y at 85 kPa | Mostafazadeh, Rahimpour, Shariati, J. Chem. Eng. Data 54 (2009) 876-881, doi:10.1021/je800675u; ThermoML data sets 0 and 1 | NIST open licence |
| DEG + TEG | 38 T-x-y at 10, 20, 40 kPa | Yang et al. 2014 (as above), ThermoML data sets 18 (T) and 19 (y) | NIST open licence |
| MEG + TEG | no open data found | - | - |
| EO + TEG | no open data found | - | - |

The three water + TEG sets do not agree at the TEG-rich end: at x_water about 0.33 the 2009 set gives 404 K at 85 kPa,
against 421 K at 79.99 kPa (2015) and 410.8 K at 70 kPa (2018); the 2009 set lies 15 K and more below the other two
there. Lab's reading: the 2015 and 2018 sets agree, the 2009 set is the outlier.

For orientation (before the stop, not results): Modified UNIFAC 2.0 with the groups of section 1.1 reproduced DEG + TEG
within 1.1 K (AAD, max 2.0 K), but missed water + TEG by 8-28 K (AAD); a Wilson fit to the 2015 and 2018 sets reached
rms 2.6 K (max 14.9 K at x_water 0.05). So DEG + TEG may stay an estimate; water + TEG needs a fit. The plant's TEG is a
trace in the water section, so water + TEG matters little to the plant's balance.

The extracted points are in property-data/measured-vle-thermoml.json (extractor property-data/thermoml_extract.py).

## 3. Ethylene oxide: what else the plant meets

**3.1 EO above its critical temperature in a liquid (chepta 0.6.3).** CHEPTA refuses a liquid that contains EO above
468.92 K under the activity models: "Ethylene oxide: no heat of vaporization at 472.15 K, at or above its critical
temperature (468.92 K): there is no liquid there (its record covers 160.65-445.47 K)". The liquid enthalpy uses the
liquid heat-capacity record (to 416.98 K) and beyond it the heat of vaporization, which ends at Tc. The plant has EO
dissolved (1.6 mol %) in water-glycol liquid at 199-203 C (472-476 K): the reactor outlet, the feed heater outlet
and the first evaporator (Fig. 5). The Henry route (proposal 0017) covers ten light gases in pure water only. No open
liquid heat capacity of EO above Tc exists (ChemSep's ends at 285 K). Peng-Robinson carries EO there but misplaces the
glycols (pure MEG boils at 459.1 K in PR against 470.3 K from CHEPTA's record). **What would help**: a dissolved
supercritical solute in an activity-model liquid (a Henry component in a mixed solvent, or a stated continuation of
the solute's partial enthalpy). Without it Lab's substitute is to run those blocks at 195 C (468.15 K), with the first
effect's pressure lowered from 1600 kPa so that it boils there; the maintainer asked for a brief check only (2026-11-27,
item f).

**3.2 EO + water.** chepta 0.6.3 has a ChemSep Wilson set (databank) and no NRTL set; under NRTL it estimates the pair
from Modified UNIFAC 2.0. Measured data to judge either: Schilk and Hurd 1957 (Shell report 240-57), as quoted by
Huang, Merker, Heilig, Hasse, Vrabec, "Molecular modeling and simulation of VLE of ethylene oxide, ethylene glycol and
water as well as their binary mixtures", Ind. Eng. Chem. Res. 51 (2012), doi:10.1021/ie300248z, Table 7, column p_exp
(read in the authors' copy, Univ. Paderborn):

| T (K) | x_EO | p_exp (MPa) |
|---|---|---|
| 330.65 | 0.800 | 0.44 |
| 334.35 | 0.300 | 0.44 |
| 338.75 | 0.200 | 0.44 |
| 350.95 | 0.100 | 0.44 |
| 368.35 | 0.050 | 0.44 |
| 390.85 | 0.020 | 0.44 |
| 370.00 | 0.048 | 0.44 |
| 350.00 | 0.06 | 0.31 |
| 370.00 | 0.03 | 0.31 |

No published NRTL parameters for EO + water were found (search of the web, OpenAlex, ThermoML; DDBST free pages have
no such set). Huang et al. state that EO reacts with water almost immediately, so measurements are few. Lab's check in
chepta 0.6.3 before the stop (CHEPTA's own pairs, TEG not involved; for orientation): ChemSep Wilson AAD 1.8 K in
bubble temperature at 0.44 MPa and 3.3 % in pressure at the 0.31 MPa points; the NRTL estimate AAD 6.8 K and -20 %,
and it predicts **two liquids at 283.66 K (x_water 0.23-0.475)**, against the fact that EO and water are miscible
(PubChem CID 6354, Solubility: "Miscible with water", NTP 1992). **Estimate with Modified UNIFAC 2.0 acceptable** for
the maintainer (2026-11-27) as a pair parameter; the false split is the one thing to look at, perhaps by fitting an
NRTL set to the points above.

**3.3 EO + MEG.** No set in chepta 0.6.3 (estimated). Measured: Di Serio, Tesser, Dimiccoli, Santacesaria, Ind. Eng.
Chem. Res. 41 (2002) 5196, as quoted by Huang et al. 2012, Table 7: 360.15 K, x_EO 0.075 and 0.13: 0.22 and 0.34 MPa;
378.15 K, x_EO 0.051 and 0.10: 0.21 and 0.38 MPa. The estimate (NRTL or Wilson) was about -33 % in pressure at these
points (before the stop, orientation only). Not a blocker (estimate acceptable).

**3.4 EO + DEG.** No set, no open data found; estimate acceptable.

## 4. Summary for CHEPTA's coordinator

| # | Item | Blocks the plant (rule A)? | Data in this file |
|---|---|---|---|
| 1 | TEG as a component, with vapour pressure, liquid density, heat of vaporization, liquid and ideal-gas heat capacity, critical constants, formation enthalpy, Modified UNIFAC 2.0 groups | **yes** | 1.1 (ChemSep), 1.2 (checks) |
| 2 | water + TEG pair | no (an estimate exists once TEG has groups), but the estimate misses data by 8-28 K | 2 |
| 3 | DEG + TEG, MEG + TEG, EO + TEG pairs | no (estimate acceptable) | 2 |
| 4 | EO in a liquid above 468.92 K | no by rule A (a property limit, with a stated substitute for the maintainer), but it moves three blocks off the paper's temperatures | 3.1 |
| 5 | EO + water NRTL (false two-liquid estimate), EO + MEG, EO + DEG | no (estimate acceptable) | 3.2-3.4 |
