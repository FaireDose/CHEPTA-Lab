#!/usr/bin/env python3
"""Append the rows of the maintainer's 2026-12-08 decisions (Q1-Q4) for the butyl acetate case to
dataset/records/butyl-acetate-al-rabiah-2022.json (append-only, same format as build_kb_rows_0_6_4.py). Then:
python scripts/kb.py index && python scripts/kb.py check.

Lessons (a) pinch vs solver, (b) feed order in feed_stage, (c) phases VLL only where two liquids are measured or
predicted; the Q1 outcome (whole plant with the T-101 stand-in); the inverted design (a labelled design variant, not
run). Every number is from a kept run (outcome.run_ids) or from Table 7 of Al-Rabiah et al. 2022, repeated in limits.
Written by an AI session (Claude) on 2026-12-08; draft, not reviewed.
"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import build_kb_rows_0_6_4 as B   # noqa: E402  (its row() helper and constants)

DRAFT_Q1 = "Draft, written by an AI session from the case's chepta 0.6.4 runs (2026-12-08); not reviewed."


def row(*a, **k):
    r = B.row(*a, **k)
    r["limits"] = [DRAFT_Q1 if x == B.DRAFT else x for x in r["limits"]]
    return r


C03A = json.loads((H / "q1_outcome.json").read_text())   # written by summarize_q1.py from the c03a/c03b results

ROWS = [
    row("lesson-pinch-not-solver-064", ["ev-ester-column"], "sep-ester-from-close-boiling-acid-alcohol", "separation", "distillation",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water"], ["azeotrope-heterogeneous", "close-boiling"],
        ["lesson", "unit-alone", "two-formulations", "stage-profile", "nrtl", "20-to-60-stages", "reflux-0.3-to-6"],
        "worked", "chepta_run",
        ["b02-t101-N20-fs10-P324", "b03-t101-N20-fs10-R0.3-B101", "b03-t101-N20-fs10-R3.0-B101", "b05-t101-N60-fs45-R6.0-B101",
         "b06-t101-N40-fs20-R2-P500", "b07-uniquac-t101-N40-fs20-R2-B101", "b04-diag-aabuoh-ideal-t101-N80-fs20-R6.0-B101"],
        {"title": "Two formulations that reach the same split, with a flat stripping profile, point to a physical pinch, not the solver",
         "when": "A column misses its purity, and the run with the purity specification ran out of time.",
         "do": "Rerun it with plain flow and reflux specifications over a wide range of stages and reflux; if every case ends at the same bottoms with flat stage compositions, stop tuning and look at the phase equilibrium.",
         "why": "A timed-out purity specification says nothing by itself: it may be a slow search or an unreachable target. A pinch gives the same end composition whatever the column; the solver would not.",
         "check": "Bottoms composition and the stripping-section profile across the scan; then one diagnostic that changes only the suspected property.",
         "result": "The purity run stopped after 600 s; every flow-specified run (20 to 60 stages, reflux 0.3 to 6) ended near 15 butanol, 34 acid, 52 ester kmol/h at 439.6 K. With the acid + butanol pair made ideal, 25 of 100.8 ester still went up.",
         "note": "b02: purity + recovery specifications, OUT_OF_TIME at 600 s. b03 (20 stages, reflux 0.3 and 3), b05 (60 stages, reflux 6), bottoms 101.0 kmol/h: 15.873/33.354/51.772, 14.859/33.871/52.269, 14.363/33.372/53.265 kmol/h butanol/acid/ester, 439.5-439.6 K. b04: pair ideal, 80 stages, reflux 6: 75.8 of 100.8 ester in the bottoms (25 overhead). Rounded in the result: near 15 butanol, 34 acid, 52 ester kmol/h."},
        "A column short of its purity with a timed-out specification.",
        "A pinch at a fixed composition (here the ester-water heteroazeotrope and the estimated acid + butanol saddle).",
        "Flow and reflux specifications over a scan of stages, reflux, pressure and two models; one diagnostic with one property changed.",
        "A verdict on whether to tune or to change the route.",
        ["Shown on one column (T-101 of Al-Rabiah et al. 2022) in CHEPTA's NRTL and UNIQUAC; the physical interpretation rests on CHEPTA's properties, and independent mixture data could revise it.",
         "The diagnostic (pair ideal) is user data, not a property claim."],
        symptom="purity-short",
        informed=[{"row": "butyl-acetate-al-rabiah-2022.plan-ester-column-purity-spec", "helped": "no", "note": "The planned purity specification ran out of time; flow specifications showed the pinch in seconds."}]),

    row("lesson-feed-stage-order-064", ["ev-extractive"], "sep-alcohol-water-azeotrope-heavy-solvent", "separation", "extractive-distillation",
        B.ALL5, ["azeotrope-heterogeneous"],
        ["lesson", "unit-alone", "paper-stream-5-feed", "two-inlets", "29-stages", "feed-stage-list"],
        "worked", "chepta_run",
        ["b10-t102-paper5-R1.0", "b14-t102-paper5-VLL-N29-fs14-S900", "b15-t102-paper5-R1.0-VLL", "b16-t102-paper5-R0.5-VLL"],
        {"title": "In a column with two inlets, the feed_stage list follows the order in which the inlet streams are listed",
         "when": "A column takes a solvent and a feed, and its feed_stage is given as a list.",
         "do": "List the inlet streams in the order of the feed_stage list (here the solvent first), and check the stage of each feed in the result before reading the separation.",
         "why": "The stages are matched to the inlet streams in their order; with the streams listed the other way the solvent entered low and the feed at the top.",
         "check": "The stage each inlet enters, and whether the solvent is in the top section's liquid.",
         "result": "With the feed listed first, the solvent entered stage 14 and the feed stage 2; the wastewater held 16.3 butanol and 4.97 acid kmol/h. Listed the right way at the same 29 stages: 2.6 butanol, no acid.",
         "note": "b10, b14: streams 5v then 9 with feed_stage [2, 14]; b14 (VLL, reflux 2, 900 kmol/h solvent): distillate 16.307 butanol, 4.972 acid, 78.452 water. b15-VLL (9 then 5v, reflux 1): 2.585 butanol, 0 acid, 96.001 water; b16 (reflux 0.5): 2.293 butanol. b10-b14 are kept and not used. Rounded in the result: 16.3 butanol, 4.97 acid; 2.6 butanol."},
        "Two inlets on one column.", "The order of the inlet streams sets the stage each enters.",
        "Inlet streams listed in the order of feed_stage.", "The solvent at the top, the feed lower.",
        ["CHEPTA 0.6.4 behaviour read from runs; Lab's error, not a CHEPTA defect."],
        symptom="purity-short"),

    row("lesson-vll-where-two-liquids-064", ["ev-extractive"], "sep-alcohol-water-azeotrope-heavy-solvent", "separation", "extractive-distillation",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water", "bdo"], ["two-liquid-phases", "azeotrope-heterogeneous"],
        ["lesson", "unit-alone", "paper-stream-5-feed", "29-stages", "phases-vll", "condenser-two-liquids"],
        "worked", "chepta_run",
        ["b15-t102-paper5-R1.0", "b15-t102-paper5-R0.5", "b15-t102-paper5-R1.0-VLL", "b16-t102-paper5-R0.5-VLL"],
        {"title": "Ask for two liquids on the stages only where two liquids are measured or predicted",
         "when": "A column refuses because a second liquid would form (here butanol + water in the condenser of the extractive column).",
         "do": "Set phases to VLL for that column if the pair is known to split (measured data or the property method's prediction); do not set it everywhere by default.",
         "why": "The refusal is correct for a vapour-liquid column; a VLL column costs more time and should model a split that is real.",
         "check": "The refused run's stage and the pair that splits, against measured two-liquid data for that pair.",
         "result": "With phases VL the column was refused on stage 1 near 367.3 K (butanol and water split); with VLL it converged in about 26 s.",
         "note": "b15 (VL, reflux 1 and 0.5): PHASE_SPLIT, a second liquid on stage 1 at 367.3 K. b15-VLL: converged, 25.6 s; b16-VLL reflux 0.5: 25.8 s (about 26 s). CHEPTA's data list 1-butanol + water as measured two liquids (RULE_A_E.md)."},
        "A column refused by a second liquid.", "Butanol + water split in the condenser.",
        "phases VLL on the one column where the split is measured.", "A converged column with the split modelled.",
        ["Only the extractive column needed it in this case."],
        symptom="wrong-phase"),

    row("case-q1-whole-plant-standin-064", ["ev-recycles", "ev-ester-column"], "plant-solvent-recycle-hot-bottoms", "plant", "recycle",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water", "bdo"], ["recycle-loop", "component-without-exit"],
        ["whole-plant", "t101-standin-table-7", "fresh-butanol-100.931", "t102-40-stages", "direct-substitution", "tolerance-1e-5"],
        C03A["status"], "chepta_run", C03A["runs"], C03A["plain"],
        "A whole plant whose first column cannot be reproduced.",
        "A labelled stand-in (Table 7's splits) and column flow specifications that leave every component an exit.",
        C03A["operation"], C03A["expected"], C03A["limits"],
        symptom="recycle-drift",
        informed=[{"row": "butyl-acetate-al-rabiah-2022.run-t103-solvent-loop-064", "helped": "yes", "note": "The same reasoning (fix the bottoms so the distillate takes what builds up) applied to T-102 removed the water drift."},
                  {"row": "ethyl-acetate-piotrowski-2021.lesson-tighten-tolerance-from-saved-answer", "helped": "partly", "note": "Started from the saved c01d tears; a per-component balance, not the tear residual, showed the drift."}]),

    row("design-variant-inverted-ester-column", ["ev-ester-column"], "sep-ester-from-close-boiling-acid-alcohol", "separation", "decanter",
        ["1-butanol", "acetic-acid", "n-butyl-acetate", "water"], ["azeotrope-heterogeneous", "two-liquid-phases"],
        ["design-variant", "not-run", "heteroazeotrope-overhead"],
        "lead", "lab_inference", [],
        {"title": "Design variant, not run: take the ester and water overhead to a decanter instead of the ester as bottoms",
         "when": "CHEPTA's first column pinches because the water carries the ester up (the heteroazeotrope).",
         "do": "Treat the inverted column (ester-water-butanol top to a decanter, water phase out, organic phase refluxed, acid to the bottoms) as a separate design variant, never as a fix of the reproduction.",
         "why": "It uses the heteroazeotrope that defeats the published split; it is a different process from the one Al-Rabiah et al. 2022 drew.",
         "check": "Not run. A first test would be the decanter split of the condensed top and the acid left in the bottoms.",
         "result": "None yet; recorded on the maintainer's decision of 2026-12-08.",
         "note": "Basis: the T-101 pinch (runs b03-b07) and p05-s5-dew (K ester 0.65 above K acid 0.51 at the paper's stream 5). Industrial practice of a decanter on the top is Lab's understanding, not checked against a source."},
        "A first column that cannot make the published split in CHEPTA.", "Use the heteroazeotrope instead of fighting it.",
        "An inverted ester column with a decanter (not run).", "A route CHEPTA's thermodynamics can follow; unknown until run.",
        ["Lab's inference; no run, no source checked in this task; the maintainer's decision (2026-12-08): a labelled design variant, not a fix to the reproduction."],
        alternatives=["the published column with the acid + butanol pair fitted to data (capability request 2), which alone will not make the published split"]),
]


def main():
    rec = B.REC
    d = json.loads(rec.read_text())
    mine = {r["id"]: r for r in ROWS}
    # this builder's own rows (added 2026-12-08, not yet on main) are replaced in place; other rows are left as they are
    d["decisions"] = [mine.pop(r["id"]) if r["id"] in mine else r for r in d["decisions"]]
    added = list(mine.values())
    d["decisions"] += added
    rec.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    print(f"added {len(added)} rows: {[r['id'] for r in added]}")


if __name__ == "__main__":
    main()
