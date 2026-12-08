"""Step A (rule A probes and the feed train / reactor on the paper's inlets), chepta 0.6.4."""
from model import *

S3 = stream3()
EO_IN = S3["ethylene-oxide"]


def flash_probe(T_K, P_kPa, fl, VF=None):
    spec = {"P_kPa": P_kPa}
    if VF is None:
        spec["T_K"] = T_K
    else:
        spec["VF"] = VF
    return chain([(feed("F", fl, T_K=T_K, P_kPa=P_kPa), "FL.in")],
                 [{"id": "FL", "type": "flash", "spec": spec}, {"links": []}],
                 [("FL.vapour", "V"), ("FL.liquid", "L")])


def heater(fl, T_in, P_in, T_out, P_out):
    return chain([(feed("F", fl, T_K=T_in, P_kPa=P_in), "E100.in")],
                 [{"id": "E100", "type": "heater", "spec": {"T_K": T_out, "P_kPa": P_out}}], [("E100.out", "3")])


def reactor(T_in, T_out, P=3480.0):
    return chain([(feed("F3", S3, T_K=T_in, P_kPa=P), "RX.in")], [reactor_block(EO_IN, T_K=T_out, P_kPa=P)],
                 [("RX.out", "4")])


RUNS = [
    ("a01-eo-feed-bubble-3534", lambda: chain([(feed("EO", flows("Ethylene Oxid"), P_kPa=3534.0, VF=0.0), "M.in")],
        [{"id": "M", "type": "mixer", "spec": {"P_kPa": 3534.0}}], [("M.out", "EO")]),
     "fresh EO given as P 3534 kPa, VF 0 (bubble point); paper's T 149.6 C kept for comparison"),
    ("a02-e100-22-to-3-195C", lambda: heater(S3, K(41.12), 3450.0, T_CAP_K, 3450.0),
     "E-100 on stream 22 (stream 3 flows, Fig. 5 41.12 C, 3450 kPa) to 195 C (cap; paper 200 C); P kept 3450 (a heater cannot raise P)"),
    ("a03-e100-22-to-3-200C", lambda: heater(S3, K(41.12), 3450.0, K(200.0), 3450.0),
     "E-100 to the paper's 200 C: EO above its critical temperature in a liquid (expected refusal, rule A record)"),
    ("a04-reactor-195C", lambda: reactor(T_CAP_K, T_CAP_K),
     "reactor on stream 3 at 195 C, 3480 kPa, conversions imposed from Table 3 extents (1131.39, 19.8, 8.8 kmol/h)"),
    ("a05-reactor-199C", lambda: reactor(T_CAP_K, K(199.0)),
     "reactor outlet at the paper's 199 C (expected refusal)"),
    ("a06-flash-s4-195C-3480", lambda: flash_probe(T_CAP_K, 3480.0, flows("4")),
     "phase of stream 4 (Table 3) at 195 C, 3480 kPa: the paper's vapour outlet 10 is 0 kmol/h"),
]
