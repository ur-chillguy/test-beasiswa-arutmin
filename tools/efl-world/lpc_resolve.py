import json,sys,os
sys.path.insert(0,'/home/claude/build'); from lpc_spec import SPEC
ROOT='/home/claude/ref/lpc'; FILES=set(l.strip() for l in open('/tmp/lpcfiles.txt'))
def pick(path,var):
    base='spritesheets/'+path
    if var:
        for v in [var,'gray','white','base']:
            f=base+'walk/'+v+'.png'
            if f in FILES: return f
    if base+'walk.png' in FILES: return base+'walk.png'
    for v in ['gray','white','base','steel']:
        f=base+'walk/'+v+'.png'
        if f in FILES: return f
    c=sorted(x for x in FILES if x.startswith(base+'walk/'))
    return c[0] if c else None
out={}; credits={}
for k,(d,var,ch) in SPEC.items():
    res={}
    if d.startswith('@'):
        for sx in ('male','female'): res[sx]=[(100 if 'eyes' in d else 50, pick(d[1:],var))]
    else:
        js=json.load(open(f'{ROOT}/sheet_definitions/{d}.json'))
        for c in js.get('credits',[]): credits[c['file']]=c
        for sx in ('male','female'):
            L=[]
            for lk,lv in js.items():
                if not lk.startswith('layer_') or lv.get('custom_animation'): continue
                p=lv.get(sx) or lv.get('male') or next((v for kk,v in lv.items() if kk not in('zPos',)),None)
                if not p: continue
                p=p.replace('${head}','human/male' if sx=='male' else 'human/female')
                f=pick(p,var)
                if f: L.append((lv['zPos'],f))
            res[sx]=L
    out[k]={'ch':ch,'layers':res}
    for sx in res:
        if not res[sx]: print('MISSING',k,sx,file=sys.stderr)
json.dump({'items':out,'credits':credits},open('/home/claude/build/lpc_resolved.json','w'),indent=1)
need=sorted({f for v in out.values() for L in v['layers'].values() for _,f in L})
open('/home/claude/build/lpc_need.txt','w').write('\n'.join(need))
print(len(need),'files')
