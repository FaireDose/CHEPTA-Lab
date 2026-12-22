// Cheap check (Lab Turn 5): how much could the acetic acid + 1-butanol excess-enthalpy sign error (fitted-grob2004,
// CHEPTA known issue; Golikova 2023 Table 2) move T-101's energy balance?
// For each liquid stream of a saved T-101 result (feed and bottoms) and each stage liquid in the column profile, it
// computes the liquid's excess enthalpy H^E with CHEPTA's default sets, and with the acid + butanol pair made ideal
// (diagnostic user data: that pair's contribution removed). The pair's contribution d = H^E(default) - H^E(pair ideal).
// The fitted set gives about -500 J/mol at the binary maximum where +475 was measured, so the error in the pair's
// contribution is about -2 d (sign flipped, same size: an order-of-magnitude bound, not a fit; it also assumes
// Golikova's 313.15 K value holds at 410-445 K, which nothing measures).
// Usage: CHEPTA_DIR=<build> node he_check.mjs <result.output.json>
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { pathToFileURL } from "node:url";
const dir = process.env.CHEPTA_DIR;
const { system } = await import(pathToFileURL(join(dir, "src/index.js")).href);
const res = JSON.parse(readFileSync(process.argv[2], "utf8"));
const fs = JSON.parse(readFileSync(process.argv[2].replace(".output.json", ".request.json"), "utf8")).input.flowsheet;
const comps = fs.components;
const ideal = { pairs: { "acetic-acid+1-butanol": { NRTL: { b_ij: 0, b_ji: 0, alpha: 0.3 }, source: { name: "diagnostic" } } } };
const sA = system({ components: comps, model: "NRTL", sets: fs.thermo.sets });
const sB = system({ components: comps, model: "NRTL", sets: fs.thermo.sets, userData: ideal });
const out = [];
const row = (name, x, T, F) => {
  const a = sA.excessEnthalpy(x, T), b = sB.excessEnthalpy(x, T), d = a - b;
  out.push({ name, T_K: +T.toFixed(2), F_kmol_h: F == null ? null : +F.toFixed(2), HE_default: +a.toFixed(1), HE_pair_ideal: +b.toFixed(1),
    pair_contribution_J_mol: +d.toFixed(1), error_bound_kW: F == null ? null : +(2 * Math.abs(d) * F * 1000 / 3.6e6).toFixed(2) });
};
for (const [id, s] of Object.entries(res.value.streams)) if (s.VF === 0 || (s.VF != null && s.VF < 1e-9)) row(`stream ${id}`, s.z, s.T_K, s.F_kmol_h);
const col = res.value.blocks.T101;
for (const st of col.profile || []) row(`stage ${st.stage} liquid (${st.name || ""})`, comps.map(c => st.x[c] ?? 0), st.T_K, st.L_kmol_h);
const stage = out.filter(r => r.name.startsWith("stage"));
const worst = stage.reduce((m, r) => (r.error_bound_kW > m.error_bound_kW ? r : m), stage[0]);
console.log(JSON.stringify({ source: process.argv[2], condenser_kW: col.state.condenser_kW, reboiler_kW: col.state.reboiler_kW, net_duty_kW: col.duty_kW,
  worst_stage: worst, streams: out.filter(r => r.name.startsWith("stream")), stages: stage }, null, 1));
