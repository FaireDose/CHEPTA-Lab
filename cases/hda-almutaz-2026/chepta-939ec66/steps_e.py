"""Engine check T3-1 (case-free): the request as CHEPTA keeps it (validation/data/lab-t3-1-bubble-light-gases) and by
the T + VF route (#303). The T for the T + VF route: 283.83 K, the bubble temperature CHEPTA's DECISIONS.md names."""
FS = lambda spec: {"capability": "solve_flowsheet", "input": {"flowsheet": {"components": ["hydrogen", "methane", "toluene"],
     "thermo": {"model": "SRK"}, "blocks": [{"id": "F", "type": "feed", "spec": dict({"flow_kmol_h": {"hydrogen": 0.03, "methane": 0.559, "toluene": 140.9}}, **spec)},
     {"id": "P", "type": "product", "spec": {}}], "streams": [{"id": "s", "from": "F.out", "to": "P.in"}]}}}
RUNS = [("e01-t3-1-P250-VF0", FS({"P_kPa": 250, "VF": 0}), "T3-1 as given"),
        ("e02-t3-1-T283.83-VF0", FS({"T_K": 283.83, "VF": 0}), "T + VF route at 283.83 K"),
        ("e03-t3-1-T311.15-VF0", FS({"T_K": 311.15, "VF": 0}), "T + VF route at 38 C"),
        ("e04-t3-1-T400-VF0", FS({"T_K": 400.0, "VF": 0}), "T + VF route at 400 K")]
def COL(cond, flows):
    return {"capability": "solve_flowsheet", "input": {"flowsheet": {"components": ["hydrogen", "methane", "benzene", "toluene"],
        "thermo": {"model": "SRK"}, "blocks": [{"id": "F", "type": "feed", "spec": {"flow_kmol_h": flows, "T_K": 353.15, "P_kPa": 280}},
        {"id": "C", "type": "column", "spec": {"mode": "shortcut", "light_key": "benzene", "heavy_key": "toluene",
         "recovery_light_key_in_distillate": 0.99, "recovery_heavy_key_in_bottoms": 0.988572, "reflux_over_minimum": 1.3,
         "condenser": cond, "P_kPa": 250, "dP_kPa": 30}}, {"id": "D", "type": "product"}, {"id": "B", "type": "product"}],
        "streams": [{"id": "f", "from": "F.out", "to": "C.in"}, {"id": "d", "from": "C.distillate", "to": "D.in"}, {"id": "b", "from": "C.bottoms", "to": "B.in"}]}}}
GAS = {"hydrogen": 0.026, "methane": 0.57, "benzene": 106.0, "toluene": 35.0}
RUNS += [("e05-shortcut-partial-gases", COL("partial", GAS), "case-free: shortcut, partial condenser, H2 0.026 + CH4 0.57 in benzene/toluene"),
         ("e06-shortcut-total-gases", COL("total", GAS), "case-free: same, total condenser"),
         ("e07-shortcut-partial-nogas", COL("partial", {"benzene": 106.0, "toluene": 35.0}), "case-free control: partial condenser, no gases")]
