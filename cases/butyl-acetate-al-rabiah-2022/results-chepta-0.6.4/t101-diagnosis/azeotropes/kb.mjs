import { createSystem } from "/home/user/chepta-064/node_modules/chepta/src/thermo/system.js";
import { bubbleT } from "/home/user/chepta-064/node_modules/chepta/src/equilibrium/bubble.js";
const comps = ["1-butanol", "acetic-acid", "n-butyl-acetate", "water"];
const ideal = { pairs: Object.fromEntries([["acetic-acid","1-butanol"],["1-butanol","n-butyl-acetate"],["n-butyl-acetate","water"],["acetic-acid","n-butyl-acetate"],["acetic-acid","water"]].map(p=>[p.join("+"),{NRTL:{b_ij:0,b_ji:0,alpha:0.3},source:{name:"diag"}}])) };
const cases = { "paper bottoms 6": [0.1, 1.0, 99.9, 0], "CHEPTA pinch (b03)": [14.2, 33.1, 53.7, 0], "ester + 5 % acid": [0, 5, 95, 0] };
for (const [name, n] of Object.entries(cases)) {
  const x = n.map(v => v / n.reduce((a, b) => a + b));
  for (const [lab, cfg] of [["NRTL, dimer on (CHEPTA)", {}], ["NRTL, dimer off", { association: false }], ["ideal liquid, dimer on", { userData: ideal }], ["ideal liquid, dimer off", { userData: ideal, association: false }]]) {
    const sys = createSystem({ components: comps, model: "NRTL", sets: { "1-butanol+water": "fitted-lladosa2008" }, ...cfg });
    const r = bubbleT(sys, x, 324);
    const K = r.y.map((y, i) => x[i] > 0 ? y / x[i] : NaN);
    console.log(`${name.padEnd(20)} ${lab.padEnd(26)} T=${r.T.toFixed(1)}  K(BuOH)=${K[0].toFixed(3)} K(acid)=${K[1].toFixed(3)} K(ester)=${K[2].toFixed(3)}  alpha(acid/ester)=${(K[1]/K[2]).toFixed(3)}`);
  }
}
