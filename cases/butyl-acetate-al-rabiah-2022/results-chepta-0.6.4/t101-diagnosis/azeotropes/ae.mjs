const S="/home/user/chepta-064/node_modules/chepta/src";
const { createSystem } = await import(S+"/thermo/system.js");
const { bubbleT } = await import(S+"/equilibrium/bubble.js");
for (const [lab,cfg] of [["NRTL+dimer",{model:"NRTL"}],["NRTL no dimer",{model:"NRTL",association:false}],["ModUNIFAC2+dimer",{model:"MOD-UNIFAC-2"}]]) for (const P of [101.325,324]) {
 const sys=createSystem({components:["acetic-acid","n-butyl-acetate"],...cfg});
 const row=[0.02,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.98].map(x=>{const r=bubbleT(sys,[x,1-x],P);const a=(r.y[0]/x)/(r.y[1]/(1-x));return `${x}:${a.toFixed(2)}`;});
 console.log(lab,P,"alpha(acid/ester) by x_acid:",row.join(" "));
}
