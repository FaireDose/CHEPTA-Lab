"""Append this task's knowledge-base rows (Lab Turn 3, CHEPTA main abe544f) to
dataset/records/ethylene-glycol-shehata-2024.json (decisions). New rows only; a row whose id exists is replaced only
with --replace. Uses the row() layout of ../chepta-0.6.4/kb_rows.py with this folder's runs and engine.
  python3 cases/ethylene-glycol-shehata-2024/chepta-abe544f/kb_rows.py"""
import importlib.util
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kb064", H.parent / "chepta-0.6.4" / "kb_rows.py")
kb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kb)
kb.RUN = "cases/ethylene-glycol-shehata-2024/chepta-abe544f/results/"
kb.ENG = "chepta@abe544f"
kb.DRAFT = ("Draft, written by an AI worker session (Claude Opus 5.5) on 2026-12-09 on CHEPTA main "
            "abe544f566db0688fee503c587bfe22116044b91 built from source (reports 0.6.4); not reviewed.")
row, C, ALL5, P = kb.row, kb.C, kb.ALL5, kb.P


def fix_limits(r):
    # row() names the 0.6.4 runs in its generic limits sentence; name this engine instead
    r["limits"] = [x.replace("the kept chepta 0.6.4 runs", "the kept CHEPTA main abe544f runs") for x in r["limits"]]
    return r


ROWS = [fix_limits(r) for r in [
    row("eo-supercritical-0033-paper-temperatures", ["ev-reactor"], "rxn-ethylene-oxide-hydration-heavy-glycols", "reaction", "pfr",
        ["ethylene-oxide", "water"], ["hazardous-component"], ["chepta-abe544f", "wilson", "199-c-3480-kpa", "unit-alone", "paper-inlet", "proposal-0033"],
        "worked", "chepta_run", ["q03-r2-eo-water-200C", "a03-e100-22-to-3-200C", "a05-reactor-199C", "u01-reactor-200to199C", "u05-e100-200C-8000kPa-liquid-test"],
        {"title": "EO above its critical temperature in a Wilson liquid: run the paper's 199-203 C under proposal 0033, within its 0.05 bound",
         "when": "A heater, reactor or flash holds a liquid with dissolved ethylene oxide above 468.92 K under an activity model, on an engine with proposal 0033.",
         "do": "Run at the paper's temperature; list the 0033 warning per stream; check the liquid's EO mole fraction against the 0.05 bound before changing pressure or composition.",
         "why": "0033 treats a dilute supercritical component as a hypothetical liquid (vapour pressure continued, heat of vaporization 0 above Tc), up to 1.2 Tc and 0.05 summed mole fraction.",
         "check": "R2 reduced request ok: VF 0.104, liquid x_EO 0.0452; E-100 to 200 C ok, x_EO 0.0446; reactor at 199 C ok, x_EO 0.0155. A liquid stream 3 at 200 C and 8000 kPa (x_EO 0.109) is refused by the bound.",
         "result": "The 195 C cap is no longer needed; stream 3 sits at x_EO 0.0454, close to the bound.",
         "note": "Runs q03, a03, a05, u01, u05; COMPARISON.md abe544f section; proposal 0033 accepted 2026-12-09 (relayed by the coordinator)."},
        "The 195 C cap moved the reactor and first effect 4-8 K from the paper.", "Hypothetical-liquid convention for a dilute gas.",
        "Heater, conversion reactor and flash at the paper's temperatures.", "Units at the paper's settings.",
        ["A convention, not data: no open measurement checks EO's hypothetical liquid above Tc (CHEPTA's own warning)."],
        symptom="feed-refused",
        informed_by=[{"row": f"{C}.eo-above-critical-cap-195c", "helped": "yes", "note": "the cap's units were the ones to rebuild"}]),
    row("heater-reactor-duty-split-feed-vapour", ["ev-reactor"], "rxn-ethylene-oxide-hydration-heavy-glycols", "reaction", "heat-exchange",
        ["ethylene-oxide", "water"], ["exothermic-reaction", "hazardous-component"], ["chepta-abe544f", "wilson", "3450-kpa", "unit-alone", "paper-inlet"],
        "worked", "chepta_run", ["a02-e100-22-to-3-195C", "a03-e100-22-to-3-200C", "u01-reactor-200to199C", "u06-e100-190C-3450"],
        {"title": "Feed heater and reactor duties: compare their sum when the model puts part of the reactor feed in the vapour",
         "when": "A heater brings a water-rich feed with a dissolved light reactant (here 11 % EO) to reaction temperature and the next unit is a liquid-phase reactor whose duty is compared with a paper.",
         "do": "Report the feed's vapour fraction and the heat in that vapour (vapour flow x (h_V - h_L)); compare the heater and the reactor separately and as a sum.",
         "why": "The vapour's heat is paid in the heater and returned in the reactor when it dissolves and reacts, so the split differs between models while the sum does not.",
         "check": "E-100 to 200 C: 55,561 kW against 44,462.57 (Table 8, +25 %); reactor -42,947 against -32,917.29 kW (+30.5 %); sum 12,614 against 11,545 kW (+9.3 %). Stream 3 is 12.4 % vapour in CHEPTA (856 kmol/h EO), about 15.7 MW (Lab's estimate).",
         "result": "Mechanism located; the separate duties stay outside ±10 % and need a ruling on comparing them as a pair.",
         "note": "Runs a02, a03, u01, u06 (190, 195, 200 C: VF 0.077, 0.100, 0.124); Table 8 Feed Heater Duty and Q-100 (p.14)."},
        "Heater +25 % and reactor +31 % against Table 8.", "Feed vapour moving duty between units.", "Heater and conversion reactor.",
        "Explained deviations; the sum within 10 %.", ["The latent-heat split is Lab's estimate from phase enthalpies, not a CHEPTA output.",
                                                       "The paper's own stream 3 phase is not printed; its reactor vapour outlet is 0 kmol/h."],
        informed_by=[{"row": "methanol-co2-campos-2022.lesson-duty-against-stream-enthalpies", "helped": "yes", "note": "looked at the stream enthalpies first"}]),
    row("plant-closed-abe544f-free-exits", ["ev-water-loop"], "plant-large-water-recycle", "plant", "recycle",
        ALL5, ["recycle-loop", "purge-and-make-up"], ["chepta-abe544f", "wilson", "closed-water-loop"],
        "worked", "chepta_run", ["w01-plant-p03-nocap", "q04-r3-side-draw-free-in-loop"],
        {"title": "The ethylene glycol plant closes once the free side draw works in a loop and the cap is lifted",
         "when": "A large water recycle with design specs on three effects and a make-up, a tower with a free bottoms rate and a column with a free side draw, on an engine that fixed R1-R3.",
         "do": "Rerun the last formulation that failed on an engine limit (p03) unchanged except for the fixed limits; keep the 1 kmol/h purge as a labelled model addition.",
         "why": "p03's only failure was the side-draw search inside the loop (R3); with every component given a free exit the loop was already contracting.",
         "check": "w01: ok in 54.3 s, tear residual 3.4e-12, four design specs met, balance 3e-8 kmol/h; MEG 1,111.54 kmol/h (-0.13 %), water removed -0.36 %, WATER REC +0.04 %, evaporators +1.9 %.",
         "result": "Closed at the first attempt; draft verdict partial on duties (E-100, reactor, chiller +14 %, E-102 -10.4 %).",
         "note": "Run w01; COMPARISON.md abe544f section; draft pass criteria reports/lab-turn3/PASS_CRITERIA.md (PR #48, draft)."},
        "The plant did not close on 0.6.4.", "Engine fixes; free exits kept.", "Whole flowsheet, one tear, four design specs.",
        "A closed plant.", ["The chiller E-101 is +14 %: WATER REC leaves the mixer at 15 kPa 8 % vapour in CHEPTA (Lab's reading)."],
        symptom="no-convergence",
        informed_by=[{"row": f"{C}.plant-loop-component-exits", "helped": "yes", "note": "free exits for every component"}]),
    row("meg-layout-purity-and-makeup-start", ["ev-glycol-column", "ev-water-loop"], "sep-glycol-homologues-heat-sensitive", "separation", "distillation",
        ALL5, ["trace-impurity-limit", "recycle-loop"], ["chepta-abe544f", "wilson", "13-kpa", "closed-water-loop"],
        "worked", "chepta_run", ["w01-plant-p03-nocap", "w02-plant-meg-distillate", "w03-plant-meg-distillate-makeup-guess"],
        {"title": "MEG side draw with a top stream exceeds the paper's purity; MEG at the top matches it once the make-up start follows the water",
         "when": "The MEG column's layout is changed inside a closed water loop whose make-up is found by a design spec on a small purge.",
         "do": "When a change moves a component's exit (here water from the column top, which returns to the loop, to the MEG product, which leaves), move the make-up's start value by the same amount from the water balance.",
         "why": "At the old start value the purge had no room, the loop drained 1.17 kmol/h water per pass and the design specs could not start.",
         "check": "w01 (side draw + 5 kmol/h top): 0.99961 mol MEG, +0.19 points against 0.9977. w02 (MEG at the top, make-up start 1132.5): exit 5. w03 (start 1134.6): ok, MEG 1,113.63 kmol/h, 0.9977 (+0.003 points).",
         "result": "Both layouts close; the purity criterion depends on the layout the maintainer compares.",
         "note": "Runs w01-w03; Table 3 MEG (p.10); Fig. 5 (MEG at the condenser) and p.8 (side stream)."},
        "Purity outside the draft ±0.10 points in the side-draw layout.", "Layout and start value.", "Rigorous column in the plant.",
        "A plant at the paper's purity.", ["w01's product meets the polyester-grade water limit (0.004 wt %); the paper's and w03's (0.067 wt %) do not."],
        symptom="recycle-drift",
        informed_by=[{"row": f"{C}.meg-column-side-draw-grade", "helped": "yes", "note": "the two layouts and the grade"}]),
]]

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
