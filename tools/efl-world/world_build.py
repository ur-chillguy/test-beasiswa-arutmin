import json, random, colorsys, os
from PIL import Image, ImageDraw
random.seed(11)
REF='/home/claude/ref/'
CO=Image.open(REF+'saland/data/textures/city_outside.png').convert('RGBA')
TER=Image.open(REF+'saland/data/textures/terrain.png').convert('RGBA')
TREE=Image.open(REF+'saland/data/textures/treetop.png').convert('RGBA')
SW=Image.open(REF+'evo/crates/client/assets/lpc-src/map/sidewalk_terrain.png').convert('RGBA')
ROAD=Image.open(REF+'evo/crates/client/assets/lpc-src/map/base_road_tile.png').convert('RGBA')
CRK=Image.open(REF+'evo/crates/client/assets/lpc-src/map/cracks_transparent.png').convert('RGBA')
CP=REF+'cuar/juego/assets/tilesets/props/'
T=32; COLS=32; ROWS=32; W=COLS*T; H=ROWS*T
def crop(im,b): return im.crop(b)
def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def ramp(h,n=6):
    r,g,b=[c/255 for c in hx(h)]; Hh,L,S=colorsys.rgb_to_hls(r,g,b)
    st=[(-0.05,0.25,-0.2,0),(-0.03,0.52,0,0),(-0.012,0.76,0.03,0),(0,1,0,0),(0.015,1,-0.04,0.15),(0.03,1,-0.1,0.32)]
    out=[]
    for dh,mul,ds,up in st:
        l=min(0.96,max(0.04,L*mul+(1-L)*up)); s=min(1,max(0,S+ds)); rr,gg,bb=colorsys.hls_to_rgb((Hh+dh)%1,l,s); out.append((int(rr*255),int(gg*255),int(bb*255)))
    return out
def gmap(im,h,strength=1.0):
    im=im.copy(); px=im.load(); w,hh=im.size; L=[]
    for y in range(hh):
        for x in range(w):
            r,g,b,a=px[x,y]
            if a: L.append(0.3*r+0.59*g+0.11*b)
    if not L: return im
    lo,hi=min(L),max(L); rp=ramp(h); n=len(rp)
    for y in range(hh):
        for x in range(w):
            r,g,b,a=px[x,y]
            if not a: continue
            t=(0.3*r+0.59*g+0.11*b-lo)/max(1,hi-lo); i=min(n-1,int(t*n)); c=rp[i]
            px[x,y]=tuple(int(c[k]*strength+(r,g,b)[k]*(1-strength)) for k in range(3))+(a,)
    return im
def tile_fill(dst,src,x0,y0,w,h):
    sw,sh=src.size
    for y in range(y0,y0+h,sh):
        for x in range(x0,x0+w,sw):
            c=src.crop((0,0,min(sw,x0+w-x),min(sh,y0+h-y))); dst.alpha_composite(c,(x,y))
def nine(src,w,h,c=32):
    sw,sh=src.size; out=Image.new('RGBA',(w,h))
    tl=src.crop((0,0,c,c)); tr=src.crop((sw-c,0,sw,c)); bl=src.crop((0,sh-c,c,sh)); br=src.crop((sw-c,sh-c,sw,sh))
    top=src.crop((c,0,sw-c,c)); bot=src.crop((c,sh-c,sw-c,sh)); lef=src.crop((0,c,c,sh-c)); rig=src.crop((sw-c,c,sw,sh-c)); mid=src.crop((c,c,sw-c,sh-c))
    tile_fill(out,mid,c,c,w-2*c,h-2*c); tile_fill(out,top,c,0,w-2*c,c); tile_fill(out,bot,c,h-c,w-2*c,c); tile_fill(out,lef,0,c,c,h-2*c); tile_fill(out,rig,w-c,c,c,h-2*c)
    out.alpha_composite(tl,(0,0)); out.alpha_composite(tr,(w-c,0)); out.alpha_composite(bl,(0,h-c)); out.alpha_composite(br,(w-c,h-c)); return out
def three(src,w):
    sw,sh=src.size; out=Image.new('RGBA',(w,sh)); c=32
    tile_fill(out,src.crop((c,0,sw-c,sh)),c,0,w-2*c,sh); out.alpha_composite(src.crop((0,0,c,sh)),(0,0)); out.alpha_composite(src.crop((sw-c,0,sw,sh)),(w-c,0)); return out

# ---------------- tiles ----------------
G_PLAIN=crop(TER,(32,288,64,320)); G_TUFT=[crop(TER,(x,352,x+32,384)) for x in (0,32,64)]; G_FLOW=[crop(TER,(x,352,x+32,384)) for x in (96,128,160)]
SIDE=crop(SW,(192,160,256,224)); STONE=crop(CO,(128,32,160,64)); WATER=crop(CO,(224,32,256,64)); WATER_TOP=crop(CO,(224,0,256,32))
POOL=crop(CO,(192,0,288,96))
ground=Image.new('RGBA',(W,H))
for r in range(ROWS):
    for c in range(COLS):
        v=random.random(); t=G_PLAIN if v<0.72 else (random.choice(G_TUFT) if v<0.95 else random.choice(G_FLOW))
        ground.alpha_composite(t,(c*T,r*T))
gd=ImageDraw.Draw(ground)
solid=[[0]*(W//16) for _ in range(H//16)]
def mark(x,y,w,h,v=1):
    for yy in range(max(0,y//16),min(H//16,(y+h+15)//16)):
        for xx in range(max(0,x//16),min(W//16,(x+w+15)//16)): solid[yy][xx]=v
# streets: (sidewalk row, road rows, sidewalk row)
STREETS=[(7,8,3),(17,18,3)]
for sw_r,rd_r,n in STREETS:
    tile_fill(ground,SIDE,0,sw_r*T,W,T); tile_fill(ground,SIDE,0,(rd_r+n)*T,W,T)
    tile_fill(ground,ROAD,0,rd_r*T,W,n*T)
    for i in range(4):
        cx=random.randrange(0,W-192); cy=rd_r*T+random.randrange(0,n*T-40); ox=random.choice([0,64,128]); oy=random.choice([0,32]); ground.alpha_composite(CRK.crop((ox,oy,ox+64,oy+48)),(cx,cy))
    y0=rd_r*T; y1=(rd_r+n)*T
    gd.rectangle([0,y0,W,y0+1],fill=(196,196,188,255)); gd.rectangle([0,y0+2,W,y0+3],fill=(60,62,70,255))
    gd.rectangle([0,y1-2,W,y1-1],fill=(150,150,144,255)); gd.rectangle([0,y1,W,y1+1],fill=(205,205,198,255))
    cy=(y0+y1)//2
    for x in range(0,W,32): gd.rectangle([x+6,cy-1,x+22,cy],fill=(236,226,170,255))
    for zx in (8*T+8,22*T+8):
        for i in range(0,n*T-8,8): gd.rectangle([zx,y0+6+i,zx+44,y0+9+i],fill=(232,232,226,255))
# plaza (band B center) and walkways
def stone(x,y,w,h,edge=True):
    tile_fill(ground,STONE,x,y,w,h)
    if edge: gd.rectangle([x,y,x+w-1,y+h-1],outline=(108,104,118,255))
stone(9*T,11*T+T,14*T,5*T)   # rows 12-16
stone(8*T,22*T,2*T,6*T); stone(22*T,22*T,2*T,6*T)  # paths in band C
stone(0,28*T,W,2*T,False)  # promenade rows 28-29
gd.rectangle([0,28*T,W,28*T+1],fill=(120,116,128,255))
tile_fill(ground,WATER,0,30*T,W,2*T); tile_fill(ground,WATER_TOP,0,30*T,W,T)
mark(0,30*T+8,W,2*T)
# park pond (band C left)

# fountain in plaza
ftn=nine(POOL,3*T,2*T); FX,FY=14*T+16,13*T+8; ground.alpha_composite(ftn,(FX,FY)); mark(FX+6,FY+8,3*T-12,2*T-12)
# map border
mark(0,0,W,16); mark(0,0,8,H); mark(W-8,0,8,H)

# ---------------- buildings ----------------
ROOF_G=crop(CO,(0,128,96,224)); ROOF_R=crop(CO,(96,128,192,224))
W_BRICK=crop(CO,(192,96,288,192)); W_PLAS=crop(CO,(288,96,384,192)); W_GRAY=crop(CO,(448,288,544,384))
WIN_ARCH=crop(CO,(579,78,605,124)); WIN_RECT=crop(CO,(610,81,638,127)); WIN_BR=crop(CO,(642,2,670,30)); WIN_BRF=crop(CO,(641,66,670,96))
DOOR2=crop(CO,(672,16,736,64)); DOORWAY=crop(CO,(576,135,608,194)); COLUMN=crop(CO,(740,234,767,320)); FLAG=crop(CO,(644,97,670,157))
B=[ # key, name, sign, tile x,y,w,h, wall tex, wall tint, roof color, window, style
 dict(k='perpus',n='Perpustakaan',sign='PERPUSTAKAAN',x=1,y=1,w=8,h=6,wall=W_PLAS,wt='#dfe6f2',roof='#4b5fa8',win='arch',acc='#2f6fb3',style='arch'),
 dict(k='aula',n='Aula Pembinaan',sign='AULA PEMBINAAN',x=11,y=0,w=10,h=7,wall=W_PLAS,wt=None,roof='#1f7a5c',win='rect',acc='#0f5b45',style='pillar'),
 dict(k='loket',n='Loket Sertifikat',sign='LOKET SERTIFIKAT',x=23,y=1,w=8,h=6,wall=W_BRICK,wt=None,roof='#c0612a',win='brown',acc='#a8641a',style='awning'),
 dict(k='izin',n='Kantor Administrasi',sign='ADMINISTRASI',x=1,y=12,w=7,h=5,wall=W_GRAY,wt='#c9ccd2',roof='#4b5563',win='rect',acc='#374151',style='office'),
 dict(k='arena',n='Arena Permainan',sign='ARENA',x=24,y=12,w=7,h=5,wall=W_GRAY,wt='#3a2b55',roof='#b0436e',win='dark',acc='#ff5fa2',style='neon'),
 dict(k='hall',n='Hall of Alumni',sign='HALL OF ALUMNI',x=10,y=22,w=12,h=6,wall=W_PLAS,wt='#efe4cf',roof='#8a6d3b',win='arch',acc='#c9892a',style='pillar'),
 dict(k='kamar',n='Asrama & Kost EFL',sign='ASRAMA & KOST',x=1,y=22,w=7,h=6,wall=W_BRICK,wt='#c9a27a',roof='#2f6fb3',win='brown',acc='#24467a',style='awning'),
 dict(k='panitia',n='Pos Panitia EFL',sign='POS PANITIA',x=24,y=22,w=7,h=6,wall=W_PLAS,wt='#e6ddf3',roof='#6b4ea8',win='brown',acc='#53398a',style='flag'),
]
def awning(w,col):
    a=Image.new('RGBA',(w,14)); d=ImageDraw.Draw(a); c1=hx(col); c2=(244,239,228)
    for i in range(0,w,8):
        d.rectangle([i,0,i+7,10],fill=(c1 if (i//8)%2==0 else c2)+(255,)); d.rectangle([i,11,i+7,12],fill=(c1 if (i//8)%2==0 else c2)+(255,)) if False else None
        d.pieslice([i,6,i+7,13],0,180,fill=(c1 if (i//8)%2==0 else c2)+(255,))
    d.line([0,0,w,0],fill=(60,40,30,255)); return a
def build(b):
    w=b['w']*T; h=b['h']*T; wallH=96; roofH=h-wallH; img=Image.new('RGBA',(w,h+6))
    roof=gmap(ROOF_G,b['roof']); img.alpha_composite(nine(roof,w,roofH+8),(0,0))
    wall=three(b['wall'] if not b['wt'] else gmap(b['wall'],b['wt'],0.85),w); img.alpha_composite(wall,(0,roofH))
    d=ImageDraw.Draw(img); d.rectangle([0,roofH,w-1,roofH+2],fill=(0,0,0,70))  # eave shadow
    dx=w//2; wins=[]; info={}
    # door
    if b['style']=='neon': dr=DOORWAY.resize((40,56),Image.NEAREST); img.alpha_composite(dr,(dx-20,h-56)); door=(dx-20,h-56,40,56)
    elif b['style']=='office':
        door=(dx-22,h-50,44,50); d.rectangle([dx-24,h-52,dx+23,h-1],fill=(55,60,70,255)); d.rectangle([dx-21,h-49,dx+20,h-1],fill=(150,200,225,255)); d.rectangle([dx-1,h-49,dx,h-1],fill=(55,60,70,255)); d.rectangle([dx-18,h-46,dx-12,h-30],fill=(205,235,250,255))
    else: img.alpha_composite(DOOR2,(dx-32,h-48)); door=(dx-32,h-48,64,48)
    d.rectangle([door[0]-4,h,door[0]+door[2]+3,h+5],fill=(170,164,152,255)); d.rectangle([door[0]-4,h+4,door[0]+door[2]+3,h+5],fill=(120,114,104,255))
    # windows
    WN={'arch':WIN_ARCH,'rect':WIN_RECT,'brown':WIN_BRF,'dark':WIN_BR}[b['win']]
    if b['win']=='dark': WN=gmap(WIN_BR,'#7b6cff',0.5)
    ww,wh=WN.size; slots=max(2,(w-40)//52); gap=(w-24)/slots
    for i in range(slots):
        x=int(12+gap*i+(gap-ww)/2)
        if abs(x+ww/2-dx)<(door[2]/2+ww/2+6): continue
        y=roofH+14 if wh>34 else roofH+26
        img.alpha_composite(WN,(x,y)); wins.append([x+2,y+2,ww-4,min(wh-6,40)])
    if b['style']=='awning':
        aw=awning(w-16,b['acc']); img.alpha_composite(aw,(8,roofH+14))
    if b['style']=='pillar':
        for i in range(5 if b['w']>=10 else 4):
            px=int(4+i*(w-35)/((5 if b['w']>=10 else 4)-1))
            if abs(px+13-dx)<44: continue
            colh=wallH-10; cx0=px+6; d.rectangle([cx0-3,roofH+4,cx0+16,roofH+8],fill=(236,230,214,255)); d.line([cx0-3,roofH+8,cx0+16,roofH+8],fill=(150,140,120,255))
            d.rectangle([cx0,roofH+9,cx0+13,roofH+4+colh],fill=(226,219,200,255)); d.rectangle([cx0,roofH+9,cx0+3,roofH+4+colh],fill=(246,242,230,255)); d.rectangle([cx0+11,roofH+9,cx0+13,roofH+4+colh],fill=(176,166,146,255))
            for k in (5,8): d.line([cx0+k,roofH+10,cx0+k,roofH+2+colh],fill=(196,188,168,255))
            d.rectangle([cx0-3,roofH+4+colh,cx0+16,roofH+8+colh],fill=(236,230,214,255)); d.line([cx0-3,roofH+8+colh,cx0+16,roofH+8+colh],fill=(120,112,96,255))
    if b['style']=='office':
        for i in range(3): ox=w-30-i*26; d.rectangle([ox,8,ox+18,22],fill=(150,156,166,255),outline=(70,74,84,255)); d.ellipse([ox+4,10,ox+14,20],outline=(90,96,106,255))
    if b['style']=='neon':
        d.rectangle([4,roofH+4,w-5,roofH+6],fill=(255,95,162,255))
    # sign plate
    sw=min(w-24,len(b['sign'])*7+20); sx=dx-sw//2; sy=roofH-12 if b['style']!='awning' else roofH-12
    c=hx(b['acc']); d.rectangle([sx-1,sy-1,sx+sw,sy+15],fill=(30,26,32,255)); d.rectangle([sx,sy,sx+sw-1,sy+14],fill=c+(255,)); d.rectangle([sx,sy+12,sx+sw-1,sy+14],fill=tuple(max(0,v-40) for v in c)+(255,))
    info.update(door=[door[0]+door[2]//2,h+4],sign=[sx,sy,sw,15],wins=wins,roofH=roofH)
    return img,info
sprites={}; world={'W':W,'H':H,'tile':T,'buildings':[],'props':[]}
for b in B:
    img,info=build(b); sprites['b_'+b['k']]=img
    X,Y=b['x']*T,b['y']*T
    world['buildings'].append(dict(k=b['k'],n=b['n'],sign=b['sign'],x=X,y=Y,w=img.width,h=b['h']*T,acc=b['acc'],roof=b['roof'],style=b['style'],
        door=[X+info['door'][0],Y+info['door'][1]+12],signr=[X+info['sign'][0],Y+info['sign'][1],info['sign'][2],info['sign'][3]],wins=[[X+a,Y+bb,c,dd] for a,bb,c,dd in info['wins']]))
    mark(X+2,Y+20,img.width-4,b['h']*T-22)
# ---------------- props ----------------
def trunk_tree(canopy,th=22):
    cw,ch=canopy.size; img=Image.new('RGBA',(cw,ch+th)); d=ImageDraw.Draw(img)
    cx=cw//2; d.ellipse([cx-26,ch+th-12,cx+26,ch+th-1],fill=(20,40,30,90))
    d.rectangle([cx-6,ch-14,cx+5,ch+th-5],fill=(92,60,38,255)); d.rectangle([cx-6,ch-14,cx-4,ch+th-5],fill=(122,84,52,255)); d.rectangle([cx+3,ch-14,cx+5,ch+th-5],fill=(64,40,26,255))
    d.rectangle([cx-7,ch+th-6,cx+6,ch+th-4],fill=(64,40,26,255))
    img.alpha_composite(canopy,(0,0)); return img
sprites['tree_r']=trunk_tree(TREE.crop((1,0,95,80)))
sprites['tree_p']=trunk_tree(TREE.crop((4,101,89,192)),16)
sprites['lamp']=crop(CO,(679,320,697,416)); sprites['lamp_on']=crop(CO,(711,320,729,352))
sprites['planter']=crop(CO,(480,385,512,416)); sprites['planter2']=crop(CO,(448,388,480,416))
def monument():
    # Monumen "EFL WORLD": undakan batu, tugu granit hijau EFL, huruf emas, bola dunia emas di puncak.
    FONT={'E':['111','100','110','100','111'],'F':['111','100','110','100','100'],'L':['100','100','100','100','111'],
          'W':['10001','10001','10101','10101','01010'],'O':['111','101','101','101','111'],'R':['110','101','110','101','101'],'D':['110','101','101','101','110']}
    W,H=52,88; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    G=(226,180,64); GL=(255,226,140); GD=(150,112,30); ST=(196,190,178); STL=(226,222,212); STD=(140,134,124)
    # undakan 3 tingkat
    for i,(x0,y0,x1,y1) in enumerate(((1,76,50,86),(4,69,47,76),(7,63,44,69))):
        d.rectangle([x0,y0,x1,y1],fill=ST+(255,)); d.rectangle([x0,y0,x1,y0+1],fill=STL+(255,)); d.rectangle([x0,y0,x1,y1],outline=STD+(255,))
    # tugu (meruncing sedikit)
    tx0,tx1,ty0,ty1=9,42,14,63; GR=(18,84,64)
    d.polygon([(tx0,ty1),(tx1,ty1),(tx1-2,ty0),(tx0+2,ty0)],fill=GR+(255,)); d.line([(tx0+2,ty0),(tx0,ty1)],fill=(40,120,92,255)); d.line([(tx1-2,ty0),(tx1,ty1)],fill=(10,52,40,255))
    d.rectangle([tx0+1,ty0-3,tx1-1,ty0],fill=G+(255,)); d.line([tx0+1,ty0-3,tx1-1,ty0-3],fill=GL+(255,))
    d.rectangle([tx0,ty1-3,tx1,ty1],fill=G+(255,)); d.line([tx0,ty1-3,tx1,ty1-3],fill=GL+(255,))
    def text(word,y,sc):
        widths=[len(FONT[c][0]) for c in word]; tw=sum(w*sc+sc for w in widths)-sc; x=(W-tw)//2
        for c,wc in zip(word,widths):
            for r,row in enumerate(FONT[c]):
                for k,b in enumerate(row):
                    if b=='1':
                        d.rectangle([x+k*sc+1,y+r*sc+1,x+k*sc+sc,y+r*sc+sc],fill=GD+(255,))  # bayangan
                        d.rectangle([x+k*sc,y+r*sc,x+k*sc+sc-1,y+r*sc+sc-1],fill=G+(255,))
                        d.point((x+k*sc,y+r*sc),fill=GL+(255,))
            x+=wc*sc+sc
    text('EFL',20,2); d.line([17,33,34,33],fill=G+(255,)); text('WORLD',37,1)
    # lambang kecil (bintang) di bawah tulisan
    cx=W//2; d.polygon([(cx,48),(cx+2,52),(cx,56),(cx-2,52)],fill=G+(255,))
    # bola dunia emas
    d.rectangle([cx-1,8,cx,11],fill=GD+(255,)); d.ellipse([cx-7,-1,cx+6,11],fill=G+(255,)); d.ellipse([cx-7,-1,cx+6,11],outline=GD+(255,))
    d.arc([cx-4,-1,cx+3,11],90,270,fill=GD+(255,)); d.line([cx-7,5,cx+6,5],fill=GD+(255,)); d.ellipse([cx-5,1,cx-2,4],fill=GL+(255,))
    return im
sprites['statue']=monument(); sprites['flag']=gmap(FLAG,'#0f5b45',1.0) if False else FLAG
# recolor only banner (reddish pixels) to EFL green
fl=FLAG.copy(); px=fl.load()
for yy in range(fl.height):
    for xx in range(fl.width):
        r,g,bb,a=px[xx,yy]
        if a and r>g+25: L=(0.3*r+0.59*g+0.11*bb)/255; px[xx,yy]=(int(15+L*60),int(91*L*1.6),int(69*L*1.5),a)
sprites['flag']=fl
for n in ['bin_green','boxes']:
    sprites[n]=Image.open(CP+n+'.png').convert('RGBA')
for n in ['car_red_h','car_blue_h','car_taxi_h','car_green_h','car_police_h']:
    im=Image.open(CP+n+'.png').convert('RGBA'); im=im.resize((round(im.width*0.56),round(im.height*0.56)),Image.LANCZOS)
    px=im.load()
    for yy in range(im.height):
        for xx in range(im.width):
            r,g,bb,a=px[xx,yy]; px[xx,yy]=(r,g,bb,255 if a>110 else 0)
    sprites[n]=im
sprites['boat']=crop(CO,(544,512,637,544))
sprites['fx_hit']=Image.open(REF+'pixel-asset-workshop/assets/art-runs/frontier-outpost/assets/fx/ground-impact-strip.png').convert('RGBA')  # CC0
def bench():
    im=Image.new('RGBA',(40,22)); d=ImageDraw.Draw(im)
    d.ellipse([2,16,38,21],fill=(20,30,20,70)); d.rectangle([4,12,7,19],fill=(48,52,60,255)); d.rectangle([32,12,35,19],fill=(48,52,60,255))
    for y,c in ((2,(150,98,58)),(6,(132,84,48))): d.rectangle([2,y,37,y+3],fill=c+(255,)); d.line([2,y,37,y],fill=(176,122,76,255))
    d.rectangle([1,11,38,14],fill=(160,106,62,255)); d.line([1,14,38,14],fill=(96,60,34,255)); d.rectangle([4,2,6,12],fill=(48,52,60,255)); d.rectangle([33,2,35,12],fill=(48,52,60,255)); return im
sprites['bench']=bench()
def board():
    im=Image.new('RGBA',(52,46)); d=ImageDraw.Draw(im)
    d.ellipse([6,40,46,45],fill=(20,30,20,70)); d.rectangle([8,28,11,42],fill=(90,60,36,255)); d.rectangle([40,28,43,42],fill=(90,60,36,255))
    d.rectangle([0,4,51,32],fill=(70,46,28,255)); d.rectangle([2,6,49,30],fill=(196,160,108,255))
    for (x,y,w,h,c) in [(5,9,12,14,(244,239,228)),(20,8,13,10,(232,195,90)),(36,10,10,15,(244,239,228)),(21,20,12,8,(178,214,236))]:
        d.rectangle([x,y,x+w,y+h],fill=c+(255,)); d.point((x+w//2,y),fill=(194,64,47,255))
        for k in range(y+3,y+h-1,3): d.line([x+2,k,x+w-2,k],fill=(140,140,150,255))
    d.rectangle([0,0,51,5],fill=(15,91,69,255)); return im
sprites['board']=board()
# place props
P=world['props']
def prop(s,x,y,sol=None):
    P.append([s,x,y]); 
    if sol: mark(x-sol[0]//2,y-sol[1],sol[0],sol[1])
DOORX=[bb['door'][0] for bb in world['buildings']]
for x in range(80,W,192):
    for sr in (7,17,11,21):
        lx=x+(96 if sr in (11,21) else 0)
        if lx>W-20 or any(abs(lx-dxx)<48 for dxx in DOORX): continue
        if sr in (11,21) and 8*T<lx<24*T and sr==11: continue
        prop('lamp',lx,sr*T+30,(10,8))
for x in (26*T,29*T): prop('planter',x,21*T+30,(26,12))
# tree border top/edges and park
for x in range(16,W,44):
    if random.random()<0.9: prop('tree_r' if random.random()<0.6 else 'tree_p',x+random.randint(-6,6),26,(14,10))
for (x,y) in [(9*T+14,4*T),(22*T+14,4*T),(22*T+18,14*T+20),(T-6,29*T-4),(31*T-14,26*T+16),(23*T+6,26*T+24),(T-12,13*T),(31*T-10,13*T)]:
    prop(random.choice(['tree_r','tree_r','tree_p']),x,y,(14,10))
prop('statue',FX+48,FY+44,None)
prop('flag',20*T+28,7*T-2,(6,6)); prop('flag',12*T-14,7*T-2,(6,6))
for (x,y) in [(11*T,13*T+6),(20*T,13*T+6),(11*T,16*T+2),(20*T,16*T+2),(12*T,29*T+8),(19*T,29*T+8)]:
    prop('bench',x,y,(36,8))
BOARD=[10*T+4,12*T+40]; prop('board',BOARD[0],BOARD[1],(46,8))
for (x,y) in [(8*T+20,7*T+28),(23*T+10,17*T+28),(9*T+8,21*T+28)]: prop('bin_green',x,y,(14,8))
prop('boat',6*T,31*T+20); prop('boat',25*T,31*T+14)
for bb in world['buildings']:
    if bb['k']=='panitia': P.append(['flag',bb['x']+bb['w']-22,bb['y']+70])
world['board']=BOARD; world['fountain']=[FX+48,FY+30]; world['spawn']=[12*T,15*T+26]
world['roads']=[[0,8*T,W,3*T],[0,18*T,W,3*T]]
world['canal']=[0,30*T,W,2*T]
# ---------------- atlas ----------------
names=sorted(sprites,key=lambda n:-sprites[n].height); AW=1024; x=y=rowh=0; rects={}
for n in names:
    im=sprites[n]
    if x+im.width>AW: x=0; y+=rowh+2; rowh=0
    rects[n]=[x,y,im.width,im.height]; x+=im.width+2; rowh=max(rowh,im.height)
atlas=Image.new('RGBA',(AW,y+rowh))
for n,(ax,ay,aw,ah) in rects.items(): atlas.alpha_composite(sprites[n],(ax,ay))
world['atlas']=rects
world['solid']=''.join(''.join(str(v) for v in row) for row in solid); world['gw']=W//16; world['gh']=H//16
os.makedirs('/home/claude/build/out/world',exist_ok=True)
ground.save('/home/claude/build/out/world/ground.png',optimize=True); atlas.save('/home/claude/build/out/world/atlas.png',optimize=True)
json.dump(world,open('/home/claude/build/out/world/world.json','w'),separators=(',',':'))
# preview composite
pv=ground.copy(); items=[]
for bb in world['buildings']: items.append((bb['y']+bb['h'],'b_'+bb['k'],bb['x'],bb['y']))
for s,px_,py_ in P: im=sprites[s]; items.append((py_,s,px_-im.width//2,py_-im.height))
for _,s,x_,y_ in sorted(items): pv.alpha_composite(sprites[s],(int(x_),int(y_))) if x_>=0 and y_>=0 else pv.paste(sprites[s],(int(x_),int(y_)),sprites[s])
pv.save('/tmp/world_preview.png')
print('atlas',atlas.size, os.path.getsize('/home/claude/build/out/world/ground.png'), os.path.getsize('/home/claude/build/out/world/atlas.png'))
