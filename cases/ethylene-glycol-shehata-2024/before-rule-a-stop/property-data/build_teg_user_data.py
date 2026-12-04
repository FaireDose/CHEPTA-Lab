#!/usr/bin/env python3
"""Build CHEPTA user data for triethylene glycol (TEG, CAS 112-27-6), which chepta 0.6.3 does not have, from the
ChemSep v8.3 pure-component database (Kooijman & Taylor, chemsep1.xml, Artistic License 2.0, as distributed with
DWSIM: github.com/DanWBR/dwsim, DWSIM.Thermodynamics/Assets/Databases/chemsep1.xml), the same chain CHEPTA uses for
DEG. Coefficients are taken over unchanged where CHEPTA evaluates ChemSep's equation (101, 105, 106); equation 16
(heat capacities) is refitted in the DIPPR100 form, as CHEPTA did for MEG and DEG. Every value is cross-checked in
check_teg.py against independent open data.

  python3 -I build_teg_user_data.py <chemsep1.xml>  ->  teg-user-data.json (next to this script)
"""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

H = Path(__file__).resolve().parent
SRC_NAME = "ChemSep v8.3 pure-component database"
SRC_REF = ("Kooijman and Taylor, ChemSep v8.3, chemsep1.xml (2021), compound 'Triethylene glycol' (LibraryIndex 1203), "
           "via https://github.com/DanWBR/dwsim (DWSIM.Thermodynamics/Assets/Databases/chemsep1.xml)")
ACCESS = "Artistic License 2.0"


def load(path):
    for c in ET.parse(path).getroot():
        cas = c.find('CAS')
        if cas is not None and cas.get('value') == '112-27-6':
            return c
    raise SystemExit("TEG (112-27-6) not found")


def val(c, tag):
    return float(c.find(tag).get('value'))


def eq(c, tag):
    e = c.find(tag)
    d = {x.tag: x.get('value') for x in e}
    return {k: float(v) for k, v in d.items()}


def eq16(T, p):  # ChemSep equation 16: Y = A + exp(B/T + C + D T + E T^2)
    return p['A'] + np.exp(p['B'] / T + p['C'] + p['D'] * T + p['E'] * T ** 2)


def fit100(T, y, deg):
    # relative least squares, as CHEPTA's user-fit (rows divided by y), on T/Tmax scaled columns
    s = T.max()
    X = np.vstack([(T / s) ** k for k in range(deg + 1)]).T / y[:, None]
    c, *_ = np.linalg.lstsq(X, np.ones_like(y), rcond=None)
    coef = [c[k] / s ** k for k in range(deg + 1)]
    fitted = sum(coef[k] * T ** k for k in range(deg + 1))
    return dict(zip("ABCDE", coef)), float(np.max(np.abs(fitted / y - 1)) * 100)


def src(fit):
    return {"name": SRC_NAME, "reference": SRC_REF, "access": ACCESS, "fit": fit}


def main(path):
    c = load(path)
    MW = val(c, 'MolecularWeight')
    Tc, Pc, om = val(c, 'CriticalTemperature'), val(c, 'CriticalPressure'), val(c, 'AcentricityFactor')
    vp = eq(c, 'VaporPressure')
    rho = eq(c, 'LiquidDensity')
    hv = eq(c, 'HeatOfVaporization')
    cpl = eq(c, 'LiquidHeatCapacityCp')
    cpg = eq(c, 'IdealGasHeatCapacityCp')
    mul = eq(c, 'LiquidViscosity')
    assert int(vp['eqno']) == 101 and int(rho['eqno']) == 105 and int(hv['eqno']) == 106
    assert int(cpl['eqno']) == 16 and int(cpg['eqno']) == 16 and int(mul['eqno']) == 101
    notes = {}
    # liquid heat capacity: eq16 J/kmol/K -> J/mol/K, refitted DIPPR100 over 265.95-600 K (plant up to about 480 K)
    T = np.linspace(cpl['Tmin'], 600.0, 200)
    cl, dl = fit100(T, eq16(T, cpl) / 1000, 3)
    notes['liquidHeatCapacity_maxdev_pct'] = dl
    Tg = np.linspace(cpg['Tmin'], 1000.0, 200)
    cg, dg = fit100(Tg, eq16(Tg, cpg) / 1000, 4)
    notes['idealGasHeatCapacity_maxdev_pct'] = dg
    rec = {
        "name": "Triethylene glycol", "formula": "C6H14O4", "cas": "112-27-6", "MW": MW,
        "aliases": ["teg", "triglycol", "2,2'-(ethylenedioxy)diethanol"],
        "Tc_K": Tc, "Pc_Pa": Pc, "omega": om,
        "vapourPressure": {"equation": "DIPPR101", "coefficients": {k: vp[k] for k in "ABCDE"}, "units": "Pa",
                           "Tmin_K": vp['Tmin'], "Tmax_K": vp['Tmax'],
                           "source": src("ChemSep equation 101 coefficients taken over unchanged (Pa)")},
        "properties": {
            "liquidDensity": {"equation": "DIPPR105", "coefficients": {"A": rho['A'] * MW, "B": rho['B'], "C": rho['C'], "D": rho['D']},
                              "units": "kg/m3", "Tmin_K": rho['Tmin'], "Tmax_K": rho['Tmax'],
                              "source": src(f"ChemSep equation 105; A converted from kmol/m3 to kg/m3 with MW {MW}")},
            "heatOfVaporization": {"equation": "DIPPR106", "coefficients": {"A": hv['A'] / 1000, "B": hv['B'], "C": hv['C'], "D": hv['D'], "E": hv['E']},
                                   "units": "J/mol", "Tc_K": Tc, "Tmin_K": hv['Tmin'], "Tmax_K": hv['Tmax'] - 0.5,
                                   "source": src("ChemSep equation 106; A converted from J/kmol to J/mol; Tmax 0.5 K below Tc")},
            "liquidHeatCapacity": {"equation": "DIPPR100", "coefficients": cl, "units": "J/mol/K", "Tmin_K": cpl['Tmin'], "Tmax_K": 600.0,
                                   "source": src(f"refitted in the DIPPR100 form (cubic) to ChemSep equation 16 (J/kmol/K to J/mol/K), 200 points {cpl['Tmin']}-600 K; max deviation {dl:.3f} %")},
            "idealGasHeatCapacity": {"equation": "DIPPR100", "coefficients": cg, "units": "J/mol/K", "Tmin_K": cpg['Tmin'], "Tmax_K": 1000.0,
                                     "source": src(f"refitted in the DIPPR100 form (quartic) to ChemSep equation 16 (J/kmol/K to J/mol/K), 200 points {cpg['Tmin']}-1000 K; max deviation {dg:.3f} %")},
            "liquidViscosity": {"equation": "DIPPR101", "coefficients": {k: mul[k] for k in "ABCDE"}, "units": "Pa s",
                                "Tmin_K": mul['Tmin'], "Tmax_K": mul['Tmax'], "source": src("ChemSep equation 101 coefficients taken over unchanged (Pa s)")},
        },
        "groups": {"subgroups": {"2": 4, "14": 2, "25": 2},
                   "source": {"name": "Lab's assignment from the structure HOCH2CH2OCH2CH2OCH2CH2OH: 4 CH2, 2 OH (P), 2 CH2O, following CHEPTA's DEG (3 CH2, 2 OH (P), 1 CH2O); ChemSep v8.3 lists the same three Modified UNIFAC (Dortmund) groups for TEG with counts 4, 2, 2"}},
        "source": {"name": SRC_NAME, "reference": SRC_REF, "access": ACCESS,
                   "constants": f"MolecularWeight {MW}, CriticalTemperature {Tc} K, CriticalPressure {Pc} Pa, AcentricityFactor {om}"},
    }
    ud = {"components": {"user:triethylene-glycol": rec}}
    out = H / "teg-user-data.json"
    out.write_text(json.dumps(ud, indent=1) + "\n")
    print(json.dumps(notes))


if __name__ == '__main__':
    main(sys.argv[1])
