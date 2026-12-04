"""Rule B: the plant one unit at a time from the reactor inlet (fresh feeds 1 and 2 plus the paper's recycle 12 as a
fixed feed), each unit fed with CHEPTA's outlet of the unit before (run ids b01...)."""
import json
from pathlib import Path
import model as M

OUT = Path(__file__).resolve().parent / "results-chepta-0.6.4"


def load(rid):
    return json.loads((OUT / f"{rid}.output.json").read_text())


# ---- b01: V-101 (a vessel at the printed 298.2 K, 111 kPa: a flash drum, so that its duty is calculated), P-101 to
# 284 kPa (Table 6: reactor feed), R-101 (conversion of n-butanol 0.698113 imposed, decision d; isothermal 363 K,
# 284 kPa), P-102 to 304 kPa (stream 4).
def reactor_section(T_V101=298.2, X=M.X_BUOH, T_R=363.0):
    b = [M.paper_feed("F1", "1"), M.paper_feed("F2", "2"), M.paper_feed("F12", "12"),
         {"id": "V101", "type": "flash", "spec": {"T_K": T_V101, "P_kPa": 111.0}},
         {"id": "P101", "type": "pump", "spec": {"P_kPa": 284.0}},
         M.reactor(T_K=T_R, P_kPa=284.0, X=X),
         {"id": "P102", "type": "pump", "spec": {"P_kPa": 304.0}},
         M.prod("PV"), M.prod("P4")]
    s = [M.st("1", "F1.out", "V101.in"), M.st("2", "F2.out", "V101.in"), M.st("12", "F12.out", "V101.in"),
         M.st("V101-vap", "V101.vapour", "PV.in"), M.st("3", "V101.liquid", "P101.in"), M.st("3p", "P101.out", "R101.in"),
         M.st("4r", "R101.out", "P102.in"), M.st("4", "P102.out", "P4.in")]
    return M.req(M.doc(b, s, reactions=M.reactions()))


RUNS = [("b01-reactor-section", reactor_section(), "V-101 flash 298.2 K 111 kPa, P-101 284 kPa, R-101 X(BuOH) 0.698113 363 K 284 kPa, P-102 304 kPa")]
RUNS.append(("b01-reactor-section-V101adiabatic", lambda: M.req(M.doc(
    [M.paper_feed("F1", "1"), M.paper_feed("F2", "2"), M.paper_feed("F12", "12"),
     {"id": "V101", "type": "mixer", "spec": {"P_kPa": 111.0}}, M.prod("P3")],
    [M.st("1", "F1.out", "V101.in"), M.st("2", "F2.out", "V101.in"), M.st("12", "F12.out", "V101.in"), M.st("3", "V101.out", "P3.in")])),
    "V-101 as an adiabatic mixer (what temperature the mix reaches without the duty)"))


# ---- b02: T-101 on CHEPTA's stream 4 (b01). Rigorous, partial condenser (vapour distillate, stream 5 is a vapour),
# one pressure (CHEPTA's column has no pressure drop): 324 kPa (stream 6, the bottoms, whose temperature decides the
# reboiler's steam) as the base; 304 and 284 kPa scanned. Specifications: the paper's product, bottoms purity of the
# ester 99.9/101.0 = 0.989109 (mole), and the ester's recovery in the bottoms 99.9/100.8 = 0.991071 (Table 7).
X_BUAC_6 = round(99.9 / 101.0, 6)
REC_BUAC_6 = round(99.9 / 100.8, 6)


def t101(N=20, fs=10, P=324.0, specs=None, extra=None, rid_in="b01-reactor-section"):
    def build():
        F = M.outlet_feed(load(rid_in), "4", "F4")
        sp = {"mode": "rigorous", "stages": N, "feed_stage": fs, "P_kPa": P, "condenser": "partial",
              "specifications": specs if specs is not None else [
                  {"kind": "purity", "product": "bottoms", "component": "n-butyl-acetate", "value": X_BUAC_6},
                  {"kind": "recovery", "product": "bottoms", "component": "n-butyl-acetate", "value": REC_BUAC_6}]}
        sp.update(extra or {})
        return M.single({"id": "T101", "type": "column", "spec": sp}, [(F, "in")], ["distillate", "bottoms"])
    return build


for N, fs in ((20, 10), (30, 15), (40, 20)):
    RUNS.append((f"b02-t101-N{N}-fs{fs}-P324", t101(N, fs), f"T-101 {N} stages, feed {fs}, 324 kPa, partial condenser; bottoms x(BuAc) 0.989109, recovery 0.991071"))

# b03: the engine's own specifications (no outer loop), to see where T-101 converges and what it reaches: the reflux
# ratio (not printed; scanned) and the bottoms flow 101.0 kmol/h (Table 7, stream 6)
for N, fs in ((20, 10), (30, 15)):
    for R in (0.3, 1.0, 3.0):
        RUNS.append((f"b03-t101-N{N}-fs{fs}-R{R}-B101", t101(N, fs, specs=[], extra={"reflux_ratio": R, "bottoms_kmol_h": 101.0}),
                     f"T-101 {N} stages, feed {fs}, 324 kPa, partial condenser; reflux ratio {R}, bottoms 101.0 kmol/h"))

# b04 (diagnostic, labelled): the same T-101 with the acetic acid + 1-butanol pair ideal (model.UD_AA_BUOH_IDEAL)
for R in (1.0, 3.0):
    RUNS.append((f"b04-diag-aabuoh-ideal-t101-N20-fs10-R{R}-B101",
                 lambda R=R: M.with_user_data(t101(20, 10, specs=[], extra={"reflux_ratio": R, "bottoms_kmol_h": 101.0})(), M.UD_AA_BUOH_IDEAL),
                 f"DIAGNOSTIC: acid + butanol ideal; T-101 20 stages, feed 10, 324 kPa, reflux {R}, bottoms 101.0"))

# b05: a wider scan of T-101 (base method): stages, feed stage, reflux ratio; bottoms 101.0 kmol/h
for N, fs in ((40, 10), (40, 30), (60, 20), (60, 45)):
    for R in (2.0, 6.0):
        RUNS.append((f"b05-t101-N{N}-fs{fs}-R{R}-B101", t101(N, fs, specs=[], extra={"reflux_ratio": R, "bottoms_kmol_h": 101.0}),
                     f"T-101 {N} stages, feed {fs}, 324 kPa, partial condenser; reflux ratio {R}, bottoms 101.0 kmol/h"))
for N, fs, R in ((60, 15, 3.0), (60, 30, 3.0), (80, 20, 6.0)):
    RUNS.append((f"b04-diag-aabuoh-ideal-t101-N{N}-fs{fs}-R{R}-B101",
                 lambda N=N, fs=fs, R=R: M.with_user_data(t101(N, fs, specs=[], extra={"reflux_ratio": R, "bottoms_kmol_h": 101.0})(), M.UD_AA_BUOH_IDEAL),
                 f"DIAGNOSTIC: acid + butanol ideal; T-101 {N} stages, feed {fs}, 324 kPa, reflux {R}, bottoms 101.0"))

# b06: T-101 pressure scan (base method): 40 stages, feed 20, reflux 2, bottoms 101.0
for P in (101.325, 200.0, 284.0, 500.0):
    RUNS.append((f"b06-t101-N40-fs20-R2-P{int(P)}", t101(40, 20, P=P, specs=[], extra={"reflux_ratio": 2.0, "bottoms_kmol_h": 101.0}),
                 f"T-101 40 stages, feed 20, {P} kPa, reflux 2, bottoms 101.0"))

# b07 (variant, labelled): T-101 with UNIQUAC for the whole request (the plan's variant method)
def t101_uniquac(N, fs, R, P=324.0):
    def build():
        r = t101(N, fs, P=P, specs=[], extra={"reflux_ratio": R, "bottoms_kmol_h": 101.0})()
        r["input"]["flowsheet"]["thermo"] = dict(M.THERMO_UNIQUAC)
        return r
    return build
RUNS.append(("b07-uniquac-t101-N40-fs20-R2-B101", t101_uniquac(40, 20, 2.0), "VARIANT UNIQUAC: T-101 40 stages, feed 20, 324 kPa, reflux 2, bottoms 101.0"))
