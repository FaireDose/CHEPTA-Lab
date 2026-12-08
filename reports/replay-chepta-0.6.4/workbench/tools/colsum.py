import json,sys,glob
for f in sys.argv[1:]:
    r=json.load(open(f)); v=r.get('value'); rid=f.split('/')[-1].replace('.output.json','')
    if not v: print(f"{rid:28s} {r.get('outcome')} {(r.get('error') or {}).get('code')} {(r.get('error') or {}).get('message','')[:200]}"); continue
    S=v['streams']; out={}
    for k,s in S.items():
        out[k]=s
    def find(sub):
        for k,s in S.items():
            if sub in k: return s
    L=[s for k,s in S.items() if 'liquid' in k.lower() or 'dist' in k.lower()]
    print(rid, r.get('outcome'), (r['run'].get('timing') or {}).get('total_s'), {k:(round(s['F_kmol_h'],1), round(100*s['flow_kmol_h'].get('methanol',0)/max(s['F_kmol_h'],1e-9),3), round(100*s['flow_kmol_h'].get('water',0)/max(s['F_kmol_h'],1e-9),4)) for k,s in S.items() if s['F_kmol_h']>0})
