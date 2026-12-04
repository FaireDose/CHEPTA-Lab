#!/usr/bin/env python3
"""Append the chepta 0.6.4 run rows of the butyl acetate case to dataset/records/butyl-acetate-al-rabiah-2022.json
(proposal 0003; append-only: a row that already exists is left as it is). Then: python scripts/kb.py index.

Every number in a row comes from a kept run in results-chepta-0.6.4/ (named in outcome.run_ids) or from Table 7 of
Al-Rabiah et al. 2022; it is repeated in the row's limits or plain.note, as scripts/kb.py check asks.
Written by an AI session (Claude) on 2026-12-04; draft, not reviewed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REC = ROOT / "dataset/records/butyl-acetate-al-rabiah-2022.json"
CASE = "butyl-acetate-al-rabiah-2022"
RUNS = f"cases/{CASE}/results-chepta-0.6.4/"
ENGINE = "chepta@0.6.4"
DRAFT = "Draft, written by an AI session from the case's chepta 0.6.4 runs (2026-12-04); not reviewed."
ALL5 = ["1-butanol", "acetic-acid", "n-butyl-acetate", "water", "bdo"]


def row(rid, ev, problem, level, op, comps, beh, cond, status, basis, runs, plain, obstacle, mechanism, operation,
        expected, limits, symptom=None, informed=None, rationale="lab_inference", alternatives=None):
    keys = {"record_status": "draft", "kind": "case-decision", "problem_id": problem, "level": level, "operation_type": op}
    if symptom:
        keys["symptom"] = symptom
    keys.update({"components": comps, "behaviours": beh, "conditions": cond,
                 "outcome": {"status": status, "basis": basis, "run_ids": [RUNS + r for r in runs], "engine": ENGINE if basis == "chepta_run" else None},
                 "plain": plain})
    if len(plain.get("note", "")) > 290:
        limits = ["Numbers: " + plain["note"]] + limits
        plain = dict(plain, note="Numbers and their runs: see this row's limits (Numbers) and the case's COMPARISON.md.")
        keys["plain"] = plain
    if informed:
        keys["informed_by"] = informed
    return {"id": f"{CASE}.{rid}", "evidence_ids": [f"{CASE}.{e}" for e in ev], "keys": keys, "obstacle": obstacle,
            "mechanism": mechanism, "operation": operation, "expected_change": expected, "alternatives": alternatives or [],
            "limits": limits + [DRAFT], "verification_required": [], "rationale_classification": rationale, "legacy_origin": None}


ROWS = [
    row("run-t101-ester-column-boundary-064", ["ev-ester-column"], "sep-ester-from-close-boiling-acid-alcohol", "separation", "distillation",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water"], ["azeotrope-heterogeneous", "associating-acid-vapour", "close-boiling"],
        ["unit-alone", "chepta-reactor-outlet-feed", "nrtl", "three-pairs-estimated", "20-to-80-stages", "reflux-0.3-to-6", "101-to-500-kpa"],
        "failed", "chepta_run",
        ["b02-t101-N20-fs10-P324", "b03-t101-N20-fs10-R3.0-B101", "b05-t101-N60-fs45-R6.0-B101", "b06-t101-N40-fs20-R2-P500",
         "b04-diag-aabuoh-ideal-t101-N80-fs20-R6.0-B101", "b07-uniquac-t101-N40-fs20-R2-B101", "p05-s5-dew", "p08-acet-1-bu-x0.6"],
        {"title": "T-101 cannot send the water and acid overhead with the ester at the bottom in CHEPTA's NRTL or UNIQUAC",
         "when": "The reactor outlet (water, butanol, acid, ester) is split in one column into a vapour top with all the water and acid and an ester bottoms, as Al-Rabiah et al. 2022 draw it.",
         "do": "Expect a pinch: every setting tried left about half the ester in the top. Look for another sequence (a decanter on an ester-water-butanol top, or acid removed first) before tuning this column.",
         "why": "In CHEPTA the water carries the ester up (K of ester above that of the acid at the top composition of Al-Rabiah et al. 2022), and the estimated acid + butanol pair makes a maximum-boiling azeotrope; with that pair ideal the ester still goes up.",
         "check": "Bottoms always near 15 butanol, 34 acid, 52 ester kmol/h at 101 kPa bottoms flow; Al-Rabiah et al. 2022 have 99.9 ester in the bottoms.",
         "note": "Runs b02-b07: 20-80 stages, reflux 0.3-6, 101.325-500 kPa, bottoms 101.0 kmol/h; bottoms about 15 butanol, 34 acid, 52 ester kmol/h (439.6 K at 324 kPa) in every NRTL run. p05-s5-dew: at the paper's stream 5, K ester 0.65, K acid 0.51. p08: acid + butanol maximum near x(acid) 0.6, 437.9 K at 324 kPa. Paper: stream 6, 99.9 ester (Table 7)."},
        "A heterogeneous ester-water azeotrope and a close-boiling acid-ester pair in one column.",
        "Water raises the ester's volatility above the acid's at the top; the acid + butanol estimate adds a saddle.",
        "Rigorous column, partial condenser, purity and flow specifications, scans of stages, feed stage, reflux and pressure.",
        "The paper's split; not reached.",
        ["Every NRTL setting: bottoms near 15 butanol, 34 acid, 52 ester kmol/h; the purity specification ran out of 600 s (best x ester 0.579).",
         "With the acid + butanol pair ideal (user data, diagnostic only) and 80 stages, reflux 6: 75.8 of 100.8 ester in the bottoms. UNIQUAC: 44.0.",
         "Property difference with the paper's Aspen NRTL, not a CHEPTA defect: no capability request for the column."],
        symptom="purity-short",
        informed=[{"row": "butyl-acetate-al-rabiah-2022.plan-ester-column-purity-spec", "helped": "no", "note": "The purity specification ran out of time; engine specifications showed the pinch in seconds."},
                  {"row": "butyl-acetate-al-rabiah-2022.paper-ester-bottoms-at-pressure", "helped": "partly", "note": "Pressure from 101 to 500 kPa moves the pinch only slightly (runs b06)."}],
        alternatives=["a decanter on a heterogeneous ester-water-butanol top (design variant, not run)", "acid + butanol pair fitted to open data (capability request)"]),

    row("run-t102-extractive-bdo-064", ["ev-extractive"], "sep-alcohol-water-azeotrope-heavy-solvent", "separation", "extractive-distillation",
        ALL5, ["azeotrope-heterogeneous", "two-liquid-phases", "associating-acid-vapour"],
        ["unit-alone-then-solvent-loop", "paper-stream-5-feed", "nrtl", "solvent-303-k", "40-stages", "solvent-stage-4", "feed-stage-30", "reflux-0.3", "phases-vll"],
        "worked", "chepta_run",
        ["b16-t102-paper5-R0.5-VLL", "b17-t102-paper5-R0.5-solv4-D100.4", "b19-t102-paper5-N29-fs14-R0.5-D100.9", "b20-t102-paper5-N40-fs30-R0.3-D100.9",
         "b20-t102-paper5-N60-fs45-R0.3-D100.9", "c01d-solvent-loop-B439.95", "p11-w0.77-solv0.7"],
        {"title": "1,4-Butanediol breaks the butanol-water azeotrope in CHEPTA, with more stages and lower reflux than Al-Rabiah et al. 2022",
         "when": "Water must leave a butanol-acid-water vapour as nearly pure water, with 1,4-butanediol fed near the top.",
         "do": "Feed the cold solvent a few stages below the condenser, keep the reflux low, allow two liquids on the stages, and give the extractive section more stages than the 29 of Al-Rabiah et al. 2022.",
         "why": "The solvent raises the water's relative volatility over butanol to about 2; more reflux dilutes the solvent and sends butanol up.",
         "check": "Wastewater 0.982 water against 0.995 in Al-Rabiah et al. 2022: the ester goes up with the water; butanol 0.931 kmol/h in it.",
         "note": "p11: alpha(water/butanol) 1.6-2.1 with 0.5-0.8 bdo at 142 kPa. b16: reflux 0.3-5, butanol in the top 2.2 to 9.3 kmol/h. b19: 29 stages give 3.2 butanol; b20: 40 stages 0.93, 60 stages 0.49. c01d: wastewater 99.067 water, 0.931 butanol, 0.899 ester of 100.9; 0.982 water mole fraction (published 0.995); bottoms 476.2 K (paper 462.6). Paper: Table 7 stream 10 (99.9 water, 0.1 butanol, 0.4 bdo), 29 stages (p.12)."},
        "A heterogeneous butanol-water azeotrope in T-101's top.",
        "A heavy polar solvent that holds butanol in the liquid.",
        "Rigorous extractive column, solvent on stage 4, the vapour feed on 30, reflux 0.3, distillate 100.9 kmol/h, two liquids allowed.",
        "Water overhead, butanol and acid to the solvent recovery column.",
        ["Paper's settings not reached: 29 stages, solvent on stage 2 left 3.2 kmol/h butanol overhead; 40 stages needed for 0.93.",
         "Butanol + water would split in the condenser (two liquids on stage 1): with phases VL the column is refused (PHASE_SPLIT).",
         "Runs b10-b14 had the two feeds on swapped stages (Lab's error: feed_stage follows the order of the inlet streams); kept, not used."],
        symptom="purity-short",
        informed=[{"row": "al-rabiah-2022.butanediol-circulation-ratio", "helped": "yes", "note": "The paper's 440 kmol/h kept; 900 kmol/h changed nothing (b14)."},
                  {"row": "blahusiak-2018-separation-selection.solvent-boiling-gap-and-selectivity", "helped": "yes", "note": "The solvent boils far above the mixture; T-103 recovers it with no azeotrope (b21)."},
                  {"row": "butyl-acetate-al-rabiah-2022.plan-extractive-solvent-scan", "helped": "partly", "note": "The solvent flow did not matter; the stage count and reflux did."}]),

    row("run-t103-solvent-loop-064", ["ev-recycles"], "plant-solvent-recycle-hot-bottoms", "plant", "recycle",
        ALL5, ["recycle-loop", "component-without-exit", "purge-and-make-up"],
        ["solvent-loop", "paper-stream-5-feed", "t103-20-stages", "t103-reflux-2", "142-kpa", "direct-substitution", "tolerance-1e-5"],
        "worked", "chepta_run",
        ["b21-t103-N20-fs8-R2.0", "c01b-solvent-loop-direct-mk0.07", "c01d-solvent-loop-B439.95", "c01-solvent-loop-g14"],
        {"title": "Close the solvent loop with the recovery column's bottoms flow fixed, not its distillate",
         "when": "A solvent loop where a trace of acid can stay with the solvent and has no other exit.",
         "do": "Fix the recovery column's bottoms at the solvent circulation, so its distillate takes whatever acid and surplus solvent build up; start the solvent tear from the published stream table.",
         "why": "With the distillate fixed the acid accumulated and CHEPTA's balance check said the answer was not a steady state.",
         "check": "Solvent loop balanced within CHEPTA's limit; solvent 511.8 K (512.2 published), recycle 84.87 kmol/h (85.7 published), E-102 within 3.8 % of the derived duty.",
         "note": "c01: no tear guess, T-102 refused (no solvent). c01b: distillate fixed 84.824, acid 0.044 kmol/h short of balance (BALANCE warning). c01d: T-103 bottoms 439.95, make-up 0.07, 33 s, balanced; 13 at 511.8 K; 12 84.87 kmol/h; E-102 -5911 kW against -6143 derived (3.8 %); 13 at 511.8 K (512.2 published), 12 84.87 (85.7). Paper: Table 7 streams 12, 13 (85.7 kmol/h, 512.2 K)."},
        "Acid circulating with the solvent.",
        "A column specification that lets the trace leave.",
        "T-103 20 stages, feed 8, reflux 2, bottoms 439.95 kmol/h; make-up fixed 0.07 kmol/h; direct substitution.",
        "A balanced steady state.",
        ["The make-up equals the measured losses (0.07 kmol/h) instead of the paper's 0.4: CHEPTA's wastewater holds 0.001 bdo, not 0.4.",
         "T-103 at one pressure (142 kPa); the paper's 132/142 kPa are not both modelled."],
        symptom="recycle-drift",
        informed=[{"row": "andreasen-2022-dwsim-evaluation.recycle-tolerance-per-component", "helped": "yes", "note": "CHEPTA's per-component balance warning caught the acid that the tear tolerance hid (c01b)."},
                  {"row": "ethyl-acetate-piotrowski-2021.lesson-tighten-tolerance-from-saved-answer", "helped": "yes", "note": "c01d started from c01b's answer at a tighter tolerance."}]),

    row("run-kinetic-reactor-064", ["ev-reactor"], "rxn-butanol-esterification-fixed-bed", "reaction", "pfr",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water"], ["equilibrium-limited-reaction", "exothermic-reaction"],
        ["variant", "paper-kinetics-eqs-13-15", "basis-assumed-kmol-m3-s", "41-m3", "2.5-m", "363-k", "isothermal"],
        "worked", "chepta_run", ["d01-kinetic-pfr-kmolm3-s", "d01-kinetic-pfr-molL-min", "b01-reactor-section"],
        {"title": "The kinetics of Al-Rabiah et al. 2022 stop at their own equilibrium, 68.92 % butanol conversion, not 69.8 %",
         "when": "The fixed bed is run with the published rate law instead of the conversion its table implies.",
         "do": "Use the kinetic reactor as a check: it reaches its equilibrium within about half the bed; keep the imposed conversion for the reproduction.",
         "why": "The forward and backward constants give an equilibrium constant near 5.0 at 363 K; the stream table is slightly past it.",
         "check": "Extent 98.625 kmol/h (68.92 %) against 99.9 (69.81 %) in the stream table.",
         "note": "d01 (basis kmol/m3 and kmol/(m3 s), assumed: the paper prints no units): conversion 0.6892 (68.92 %; expected 68.9 %, kF/kB = 5.0 at 363 K; stream table 69.81 %, extent 99.9) reached at about 1.3 m of 2.5 m; extent 98.625. With mol/L and mol/(L min): 0.2156 at 2.5 m (too slow for the paper's ~2.5 m). Imposed run b01: 0.698113, R-101 duty +810 kW at 363 K. Paper: Eqs. 13-15, Table 6 (41 m3), p.11 (69.8 %, ~2.5 m)."},
        "Equilibrium-limited esterification.", "Reversible second-order rate law.", "Isothermal plug flow, 41 m3 as one 2.5 m bed.",
        "Conversion at the kinetics' equilibrium.",
        ["The rate law's units are not printed; the per-second basis is Lab's assumption, supported only by the paper's bed length.",
         "Not tuned towards 69.8 % (decision d)."],
        informed=[{"row": "butyl-acetate-al-rabiah-2022.plan-reactor-imposed-then-kinetic", "helped": "yes", "note": "The plan's expectation (68.9 %) was met."}]),

    row("design-no-decanter-064", ["ev-ester-column"], "sep-ester-from-close-boiling-acid-alcohol", "separation", "decanter",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water"], ["two-liquid-phases", "associating-acid-vapour"],
        ["rule-c", "paper-stream-5", "284-kpa", "313-to-353-k"],
        "worked", "chepta_run", ["p05-s5-liquid-T313", "p05-s5-liquid-T333", "p05-s5-liquid-T353"],
        {"title": "Why no decanter on the first column's top: with the acid in it, the condensed top is one liquid",
         "when": "The first column of Al-Rabiah et al. 2022 sends water, butanol and acid overhead; their reactive distillation route uses a decanter.",
         "do": "A decanter does not help on this top; it would need the acid removed first.",
         "why": "The acid acts as a co-solvent for butanol and water.",
         "check": "Condensed stream 5 at 313-353 K: one liquid in CHEPTA.",
         "note": "p05: Table 7 stream 5 (43.1 butanol, 41.8 acid, 0.9 ester, 99.9 water kmol/h) condensed at 313.15, 333.15, 353.15 K and 284 kPa: one liquid. The paper does not state this reason (unresolved in the README's rule C table)."},
        "No decanter in the conventional route.", "Acid as co-solvent.", "Flash of the condensed top.", "The reason, from CHEPTA.",
        ["Lab's inference from CHEPTA's NRTL, not stated by the authors."]),

    row("design-reactor-pressure-064", ["ev-reactor"], "rxn-butanol-esterification-fixed-bed", "reaction", "pfr",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water"], ["equilibrium-limited-reaction"],
        ["rule-c", "363-k", "paper-streams-3-4"],
        "worked", "chepta_run", ["p06b-s3-363-P20", "p06b-s3-363-P30", "p06-s4-bubbleP-363"],
        {"title": "Why 284 kPa in the reactor: not to keep it liquid; the pressure serves the first column",
         "when": "The liquid fixed bed at 363 K is fed at 284 kPa.",
         "do": "Set the reactor pressure by what follows: the first column runs at 284-324 kPa, so one pump before the reactor serves both.",
         "why": "The reactor feed boils below 30 kPa and the outlet near 89.99 kPa at 363 K.",
         "check": "Bubble pressures in CHEPTA: feed between 20 and 30 kPa, outlet 89.99 kPa.",
         "note": "p06b: stream 3 at 363 K is vapour at 20 kPa and liquid at 30 kPa; p06-s4: stream 4 bubble pressure 89.99 kPa at 363.3 K. Paper: Table 6, 284 kPa; T-101 streams 5 and 6 at 284 and 324 kPa (Table 7). The VF flash at 363 K was refused (p06; capability request 1)."},
        "Reactor pressure not explained.", "Bubble pressure far below.", "Flashes of streams 3 and 4.", "The reason, from CHEPTA.",
        ["Lab's inference; the authors give no reason."]),

    row("design-cooled-solvent-064", ["ev-extractive"], "sep-alcohol-water-azeotrope-heavy-solvent", "separation", "extractive-distillation",
        ALL5, ["azeotrope-heterogeneous", "heat-recovery-potential"],
        ["rule-c", "variant-b", "solvent-507-k", "paper-stream-5-feed", "40-stages"],
        "worked", "chepta_run", ["d03-t102-hot-R0.3", "d03-t102-hot-R1.0", "d03-t102-hot-R2.0", "d02-hot-solvent-loop", "c01d-solvent-loop-B439.95"],
        {"title": "Why the solvent is cooled before the extractive column: hot solvent hardly separates",
         "when": "The recovered 1,4-butanediol leaves its column near 511.8 K and could be fed hot.",
         "do": "Cool it, as Al-Rabiah et al. 2022 draw it; its heat is worth recovering elsewhere.",
         "why": "Hot solvent vaporises the extractive section's liquid; the column hardly boils up and butanol goes overhead.",
         "check": "Hot solvent: 19.0 kmol/h butanol in the wastewater, converged only at reflux 2; cooled: 0.931.",
         "note": "d03 (solvent 507 K, the printed stream 9): reflux 0.3 and 1 not converged; reflux 2: wastewater 79.5 water, 19.0 butanol; net duty -3023 kW (paper's hot-solvent net, derived: -3246 kW). d02: the loop with hot solvent failed (T-102 at pass 2). c01d (303.2 K): 0.931 butanol; T-103 bottoms 511.8 K. Paper: Figure 11 draws E-102; Table 7 stream 9 at 507.0 K."},
        "Hot or cooled solvent.", "Solvent temperature sets the internal vapour.", "T-102 with the solvent at 507 K.", "The reason, from CHEPTA.",
        ["Lab's inference from CHEPTA; the authors give no reason; the paper's table carries the hot solvent's enthalpy."]),

    row("design-hot-bottoms-steam-064", ["ev-recycles"], "plant-solvent-recycle-hot-bottoms", "plant", "heat-exchange",
        ["bdo", "1-butanol", "acetic-acid"], ["heat-recovery-potential"],
        ["rule-c", "142-kpa", "steam-448-k"],
        "worked", "chepta_run", ["c01d-solvent-loop-B439.95", "p07-s13-bubble"],
        {"title": "The extractive and recovery columns' bottoms are hotter than the medium-pressure steam of Al-Rabiah et al. 2022",
         "when": "Columns T-102 and T-103 boil 1,4-butanediol-rich liquids near atmospheric pressure.",
         "do": "Ask for a hotter utility (high-pressure steam or hot oil) or run T-103 under vacuum; check the reboiler temperature against the utility before sizing.",
         "why": "The solvent boils near 511.86 K at 142 kPa; Al-Rabiah et al. 2022 name steam at 448 K.",
         "check": "CHEPTA: T-102 bottoms 476.2 K, T-103 511.8 K.",
         "note": "c01d: 11 at 476.2 K, 13 at 511.8 K (142 kPa). p07-s13: pure bdo bubble 511.86 K at 142 kPa. Paper: 448 K medium-pressure steam (p.16); 462.6 and 512.2 K (Table 7). A lower T-103 pressure was planned but not run in this task."},
        "Reboiler hotter than the utility.", "Boiling point of the solvent.", "Bottoms temperatures from the closed solvent loop.",
        "A utility question for design.", ["The remedy (a hotter utility or a lower T-103 pressure) was not run in this task: a lead."]),
]


def main():
    d = json.loads(REC.read_text())
    have = {r["id"] for r in d["decisions"]}
    added = [r for r in ROWS if r["id"] not in have]
    d["decisions"] += added
    REC.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    print(f"added {len(added)} rows: {[r['id'] for r in added]}")


if __name__ == "__main__":
    main()
