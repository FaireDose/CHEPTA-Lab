"""Rule B, first pass: each unit of the front end alone on the paper's (or derived) inlets."""
import model as M

RUNS = []
EO = M.feed("EO", M.flows("Ethylene Oxid"), P_kPa=3534.0, VF=0.0)   # the text: liquid EO; Fig. 5 marks only P
MK = M.paper_feed("MK", "WATER MKUP")
S11 = M.paper_feed("S11", "11")
RUNS.append(("a01-feed-eo-bubble", M.single({"id": "MX", "type": "mixer", "spec": {}}, [(EO, "in")], ["out"]),
             "fresh EO at 3534 kPa as saturated liquid (VF 0): its temperature against Fig. 5's 149.6 C"))
RUNS.append(("a02-mix102", M.single({"id": "MIX102", "type": "mixer", "spec": {}}, [(MK, "in"), (S11, "in")], ["out"]),
             "MIX-102: WATER MKUP + 11 -> Water FEED (Fig. 5: 4.036 C, 3500 kPa)"))
WF = M.feed("WF", M.add(M.flows("WATER MKUP"), M.flows("11")), T_K=M.K(4.036), P_kPa=3500.0)
RUNS.append(("a03-mix100", M.single({"id": "MIX100", "type": "mixer", "spec": {}}, [(WF, "in"), (EO, "in")], ["out"]),
             "MIX-100: Water FEED + Ethylene Oxid -> 2 (Fig. 5: 19.65 C, 3500 kPa)"))
S2 = M.feed("S2", M.reactor_inlet(), T_K=M.K(19.65), P_kPa=3500.0)
RUNS.append(("a04-e105-cold-as-heater", M.single({"id": "E105C", "type": "heater", "spec": {"T_K": M.K(41.12), "P_kPa": 3450.0}}, [(S2, "in")], ["out"]),
             "E-105 cold side alone: 2 -> 22 at 41.12 C, 3450 kPa (its hot side, stream 21, comes from the MEG column)"))
S22 = M.feed("S22", M.reactor_inlet(), T_K=M.K(41.12), P_kPa=3450.0)
for T_C in (200.0, 195.5, 195.0):
    RUNS.append((f"a05-e100-to-{T_C:g}C", M.single({"id": "E100", "type": "heater", "spec": {"T_K": M.K(T_C), "P_kPa": 3480.0}}, [(S22, "in")], ["out"]),
                 f"E-100 feed heater: 22 (41.12 C) -> 3 at {T_C:g} C, 3480 kPa; duty calculated (paper: 44,462.57 kW Table 8; 4.446 MW text; outlet 200 C Fig. 5)"))
for T_C in (199.0, 195.0):
    S3 = M.feed("S3", M.reactor_inlet(), T_K=M.K(min(T_C, 195.0)), P_kPa=3480.0)
    RUNS.append((f"a06-reactor-{T_C:g}C", M.single({"id": "RX", "type": "conversion-reactor", "spec": M.reactor_spec(M.K(T_C))}, [(S3, "in")], ["out"], reactions=M.reactions()),
                 f"hydration reactor, conversion reactor (Table 3 extents as series conversions of EO), outlet {T_C:g} C, 3480 kPa (paper 199 C)"))
