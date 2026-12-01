"""Rule B, steps 4-5: the once-through chain from the feeds (recycle stream 11 and E-105's hot side given as the
paper's streams), then E-105 closed, then the water recycle closed (make-up by a design spec), then the full plant.
Tear guesses: the once-through run's own streams (d01-once-through-r2): 22, and 13 for the recycle 11."""
import json
from pathlib import Path
import model as M

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.3"


def guess(rid, sid):
    s = json.loads((OUT / f"{rid}.output.json").read_text())["value"]["streams"][sid]
    return {"flow_kmol_h": {k: round(v, 6) for k, v in s["flow_kmol_h"].items() if v > 1e-9}, "T_K": round(s["T_K"], 4), "P_kPa": s["P_kPa"]}


def G():
    return {"22": guess("d01-once-through-r2", "22"), "11": guess("d01-once-through-r2", "13")}


RUNS = [
    ("d01-once-through", M.plant(), "once-through: fresh feeds + paper's stream 11; E-105 cold side as a heater to 41.12 C; every unit with the settings found alone"),
    ("d02-e105-closed", lambda: M.plant(closed_e105=True, guesses=G()), "E-105 closed (hot side from P-101, hot outlet 34.65 C), tear 22 guessed from d01; stream 11 still the paper's"),
    ("d03-plant", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G()), "full plant: water recycle closed (tear 11), E-105 closed (tear 22), guesses from d01; make-up by design spec for Water FEED water 10814.44 kmol/h"),
    ("d04-e105-closed-side-fixed", lambda: M.plant(closed_e105=True, guesses=G(), meg_side=1102.73), "as d02, the MEG side draw at 1102.73 kmol/h (d01's own rate)"),
    ("d05-plant-side-fixed", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G(), meg_side=1102.73), "full plant as d03, the MEG side draw at 1102.73 kmol/h"),
]
RUNS += [
    ("d06-plant-direct", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G(), meg_side=1102.73, solver={"method": "direct", "maxIterations": 300}),
     "as d05 with direct substitution (d05: Broyden's accelerated guess put EO into the MEG column above its critical temperature at iteration 8)"),
]
RUNS += [
    ("d07-plant-rcy9870-mk1135", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G(), meg_side=1102.73, recycle_fixed=9870.0, makeup=1135.0,
                                                 solver={"method": "direct", "maxIterations": 300}),
     "full plant, recycle 11 fixed at 9870 kmol/h (Table 3) by a splitter, the rest a purge; make-up fixed at 1135 kmol/h (no design spec): does the inner loop converge?"),
    ("d08-plant-rcy9870-ds-purge", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G(), meg_side=1102.73, recycle_fixed=9870.0, makeup=1135.0, purge_target=0.1,
                                                   solver={"method": "direct", "maxIterations": 300}),
     "full plant as d07, the make-up varied by a design spec for a purge of 0.1 kmol/h (the make-up follows)"),
]
RUNS += [
    ("d09-plant-bleed0.001-mk1142", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G(), meg_side=1102.73, bleed=0.001, makeup=1142.0),
     "full plant with a 0.1 % bleed of the recycle (component separator) and the make-up fixed at 1142 kmol/h; Broyden (default)"),
    ("d10-plant-bleed0.001-ds-rcy9870", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G(), meg_side=1102.73, bleed=0.001, makeup=1142.0, rcy_target=9870.0),
     "full plant as d09, the make-up varied by a design spec for stream 11 = 9870 kmol/h (rule d)"),
]
RUNS += [
    ("d11-plant-bleed0.001-mk1142-wegstein", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G(), meg_side=1102.73, bleed=0.001, makeup=1142.0,
                                                             solver={"method": "wegstein", "maxIterations": 300}),
     "as d09 (builder fixed: no make-up design spec), Wegstein (d09 Broyden: EO into the MEG column above its Tc at iteration 8)"),
]


def G2():
    g11 = guess("d04-e105-closed-side-fixed", "13")
    g11["flow_kmol_h"]["water"] = 9684.444   # the paper's stream 11 water (Table 3): it fixes the loop's water inventory
    return {"22": guess("d04-e105-closed-side-fixed", "22"), "11": g11}


RUNS += [
    ("d12-plant-mk-balance", lambda: M.plant(closed_water=True, closed_e105=True, guesses=G2(), meg_side=1102.73, makeup=1132.2554, makeup_spec=False,
                                             solver={"method": "direct", "maxIterations": 200, "tolerance": 1e-5}),
     "full plant, no bleed: make-up = water reacted + water in the MEG product from d04 (1131.39 + 0.87 = 1132.2554 kmol/h); the loop's water inventory "
     "fixed by the tear's start (paper's stream 11 water 9684.444); direct substitution, tolerance 1e-5"),
]
