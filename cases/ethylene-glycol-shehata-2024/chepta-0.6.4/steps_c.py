"""Step C: limiting-case check of the effects (rule B, the worker instruction: a limiting case to locate the
difference). Bubble temperature (P, VF 0) of the paper's saturated outlet liquids 5, 6, 1 at their printed P, as
printed and with EO removed; and the vapour flow of each paper outlet re-flashed at its printed T and P."""
from model import *

PT = {"5": (1600.0, 202.8), "6": (804.5, 175.0), "1": (400.0, 150.0)}


def bubble(sid, no_eo=False, P=None):
    fl = flows(sid)
    if no_eo:
        fl.pop("ethylene-oxide", None)
    P = P or PT[sid][0]
    return chain([(feed("F", fl, P_kPa=P, VF=0.0), "M.in")], [{"id": "M", "type": "mixer", "spec": {"P_kPa": P}}],
                 [("M.out", "S")])


def tp(sid, no_eo=False):
    fl = flows(sid)
    if no_eo:
        fl.pop("ethylene-oxide", None)
    P, T = PT[sid]
    T = min(K(T), T_CAP_K)
    return chain([(feed("F", fl, T_K=T, P_kPa=P), "FL.in")], [{"id": "FL", "type": "flash", "spec": {"P_kPa": P, "T_K": T}}],
                 [("FL.vapour", "V"), ("FL.liquid", "L")])


RUNS = []
for sid in ("5", "6", "1"):
    RUNS.append((f"c01-bubble-{sid}", (lambda s=sid: bubble(s)), f"bubble T of Table 3 stream {sid} at its printed P (paper's T {PT[sid][1]} C)"))
    RUNS.append((f"c02-bubble-{sid}-noEO", (lambda s=sid: bubble(s, True)), f"same, EO removed (limiting case)"))
    RUNS.append((f"c03-tp-{sid}", (lambda s=sid: tp(s)), f"stream {sid} flashed at its printed T (195 C cap) and P"))
    RUNS.append((f"c04-tp-{sid}-noEO", (lambda s=sid: tp(s, True)), f"same, EO removed"))
