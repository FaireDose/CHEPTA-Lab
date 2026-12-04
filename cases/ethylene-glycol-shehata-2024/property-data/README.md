# Components, properties and pairs for the ethylene glycol plant (rule A), chepta 0.6.3

Written by an AI session on 2026-11-27/28 (docs/SIMULATION_PRACTICES.md, rule A). Draft; not checked by a person.
Plant range (Fig. 5, Table 3): 0.8 to 203 C, 10 to 3534 kPa.

**The maintainer (2026-11-27): CHEPTA owns its components; Lab does not add TEG as its own user data, and no plant
run starts while TEG is missing from CHEPTA.** What CHEPTA needs, with values, sources and licences, is in
[../CHEPTA_COMPONENT_REQUEST.md](../CHEPTA_COMPONENT_REQUEST.md). Files made before that decision are in
[../before-rule-a-stop/](../before-rule-a-stop/README.md): not valid under rule A, not results.

## Rule A list

| Paper | CHEPTA id | In chepta 0.6.3 | Over the plant's range |
|---|---|---|---|
| water | water | yes | all records (CoolProp / IAPWS-95) |
| EO | ethylene-oxide | yes | records to its critical temperature, 468.92 K (195.77 C): liquid heat capacity to 416.98 K, heat of vaporization to 445.47 K. A liquid with EO above 468.92 K is refused (request item 3) |
| MEG | ethylene-glycol | yes | all; liquid heat capacity to 493.15 K |
| DEG | diethylene-glycol | yes | all (ChemSep v8.3) |
| **TEG** | **none** | **no: blocks the plant** | request item 1 |
| O2, ethylene, CO2 | - | - | left out: 0.0 in every stream of Table 3 |

| Pair | chepta 0.6.3 (NRTL / Wilson) | Open data found | Blocker? |
|---|---|---|---|
| water + MEG | fitted (Kamihama 2012) / fitted | reused (AGENTS.md) | no |
| water + DEG | ChemSep databank / databank | reused | no |
| MEG + DEG | fitted (Yang 2014) / fitted | reused | no |
| EO + water | Modified UNIFAC 2.0 estimate / ChemSep databank | 9 bubble points (Schilk and Hurd 1957, quoted by Huang et al. 2012, Table 7) | no (estimate acceptable, the maintainer); the NRTL estimate predicts a false two-liquid region |
| EO + MEG | estimate / estimate | 4 points (Di Serio et al. 2002, quoted by Huang et al. 2012) | no |
| EO + DEG | estimate / estimate | none found | no |
| TEG + water, MEG, DEG, EO | none until TEG exists | water + TEG: three ThermoML sets; DEG + TEG: Yang 2014 | follows item 1 |

Measured points used: [measured-vle-thermoml.json](measured-vle-thermoml.json), extracted by
[thermoml_extract.py](thermoml_extract.py) from NIST TRC ThermoML Archive files (NIST open licence; downloads kept in
the git-ignored raw_papers/).

## Property method, for the run task after CHEPTA adds TEG (recommendation, not tried as a result)

- Peng-Robinson alone or with MHV1 misplaces the glycols: pure MEG's normal boiling point 459.1 K against 470.3 K from
  CHEPTA's own vapour-pressure record (a property call, not a plant run). An activity model is needed.
- Wilson against NRTL: the glycol pairs are the same fitted sets. For EO + water only Wilson has a databank set;
  under NRTL the pair is estimated, and the estimate predicts two liquids although EO and water are miscible
  (PubChem CID 6354). Recommendation: Wilson for the whole plant (rule E), unless CHEPTA adds a fitted NRTL set.
