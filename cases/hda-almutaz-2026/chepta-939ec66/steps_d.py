"""Diagnostic (labelled, not a verdict): the predeclared conventional run A with every SRK pair on the databank tier
(thermo.prefer ["databank"]: ChemSep's k_ij where it has one), to see how much of the change from Turn 3's stabiliser
result comes from 939ec66's new fitted k_ij sets. Not a replay of 0.6.4."""
from model import conventional, request
def rq(**kw):
    fs = conventional("A", st_max_C=125.0, st_guess_C=118.0, **kw); fs["thermo"]["prefer"] = ["databank"]; return request(fs)
RUNS = [("d01-conv-A-databank-kij", rq, "DIAGNOSTIC: run A with thermo.prefer databank (ChemSep k_ij)")]
