import json,colorsys
from PIL import Image
R=json.load(open('/home/claude/build/lpc_resolved.json'))['items']; ROOT='/home/claude/ref/lpc/'
def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def ramp(h):
    r,g,b=[c/255 for c in hx(h)]; H,L,S=colorsys.rgb_to_hls(r,g,b)
    st=[(-0.05,0.22,-0.25,0),(-0.03,0.5,0.0,0),(-0.012,0.75,0.04,0),(0,1,0,0),(0.015,1,-0.04,0.16),(0.03,1,-0.1,0.34)]
    out=[]
    for dh,mul,ds,up in st:
        l=L*mul+(1-L)*up; l=min(0.96,max(0.04,l)); s=min(1,max(0,S+ds))
        rr,gg,bb=colorsys.hls_to_rgb((H+dh)%1,l,s); out.append((int(rr*255),int(gg*255),int(bb*255)))
    return out
SKIN={'light':['#271920','#99423c','#cc8665','#E4A47C','#F9D5BA','#FAECE7']}
def recolor(im,rmp):
    px=im.load(); W,H=im.size; lums=[]
    for y in range(H):
        for x in range(W):
            r,g,b,a=px[x,y]
            if a>0: lums.append(0.3*r+0.59*g+0.11*b)
    if not lums: return im
    lo,hi=min(lums),max(lums); n=len(rmp); u=sorted(set(round(l) for l in lums)); rank={v:i for i,v in enumerate(u)}
    for y in range(H):
        for x in range(W):
            r,g,b,a=px[x,y]
            if a==0: continue
            l=0.3*r+0.59*g+0.11*b
            if len(u)<=8: i=round(rank[round(l)]*(n-1)/max(1,len(u)-1))
            else: t=(l-lo)/max(1,hi-lo); i=min(n-1,int(t*n))
            c=rmp[i]; px[x,y]=(c[0],c[1],c[2],a)
    return im
def layers(av,sx):
    L=[]
    def add(k,col):
        it=R[k]
        for z,f in it['layers'][sx]: L.append((z,f,col if it['ch']!='fixed' else None))
    add('body',SKN); add('head_'+('L' if sx=='male' else 'P'),SKN); add('eyes',None)
    for k,col in av: add(k,col)
    return sorted(L,key=lambda t:t[0])
cache={}
def frame(av,sx,row,col):
    c=Image.new('RGBA',(64,64))
    for z,f,colr in layers(av,sx):
        im=Image.open(ROOT+f).convert('RGBA').crop((col*64,row*64,col*64+64,row*64+64))
        if colr: im=recolor(im,colr if isinstance(colr,list) else ramp(colr))
        c.alpha_composite(im)
    return c
SKN=[hx(h) for h in SKIN['light']]
