// Rule A checks for the ethylene glycol plant on chepta 0.6.3 (Lab's script; run from the repository root or here):
//   node check_properties.mjs > check-properties-chepta-0.6.3.json
// 1. TEG user data (ChemSep v8.3) against independent open data; 2. the pairs CHEPTA estimates or Lab adds,
// against measured VLE (ThermoML Archive; Huang et al. 2012 Table 7 quoting Schilk & Hurd 1957 and Di Serio et al. 2002).
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const H = path.dirname(fileURLToPath(import.meta.url));
const M = await import(path.join(H, "../../../node_modules/chepta/dist/chepta.mjs")); const CH = M.default ?? M;
const udTeg = JSON.parse(readFileSync(path.join(H, "teg-user-data.json"), "utf8"));
const udPlant = JSON.parse(readFileSync(path.join(H, "plant-user-data.json"), "utf8"));
const ud = udTeg;
const meas = JSON.parse(readFileSync(path.join(H, "measured-vle-thermoml.json"), "utf8"));
const TEG = "user:triethylene-glycol";
const out = { chepta: JSON.parse(readFileSync(path.join(H, "../../../node_modules/chepta/package.json"), "utf8")).version, pure: [], binaries: [] };

// ---- 1. pure TEG
const p = CH.pure(TEG, { userData: ud });
const row = (what, T, model, ref, unit, src) => ({ what, T_K: T, chepta: model, reference: ref, unit, dev_pct: +((model / ref - 1) * 100).toFixed(2), source: src });
const stull = T => 100 * Math.pow(10, 6.7568 - 3715.222 / (T - 1.299));   // kPa; NIST WebBook Antoine (Stull 1947), 387-551.4 K
for (const T of [400, 450, 500, 550]) out.pure.push(row("vapour pressure", T, p.property("vapourPressure", T), stull(T), "kPa", "NIST WebBook, TEG phase-change data: Antoine, Stull 1947, 387-551.4 K"));
const y14 = meas.sets.find(s => s.doi === "10.1021/je401020e" && s.thermoml_index === 11);
for (const q of y14.points) out.pure.push(row("vapour pressure", q.v1, p.property("vapourPressure", q.v1), q.p1, "kPa", "Yang et al., J. Chem. Eng. Data 59 (2014) 1273, ThermoML data set 11"));
const f15 = meas.sets.find(s => s.doi === "10.1016/j.fluid.2015.07.030" && s.thermoml_index === 1);
for (const q of f15.points) out.pure.push(row("vapour pressure", q.v1, p.property("vapourPressure", q.v1), q.p1, "kPa", "Fluid Phase Equilib. (2015), doi:10.1016/j.fluid.2015.07.030, ThermoML data set 1 (ebulliometry)"));
for (const [T, h] of [[440, 72.2], [480, 68.5], [520, 64.6], [560, 60.8]]) out.pure.push(row("heat of vaporization", T, p.property("heatOfVaporization", T) / 1000, h, "kJ/mol", "NIST WebBook: Steele, Chirico et al. 2002 (ebulliometry, 442-562 K), +-0.3-0.5 kJ/mol"));
out.pure.push(row("liquid density", 298.15, p.property("liquidDensity", 298.15), 1120.7, "kg/m3", "Yang et al. 2014, ThermoML data set 9 (vibrating tube)"));
for (const q of meas.sets.find(s => s.doi === "10.1016/j.fluid.2015.07.030" && s.thermoml_index === 0)?.points ?? []) out.pure.push(row("liquid density", q.v1, p.property("liquidDensity", q.v1), q.p1, "kg/m3", "Fluid Phase Equilib. (2015), doi:10.1016/j.fluid.2015.07.030, ThermoML data set 0 (vibrating tube)"));
out.pure.push(row("liquid heat capacity", 298.15, p.property("liquidHeatCapacity", 298.15), 327.6, "J/mol/K", "NIST WebBook: Stephens and Tamplin, J. Chem. Eng. Data 24 (1979) 81 (Union Carbide data)"));
out.pure.push(row("liquid heat capacity", 298.15, p.property("liquidHeatCapacity", 298.15), 333.7, "J/mol/K", "NIST WebBook: Zaripov 1982"));
// normal boiling point: ChemSep 561.5 K; CAMEO 545 F = 558.15 K
let lo = 500, hi = 620; for (let k = 0; k < 60; k++) { const m = (lo + hi) / 2; (p.property("vapourPressure", m) < 101.325 ? lo = m : hi = m); }
out.pure.push(row("normal boiling point", null, lo, 558.15, "K", "NOAA CAMEO Chemicals datasheet: 545 F at 760 mmHg"));

// ---- 2. binaries: bubble points against measured data, NRTL (the plant method) and Wilson
// "WILSON+Lab": Wilson with Lab's fitted pairs (plant-user-data.json), the plant's method
const cfgOf = model => model === "WILSON+Lab" ? { model: "WILSON", userData: udPlant } : { model, userData: udTeg };
function bub(comps, model, x, P, T) {
  const s = CH.system({ components: comps, ...cfgOf(model) });
  return P != null ? s.bubbleT(x, P) : s.bubbleP(x, T);
}
function pairInfo(comps, model) {
  const s = CH.system({ components: comps, ...cfgOf(model) });
  return { pairs: s.info.pairs.map(q => ({ pair: q.pair ?? [q.i, q.j], tier: q.tier, set: q.set })), warnings: s.warnings() };
}
function series(label, comps, pts, src) {
  for (const model of ["NRTL", "WILSON", "WILSON+Lab"]) {
    const res = { label, model, components: comps, source: src, info: null, points: [] };
    try { res.info = pairInfo(comps, model); } catch (e) { res.info = { error: e.code, message: e.message }; out.binaries.push(res); continue; }
    for (const q of pts) {
      try {
        const r = bub(comps, model, q.x, q.P, q.T);
        res.points.push(q.P != null ? { x: q.x, P_kPa: q.P, T_meas: q.Tm, T_calc: +r.T.toFixed(2), dT: +(r.T - q.Tm).toFixed(2), y_meas: q.ym ?? null, y_calc: +r.y[0].toFixed(4) }
                                    : { x: q.x, T_K: q.T, P_meas: q.Pm, P_calc: +r.P.toFixed(1), dP_pct: +((r.P / q.Pm - 1) * 100).toFixed(1) });
      } catch (e) { res.points.push({ x: q.x, error: e.code, message: e.message.slice(0, 200) }); }
    }
    const d = res.points.filter(q => q.dT != null).map(q => Math.abs(q.dT));
    const dp = res.points.filter(q => q.dP_pct != null).map(q => Math.abs(q.dP_pct));
    res.AAD_T_K = d.length ? +(d.reduce((a, b) => a + b, 0) / d.length).toFixed(2) : null;
    res.max_T_K = d.length ? Math.max(...d) : null;
    res.AAD_P_pct = dp.length ? +(dp.reduce((a, b) => a + b, 0) / dp.length).toFixed(1) : null;
    out.binaries.push(res);
  }
}
// water + TEG, 85 kPa, T-x-y (Mostafazadeh et al. 2009)
{
  const t = meas.sets.find(s => s.doi === "10.1021/je800675u" && s.thermoml_index === 0), y = meas.sets.find(s => s.doi === "10.1021/je800675u" && s.thermoml_index === 1);
  series("water + TEG, 85 kPa", ["water", TEG], t.points.map((q, k) => ({ x: [q.v1, 1 - q.v1], P: 85, Tm: q.p1, ym: y.points[k].p1 })), "Mostafazadeh, Rahimpour, Shariati, J. Chem. Eng. Data 54 (2009) 876, ThermoML data sets 0-1");
}
{
  const t = meas.sets.find(s => s.doi === "10.1021/acs.jced.7b00945");
  series("water + TEG, 50-100 kPa, T-x", ["water", TEG], t.points.map(q => ({ x: [q.v2, 1 - q.v2], P: q.v1, Tm: q.p1 })), "Chouireb et al., J. Chem. Eng. Data 63 (2018) 2394, ThermoML data set 5");
}
{
  const t = meas.sets.find(s => s.doi === "10.1016/j.fluid.2015.07.030" && s.thermoml_index === 6);
  series("water + TEG, 53-96 kPa, T-x", ["water", TEG], t.points.filter(q => q.v1 > 0 && q.v1 < 1).map(q => ({ x: [q.v1, 1 - q.v1], P: q.v2, Tm: q.p1 })), "Fluid Phase Equilib. (2015), doi:10.1016/j.fluid.2015.07.030, ThermoML data set 6");
}
{
  const t = meas.sets.find(s => s.doi === "10.1021/je401020e" && s.thermoml_index === 18), y = meas.sets.find(s => s.doi === "10.1021/je401020e" && s.thermoml_index === 19);
  const pts = t.points.map((q, k) => ({ x: [q.v1, 1 - q.v1], P: q.v2, Tm: q.p1, ym: y.points[k].p1 })).filter(q => q.x[0] > 0 && q.x[0] < 1);
  series("DEG + TEG, 10-40 kPa", ["diethylene glycol", TEG], pts, "Yang et al., J. Chem. Eng. Data 59 (2014) 1273, ThermoML data sets 18-19");
}
// EO + water (Schilk & Hurd 1957, as quoted by Huang et al. 2012, Table 7, column p_exp): isobaric 0.44 MPa and two isothermal points
const hu = "Huang, Merker, Heilig, Hasse, Vrabec, Ind. Eng. Chem. Res. 51 (2012) 7428, doi:10.1021/ie300248z, Table 7 (author copy, Univ. Paderborn), experimental column quoting ";
series("EO + water, 440 kPa (bubble T)", ["ethylene oxide", "water"],
  [[330.65, 0.80], [334.35, 0.30], [338.75, 0.20], [350.95, 0.10], [368.35, 0.05], [390.85, 0.02], [370.0, 0.048]].map(([T, x]) => ({ x: [x, 1 - x], P: 440, Tm: T })), hu + "Schilk and Hurd, Shell report 240-57 (1957)");
series("EO + water, isothermal 0.31 MPa points (bubble P)", ["ethylene oxide", "water"],
  [[350.0, 0.06, 310], [370.0, 0.03, 310]].map(([T, x, P]) => ({ x: [x, 1 - x], T, Pm: P })), hu + "Schilk and Hurd 1957");
series("EO + MEG (bubble P)", ["ethylene oxide", "ethylene glycol"],
  [[360.15, 0.075, 220], [360.15, 0.13, 340], [378.15, 0.051, 210], [378.15, 0.10, 380]].map(([T, x, P]) => ({ x: [x, 1 - x], T, Pm: P })), hu + "Di Serio et al., Ind. Eng. Chem. Res. 41 (2002) 5196");
console.log(JSON.stringify(out, null, 1));
