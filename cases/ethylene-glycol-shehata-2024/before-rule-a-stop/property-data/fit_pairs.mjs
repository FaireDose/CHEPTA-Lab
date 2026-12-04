// Lab's Wilson fits (derived values) for two pairs where CHEPTA's Modified UNIFAC 2.0 estimate misses open measured
// data (check_properties.mjs): water + TEG (69 bubble points, ThermoML) and EO + MEG (4 bubble pressures, Di Serio et
// al. 2002 as quoted by Huang et al. 2012 Table 7). Wilson as CHEPTA: Lambda_ij = exp(a_ij + b_ij / T); a_ij =
// ln(V_j / V_i) with CHEPTA's liquid molar volumes at 298.15 K (the ChemSep convention), b_ij and b_ji fitted by
// Nelder-Mead on bubble temperatures (water + TEG) or relative bubble pressures (EO + MEG), CHEPTA 0.6.3 evaluating.
//   node fit_pairs.mjs > fitted-wilson-pairs.json
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const H = path.dirname(fileURLToPath(import.meta.url));
const M = await import(path.join(H, "../../../node_modules/chepta/dist/chepta.mjs")); const CH = M.default ?? M;
const ud0 = JSON.parse(readFileSync(path.join(H, "teg-user-data.json"), "utf8"));
const meas = JSON.parse(readFileSync(path.join(H, "measured-vle-thermoml.json"), "utf8"));
const TEG = "user:triethylene-glycol";
function molarVolume(id) { const p = CH.pure(id, { userData: ud0 }); const rho = p.property("liquidDensity", 298.15); return p.MW ? p.MW / rho : null; }
function nm(f, x0, steps, iters = 400) {
  let s = [x0, ...x0.map((_, k) => x0.map((v, j) => v + (j === k ? steps[k] : 0)))].map(x => ({ x, f: f(x) }));
  for (let it = 0; it < iters; it++) {
    s.sort((a, b) => a.f - b.f);
    const n = x0.length, c = x0.map((_, j) => s.slice(0, n).reduce((a, p) => a + p.x[j], 0) / n);
    const w = s[n], pt = t => c.map((v, j) => v + t * (w.x[j] - v));
    const r = { x: pt(-1) }; r.f = f(r.x);
    if (r.f < s[0].f) { const e = { x: pt(-2) }; e.f = f(e.x); s[n] = e.f < r.f ? e : r; }
    else if (r.f < s[n - 1].f) s[n] = r;
    else { const k = { x: pt(0.5) }; k.f = f(k.x); if (k.f < w.f) s[n] = k; else s = s.map((p, i) => i === 0 ? p : ({ x: s[0].x.map((v, j) => v + 0.5 * (p.x[j] - v)) })).map(p => ({ x: p.x, f: p.f ?? f(p.x) })); }
    if (Math.abs(s[n].f - s[0].f) < 1e-10 * (1 + Math.abs(s[0].f))) break;
  }
  s.sort((a, b) => a.f - b.f); return s[0];
}
const out = { chepta: JSON.parse(readFileSync(path.join(H, "../../../node_modules/chepta/package.json"), "utf8")).version, kind: "derived (Lab's fit to measured data)", fits: [] };
function fit(label, i, j, ids, pts, objective, src) {
  const Vi = molarVolume(i), Vj = molarVolume(j);
  const a_ij = Math.log(Vj / Vi), a_ji = -a_ij;
  const key = `${ids[0]}+${ids[1]}`;
  const mk = b => ({ ...ud0, pairs: { [key]: { WILSON: { a_ij, a_ji, b_ij: b[0], b_ji: b[1] }, source: { name: "fit in progress" } } } });
  const resid = b => {
    const s = CH.system({ components: [i, j], model: "WILSON", userData: mk(b) });
    return pts.map(q => { try { return objective(s, q); } catch { return 50; } });
  };
  const f = b => resid(b).reduce((a, r) => a + r * r, 0);
  // coarse grid first (Nelder-Mead alone stopped in a poor local minimum for water + TEG), then Nelder-Mead from the best
  let start = [0, 0], fs = f(start);
  for (let b1 = -1500; b1 <= 1500; b1 += 150) for (let b2 = -1500; b2 <= 1500; b2 += 150) { const v = f([b1, b2]); if (v < fs) { fs = v; start = [b1, b2]; } }
  const best = nm(f, start, [100, 100]);
  const r = resid(best.x);
  out.fits.push({ label, pair: key, order: [i, j], model: "WILSON", a_ij, a_ji, b_ij: +best.x[0].toFixed(3), b_ji: +best.x[1].toFixed(3),
    V_m3_kmol_298K: { [i]: Vi, [j]: Vj }, n_points: pts.length, rms: Math.sqrt(best.f / pts.length), max_abs: Math.max(...r.map(Math.abs)), residuals: r.map(v => +v.toFixed(3)), data: src });
}
// water + TEG: 50-100 kPa (Chouireb et al. 2018) and 53-96 kPa (Fluid Phase Equilib. 2015), bubble T. The 85 kPa set of
// Mostafazadeh et al. 2009 is kept as a check only: at the TEG-rich end it lies about 15 K below both other sets
// (x_water 0.33: 404 K at 85 kPa against 421 K at 80 kPa (2015) and 411 K at 70 kPa (2018)).
{
  const b = meas.sets.find(s => s.doi === "10.1021/acs.jced.7b00945").points.map(q => ({ x: [q.v2, 1 - q.v2], P: q.v1, T: q.p1 }));
  const c = meas.sets.find(s => s.doi === "10.1016/j.fluid.2015.07.030" && s.thermoml_index === 6).points.filter(q => q.v1 > 0 && q.v1 < 1).map(q => ({ x: [q.v1, 1 - q.v1], P: q.v2, T: q.p1 }));
  fit("water + TEG", "water", TEG, ["water", TEG], [...b, ...c], (s, q) => s.bubbleT(q.x, q.P).T - q.T,
    "Chouireb et al., J. Chem. Eng. Data 63 (2018) 2394 (51 T-x, 50-100 kPa) and Fluid Phase Equilib. (2015), doi:10.1016/j.fluid.2015.07.030 (T-x-y, 53.33-95.99 kPa, ThermoML data set 6); NIST TRC ThermoML Archive, NIST open licence; residual = T_calc - T_meas (K)");
}
// EO + MEG: bubble pressures
fit("EO + MEG", "ethylene-oxide", "ethylene-glycol", ["ethylene-oxide", "ethylene-glycol"],
  [[360.15, 0.075, 220], [360.15, 0.13, 340], [378.15, 0.051, 210], [378.15, 0.10, 380]].map(([T, x, P]) => ({ x: [x, 1 - x], T, P })),
  (s, q) => s.bubbleP(q.x, q.T).P / q.P - 1,
  "Di Serio, Tesser, Dimiccoli, Santacesaria, Ind. Eng. Chem. Res. 41 (2002) 5196, as quoted by Huang et al., Ind. Eng. Chem. Res. 51 (2012), doi:10.1021/ie300248z, Table 7 (p_exp, two figures); residual = P_calc/P_meas - 1");
console.log(JSON.stringify(out, null, 1));
