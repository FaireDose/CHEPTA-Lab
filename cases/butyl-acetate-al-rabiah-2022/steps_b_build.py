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

# ---- b10: T-102 (extractive, 29 stages counted with condenser and reboiler, as RadFrac counts them), on the PAPER'S
# stream 5 as a fixed feed (rule B.3 workaround: CHEPTA's T-101 cannot make stream 5, runs b02-b07), through a valve to
# the column pressure. Solvent: stream 14 (303.2 K, cooled as drawn, decision b) + make-up 8 = 440.3 kmol/h bdo on
# stage 2; stream 5 on stage 14 (Figure 15: 13-14). One pressure: 142 kPa (the bottoms', stream 11), as for T-101.
# Total condenser (stream 10 is a liquid). Specifications: distillate 100.4 kmol/h (stream 10) and the reflux ratio
# (not printed; scanned).
def t102(R=1.0, P=142.0, fs_feed=14, fs_solv=2, N=29, specs=None, extra=None, T_solv=303.2, s5=None, solvent=440.3):
    def build():
        f5 = s5() if callable(s5) else (s5 or M.paper_feed("F5", "5"))
        b = [f5, {"id": "VLV5", "type": "valve", "spec": {"P_kPa": P}},
             M.feed("F9", {"bdo": solvent}, T_K=T_solv, P_kPa=P),
             {"id": "T102", "type": "column", "spec": dict({"mode": "rigorous", "stages": N, "feed_stage": [fs_solv, fs_feed], "P_kPa": P,
                                                             "condenser": "total"}, **({"specifications": specs} if specs else {}), **(extra or {"reflux_ratio": R, "distillate_kmol_h": 100.4}))},
             M.prod("P10"), M.prod("P11")]
        # feed_stage is matched to the column's inlets in the order of the streams: the solvent (9) first, then 5.
        # Runs b10-b14 had 5v first: the solvent entered stage 14 and stream 5 stage 2 (Lab's error; kept, not used)
        s = [M.st("9", "F9.out", "T102.in"), M.st("5", f"{f5['id']}.out", "VLV5.in"), M.st("5v", "VLV5.out", "T102.in"),
             M.st("10", "T102.distillate", "P10.in"), M.st("11", "T102.bottoms", "P11.in")]
        return M.req(M.doc(b, s))
    return build


for R in (0.5, 1.0, 2.0):
    RUNS.append((f"b10-t102-paper5-R{R}", t102(R), f"T-102 on the paper's stream 5; 29 stages, solvent stage 2, feed 14, 142 kPa; reflux {R}, distillate 100.4"))
for R, D, fsf in ((3.0, 100.4, 14), (5.0, 100.4, 14), (3.0, 95.0, 14), (3.0, 100.4, 20), (1.0, 95.0, 20)):
    RUNS.append((f"b11-t102-paper5-R{R}-D{D}-fs{fsf}", t102(R, fs_feed=fsf, extra={"reflux_ratio": R, "distillate_kmol_h": D}),
                 f"T-102 on the paper's stream 5; 29 stages, solvent stage 2, feed {fsf}, 142 kPa; reflux {R}, distillate {D}"))
RUNS.append(("b12-t102-paper5-VLL", t102(extra={"reflux_ratio": 1.0, "distillate_kmol_h": 100.4, "phases": "VLL"}),
             "T-102 on the paper's stream 5, reflux 1, D 100.4, phases VLL (two liquids on the stages)"))
RUNS.append(("b12-t102-paper5-purity", t102(specs=[{"kind": "purity", "product": "distillate", "component": "water", "value": round(99.9 / 100.4, 6)}],
                                            extra={"distillate_kmol_h": 100.4}),
             "T-102 on the paper's stream 5, distillate 100.4 and water purity 0.99502 (stream 10)"))
RUNS.append(("b12-t102-paper5-solv400-R1", t102(R=1.0, T_solv=400.0), "T-102 on the paper's stream 5, solvent at 400 K, reflux 1, D 100.4"))
RUNS.append(("b12-t102-paper5-R1-D80", t102(extra={"reflux_ratio": 1.0, "distillate_kmol_h": 80.0}), "T-102 on the paper's stream 5, reflux 1, D 80 (less than the water: what CHEPTA reaches)"))
for R in (2.0, 3.0, 5.0):
    RUNS.append((f"b13-t102-paper5-VLL-R{R}", t102(extra={"reflux_ratio": R, "distillate_kmol_h": 100.4, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, reflux {R}, D 100.4, phases VLL"))
for N, fsf, solv in ((29, 14, 900.0), (45, 30, 440.3), (45, 30, 900.0)):
    RUNS.append((f"b14-t102-paper5-VLL-N{N}-fs{fsf}-S{int(solv)}", t102(N=N, fs_feed=fsf, solvent=solv, extra={"reflux_ratio": 2.0, "distillate_kmol_h": 100.4, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, {N} stages, feed {fsf}, solvent {solv} kmol/h, reflux 2, D 100.4, phases VLL"))

# b15: T-102 with the feeds on the intended stages (solvent 2, stream 5 on 14)
for R, ph in ((1.0, None), (0.5, None), (1.0, "VLL")):
    RUNS.append((f"b15-t102-paper5-R{R}{'-VLL' if ph else ''}", t102(extra=dict({"reflux_ratio": R, "distillate_kmol_h": 100.4}, **({"phases": ph} if ph else {}))),
                 f"T-102 on the paper's stream 5, solvent on stage 2, stream 5 on 14, reflux {R}, D 100.4{', phases VLL' if ph else ''}"))
for R in (2.0, 3.0, 5.0):
    RUNS.append((f"b16-t102-paper5-R{R}-VLL", t102(extra={"reflux_ratio": R, "distillate_kmol_h": 100.4, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, solvent 2, feed 14, reflux {R}, D 100.4, phases VLL"))
for R in (0.3, 0.5, 0.7):
    RUNS.append((f"b16-t102-paper5-R{R}-VLL", t102(extra={"reflux_ratio": R, "distillate_kmol_h": 100.4, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, solvent 2, feed 14, reflux {R}, D 100.4, phases VLL"))
for fss, D in ((4, 100.4), (4, 104.0), (2, 104.0), (6, 104.0)):
    RUNS.append((f"b17-t102-paper5-R0.5-solv{fss}-D{D}", t102(fs_solv=fss, extra={"reflux_ratio": 0.5, "distillate_kmol_h": D, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, solvent on stage {fss}, feed 14, reflux 0.5, D {D}, phases VLL"))
for N, fsf, solv, R in ((29, 14, 700.0, 0.5), (40, 20, 440.3, 0.5), (40, 25, 440.3, 0.3), (29, 14, 440.3, 0.2)):
    RUNS.append((f"b18-t102-paper5-N{N}-fs{fsf}-S{int(solv)}-R{R}", t102(N=N, fs_feed=fsf, fs_solv=4, solvent=solv, extra={"reflux_ratio": R, "distillate_kmol_h": 104.0, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, {N} stages, solvent {solv} on stage 4, feed {fsf}, reflux {R}, D 104, phases VLL"))
for N, fsf, R, D in ((29, 14, 0.5, 100.9), (40, 25, 0.3, 100.9), (29, 14, 0.5, 101.2)):
    RUNS.append((f"b19-t102-paper5-N{N}-fs{fsf}-R{R}-D{D}", t102(N=N, fs_feed=fsf, fs_solv=4, extra={"reflux_ratio": R, "distillate_kmol_h": D, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, {N} stages, solvent 440.3 on stage 4, feed {fsf}, reflux {R}, D {D}, phases VLL"))
for N, fsf, R in ((50, 35, 0.3), (60, 45, 0.3), (40, 30, 0.3)):
    RUNS.append((f"b20-t102-paper5-N{N}-fs{fsf}-R{R}-D100.9", t102(N=N, fs_feed=fsf, fs_solv=4, extra={"reflux_ratio": R, "distillate_kmol_h": 100.9, "phases": "VLL"}),
                 f"T-102 on the paper's stream 5, {N} stages, solvent 440.3 on stage 4, feed {fsf}, reflux {R}, D 100.9, phases VLL"))

# ---- b21: T-103 (solvent recovery) on CHEPTA's T-102 bottoms (run b20-t102-paper5-N40-fs30-R0.3-D100.9). One pressure,
# 142 kPa (the bottoms', stream 13). Total condenser. Stages not printed: scanned. Specifications: the distillate = the
# feed's non-solvent flow (all acid, butanol, ester, water up) and the reflux ratio (scanned).
T102_BASE = "b20-t102-paper5-N40-fs30-R0.3-D100.9"


def t103(N=12, fs=6, R=1.0, P=142.0, rid_in=T102_BASE, sid="11", extra=None):
    def build():
        F = M.outlet_feed(load(rid_in), sid, "F11")
        D = round(sum(v for k, v in F["spec"]["flow_kmol_h"].items() if k != "bdo"), 4)
        sp = {"mode": "rigorous", "stages": N, "feed_stage": fs, "P_kPa": P, "condenser": "total", "reflux_ratio": R, "distillate_kmol_h": D}
        sp.update(extra or {})
        return M.single({"id": "T103", "type": "column", "spec": sp}, [(F, "in")], ["distillate", "bottoms"])
    return build


for N, fs, R in ((8, 4, 0.5), (12, 6, 0.5), (12, 6, 1.0)):
    RUNS.append((f"b21-t103-N{N}-fs{fs}-R{R}", t103(N, fs, R), f"T-103 on CHEPTA's T-102 bottoms, {N} stages, feed {fs}, 142 kPa, reflux {R}, D = non-solvent flow"))
for N, fs, R in ((12, 6, 2.0), (12, 6, 3.0), (20, 8, 1.0), (20, 8, 2.0)):
    RUNS.append((f"b21-t103-N{N}-fs{fs}-R{R}", t103(N, fs, R), f"T-103 on CHEPTA's T-102 bottoms, {N} stages, feed {fs}, 142 kPa, reflux {R}, D = non-solvent flow"))
RUNS.append(("b22-t103-N20-fs8-R2-xbdo", t103(20, 8, 2.0, extra={"distillate_kmol_h": None}),
             "placeholder"))
RUNS.pop()
def t103_purity(N=20, fs=8, R=2.0, x=0.9999):
    def build():
        r = t103(N, fs, R)()
        sp = r["input"]["flowsheet"]["blocks"][1]["spec"]
        sp.pop("distillate_kmol_h")
        sp["specifications"] = [{"kind": "purity", "product": "bottoms", "component": "bdo", "value": x}]
        return r
    return build
RUNS.append(("b22-t103-N20-fs8-R2-xbdo0.9999", t103_purity(), "T-103 20 stages, feed 8, reflux 2, bottoms bdo purity 0.9999 (outer loop on the distillate)"))
