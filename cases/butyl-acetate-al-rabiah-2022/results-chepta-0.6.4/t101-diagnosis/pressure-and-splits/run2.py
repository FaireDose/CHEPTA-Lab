import os, json, subprocess, sys, time, copy
SRC='/tmp/claude-0/s/274319231855/scratchpad/ba/x00-as-chepta.request.json'
base=json.load(open(SRC))
def make(rid, P=324.0, B=101.0, phases=None, model=None, N=None, fs=None, R=None):
    r=copy.deepcopy(base); fsh=r['input']['flowsheet']
    if model: fsh['thermo']={'model':model}
    for b in fsh['blocks']:
        if b['type']=='feed': b['spec']['P_kPa']=max(304,P)
        if b['type']=='column':
            s=b['spec']; s['P_kPa']=P; s['bottoms_kmol_h']=B
            if phases: s['phases']=phases
            if N: s['stages']=N
            if fs: s['feed_stage']=fs
            if R: s['reflux_ratio']=R
    f=f'{rid}.request.json'; json.dump(r,open(f,'w'),indent=1)
    t=time.time(); p=subprocess.run([os.environ.get('CHEPTA','/home/user/chepta-064/node_modules/.bin/chepta'),'request','--time-ms','600000',f],capture_output=True,text=True)
    open(f'{rid}.output.json','w').write(p.stdout)
    try: o=json.loads(p.stdout)
    except Exception: print(rid,'no json',p.stderr[:300],flush=True); return
    if o.get('outcome')!='ok': print(rid,o.get('outcome'),json.dumps(o.get('error'))[:500],flush=True); return
    s=o['value']['streams']; d=s['out-distillate']; b=s['out-bottoms']
    fm=lambda x:{k[:6]:round(v,2) for k,v in x['flow_kmol_h'].items() if k!='bdo'}
    print(f"{rid:28s} {time.time()-t:5.1f}s  top {fm(d)} T={d['T_K']-273.15:.1f}C  bottom {fm(b)} T={b['T_K']-273.15:.1f}C",flush=True)
runs={
 'a-P324-B101':dict(),
 'a-P405-B101':dict(P=405.0),
 'a-P506-B101':dict(P=506.0),
 'v-P324-B101-VLL':dict(phases='VLL'),
 'u-P324-B101-MODUNIFAC2':dict(model='MOD-UNIFAC-2'),
 'u-P506-B101-MODUNIFAC2':dict(model='MOD-UNIFAC-2',P=506.0),
 'uv-P506-B101-MODUNIFAC2-VLL':dict(model='MOD-UNIFAC-2',P=506.0,phases='VLL'),
 's-P324-B144':dict(B=144.0),
 's-P405-B144':dict(B=144.0,P=405.0),
 's-P506-B144':dict(B=144.0,P=506.0),
 'su-P324-B144-MODUNIFAC2':dict(B=144.0,model='MOD-UNIFAC-2'),
}
rid=sys.argv[1]; make(rid, **runs[rid])
