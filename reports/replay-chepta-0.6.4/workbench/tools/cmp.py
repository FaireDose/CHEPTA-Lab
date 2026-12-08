import json,sys
def diff(a,b,path=''):
    out=[]
    if isinstance(a,dict) and isinstance(b,dict):
        for k in sorted(set(a)|set(b)):
            if k not in a: out.append(f'{path}.{k}: added {json.dumps(b[k])[:150]}')
            elif k not in b: out.append(f'{path}.{k}: dropped (was {json.dumps(a[k])[:150]})')
            else: out+=diff(a[k],b[k],f'{path}.{k}')
    elif isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b): out.append(f'{path}: list length {len(a)} -> {len(b)}')
        for i,(x,y) in enumerate(zip(a,b)):
            tag = x.get('id') if isinstance(x,dict) and 'id' in x else i
            out+=diff(x,y,f'{path}[{tag}]')
    elif a!=b: out.append(f'{path}: {json.dumps(a)[:120]} -> {json.dumps(b)[:120]}')
    return out
a,b=json.load(open(sys.argv[1])),json.load(open(sys.argv[2]))
d=diff(a,b)
print(len(d),'differences'); print('\n'.join(d[:80]))
