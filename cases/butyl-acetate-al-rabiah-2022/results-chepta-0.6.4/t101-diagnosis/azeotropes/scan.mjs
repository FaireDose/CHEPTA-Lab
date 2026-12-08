const S="/home/user/chepta-064/node_modules/chepta/src";
const { createSystem } = await import(S+"/thermo/system.js");
const { bubbleT } = await import(S+"/equilibrium/bubble.js");
const { findAzeotrope } = await import(S+"/equilibrium/azeotrope.js");
const comps=["acetic-acid","1-butanol","n-butyl-acetate"];
for (const assoc of [true,false]) for (const model of ["NRTL","MOD-UNIFAC-2"]) {
 if(!assoc && model!=="NRTL") continue;
 const sys=createSystem({components:comps,model,association:assoc});
 for (const P of (process.env.PS||"405,506,700").split(",").map(Number)) {
  const found=[];
  for (let a=0.05;a<0.95;a+=0.075) for (let b=0.05;a+b<0.97;b+=0.075){ let z=null; try{z=findAzeotrope(sys,[a,b,1-a-b],P);}catch(e){}
    if(z&&Math.min(...z.x)>1e-3&&!found.some(o=>Math.hypot(...o.x.map((v,k)=>v-z.x[k]))<0.01)) found.push(z);}
  // nearest-to-azeotrope point: min |y-x| on grid
  let best=null; for (let a=0.02;a<0.98;a+=0.02) for (let b=0.02;a+b<0.99;b+=0.02){const x=[a,b,1-a-b]; const r=bubbleT(sys,x,P); const d=Math.max(...r.y.map((y,i)=>Math.abs(y/x[i]-1))); if(!best||d<best.d) best={d,x,T:r.T};}
  console.log(`${model}${assoc?"+dimer":" no-dimer"} P=${P}: ternary ${found.length?found.map(z=>`[${z.x.map(v=>v.toFixed(3))}] ${(z.T-273.15).toFixed(1)}C`).join("; "):"none"} | closest max|K-1|=${best.d.toFixed(3)} at [${best.x.map(v=>v.toFixed(2))}] ${(best.T-273.15).toFixed(1)}C`);
 }
}
