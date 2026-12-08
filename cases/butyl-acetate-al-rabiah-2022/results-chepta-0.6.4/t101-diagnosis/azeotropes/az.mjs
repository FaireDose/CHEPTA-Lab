const S="/home/user/chepta-064/node_modules/chepta/src";
const { createSystem } = await import(S+"/thermo/system.js");
const { pureBoilingPoints } = await import(S+"/equilibrium/bubble.js");
const { binaryAzeotropes, ternaryAzeotropes, findAzeotrope } = await import(S+"/equilibrium/azeotrope.js");
const NAMES={"1-butanol":"BuOH","acetic-acid":"acid","n-butyl-acetate":"BuAc","water":"water"};
const mk=(comps,cfg)=>{const c={components:comps,model:cfg.model,association:cfg.assoc};
  if(cfg.model==="NRTL"&&comps.includes("1-butanol")&&comps.includes("water")) c.sets={"1-butanol+water":"fitted-lladosa2008"};
  return createSystem(c);};
const cfgs={ "NRTL+dimer (CHEPTA)":{model:"NRTL",assoc:true}, "NRTL, no dimer":{model:"NRTL",assoc:false}, "ModUNIFAC2+dimer":{model:"MOD-UNIFAC-2",assoc:true}};
const Ps=[101.325,304,400,500];
const C=x=>x-273.15;
const out={};
for(const [cn,cfg] of Object.entries(cfgs)){
 out[cn]={};
 for(const P of Ps){
  const r={};
  const s4=mk(["1-butanol","acetic-acid","n-butyl-acetate","water"],cfg);
  r.pure=Object.fromEntries(pureBoilingPoints(s4,P).map((T,i)=>[NAMES[s4.ids?.[i]??i]??i,+C(T).toFixed(1)]));
  r.bin={};
  for(const pr of [["acetic-acid","1-butanol"],["1-butanol","n-butyl-acetate"],["acetic-acid","n-butyl-acetate"]]){
    const s=mk(pr,cfg); r.bin[pr.map(n=>NAMES[n]).join("-")]=binaryAzeotropes(s,P,200,{gaps:true}).map(a=>({x1:+a.x.toFixed(3),T_C:+C(a.T).toFixed(1),type:a.type}));
  }
  const s3=mk(["acetic-acid","1-butanol","n-butyl-acetate"],cfg);
  const t=ternaryAzeotropes(s3,P,ids=>mk(ids,cfg),{gaps:true});
  const extra=[[0.3,0.4,0.3],[0.5,0.3,0.2],[0.2,0.3,0.5],[0.4,0.2,0.4],[0.15,0.15,0.7],[0.6,0.3,0.1]];
  for(const x0 of extra){let z=null;try{z=findAzeotrope(s3,x0,P);}catch(e){} if(z&&Math.min(...z.x)>1e-3&&!t.some(o=>Math.hypot(...o.x.map((v,k)=>v-z.x[k]))<0.01)) t.push({...z,kind:"ternary"});}
  r.tern=t.filter(a=>a.kind==="ternary").map(a=>({x_acid_BuOH_BuAc:a.x.map(v=>+v.toFixed(3)),T_C:+C(a.T).toFixed(1)}));
  out[cn][P]=r;
  console.log(cn,P,JSON.stringify(r));
 }
}
// pair sources
const s4=mk(["1-butanol","acetic-acid","n-butyl-acetate","water"],cfgs["NRTL+dimer (CHEPTA)"]);
const prs=s4.pairs||s4.info?.pairs||s4.describe?.().pairs;
console.log("PAIRS",JSON.stringify((prs||[]).map(p=>({pair:p.pair,tier:p.tier,set:p.set,src:(typeof p.source==="string"?p.source:p.source?.name||JSON.stringify(p.source)).slice(0,140)}))));
import fs from "fs"; fs.writeFileSync("az.json",JSON.stringify(out,null,1));
