import json,sys
KEY=['31-MEOH','30-WATER','32','24','39-REC','36-REC','44-PURGE','13','2']
def comp(s,c): return 100*s['flow_kmol_h'].get(c,0)/s['F_kmol_h'] if s['F_kmol_h'] else 0
for f in sys.argv[1:]:
    r=json.load(open(f)); v=r.get('value')
    print('==',f.split('/')[-2]+'/'+f.split('/')[-1], r.get('outcome'), (r.get('error') or {}).get('message','')[:300])
    if not v: continue
    l=v['loops'][0] if v.get('loops') else {}
    sg=l.get('safeguards') or []
    print('  loop it',l.get('iterations'),'tears',l.get('tears'),'safeguards',[ (s.get('action'),s.get('fraction')) for s in sg][:8], 'negNeg', l.get('negligibleNegative'), 'time', (r['run'].get('timing') or {}).get('total_s'), 'elapsed', r['run'].get('elapsed_ms'))
    S=v['streams']
    for k in KEY:
        s=S.get(k)
        if not s: print('  ',k,'missing'); continue
        print('   %-9s F=%9.2f T=%6.2fC MeOH=%7.3f%% H2O=%8.4f%% CO2=%7.3f%%'%(k,s['F_kmol_h'],s['T_K']-273.15,comp(s,'methanol'),comp(s,'water'),comp(s,'carbon-dioxide')))
    e=v.get('energy',{})
    print('   duties', {k:round(q['duty_kW']/1000,2) for k,q in e.items() if any(x in k for x in ['COLUMN','HE4','HE5','HE6','HE7','REACTOR1','CP1'])})
    b=v.get('balance',{})
    print('   balance energy_kW', b.get('energy_kW'), 'max mat', max(abs(x) for x in (b.get('material_kmol_h') or {0:0}).values()))
