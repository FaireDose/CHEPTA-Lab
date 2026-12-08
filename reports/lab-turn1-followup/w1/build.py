import json,sys,os
sys.path.insert(0,os.path.dirname(__file__)); from monitor import run_policy
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,'..','..','..'))
h=json.load(open(f'{HERE}/hist.json'))
def hist_of(o):
    out={'hist':None,'passes':None}
    def walk(x):
        if isinstance(x,dict):
            for k,v in x.items():
                if k=='history' and isinstance(v,list) and v and isinstance(v[0],(int,float)) and out['hist'] is None: out['hist']=v
                elif k=='passes' and isinstance(v,list) and v and isinstance(v[0],dict) and out['passes'] is None: out['passes']=v
                else: walk(v)
        elif isinstance(x,list):
            for v in x: walk(v)
    walk(o); return out
def times(n,total,passes=None):
    if passes and len(passes)>=n and all('s' in p for p in passes[:n]): sec=[p['s'] for p in passes[:n]]
    else: sec=[total/n]*n
    t=[];acc=0
    for x in sec: acc+=x; t.append(acc)
    return sec,t
rows=[]
def add(label,short,real,errs,sec,t,tol,plot):
    n,tt,what,why=run_policy(errs,sec,tol)
    rule=f"stops after {tt:.0f} s (pass {n}): {what.replace('stopped: ','')}; {why}" if 'stopped' in what else (f"keeps going to the end: {what}; {why}" )
    rows.append(dict(label=label,short=short,real=real,rule=rule,**({'t':t,'e':errs,'stopAt':n-1} if plot else {})))
# converging runs (capped reruns)
FULL={'meoh-cap26':f'{ROOT}/cases/methanol-co2-campos-2022/results-chepta-0.6.4/plant-pr-B4581.output.json','ba-cap190':f'{ROOT}/cases/butyl-acetate-al-rabiah-2022/results-chepta-0.6.4/c03a-plant-standin-printed-B524.82.output.json'}
import os.path
for f,label,short,real,tol,full_total,full_n in [('meoh-cap26','Methanol plant (paper start)','methanol','converged after 57 iterations, 507 s (first 26 shown)',1e-7,507.27,57),('ba-cap190','Butyl acetate loop c03a','butyl c03a','converged in 191 passes, 699 s',1e-5,698.8,191)]:
    if not os.path.getsize(f'{HERE}/{f}.output.json'): continue
    o=json.load(open(f'{HERE}/{f}.output.json')); x=hist_of(o)
    fo=json.load(open(FULL[f])); full=hist_of(fo)
    last=max(fo['value']['loops'],key=lambda l:l.get('iterations',0))['residual']
    if f=='meoh-cap26':
        errs=x['hist']; n=len(errs); sec,t=times(n,full_total*n/full_n)
    else:
        errs=x['hist']+[last]; n=len(errs); sec,t=times(n,full_total,full['passes'])
    add(label,short,real,errs,sec,t,tol,True)
el={'c02b-plant-standin':144.3,'c02c-plant-standin-broyden':1625.6,'c02d-plant-standin-direct400':811.1,'c02e-plant-standin-buoh100.931':114.3}
labels={'c02d-plant-standin-direct400':('Butyl acetate c02d','butyl c02d','stuck for 270 passes, 811 s: water had no way out of the loop (found later)'),
        'c02c-plant-standin-broyden':('Butyl acetate c02c','butyl c02c','error rose and fell for 45 passes, 1,626 s; then a column failed'),
        'c02b-plant-standin':('Butyl acetate c02b','c02b','stuck for 80 passes, 144 s (same water cause)'),
        'c02e-plant-standin-buoh100.931':('Butyl acetate c02e','c02e','slow drift for 23 passes, 114 s; then a flash failed'),
        'sec-loop':('Methanol section loop','sec-loop','got close (2e-6) but ran out of passes at 50'),
        'plant62-R-bottoms-open':('Ethyl acetate plant (open)','etac','wandered for 112 passes without settling'),
        'plant62-R-bottoms-warm-col5iter100':('Ethyl acetate plant (warm)','etac warm','wandered for 29 passes; then a column failed')}
seen=set()
for f,v in h.items():
    name=os.path.basename(f).replace('.output.json','')
    if name not in labels or name in seen or not v['hist'] or len(v['hist'])<20: continue
    if name=='plant62-R-bottoms-open' and len(v['hist'])<100: continue
    seen.add(name)
    errs=v['hist']; n=len(errs); total=el.get(name,10*n)
    sec,t=times(n,total)
    lab,short,real=labels[name]
    add(lab,short,real,errs,sec,t,1e-5 if name.startswith('c0') else 1e-6, name in ('c02d-plant-standin-direct400','c02c-plant-standin-broyden'))
json.dump(rows,open(f'{HERE}/w1data.json','w'))
for r in rows: print(r['label'],'|',r['real'],'|',r['rule'])
