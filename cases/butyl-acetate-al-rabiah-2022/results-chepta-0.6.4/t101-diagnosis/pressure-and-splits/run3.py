import os, json, subprocess, sys, time, copy
base=json.load(open('/tmp/claude-0/s/274319231855/scratchpad/ba/x00-as-chepta.request.json'))
def make(rid, feed, P, B, N=40, fs=20, R=3.0, model=None, src_out=None):
    r=copy.deepcopy(base); fsh=r['input']['flowsheet']
    if model: fsh['thermo']={'model':model}
    for b in fsh['blocks']:
        if b['type']=='feed':
            b['spec']['flow_kmol_h']={k:max(v,1e-6) for k,v in feed.items()}; b['spec']['P_kPa']=max(P,110); b['spec'].pop('T_K',None); b['spec']['VF']=0.0
        if b['type']=='column':
            s=b['spec']; s.update(P_kPa=P,bottoms_kmol_h=B,stages=N,feed_stage=fs,reflux_ratio=R,condenser='total')
    f=f'{rid}.request.json'; json.dump(r,open(f,'w'),indent=1)
    t=time.time(); p=subprocess.run(['/home/user/chepta-064/node_modules/.bin/chepta','request','--time-ms','600000',f],capture_output=True,text=True)
    open(f'{rid}.output.json','w').write(p.stdout)
    try: o=json.loads(p.stdout)
    except Exception: print(rid,'no json',p.stderr[:300],flush=True); return
    if o.get('outcome')!='ok': print(rid,o.get('outcome'),json.dumps(o.get('error'))[:300],flush=True); return
    s=o['value']['streams']; d=s['out-distillate']; b=s['out-bottoms']
    fm=lambda x:{k[:6]:round(v,2) for k,v in x['flow_kmol_h'].items() if k not in('bdo','water')}
    print(f"{rid:26s} {time.time()-t:5.1f}s top {fm(d)} T={d['T_K']-273.15:.1f}C | bottom {fm(b)} T={b['T_K']-273.15:.1f}C",flush=True)
fu={'1-butanol':1.92,'acetic-acid':42.8,'n-butyl-acetate':99.28,'water':0}
fn={'1-butanol':17.55,'acetic-acid':42.78,'n-butyl-acetate':83.67,'water':0}
f0={'1-butanol':0,'acetic-acid':42.8,'n-butyl-acetate':99.28,'water':0}
runs={
 't2-nobutanol-P101-B99-N80-R15':dict(feed=f0,P=101.325,B=99.28,N=80,fs=40,R=15.0),
 't2-nobutanol-P101-B99-N40-R3':dict(feed=f0,P=101.325,B=99.28),
 't2-nobutanol-P324-B99-N40-R3':dict(feed=f0,P=324.0,B=99.28),
 't2-unifacfeed-P101-B99':dict(feed=fu,P=101.325,B=99.3),
 't2-unifacfeed-P324-B99':dict(feed=fu,P=324.0,B=99.3),
 't2-unifacfeed-P101-B99-MU2':dict(feed=fu,P=101.325,B=99.3,model='MOD-UNIFAC-2'),
 't2-nrtlfeed-P324-B83':dict(feed=fn,P=324.0,B=83.0),
 's-P324-B144-N80-R10':None,
 't2-unifacfeed-P101-B99-N60-R8':dict(feed=fu,P=101.325,B=99.3,N=60,fs=30,R=8.0),
 't2-unifacfeed-P101-B99-N80-R15':dict(feed=fu,P=101.325,B=99.3,N=80,fs=40,R=15.0),
 't2-unifacfeed-P324-B99-N80-R15':dict(feed=fu,P=324.0,B=99.3,N=80,fs=40,R=15.0),
}
rid=sys.argv[1]
if rid=='s-P324-B144-N80-R10':
    exec(open('run2.py').read().split('runs={')[0]); make(rid,B=144.0,R=10.0)
else: make(rid,**runs[rid])
