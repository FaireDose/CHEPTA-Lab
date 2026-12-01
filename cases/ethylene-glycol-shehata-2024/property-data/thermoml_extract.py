#!/usr/bin/env python3
"""Extract the data sets of a ThermoML file (NIST TRC ThermoML Archive) into plain JSON: components, the properties
and variables of each data set, and its points. Lab's own script; the ThermoML file is passed as an argument and
read as data only.  python3 -I thermoml_extract.py <file.xml> [--summary]
"""
import json
import sys
import xml.etree.ElementTree as ET


def strip(tag):
    return tag.split('}', 1)[-1]


def kids(e, name):
    return [c for c in e if strip(c.tag) == name]


def kid(e, name):
    k = kids(e, name)
    return k[0] if k else None


def text(e, name):
    k = kid(e, name)
    return k.text.strip() if k is not None and k.text else None


def deep_text(e):
    return " ".join(t.strip() for t in e.itertext() if t.strip())


def main(path, summary=False):
    root = ET.parse(path).getroot()
    comps = {}
    for c in kids(root, 'Compound'):
        org = kid(c, 'RegNum')
        n = text(org, 'nOrgNum') if org is not None else None
        comps[n] = text(c, 'sCommonName')
    cit = kid(root, 'Citation')
    out = {"file": path.split('/')[-1], "citation": {k: text(cit, k) for k in ('sDOI', 'sPubName', 'yrPubYr', 'sTitle')} if cit is not None else None,
           "components": comps, "datasets": []}
    for k, pmd in enumerate(kids(root, 'PureOrMixtureData')):
        cs = [comps.get(text(kid(x, 'RegNum'), 'nOrgNum')) for x in kids(pmd, 'Component')]
        props = []
        for p in kids(pmd, 'Property'):
            props.append({"n": text(p, 'nPropNumber'), "what": deep_text(kid(p, 'Property-MethodID') or p)[:200],
                          "phase": [deep_text(x) for x in kids(p, 'PropPhaseID')]})
        cons = []
        for c in kids(pmd, 'Constraint'):
            cons.append({"what": deep_text(kid(c, 'ConstraintID')), "value": text(c, 'nConstraintValue')})
        var = []
        for v in kids(pmd, 'Variable'):
            vid = kid(v, 'VariableID')
            on = kid(vid, 'RegNum') if vid is not None else None
            var.append({"n": text(v, 'nVarNumber'), "what": deep_text(kid(vid, 'VariableType')) if vid is not None else None,
                        "of": comps.get(text(on, 'nOrgNum')) if on is not None else None})
        pts = []
        for nv in kids(pmd, 'NumValues'):
            row = {}
            for vv in kids(nv, 'VariableValue'):
                row['v' + text(vv, 'nVarNumber')] = float(text(vv, 'nVarValue'))
            for pv in kids(nv, 'PropertyValue'):
                row['p' + text(pv, 'nPropNumber')] = float(text(pv, 'nPropValue'))
            pts.append(row)
        ds = {"index": k, "components": cs, "properties": props, "constraints": cons, "variables": var, "n_points": len(pts)}
        if not summary:
            ds["points"] = pts
        out["datasets"].append(ds)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1], '--summary' in sys.argv)
