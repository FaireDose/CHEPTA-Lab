import json,sys
MW={'ethanol':46.069,'water':18.015,'ethyl-acetate':88.106,'acetic-acid':60.052}
def load(f):
    r=json.load(open(f)); v=r['value']; return r,v
def mass(s):
    fl=s['flow_kmol_h']; m={k:fl[k]*MW.get(k,0) for k in fl}; t=sum(m.values()); return t,{k:100*m[k]/t for k in m}
a,va=load(sys.argv[1]); b,vb=load(sys.argv[2])
print('loops A', [(l.get('iterations'),l.get('converged'),l.get('residual')) for l in va.get('loops',[])][:3])
print('loops B', [(l.get('iterations'),l.get('converged'),l.get('residual')) for l in vb.get('loops',[])][:3])
print('timing', a['run'].get('timing',{}).get('total_s'), b['run'].get('timing',{}).get('total_s'))
worst=[]
for sid in va['streams']:
    sa,sb=va['streams'][sid],vb['streams'].get(sid)
    if not sb: print('missing',sid); continue
    fa,fb=sa['F_kmol_h'],sb['F_kmol_h']
    worst.append((abs(fb-fa)/max(fa,1e-9),sid,fa,fb,sa['T_K'],sb['T_K']))
worst.sort(reverse=True)
for w in worst[:6]: print('  %s F %.4f -> %.4f (%.2e rel) T %.2f -> %.2f'%(w[1],w[2],w[3],w[0],w[4],w[5]))
for sid in sys.argv[3:]:
    ta,ma=mass(va['streams'][sid]); tb,mb=mass(vb['streams'][sid])
    print(sid,'kg/h %.1f -> %.1f'%(ta,tb), {k:'%.4f->%.4f'%(ma[k],mb[k]) for k in ma})
