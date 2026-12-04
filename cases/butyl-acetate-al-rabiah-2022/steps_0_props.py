"""Step 0 (rule A follow-up on chepta 0.6.4): component records and property checks before any plant run.
Each check is a small flowsheet (feed -> flash drum with a second-liquid outlet) in the plant's method (model.THERMO)."""
import model as M

RUNS = []
for c in M.COMPONENTS:
    RUNS.append((f"p00-info-{c}", {"capability": "component_info", "input": {"component": c}}, f"component_info {c}"))


def flash(fl, spec, thermo=None):
    blk = {"id": "D", "type": "flash", "spec": spec}
    f = M.feed("F", fl, T_K=spec.get("T_K", 350.0), P_kPa=spec.get("P_kPa", 101.325) if "P_kPa" in spec else 101.325)
    return M.single(blk, [(f, "in")], ["vapour", "liquid", "liquid2"], thermo=thermo)


# a) the whole plant's pair list and warnings: stream 11's composition (all five components) flashed at T-102's bottoms
RUNS.append(("p01-pairs-s11", flash(M.flows("11"), {"T_K": 462.6, "P_kPa": 142.0}),
             "stream 11 (all five components), 462.6 K, 142 kPa: the pair list, estimated pairs and range warnings"))
RUNS.append(("p01-pairs-all5", flash({"1-butanol": 43.0, "acetic-acid": 41.8, "n-butyl-acetate": 10.0, "water": 99.9, "bdo": 440.0}, {"T_K": 400.0, "P_kPa": 121.0}),
             "all five components with water (T-102's feed plus solvent), 400 K, 121 kPa: the pair list with every pair present"))
# b) does the default NRTL water + bdo set (fitted-seo2024) split anywhere between 300 and 470 K?
for T in (300.0, 330.0, 370.0, 420.0, 470.0):
    for xb in (0.2, 0.5, 0.8, 0.9):
        RUNS.append((f"p02-water-bdo-T{int(T)}-x{xb}", flash({"water": round(1 - xb, 3), "bdo": xb}, {"T_K": T, "P_kPa": 2000.0}),
                     f"water + bdo, x(bdo) {xb}, {T} K, 2000 kPa (liquid): one liquid or two?"))
# c) butanol + water heteroazeotrope at 101.3 kPa (p.3: 91.6 C, 23.5 % butanol, basis not stated): bubble points
for xb in (0.05, 0.1, 0.235, 0.3, 0.5, 0.7):
    RUNS.append((f"p03-buoh-water-x{xb}", flash({"1-butanol": xb, "water": round(1 - xb, 3)}, {"P_kPa": 101.325, "VF": 0.0001}),
                 f"1-butanol + water, x(BuOH) {xb}, bubble point at 101.325 kPa (VF 1e-4)"))
# d) butanol + ester azeotrope at 101.3 and 304 kPa (p.7; the reason the paper gives for T-101's pressure)
for P in (101.325, 304.0):
    for xb in (0.5, 0.7, 0.8, 0.9, 0.95):
        RUNS.append((f"p04-buoh-ester-P{int(P)}-x{xb}", flash({"1-butanol": xb, "n-butyl-acetate": round(1 - xb, 3)}, {"P_kPa": P, "VF": 0.0001}),
                     f"1-butanol + n-butyl acetate, x(BuOH) {xb}, bubble point at {P} kPa"))
# e) stream 5 condensed: two liquids with the acid present? (decides whether a decanter is a real alternative)
for T in (313.15, 333.15, 353.15):
    RUNS.append((f"p05-s5-liquid-T{int(T)}", flash(M.flows("5"), {"T_K": T, "P_kPa": 284.0}),
                 f"stream 5 (T-101 top) condensed at {T} K, 284 kPa: one liquid or two?"))
RUNS.append(("p05-s5-bubble", flash(M.flows("5"), {"P_kPa": 284.0, "VF": 0.0001}), "stream 5 at its bubble point, 284 kPa"))
RUNS.append(("p05-s5-dew", flash(M.flows("5"), {"P_kPa": 284.0, "VF": 0.9999}), "stream 5 at its dew point, 284 kPa (paper 411.1 K, vapour)"))
# f) stream 3 at 363 K: bubble pressure (is 284 kPa needed to keep the reactor liquid?) and stream 4 at 363.3 K
RUNS.append(("p06-s3-bubbleP-363", flash(M.flows("3"), {"T_K": 363.0, "VF": 0.0001}), "stream 3, bubble pressure at 363 K"))
RUNS.append(("p06-s4-bubbleP-363", flash(M.flows("4"), {"T_K": 363.3, "VF": 0.0001}), "stream 4 (reactor outlet), bubble pressure at 363.3 K"))
# g) the column end temperatures at the paper's pressures (bubble points of the printed bottoms; dew point of 5 above)
for sid, P in (("6", 324.0), ("11", 142.0), ("13", 142.0), ("10", 111.0)):
    RUNS.append((f"p07-s{sid}-bubble", flash(M.flows(sid), {"P_kPa": P, "VF": 0.0001}), f"stream {sid}, bubble point at {P} kPa (paper's temperature: Table 7)"))
RUNS.append(("p07-s12-bubble", flash(M.flows("12"), {"P_kPa": 132.0, "VF": 0.0001}), "stream 12, bubble point at 132 kPa (paper 393.6 K)"))
RUNS.append(("p07-s12-dew", flash(M.flows("12"), {"P_kPa": 132.0, "VF": 0.9999}), "stream 12, dew point at 132 kPa (paper 393.6 K, liquid)"))

# workarounds for the failed vapour-fraction flashes (rule B.3), kept apart from the failures above:
# p03 inside the two-liquid region (VF flash refused: "the result jumps ... 366.4202 K"): T-P flashes either side
for xb in (0.05, 0.235):
    for T in (366.3, 366.42, 366.6):
        RUNS.append((f"p03b-buoh-water-x{xb}-T{T}", flash({"1-butanol": xb, "water": round(1 - xb, 3)}, {"T_K": T, "P_kPa": 101.325}),
                     f"1-butanol + water, x(BuOH) {xb}, T-P flash {T} K, 101.325 kPa (workaround for p03)"))
# p06 stream 3 at 363 K (VF flash refused: K-values at 25.5 kPa): T-P flashes at 20-100 kPa
for P in (20.0, 30.0, 40.0, 60.0, 100.0, 284.0):
    RUNS.append((f"p06b-s3-363-P{int(P)}", flash(M.flows("3"), {"T_K": 363.0, "P_kPa": P}), f"stream 3, T-P flash 363 K, {P} kPa (workaround for p06)"))

# p08: why T-101 pinches (runs b03): binary bubble points at T-101's pressure, 324 kPa, for the pairs of the pinch
for a, b in (("acetic-acid", "1-butanol"), ("acetic-acid", "n-butyl-acetate")):
    for xa in (0.05, 0.2, 0.4, 0.6, 0.8, 0.95):
        RUNS.append((f"p08-{a[:4]}-{b[:4]}-x{xa}", flash({a: xa, b: round(1 - xa, 3)}, {"P_kPa": 324.0, "VF": 0.0001}),
                     f"{a} + {b}, x({a}) {xa}, bubble point at 324 kPa"))
# the pinch composition of b03 (stage 20): x BuOH 0.147, AA 0.335, BuAc 0.518 at 324 kPa
RUNS.append(("p08-pinch-b03", flash({"1-butanol": 0.1471, "acetic-acid": 0.3354, "n-butyl-acetate": 0.5175}, {"P_kPa": 324.0, "VF": 0.0001}),
             "T-101 pinch composition of run b03 (stage 20), bubble point at 324 kPa"))

# p09 (diagnostic): acid + butanol bubble points at 324 kPa with the pair ideal (user data)
for xa in (0.2, 0.6, 0.8):
    RUNS.append((f"p09-diag-aabuoh-ideal-x{xa}", M.with_user_data(flash({"acetic-acid": xa, "1-butanol": round(1 - xa, 3)}, {"P_kPa": 324.0, "VF": 0.0001}), M.UD_AA_BUOH_IDEAL),
                 f"DIAGNOSTIC: acid + butanol ideal, x(acid) {xa}, bubble point 324 kPa"))

# p10: n-butyl acetate + water at 101.325 kPa (the heteroazeotrope that carries the ester up T-101): T-P flashes
for T in (362.0, 363.0, 363.5, 364.0, 365.0):
    RUNS.append((f"p10-buac-water-T{T}", flash({"n-butyl-acetate": 0.3, "water": 0.7}, {"T_K": T, "P_kPa": 101.325}),
                 f"n-butyl acetate + water, x(BuAc) 0.3, {T} K, 101.325 kPa: where the heteroazeotrope boils"))

# p11: does bdo raise the volatility of water over 1-butanol? Bubble points at 142 kPa of water + butanol (1:1 and the
# azeotrope's 0.77:0.23) with solvent mole fractions 0, 0.5, 0.7, 0.8 (rule C: the solvent; Shen et al. via p.3)
for xw, xb in ((0.5, 0.5), (0.77, 0.23)):
    for s in (0.0, 0.5, 0.7, 0.8):
        fl = {"water": round(xw * (1 - s), 4), "1-butanol": round(xb * (1 - s), 4)}
        if s:
            fl["bdo"] = s
        RUNS.append((f"p11-w{xw}-solv{s}", flash(fl, {"P_kPa": 142.0, "VF": 0.0001}), f"water:butanol {xw}:{xb}, bdo {s}, bubble point 142 kPa"))
