"""Request builders for HDA Turn 7 on CHEPTA 73ed65a (predeclared/PREDECLARED_T7_AMENDMENT.md, which wins).
The plant is ../chepta-939ec66/model.py's, unchanged, except that the heated drum after the second flash is replaced
by LAB'S ADDITION, a small rigorous stabiliser column (block STAB). The paper has no such column (Fig. 1 shows a
heater and an unnamed drum)."""
import importlib.util
from pathlib import Path

_s = importlib.util.spec_from_file_location("hda_t5_model", Path(__file__).resolve().parent.parent / "chepta-939ec66" / "model.py")
t5 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t5)
C, request = t5.C, t5.request


def stab_spec(R, stages=10, feed_stage=4):
    """Amendment item 4: partial condenser at 38 C, vapour distillate, reflux ratio R, 280 kPa, no pressure drop."""
    return {"mode": "rigorous", "stages": stages, "feed_stage": feed_stage, "condenser": "partial",
            "condenser_T_K": 38.0 + C, "reflux_ratio": R, "P_kPa": 280.0}


def with_column(R, stages=10, feed_stage=4, membrane_kPa=None, ratio=None, cells=50):
    kw = {} if membrane_kPa is None else dict(membrane={"P_kPa": membrane_kPa}, ratio=ratio, fresh_ch4=15.0, cells=cells)
    fs = t5.conventional("B", **kw)              # 18 -> HTR18 (80 C, 280 kPa) -> "10" -> benzene column
    t5.B(fs, "STAB", "column", stab_spec(R, stages, feed_stage))
    t5.B(fs, "VST", "valve", {"P_kPa": 250.0})
    s10 = next(s for s in fs["streams"] if s["id"] == "10")
    s10["from"] = "STAB.bottoms"
    t5.S(fs, "18h", "HTR18.out", "STAB.in")
    t5.S(fs, "stv", "STAB.distillate", "VST.in"); t5.S(fs, "stvv", "VST.out", "MIXF.in")
    return fs


def column_alone(feed_kmol_h, R, stages=10, feed_stage=4):
    """The column on a given stream 18 at 80 C and 280 kPa."""
    fs = t5.fs_base(); fs["reactions"] = []
    t5.B(fs, "FEED", "feed", {"flow_kmol_h": feed_kmol_h, "T_K": 80.0 + C, "P_kPa": 280.0})
    t5.B(fs, "STAB", "column", stab_spec(R, stages, feed_stage))
    t5.B(fs, "GAS", "product"); t5.B(fs, "BOT", "product")
    t5.S(fs, "18h", "FEED.out", "STAB.in"); t5.S(fs, "stv", "STAB.distillate", "GAS.in"); t5.S(fs, "10", "STAB.bottoms", "BOT.in")
    return fs


def by_spec(fs, guess=0.66, lo=0.62, hi=1.5):
    """Same column, same two specifications (38 C and the reflux ratio); the 38 C is reached by a flowsheet design
    specification on the distillate flow instead of the column's own search, which refuses R = 0.5 (run a01: its
    scan starts at 1.4 kmol/h of distillate, above the answer 0.65). A solver route, not another column."""
    sp = next(b for b in fs["blocks"] if b["id"] == "STAB")["spec"]
    del sp["condenser_T_K"]; sp["distillate_kmol_h"] = guess
    fs.setdefault("designSpecs", []).append(
        {"id": "TCOND", "vary": {"block": "STAB", "key": "distillate_kmol_h", "min": lo, "max": hi, "guess": guess},
         "target": {"stream": "stv", "quantity": "T_K", "value": 38.0 + C}})
    return fs


def start_from(fs, saved, stab_top=None):
    """Solver start only: tears, fresh H2 and the column's distillate flow taken from a saved, converged run."""
    ss = saved["value"]["streams"]
    for s in fs["streams"]:
        if s.get("tear"):
            x = ss[s["id"]]
            s["guess"] = {"flow_kmol_h": x["flow_kmol_h"], "T_K": x["T_K"], "P_kPa": x["P_kPa"]}
    for ds in fs.get("designSpecs", []):
        g = {"H2RATIO": ss["3"]["flow_kmol_h"].get("hydrogen"), "TCOND": ss["stv"]["F_kmol_h"] if "stv" in ss else None}[ds["id"]]
        b = next(b for b in fs["blocks"] if b["id"] == ds["vary"]["block"])
        ds["vary"]["guess"] = g
        if ds["id"] == "H2RATIO": b["spec"]["flow_kmol_h"]["hydrogen"] = g
        else:
            b["spec"]["distillate_kmol_h"] = g
            ds["vary"].update({"min": 0.95 * g, "max": 2.5 * g})
    return fs
