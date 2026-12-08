"""Append this task's knowledge-base rows to dataset/records/ethylene-glycol-shehata-2024.json (decisions). Idempotent:
a row whose id exists is replaced only if --replace is given. Numbers come from the kept runs (results/) and the
case's transcriptions; each row's note names them.
  python3 cases/ethylene-glycol-shehata-2024/chepta-0.6.4/kb_rows.py"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
P = ROOT / "dataset" / "records" / "ethylene-glycol-shehata-2024.json"
C = "ethylene-glycol-shehata-2024"
RUN = "cases/ethylene-glycol-shehata-2024/chepta-0.6.4/results/"
ENG = "chepta@0.6.4"
ALL5 = ["diethylene-glycol", "ethylene-glycol", "ethylene-oxide", "triethylene-glycol", "water"]
DRAFT = "Draft, written by an AI worker session (Claude Opus 5.5) on 2026-12-08 on chepta 0.6.4, branch-pinned (stacked on PR #43); not reviewed."


def row(rid, ev, problem, level, op, comps, beh, cond, status, basis, runs, plain, obstacle, mechanism, operation,
        expected, limits, symptom=None, informed_by=None, alternatives=None, rc="lab_inference"):
    keys = {"record_status": "draft", "kind": "case-decision", "problem_id": problem, "level": level, "operation_type": op}
    if symptom:
        keys["symptom"] = symptom
    keys.update({"components": comps, "behaviours": beh, "conditions": cond,
                 "outcome": {"status": status, "basis": basis, "run_ids": [RUN + r for r in runs], "engine": ENG if runs else None}})
    if informed_by:
        keys["informed_by"] = informed_by
    keys["plain"] = plain
    for f in ("title", "when", "do", "why", "check", "result"):
        if f in plain:
            plain[f] = plain[f].replace("the paper's", "Shehata et al. 2024's").replace("The paper's", "Shehata et al. 2024's")
    vals = " ".join(plain.get(f, "") for f in ("title", "when", "do", "why", "check", "result"))
    limits = limits + ["Values in the plain text, as computed or read for this row (the kept chepta 0.6.4 runs in outcome.run_ids; the paper's from Table 3, Table 8, Fig. 5 and the text as named in plain.note; Lab's derivations marked so): " + vals]
    return {"id": f"{C}.{rid}", "evidence_ids": [f"{C}.{e}" for e in ev], "keys": keys, "obstacle": obstacle,
            "mechanism": mechanism, "operation": operation, "expected_change": expected,
            "alternatives": alternatives or [], "limits": limits + [DRAFT], "verification_required": [],
            "rationale_classification": rc, "legacy_origin": None}


ROWS = [
    row("rule-a-teg-released-064", ["ev-glycol-column"], "sep-glycol-homologues-heat-sensitive", "separation", "process-route",
        ALL5, ["side-products"], ["chepta-0.6.4", "wilson", "rule-a"], "worked", "chepta_run",
        ["a04-reactor-195C", "e04-evap-section-ds"],
        {"title": "Rule A met on chepta 0.6.4: triethylene glycol is released; five glycol and oxide pairs are estimated",
         "when": "A plant needs a heavy side product (here TEG) that an earlier engine release lacked.",
         "do": "Before any unit, list each component's property records and their temperature ranges, and each pair's set and tier as CHEPTA reports them (qualifications.pairs, estimated_pairs, extrapolations), against every unit's conditions.",
         "why": "Rule A: no plant starts until every component, property and pair is in the pinned engine; pairs may be estimated by CHEPTA's predictive method.",
         "check": "triethylene-glycol in chepta 0.6.4 (ChemSep v8.3 records, vapour pressure 265.95-731.02 K); Wilson pairs: 5 fitted or databank, 5 estimated by Modified UNIFAC 2.0; missing_pairs empty.",
         "result": "No unit stopped by TEG. The limits found are EO above its critical temperature and a P + VF bracket (requests R1, R2).",
         "note": "RULE_A.md in the case; components.json and binaries.json of the npm package chepta@0.6.4."},
        "Triethylene glycol was missing from chepta 0.6.3.", "CHEPTA's released component and pairs.",
        "Rule A table, per unit.", "Unit runs can start.",
        ["MEG + TEG and DEG + TEG are estimated at 470-550 K and 518-550 K and used in the MEG column at 410-463 K (below the estimate's points).",
         "Water + TEG carries CHEPTA's quality warning (AAD 1.47 K)."]),
    row("eo-above-critical-cap-195c", ["ev-reactor"], "rxn-ethylene-oxide-hydration-heavy-glycols", "reaction", "pfr",
        ["ethylene-oxide", "water"], ["hazardous-component"], ["chepta-0.6.4", "wilson", "199-c-3480-kpa", "unit-alone", "paper-inlet"],
        "failed", "chepta_run", ["a03-e100-22-to-3-200C", "a05-reactor-199C"],
        {"title": "A liquid with ethylene oxide above 195.77 C is refused: run the reactor and first effect at 195 C",
         "when": "A unit holds a liquid with dissolved ethylene oxide above its critical temperature (468.92 K) under an activity model.",
         "do": "Run it at 195 C (the maintainer's cap, 2026-12-01) and keep the separation by moving another setting (EVA_1's pressure from 1600 to 1453 kPa).",
         "why": "CHEPTA needs EO's heat of vaporization for the liquid enthalpy and has none at or above its critical temperature.",
         "check": "Exit 2, OUT_OF_RANGE, 'no heat of vaporization at 473.15 K, at or above its critical temperature (468.92 K)'.",
         "result": "Reactor at 195 C reproduces stream 4 (imposed conversions); the effects are matched by their vapour flows.",
         "note": "Runs a03, a05; reduced input chepta-0.6.4/reduced/r2-eo-water-200C.request.json (request R2 in CHEPTA_REQUESTS_0.6.4.md)."},
        "The paper runs E-100's outlet, the reactor and EVA_1 at 199-203 C.", "Temperature cap below EO's critical temperature.",
        "Heater, conversion reactor and flash at 195 C.", "Units solve; settings differ from the paper's by 4-8 K.",
        ["Between 416.98 and 468.92 K EO's liquid heat capacity and heat of vaporization are extrapolated by CHEPTA (reported per run)."],
        symptom="feed-refused"),
    row("bubble-feed-bracket-heavy-listed", ["ev-water-removal"], "sep-water-from-dilute-glycol", "separation", "flash",
        ALL5, ["side-products"], ["chepta-0.6.4", "wilson", "1600-kpa", "unit-alone", "paper-inlet"],
        "failed", "chepta_run", ["a01-eo-feed-bubble-3534", "b02-eva1-VF-P1600", "b04-eva2-VF", "c01-bubble-5", "c01-bubble-6"],
        {"title": "A bubble-point feed or P + VF flash above about 800 kPa is refused when a glycol is listed; give T instead",
         "when": "A feed or flash is specified by pressure and vapour fraction at high pressure, with DEG or TEG in the component list (even at zero flow), under an activity model.",
         "do": "Give the temperature: the fresh EO at 149.5 C (bubble temperature 149.54 C at 3534 kPa); each effect by T or P with a design specification on its vapour flow.",
         "why": "The temperature search reaches 775 K (TEG) or 850 K (DEG), where the heavy component's vapour-pressure equation has no value.",
         "check": "Exit 2, OUT_OF_RANGE, 'its vapour-pressure curve, extrapolated to 775.00 K (critical temperature 769.5 K), has no finite value'. The same request with only EO listed gives 422.69 K.",
         "result": "Worked around; at 400 kPa the P + VF flash works (run b06).",
         "note": "Reduced input chepta-0.6.4/reduced/r1-eo-teg-bubble.request.json and its control r1-control-eo-only; request R1 in CHEPTA_REQUESTS_0.6.4.md."},
        "Specifying a saturated state by P and VF.", "Bracket of the bubble-temperature search.", "Feed and flash.",
        "T-specified units with design specs.", ["Not specific to TEG: reproduces with DEG at 850 K."], symptom="feed-refused"),
    row("effects-set-by-vapour-flow", ["ev-water-removal"], "sep-water-from-dilute-glycol", "separation", "reactor-evaporator",
        ALL5, ["dilute-product", "heat-recovery-potential"], ["chepta-0.6.4", "wilson", "shehata-2024-direct-hydration", "section"],
        "worked", "chepta_run", ["b03-eva2-T175C", "b05-eva3-T150C", "c03-tp-6", "c04-tp-6-noEO", "e04-evap-section-ds"],
        {"title": "Evaporator effects: specify each by its vapour flow, not the paper's temperature; dissolved EO sets the vapour",
         "when": "A train of flash effects on a water-glycol liquid with a little dissolved ethylene oxide is compared with a published simulation.",
         "do": "Give each effect the paper's vapour flow (by difference from the liquid streams) with a design spec on its free setting; compare temperatures and duties afterwards.",
         "why": "A 1 K change near the bubble point moves 10-15 % of the feed to vapour, and the dissolved EO (0.3 mol %) carries most of that sensitivity: Table 3 stream 6 without its EO is all liquid at 175 C and 804.5 kPa, with it 568 kmol/h is vapour.",
         "check": "Section from stream 4: streams 5, 6, 1 within 1 kmol/h; water removed 2875 vs 2885 kmol/h; EVA_2 174.43 C (paper 175), EVA_3 148.71 C (paper 150).",
         "result": "Reproduced on flows. CHEPTA strips EO faster than the paper (EO in stream 1: 1.40 vs 5.55 kmol/h). Duties 7318 / 6733 / 5285 kW against Q1-Q3 8880 / 3839 / 5038 kW; sum 19.34 MW against 17.76 MW (+8.9 %).",
         "note": "Runs b03, b05 (paper T: 2112 and 2576 kmol/h vapour against 1203 and 1052), c03/c04 limiting case, e04; COMPARISON.md."},
        "At the paper's temperatures CHEPTA vaporizes 75-145 % more than Table 3.", "Separation-based specification.",
        "Valve + flash per effect, design specs on vapour flows.", "Paper's flows met; temperatures within 1.3 K for EVA_2, EVA_3.",
        ["EVA_1 is at the 195 C cap and 1453 kPa, not 202.8 C and 1600 kPa.", "The EO pairs are a databank set and estimates; EO liquid records are extrapolated above 172 C."],
        informed_by=[{"row": "andreasen-2022-dwsim-evaluation.flash-instability-not-solver", "helped": "partly", "note": "the sensitivity is physical (bubble point), not the solver"}]),
    row("section-vs-total-water", ["ev-water-removal", "ev-water-loop"], "plant-large-water-recycle", "plant", "recycle",
        ["water", "ethylene-oxide", "ethylene-glycol"], ["recycle-loop", "dilute-product"], ["shehata-2024-direct-hydration", "table-3-baseline"],
        "worked", "chepta_run", ["e04-evap-section-ds"],
        {"title": "Keep apart water removed by the three effects (29.8 %) and total water recycled (WATER REC)",
         "when": "Reading or reproducing the evaporator train of a direct-hydration MEG plant against the paper's text.",
         "do": "Report section removal as the effects' vapour water over the reactor outlet water (Table 3: 2885 of 9683 kmol/h, 29.8 %), and total recycle as WATER REC (9867 kmol/h), which also collects the dehydration tower's distillate (about 6800 kmol/h).",
         "why": "The paper's 'about 75 %' (p.8) cannot be the effects' share of stream 4's water; Table 3 is the reproducible baseline (the maintainer, 2026-12-08); 75 % is a sensitivity case only.",
         "check": "CHEPTA section run: 2875 kmol/h water removed (29.7 %); the dehydration distillate 6801 kmol/h.",
         "result": "Baseline reproduced on the section basis. Limit: the 75 % reading was not run (not needed for the baseline).",
         "note": "Table 3 (p.10) streams 4, 1, WATER REC; text p.8; run e04; the maintainer's boundary decision 2026-12-08."},
        "The text's 75 % and Table 3's 29.8 % disagree.", "Two bases kept distinct.", "Comparison basis.",
        "No confusion of section and plant water.", ["The 75 % sensitivity case was not run."], rc="author_stated"),
    row("dehydration-duty-feed-state", ["ev-water-removal"], "sep-water-from-dilute-glycol", "separation", "distillation",
        ALL5, ["heat-sensitive", "dilute-product"], ["chepta-0.6.4", "wilson", "20-kpa", "unit-alone", "paper-inlet"],
        "worked", "chepta_run", ["f01-deh-P20-fs5", "f01-deh-P20-fs9", "f02-deh-P15-fs9", "g01-deh-P20-fs5-sat-feed", "g02-deh-P20-fs5-sat-feed-Qc-paper"],
        {"title": "Vacuum dehydration of the glycol: compare duties at the paper's condenser duty and a saturated feed",
         "when": "A vacuum column strips water from a glycol stream and its duties are compared with a published simulation.",
         "do": "Specify the separation (bottoms 1133 kmol/h, water 0.0023 mol); feed the paper's inlet as a saturated liquid; then repeat with the paper's condenser duty in place of the purity.",
         "why": "At its printed 150 C and 400 kPa the inlet is already 16 % vapour in CHEPTA (about 14 MW more feed enthalpy), and the purity is met at a reflux ratio of only 0.017-0.03, so neither duty is set by the separation.",
         "check": "With the paper's condenser duty (107,393 kW) the reboiler is 94,772 kW against Table 8's 94,108 kW (+0.7 %), reflux 0.330, water in bottoms 0.0020.",
         "result": "Streams reproduced (distillate 6801 vs 6802 kmol/h; bottoms 149.4 C vs 149 C at 20 kPa; top 50.9 C vs 50.74 C at 15 kPa). The paper's column runs at about 13 times the reflux its bottoms purity needs (Lab's derivation).",
         "note": "Runs f01, f02, g01, g02; Table 8 DEH CON Q and DEH REQ Q (p.14); Fig. 5 temperatures."},
        "Duties at the separation spec are 82.8 / 70.2 MW against 107.4 / 94.1 MW.", "The paper's reflux is a setting, not the separation's minimum.",
        "Rigorous column, 17 stages, one pressure.", "Energy balance agrees with the paper within 1 % at its condenser duty.",
        ["A CHEPTA column has one pressure: 20 kPa used (bottom), 15 kPa as a check.", "Feed stage not printed; 5, 9, 13 give the same products."],
        informed_by=[{"row": "methanol-co2-campos-2022.lesson-duty-against-stream-enthalpies", "helped": "yes", "note": "the feed's enthalpy explained the duty gap"}]),
    row("meg-column-side-draw-grade", ["ev-glycol-column"], "sep-glycol-homologues-heat-sensitive", "separation", "distillation",
        ALL5, ["heat-sensitive", "trace-impurity-limit"], ["chepta-0.6.4", "wilson", "13-kpa", "unit-alone", "paper-inlet"],
        "worked", "chepta_run", ["h01-meg-distillate-fs14", "h04-meg-distillate-fs6", "h06-meg-distillate-Qc-fs14", "h07-meg-side4-D5-Qc-fs14"],
        {"title": "Vacuum MEG column: a side draw with a small top stream meets the polyester-grade water limit",
         "when": "MEG is separated from DEG and TEG under vacuum and a trace of water reaches the column.",
         "do": "Draw MEG as a liquid side stream a few stages below the condenser with a small distillate (5 kmol/h here); before specifying the heavy product's rate and MEG content together, check them against the DEG + TEG fed.",
         "why": "The water leaves overhead instead of in the product; and Table 3's heavy product (20.43 kmol/h with 0.472 kmol/h MEG) cannot hold the 19.94 kmol/h of DEG + TEG fed plus the MEG and water (its fractions sum to 1.0023).",
         "check": "Side draw: 1107.99 kmol/h, 99.951 wt % MEG, 0.004 wt % water, 0.045 wt % DEG; reboiler 21,017 kW vs 20,870 kW (Table 8) at the paper's condenser duty.",
         "result": "Meets polyester grade (at least 99.9 wt % MEG, at most 0.05 wt % water and DEG; MEGlobal 2024); MEG as distillate gives 0.068 wt % water, as the paper's product (0.067). The infeasible target ran out of time (h04, 600 s; best 0.489 kmol/h MEG at reflux 176).",
         "note": "Runs h01-h07; Table 3 (p.10) MEG Column FEED, MEG, DEG+TEG; Table 8 MEG CON Q, MEG Q; README rule D."},
        "MEG product grade and an over-specified heavy product.", "Side draw; heavy rate left free.",
        "Rigorous column, 28 stages, 13 kPa, one pressure.", "MEG within 0.45 % of Table 3 and on grade.",
        ["DEG in the product (0.045 wt %) is close to the 0.05 wt % limit.", "MEG + TEG and DEG + TEG pairs are estimates used below their fit temperatures."],
        symptom="purity-short",
        informed_by=[{"row": f"{C}.paper-vacuum-glycol-column", "helped": "yes", "note": "the side draw of p.8"}]),
    row("plant-loop-component-exits", ["ev-water-loop"], "plant-large-water-recycle", "plant", "recycle",
        ALL5, ["recycle-loop", "purge-and-make-up", "component-without-exit"], ["chepta-0.6.4", "wilson", "closed-water-loop"],
        "failed", "chepta_run", ["p01-plant-closed-broyden", "p02-plant-closed-direct", "p03-plant-closed-free-rates",
                                 "r01-megcol-side-free-in-loop", "r02-megcol-side-free-in-loop-h07-feed"],
        {"title": "Closing a large water recycle: every component needs an exit whose rate follows its inventory",
         "when": "A plant's unit runs are matched with fixed product rates and the recycle is then closed.",
         "do": "Before closing, list each component's exits; keep at least one exit per component free (a purity, reflux or duty specification, not a fixed rate). Here: the dehydration tower by reflux and bottoms water, not by a fixed bottoms rate.",
         "why": "With the tower's bottoms and the MEG side draw both fixed, the MEG made (about 1111.6 kmol/h net) had about 1108 kmol/h of fixed exits; the rest went round the water loop and the tower failed on the third pass.",
         "check": "p01 (Broyden) and p02 (direct substitution) fail identically at iteration 3; net change per pass MEG +3.36, water -3.34 kmol/h.",
         "result": "Not closed in 3 attempts. With the rates freed (p03) the MEG column's free side draw is refused inside the loop (request R3). Next attempt recommended: free tower bottoms with the MEG side draw fixed and the heavy product free.",
         "note": "Runs p01-p03, r01, r02; COMPARISON.md, CHEPTA_REQUESTS_0.6.4.md R3."},
        "The closed plant did not converge.", "Component exits fixed by rate.", "Whole flowsheet with one tear and design specs.",
        "A converging loop.", ["The recommended fourth attempt was not run (the task's limit of three)."], symptom="recycle-drift",
        informed_by=[{"row": "larsson-skogestad-2000-plantwide.fix-a-recycle-flow", "helped": "partly", "note": "fixing 11 made the water inventory determinate; MEG's exits were the missing part"}]),
    row("plant-attempt-4-meg-column-eo-start", ["ev-water-loop"], "plant-large-water-recycle", "plant", "recycle",
        ALL5, ["recycle-loop", "hazardous-component"], ["chepta-0.6.4", "wilson", "closed-water-loop"],
        "failed", "chepta_run", ["p04-plant-closed-deh-free-meg-side-fixed"],
        {"title": "Fourth plant attempt (tower bottoms free, MEG side draw fixed): the MEG column fails on the first pass",
         "when": "The closed plant is retried with every component given a free exit and no free side draw (avoiding request R3).",
         "do": "Run once, as decided by the coordinator (2026-12-08), and record the failing unit; no tuning around it.",
         "why": "It asks what the saved evidence could not: does the Table 3 baseline close as a plant on this engine?",
         "check": "Exit 5, NO_CONVERGENCE: the MEG column's bubble-point start met ethylene oxide above its critical temperature (469.03 K), and both continuations stopped.",
         "result": "Not closed. Disposition: Table 3 baseline reproduced unit by unit; plant not closed on chepta 0.6.4; requests R2, R3 and the reformulation recorded.",
         "note": "Run p04 (114 s); COMPARISON.md, whole plant; CHEPTA_REQUESTS_0.6.4.md R2."},
        "The closed plant did not converge.", "Free exits, fixed side draw.", "Whole flowsheet, one tear, design specs.",
        "A converging loop.", ["CHEPTA also notes that a 307.8 mol/s side draw larger than the liquid reaching its stage has no solution; which cause dominates was not tested (one run only)."],
        symptom="no-convergence"),
]

if __name__ == "__main__":
    d = json.loads(P.read_text())
    have = {x["id"]: i for i, x in enumerate(d["decisions"])}
    for r in ROWS:
        if r["id"] in have:
            if "--replace" in sys.argv:
                d["decisions"][have[r["id"]]] = r
        else:
            d["decisions"].append(r)
    P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    print(len(ROWS), "rows")
