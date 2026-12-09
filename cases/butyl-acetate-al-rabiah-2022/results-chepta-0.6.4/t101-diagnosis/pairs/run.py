import os, json, subprocess, sys, time, copy
SRC='/tmp/claude-0/s/274319231855/scratchpad/wt/lab-butyl-acetate-plant/cases/butyl-acetate-al-rabiah-2022/results-chepta-0.6.4/b04-diag-aabuoh-ideal-t101-N80-fs20-R6.0-B101.request.json'
base=json.load(open(SRC))
IDEAL=lambda: {"NRTL":{"b_ij":0.0,"b_ji":0.0,"alpha":0.3},"source":{"name":"CHEPTA-Lab diagnostic: the pair taken as ideal; not a property claim"}}
def make(rid, ideal_pairs, phases=None, N=None, fs=None, R=None):
    r=copy.deepcopy(base)
    if '1-butanol+water' in ideal_pairs: r['input']['flowsheet']['thermo'].pop('sets',None)
    if ideal_pairs: r['input']['user_data']={"pairs":{p:IDEAL() for p in ideal_pairs}}
    else: r['input'].pop('user_data',None)
    for b in r['input']['flowsheet']['blocks']:
        if b['type']=='column':
            if phases: b['spec']['phases']=phases
            if N: b['spec']['stages']=N
            if fs: b['spec']['feed_stage']=fs
            if R: b['spec']['reflux_ratio']=R
    f=f'{rid}.request.json'; json.dump(r,open(f,'w'),indent=1)
    t=time.time(); p=subprocess.run([os.environ.get('CHEPTA','/home/user/chepta-064/node_modules/.bin/chepta'),'request','--time-ms','300000',f],capture_output=True,text=True)
    open(f'{rid}.output.json','w').write(p.stdout)
    try: o=json.loads(p.stdout)
    except Exception: print(rid,'no json',p.stderr[:300]); return
    if o.get('outcome')!='ok': print(rid,o.get('outcome'),json.dumps(o.get('error'))[:400]); return
    s=o['value']['streams']; d=s['out-distillate']['flow_kmol_h']; b=s['out-bottoms']['flow_kmol_h']
    fm=lambda x:{k[:6]:round(v,2) for k,v in x.items() if k!='bdo'}
    print(f"{rid:34s} {time.time()-t:5.1f}s  top {fm(d)}  bottom {fm(b)} T_b={s['out-bottoms']['T_K']:.1f}")
runs={
 'y00-nodimer':[],
 'y01-nodimer-acid-buoh-ideal':['acetic-acid+1-butanol'],
 'y03-nodimer-+buac-water-ideal':['acetic-acid+1-butanol','n-butyl-acetate+water'],
 'y06-nodimer-all-ideal':['acetic-acid+1-butanol','1-butanol+n-butyl-acetate','n-butyl-acetate+water','1-butanol+water','acetic-acid+n-butyl-acetate','acetic-acid+water'],
 'x00-as-chepta':[],
 'x01-acid-buoh-ideal':['acetic-acid+1-butanol'],
 'x02-+buoh-buac-ideal':['acetic-acid+1-butanol','1-butanol+n-butyl-acetate'],
 'x03-+buac-water-ideal':['acetic-acid+1-butanol','n-butyl-acetate+water'],
 'x04-+buoh-water-ideal':['acetic-acid+1-butanol','1-butanol+water'],
 'x05-acid+buac-ideal':['acetic-acid+1-butanol','acetic-acid+n-butyl-acetate'],
 'x06-all-ideal':['acetic-acid+1-butanol','1-butanol+n-butyl-acetate','n-butyl-acetate+water','1-butanol+water','acetic-acid+n-butyl-acetate','acetic-acid+water'],
}
runs.update({'z-real-acid+buoh':['1-butanol+n-butyl-acetate', 'n-butyl-acetate+water', '1-butanol+water', 'acetic-acid+n-butyl-acetate', 'acetic-acid+water'],'z-real-buoh+buac':['acetic-acid+1-butanol', 'n-butyl-acetate+water', '1-butanol+water', 'acetic-acid+n-butyl-acetate', 'acetic-acid+water'],'z-real-buac+water':['acetic-acid+1-butanol', '1-butanol+n-butyl-acetate', '1-butanol+water', 'acetic-acid+n-butyl-acetate', 'acetic-acid+water'],'z-real-buoh+water':['acetic-acid+1-butanol', '1-butanol+n-butyl-acetate', 'n-butyl-acetate+water', 'acetic-acid+n-butyl-acetate', 'acetic-acid+water'],'z-real-acid+buac':['acetic-acid+1-butanol', '1-butanol+n-butyl-acetate', 'n-butyl-acetate+water', '1-butanol+water', 'acetic-acid+water'],'z-real-acid+water':['acetic-acid+1-butanol', '1-butanol+n-butyl-acetate', 'n-butyl-acetate+water', '1-butanol+water', 'acetic-acid+n-butyl-acetate']})
runs.update({'w1-ideal-acid-buac':['acetic-acid+n-butyl-acetate'],'w2-ideal-acid-buac-acid-buoh':['acetic-acid+n-butyl-acetate','acetic-acid+1-butanol'],'w3-ideal-acid-pairs-buac-water':['acetic-acid+n-butyl-acetate','acetic-acid+1-butanol','n-butyl-acetate+water']})
for rid in (sys.argv[1:] or runs): make(rid, runs[rid])
