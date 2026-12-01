// Rule C: CHEPTA numbers behind the design choices (Wilson + plant user data, chepta 0.6.3). Lab's script.
//   node design_checks.mjs > results-chepta-0.6.3/design-checks.json
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const H = path.dirname(fileURLToPath(import.meta.url));
const M = await import(path.join(H, "../../node_modules/chepta/dist/chepta.mjs")); const CH = M.default ?? M;
const ud = JSON.parse(readFileSync(path.join(H, "property-data/plant-user-data.json"), "utf8"));
const ids = ["water", "ethylene-oxide", "ethylene-glycol", "diethylene-glycol", "user:triethylene-glycol"];
const s = CH.system({ components: ids, model: "WILSON", userData: ud });
const run = id => JSON.parse(readFileSync(path.join(H, "results-chepta-0.6.3", id + ".output.json"), "utf8")).value.streams;
const st = run("d01-once-through-r2");
const z = q => ids.map(i => (q.flow_kmol_h[i] ?? 0) / q.F_kmol_h);
const out = { chepta: "0.6.3", method: "WILSON + property-data/plant-user-data.json", from_run: "d01-once-through-r2", checks: [] };
const add = (what, f) => { try { out.checks.push({ what, ...f() }); } catch (e) { out.checks.push({ what, error: e.code, message: e.message.slice(0, 300) }); } };
for (const sid of ["3", "4"]) for (const T of [468.15]) add(`bubble pressure of stream ${sid} at ${T} K`, () => ({ P_kPa: +s.bubbleP(z(st[sid]), T).P.toFixed(1) }));
add("dew pressure of stream 3 at 468.15 K", () => ({ P_kPa: +s.dewP(z(st["3"]), 468.15).P.toFixed(1) }));
for (const [sid, label] of [["MEG", "MEG product"], ["DEG+TEG", "heavy product"], ["MEG-Column-FEED", "MEG column feed"]])
  for (const P of [13, 101.325]) add(`bubble temperature of the ${label} (${sid}) at ${P} kPa`, () => ({ T_C: +(s.bubbleT(z(st[sid]), P).T - 273.15).toFixed(2) }));
for (const P of [20, 101.325]) add(`bubble temperature of the dehydration bottoms (MEG-Column-FEED) at ${P} kPa`, () => ({ T_C: +(s.bubbleT(z(st["MEG-Column-FEED"]), P).T - 273.15).toFixed(2) }));
console.log(JSON.stringify(out, null, 1));
