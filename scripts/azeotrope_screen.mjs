#!/usr/bin/env node
// Azeotrope and boiling-point screen at several pressures, before designing a distillation sequence.
//
// For every pressure and property model it reports, from the pinned CHEPTA's public API:
//   1. the pure boiling points;
//   2. every binary azeotrope (minimum- or maximum-boiling) of every pair;
//   3. every ternary azeotrope of every triple of components, found by Newton's method from a grid of starts;
//   4. for every triple, the point where the volatilities are closest to equal (max |K - 1|): a small value with no
//      azeotrope means a near-tangent pinch that a column can still stall on;
//   5. where each pair's parameters come from (fitted, databank or estimated), and the flags that matter for design:
//      a maximum-boiling azeotrope (or ternary) near or above the boiling point of a product named as a heavy
//      bottom product, a minimum-boiling one near or below a product named as a light top product, estimated pairs.
//
// The azeotrope search assumes one liquid. Each azeotrope found is then checked with CHEPTA's T-P flash just below
// its temperature: if that liquid splits into two, the azeotrope is heterogeneous (two liquids, a decanter can cross
// it), and its real temperature is where a vapour first appears over the two liquids, found by bisection with the
// same flash. Confirm design-critical ones with a flash or column allowing two liquids (phases "VLL").
//
// Usage (from the repository root, after `npm ci`):
//   node scripts/azeotrope_screen.mjs --components acetic-acid,1-butanol,n-butyl-acetate,water \
//     --pressures 101.325,304,405,506 --models NRTL,MOD-UNIFAC-2 --sets 1-butanol+water=fitted-lladosa2008 \
//     --heavy n-butyl-acetate [--light NAME] [--no-dimer] [--margin 5] [--json out.json]
// CHEPTA is taken from ./node_modules/chepta (the pin in package.json), or from CHEPTA_DIR if set.
// --no-dimer switches off acetic acid's vapour association through an engine option flowsheets cannot set today:
// a labelled diagnostic, not CHEPTA's normal physics.
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { resolve, join } from "node:path";
import { pathToFileURL } from "node:url";

const argv = process.argv.slice(2);
const opt = (k, d) => { const i = argv.indexOf(`--${k}`); return i < 0 ? d : argv[i + 1]; };
const flag = k => argv.includes(`--${k}`);
if (flag("help") || !opt("components")) {
  console.log(readFileSync(new URL(import.meta.url)).toString().split("\n").filter(l => l.startsWith("//")).map(l => l.slice(3)).join("\n"));
  process.exit(opt("components") ? 0 : 1);
}
const dir = process.env.CHEPTA_DIR || resolve("node_modules/chepta");
const pkg = join(dir, "package.json");
if (!existsSync(pkg)) { console.error(`No CHEPTA at ${dir}: run npm ci, or set CHEPTA_DIR.`); process.exit(2); }
const version = JSON.parse(readFileSync(pkg, "utf8")).version;
const C = await import(pathToFileURL(join(dir, "dist/chepta.mjs")).href);

const comps = opt("components").split(",");
const pressures = opt("pressures", "101.325").split(",").map(Number);
const models = opt("models", "NRTL").split(",");
const sets = Object.fromEntries((opt("sets", "") || "").split(",").filter(Boolean).map(s => s.split("=")));
const heavy = opt("heavy", null), light = opt("light", null);
const margin = Number(opt("margin", "5"));      // K: "near" a product's boiling point
const association = !flag("no-dimer");
const toC = T => T - 273.15;
const r1 = v => Math.round(v * 10) / 10, r3 = v => Math.round(v * 1000) / 1000;

const make = (ids, model) => {
  const s = Object.fromEntries(Object.entries(sets).filter(([k]) => k.split("+").every(c => ids.includes(c))));
  return C.createSystem({ components: ids, model, association, ...(model !== "MOD-UNIFAC-2" && Object.keys(s).length ? { sets: s } : {}) });
};
const pairsOf = a => a.flatMap((x, i) => a.slice(i + 1).map(y => [x, y]));
const triplesOf = a => a.flatMap((x, i) => a.slice(i + 1).flatMap((y, j) => a.slice(i + j + 2).map(z => [x, y, z])));

// Heterogeneous check: does the liquid at the azeotrope's composition split into two just below its temperature?
// If so, bisect the T-P flash for the temperature where the first vapour appears (the heteroazeotrope).
function hetero(sys, x, T, P) {
  const fl = Tq => { try { return C.flash(sys, { z: x, T: Tq, P }); } catch { return null; } };
  const below = fl(T - 0.5);
  if (!below || below.phases.filter(ph => ph.type === "liquid").length < 2) return null;
  let lo = T - 0.5, hi = T + 5, k = 0;
  while (k++ < 40) { const f = fl(lo); if (f && f.VF === 0) break; lo -= 5; }
  for (k = 0; k < 50 && hi - lo > 0.01; k++) { const m = (lo + hi) / 2, f = fl(m); if (f && f.VF > 0) hi = m; else lo = m; }
  const f = fl(hi), v = f?.phases.find(ph => ph.type === "vapour");
  return { T: hi, y: v ? v.composition : null };
}

function ternary(sys, P) {
  const found = [];
  for (let a = 0.05; a < 0.95; a += 0.1) for (let b = 0.05; a + b < 0.96; b += 0.1) {
    let z = null; try { z = C.findAzeotrope(sys, [a, b, 1 - a - b], P); } catch { /* a start that fails is skipped */ }
    if (z && Math.min(...z.x) > 1e-3 && !found.some(o => Math.hypot(...o.x.map((v, k) => v - z.x[k])) < 0.01)) found.push(z);
  }
  let best = null;
  for (let a = 0.02; a < 0.98; a += 0.04) for (let b = 0.02; a + b < 0.99; b += 0.04) {
    const x = [a, b, 1 - a - b]; let r; try { r = C.bubbleT(sys, x, P); } catch { continue; }
    const d = Math.max(...r.y.map((y, i) => Math.abs(y / x[i] - 1)));
    if (!best || d < best.d) best = { d, x, T: r.T };
  }
  return { found, best };
}

const out = { chepta: version, components: comps, pressures_kPa: pressures, models, sets, vapour_association: association, results: [] };
const lines = [`# Azeotrope screen (chepta ${version})`, "",
  `Components: ${comps.join(", ")}. Vapour association (acid dimer): ${association ? "on (CHEPTA's default)" : "**off (diagnostic)**"}. Homogeneous liquid: confirm any azeotrope with water using a flash or column allowing two liquids.`, ""];
for (const model of models) {
  let all; try { all = make(comps, model); } catch (e) { lines.push(`## ${model}: refused: ${e.message}`, ""); continue; }
  const src = (all.pairs || all.info?.pairs || []).map(p => ({ pair: p.pair, tier: p.tier, set: p.set,
    source: (typeof p.source === "string" ? p.source : p.source?.name || "").slice(0, 160) }));
  lines.push(`## ${model}`, "", "| Pair | Tier | Set | Source |", "|---|---|---|---|",
    ...src.map(p => `| ${p.pair.join(" + ")} | ${p.tier}${/predicted|estimated/.test(p.tier + p.set) ? " **(estimated)**" : ""} | ${p.set} | ${p.source.replace(/\|/g, "/")} |`), "");
  for (const P of pressures) {
    const row = { model, P_kPa: P, pure_C: {}, binary: [], ternary: [], nearest_equal_volatility: [], flags: [] };
    const tb = C.pureBoilingPoints(all, P);
    comps.forEach((c, i) => { row.pure_C[c] = r1(toC(tb[i])); });
    for (const pr of pairsOf(comps)) {
      let az = []; try { az = C.binaryAzeotropes(make(pr, model), P, 200, { gaps: true }); } catch (e) { row.binary.push({ pair: pr, error: e.message }); continue; }
      const ps = make(pr, model);
      for (const a of az) {
        const h = hetero(ps, [a.x, 1 - a.x], a.T, P);
        row.binary.push(h ? { pair: pr, x_first: r3(h.y ? h.y[0] : a.x), T_C: r1(toC(h.T)), type: "minimum-boiling, two liquids (heterogeneous)", one_liquid_estimate_C: r1(toC(a.T)) }
                          : { pair: pr, x_first: r3(a.x), T_C: r1(toC(a.T)), type: a.type });
      }
    }
    for (const tr of triplesOf(comps)) {
      let t; try { t = ternary(make(tr, model), P); } catch (e) { row.ternary.push({ triple: tr, error: e.message }); continue; }
      const ts = make(tr, model);
      for (const z of t.found) {
        const h = hetero(ts, z.x, z.T, P);
        row.ternary.push(h ? { triple: tr, x: (h.y || z.x).map(r3), T_C: r1(toC(h.T)), type: "ternary, two liquids (heterogeneous)", one_liquid_estimate_C: r1(toC(z.T)) }
                           : { triple: tr, x: z.x.map(r3), T_C: r1(toC(z.T)), type: "ternary" });
      }
      if (t.best) row.nearest_equal_volatility.push({ triple: tr, max_abs_K_minus_1: r3(t.best.d), x: t.best.x.map(r3), T_C: r1(toC(t.best.T)) });
    }
    // flags for design
    const hot = [...row.binary.filter(b => b.type === "maximum-boiling").map(b => ({ what: `${b.pair.join(" + ")} maximum-boiling azeotrope`, T: b.T_C })),
                 ...row.ternary.filter(t => !t.error && t.type === "ternary").map(t => ({ what: `${t.triple.join(" + ")} ternary azeotrope`, T: t.T_C }))];
    if (heavy) for (const h of hot) if (h.T >= row.pure_C[heavy] - margin)
      row.flags.push(`${h.what} at ${h.T} °C is ${h.T >= row.pure_C[heavy] ? "**above**" : "within " + margin + " K of"} ${heavy} (${row.pure_C[heavy]} °C): it will collect in the bottom with the product`);
    if (light) for (const b of row.binary.filter(b => b.type?.startsWith("minimum-boiling"))) if (b.T_C <= row.pure_C[light] + margin)
      row.flags.push(`${b.pair.join(" + ")} minimum-boiling azeotrope at ${b.T_C} °C is near or below ${light} (${row.pure_C[light]} °C): it will leave the top with the product`);
    for (const n of row.nearest_equal_volatility) if (n.max_abs_K_minus_1 < 0.02 && !row.ternary.some(t => t.triple?.join() === n.triple.join()))
      row.flags.push(`${n.triple.join(" + ")}: no ternary azeotrope, but the volatilities are within ${(n.max_abs_K_minus_1 * 100).toFixed(1)} % of each other near x = ${n.x.join("/")}, ${n.T_C} °C: a column crossing that region can pinch`);
    out.results.push(row);
    lines.push(`### ${model}, ${P} kPa`, "", "| Component | Boils at (°C) |", "|---|---:|",
      ...Object.entries(row.pure_C).sort((a, b) => a[1] - b[1]).map(([c, T]) => `| ${c} | ${T} |`), "",
      "| Azeotrope | Composition | T (°C) | Type |", "|---|---|---:|---|",
      ...row.binary.map(b => b.error ? `| ${b.pair.join(" + ")} | refused: ${b.error.slice(0, 80)} | | |` : `| ${b.pair.join(" + ")} | x(${b.pair[0]}) ${b.x_first} | ${b.T_C} | ${b.type}${b.one_liquid_estimate_C != null ? ` (one-liquid estimate ${b.one_liquid_estimate_C} °C, not physical)` : ""} |`),
      ...row.ternary.map(t => t.error ? `| ${t.triple.join(" + ")} | refused: ${t.error.slice(0, 80)} | | |` : `| ${t.triple.join(" + ")} | ${t.x.join(" / ")} | ${t.T_C} | ${t.type}${t.one_liquid_estimate_C != null ? ` (one-liquid estimate ${t.one_liquid_estimate_C} °C, not physical)` : ""} |`),
      "", "Closest to equal volatility in each triple: " + row.nearest_equal_volatility.map(n => `${n.triple.join("+")} ${(n.max_abs_K_minus_1 * 100).toFixed(1)} % at ${n.T_C} °C`).join("; "), "",
      ...(row.flags.length ? ["**Flags**", "", ...row.flags.map(f => `- ${f}`), ""] : ["No flags.", ""]));
  }
}
const md = lines.join("\n");
console.log(md);
if (opt("json")) writeFileSync(opt("json"), JSON.stringify(out, null, 1));
