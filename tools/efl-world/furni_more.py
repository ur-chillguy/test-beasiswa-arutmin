# Furnitur prosedural EFL World — 3 segmen (murah / menengah / mewah). Semua digambar sendiri (CC0 bagian proyek).
from PIL import Image, ImageDraw
A=255
def sh(c,k): return tuple(max(0,min(255,int(v+k))) for v in c[:3])
def C(c,k=0): return sh(c,k)+(A,)
GOLD=(226,180,64); MARB=(234,230,222); JATI=(118,70,38); KAYU=(178,126,76); PUTIH=(236,236,240); HITAM=(34,34,42); CHROME=(176,184,196)
def new(w,h): im=Image.new('RGBA',(w,h)); return im, ImageDraw.Draw(im)
def shadow(d,x0,y0,x1,y1,a=70): d.ellipse([x0,y0,x1,y1],fill=(20,20,30,a))
def box(d,x,y,w,top,front,col,ol=True,tk=28,fk=0):
    """balok 3/4: permukaan atas (top px) + muka depan (front px)."""
    d.rectangle([x,y,x+w-1,y+top-1],fill=C(col,tk)); d.rectangle([x,y+top,x+w-1,y+top+front-1],fill=C(col,fk))
    d.line([x,y+top,x+w-1,y+top],fill=C(col,-30))
    if ol: d.rectangle([x,y,x+w-1,y+top+front-1],outline=C(col,-60))
def gold_trim(d,x0,y0,x1,y1): d.rectangle([x0,y0,x1,y1],outline=C(GOLD)); d.point((x0,y0),fill=C(GOLD,40)); d.point((x1,y0),fill=C(GOLD,40))
def marble(d,x0,y0,x1,y1,base=MARB):
    d.rectangle([x0,y0,x1,y1],fill=C(base))
    for i in range(x0+3,x1-2,9): d.line([(i,y0+1),(i+5,y1-1)],fill=C(base,-34))
    d.line([(x0+1,y0+1),(x1-1,y0+1)],fill=C(base,14))

# ---------- RANJANG ----------
def bed(W,H,frame,sheet,blanket,head=12,gold=False,posts=False,trim=None):
    im,d=new(W,H); shadow(d,2,H-6,W-3,H-1)
    d.rectangle([1,4,W-2,4+head],fill=C(frame)); d.rectangle([1,4,W-2,6],fill=C(frame,30)); d.rectangle([1,4,W-2,4+head],outline=C(frame,-60))
    if gold:
        d.arc([W//2-12,-4,W//2+12,14],180,360,fill=C(GOLD,30),width=3); d.rectangle([4,7,W-5,4+head-3],outline=C(GOLD))
    d.rectangle([2,4+head,W-3,H-6],fill=C(sheet)); d.rectangle([2,4+head,W-3,H-6],outline=C(frame,-30))
    n=2 if W>40 else 1; pw=(W-8-(n-1)*3)//n
    for i in range(n): x=4+i*(pw+3); d.rounded_rectangle([x,6+head,x+pw-1,15+head],3,fill=C((250,250,246))); d.line([x+2,15+head,x+pw-3,15+head],fill=C((200,200,196)))
    by=19+head; d.rectangle([2,by,W-3,H-7],fill=C(blanket)); d.rectangle([2,by,W-3,by+2],fill=C(blanket,36))
    if trim: d.rectangle([2,H-10,W-3,H-8],fill=C(trim)); d.line([2,by+3,W-3,by+3],fill=C(trim))
    d.rectangle([1,H-7,W-2,H-4],fill=C(frame,-20))
    if posts:
        for x in (0,W-4): d.rectangle([x,0,x+3,H-4],fill=C(GOLD)); d.rectangle([x,0,x+1,H-4],fill=C(GOLD,40)); d.ellipse([x-1,-1,x+4,4],fill=C(GOLD,50))
    return im

# ---------- LEMARI / LACI ----------
def wardrobe(W,H,col,handle,kind=''):
    im,d=new(W,H); shadow(d,1,H-5,W-2,H-1)
    box(d,1,0,W-2,5,H-6,col)
    if kind=='plastik':
        d.line([W//2,8,W//2,H-8],fill=C(col,-40)); d.rectangle([4,8,W-5,H-9],outline=C(col,-25))
        for y in range(10,H-10,4): d.point((W//2,y),fill=C((240,240,240)))
        d.rectangle([W//2-1,H//2,W//2+1,H//2+3],fill=C((60,60,70)))
    else:
        d.line([W//2,7,W//2,H-7],fill=C(col,-50)); d.rectangle([3,7,W-4,H-8],outline=C(col,-30))
        d.rectangle([W//2-4,H//2-3,W//2-3,H//2+3],fill=C(handle)); d.rectangle([W//2+2,H//2-3,W//2+3,H//2+3],fill=C(handle))
    if kind=='ukir':
        d.polygon([(1,1),(W//2,-1),(W-2,1),(W-2,4),(1,4)],fill=C(GOLD)); gold_trim(d,3,7,W//2-2,H-8); gold_trim(d,W//2+1,7,W-4,H-8)
        for cx in (W//4,3*W//4): d.ellipse([cx-3,14,cx+3,20],outline=C(GOLD)); d.ellipse([cx-3,H-20,cx+3,H-14],outline=C(GOLD))
    d.rectangle([2,H-6,4,H-3],fill=C(col,-60)); d.rectangle([W-5,H-6,W-3,H-3],fill=C(col,-60))
    return im
def dresser(W,H,col,top=None,n=3,handle=(80,80,90),gold=False):
    im,d=new(W,H); shadow(d,1,H-5,W-2,H-1); box(d,1,0,W-2,6,H-8,col)
    if top=='marmer': marble(d,1,0,W-2,5)
    dh=(H-10)//n
    for i in range(n):
        y=7+i*dh; d.rectangle([3,y,W-4,y+dh-2],outline=C(col,-35)); hx=W//2
        d.rectangle([hx-4,y+dh//2-1,hx+3,y+dh//2],fill=C(GOLD if gold else handle))
    if gold: gold_trim(d,1,0,W-2,H-3)
    for x in (2,W-5): d.rectangle([x,H-3,x+2,H-1],fill=C(GOLD if gold else sh(col,-60)))
    return im

# ---------- MEJA ----------
def table(W,H,col,leg=None,top_h=8,legs=4,thin=False,glass=False,marm=False):
    im,d=new(W,H); shadow(d,3,H-5,W-4,H-1); leg=leg or sh(col,-40)
    ly=top_h+3
    for x in ([3,W-6] if legs==2 else [3,W-6,9,W-12]):
        d.rectangle([x,ly,x+2,H-4],fill=C(leg))
    if glass:
        d.rectangle([1,2,W-2,top_h+2],fill=(170,220,236,150)); d.rectangle([1,2,W-2,top_h+2],outline=C((120,170,190))); d.line([4,4,14,4],fill=(255,255,255,220)); d.rectangle([4,top_h+7,W-5,top_h+8],fill=C(leg))
    elif marm: marble(d,1,2,W-2,top_h+1); d.rectangle([1,top_h+2,W-2,top_h+4],fill=C(GOLD));
    else: box(d,1,2,W-2,top_h-1,3,col)
    return im
def exec_desk():
    im,d=new(92,40); shadow(d,2,35,89,39); box(d,1,4,90,12,20,JATI); gold_trim(d,1,4,90,35)
    d.rectangle([20,5,58,13],fill=C((40,90,60))); d.rectangle([20,5,58,13],outline=C(GOLD))
    d.rectangle([4,19,30,33],outline=C(JATI,-40)); d.rectangle([62,19,87,33],outline=C(JATI,-40))
    d.rectangle([15,25,19,26],fill=C(GOLD)); d.rectangle([72,25,76,26],fill=C(GOLD))
    d.rectangle([66,0,68,6],fill=C(GOLD)); d.polygon([(62,0),(73,0),(70,-3),(65,-3)],fill=C((30,110,70))); d.rectangle([62,0,73,1],fill=C((40,140,90)))
    d.rectangle([8,6,14,10],fill=C((240,240,232))); return im
def folding():
    im,d=new(28,24); shadow(d,2,19,25,23); box(d,1,3,26,7,3,(196,160,110)); d.line([4,13,23,21],fill=C((90,90,100)),width=2); d.line([23,13,4,21],fill=C((90,90,100)),width=2); return im

# ---------- KURSI / SOFA ----------
def sofa(col,W=64,feet=(60,40,30),trim=None,tufted=False):
    im,d=new(W,44); dk=sh(col,-50); lt=sh(col,35)
    shadow(d,4,38,W-4,43); d.rounded_rectangle([2,4,W-3,24],5,fill=dk+(A,)); d.rounded_rectangle([4,16,W-5,36],4,fill=col+(A,))
    n=max(2,(W-12)//28); cw=(W-12)//n
    for i in range(n):
        x=6+i*cw; d.rectangle([x,17,x+cw-3,20],fill=lt+(A,))
        if i: d.line([x-1,16,x-1,35],fill=dk+(A,))
    if tufted:
        for x in range(8,W-8,7):
            for y in (8,14): d.point((x,y),fill=C(col,-80))
    d.rounded_rectangle([0,12,8,38],3,fill=dk+(A,)); d.rounded_rectangle([W-9,12,W-1,38],3,fill=dk+(A,))
    if trim: d.line([2,4,W-3,4],fill=C(trim)); d.line([0,12,0,38],fill=C(trim)); d.line([W-1,12,W-1,38],fill=C(trim)); d.line([4,36,W-5,36],fill=C(trim))
    for x in (6,W-10): d.rectangle([x,37,x+3,41],fill=feet+(A,))
    return im
def bench():
    im,d=new(60,30); shadow(d,3,25,57,29); box(d,1,8,58,6,4,KAYU)
    for x in (4,52): d.rectangle([x,18,x+3,26],fill=C(KAYU,-50))
    d.rectangle([1,0,58,5],fill=C(KAYU,-10)); d.rectangle([1,0,58,5],outline=C(KAYU,-60))
    for x in (3,55): d.rectangle([x,5,x+2,9],fill=C(KAYU,-40))
    return im
def throne():
    im,d=new(30,46); shadow(d,3,41,27,45); V=(140,26,44)
    d.rectangle([4,4,25,26],fill=C(GOLD)); d.polygon([(4,4),(9,-1),(15,3),(20,-1),(25,4)],fill=C(GOLD,20)); d.rectangle([7,7,22,24],fill=C(V)); d.point((15,1),fill=C((90,200,240)))
    for x in range(9,22,4): d.point((x,14),fill=C(V,-50))
    d.rectangle([2,24,27,32],fill=C(GOLD)); d.rectangle([4,25,25,30],fill=C(V,20)); d.rectangle([0,20,4,34],fill=C(GOLD,-10)); d.rectangle([25,20,29,34],fill=C(GOLD,-10))
    for x in (3,24): d.rectangle([x,33,x+2,42],fill=C(GOLD,-30))
    return im
def beanbag(col,W=30,H=28,piping=None,dots=False):
    im,d=new(W,H); dk=sh(col,-55); lt=sh(col,40)
    shadow(d,2,H-6,W-2,H-1); d.ellipse([1,6,W-2,H-3],fill=dk+(A,)); d.ellipse([3,5,W-4,H-7],fill=col+(A,)); d.ellipse([8,8,W//2,13],fill=lt+(A,))
    if piping: d.arc([3,5,W-4,H-7],0,360,fill=C(piping))
    if dots:
        for x,y in ((10,16),(18,12),(22,19),(13,21)): d.point((x,y),fill=C(lt))
    return im

# ---------- KARPET ----------
def rug(W,H,c1,c2,pat='plain',c3=None):
    im,d=new(W,H)
    d.rounded_rectangle([2,2,W-3,H-3],4,fill=C(c1)); d.rounded_rectangle([5,5,W-6,H-6],3,outline=C(c2),width=2)
    if pat=='anyam':
        for y in range(4,H-4,4):
            for x in range(4+(y//4)%2*4,W-4,8): d.rectangle([x,y,x+3,y+1],fill=C(c1,-28))
        d.rectangle([2,2,W-3,H-3],outline=C(c1,-45))
    elif pat=='persia':
        c3=c3 or GOLD; cx,cy=W//2,H//2
        d.rectangle([9,9,W-10,H-10],outline=C(c3))
        d.polygon([(cx,12),(cx+18,cy),(cx,H-13),(cx-18,cy)],fill=C(c2)); d.polygon([(cx,18),(cx+10,cy),(cx,H-19),(cx-10,cy)],fill=C(c3))
        d.ellipse([cx-3,cy-3,cx+3,cy+3],fill=C(c1))
        for x,y in ((14,14),(W-15,14),(14,H-15),(W-15,H-15)): d.polygon([(x,y-4),(x+4,y),(x,y+4),(x-4,y)],fill=C(c3))
        for x in range(4,W-4,4): d.point((x,0),fill=C(c2)); d.point((x,H-1),fill=C(c2))
    elif pat=='yoga':
        d.rounded_rectangle([2,2,W-3,H-3],5,fill=C(c1));
        for y in range(6,H-6,6): d.line([5,y,W-6,y],fill=C(c1,-18))
    else:
        for i in range(8,H-8,6): d.point((W//2,i),fill=C(c2))
    return im

# ---------- LAMPU ----------
def bedside_lamp():
    im,d=new(26,36); shadow(d,2,31,23,35); box(d,2,14,22,5,14,KAYU); d.rectangle([9,24,16,25],fill=C(KAYU,-60))
    d.rectangle([12,9,13,14],fill=C((80,80,90))); d.polygon([(6,10),(19,10),(16,1),(9,1)],fill=C((246,226,170))); d.line([(6,10),(19,10)],fill=C((200,160,90))); return im
def floorlamp():
    im,d=new(18,60); d.ellipse([3,55,15,59],fill=(20,20,30,80)); d.rectangle([8,14,9,56],fill=(50,50,58,A)); d.rectangle([4,55,13,57],fill=(40,40,48,A))
    d.polygon([(3,14),(14,14),(12,3),(5,3)],fill=(240,214,150,A)); d.line([(3,14),(14,14)],fill=(190,150,80,A)); d.line([(5,3),(12,3)],fill=(255,240,200,A)); return im
def candelabra():
    im,d=new(26,62); shadow(d,4,57,21,61); d.rectangle([12,18,13,58],fill=C(GOLD)); d.rectangle([7,56,18,58],fill=C(GOLD,-20)); d.rectangle([9,53,16,56],fill=C(GOLD))
    d.ellipse([3,8,22,22],outline=C(GOLD),width=2)
    for x,y in ((3,15),(22,15),(12,8),(7,10),(17,10)):
        d.rectangle([x-1,y-5,x,y],fill=C((250,246,236))); d.point((x,y-7),fill=C((255,210,90))); d.point((x,y-6),fill=C((255,150,60)))
    for x,y in ((6,22),(12,24),(19,22),(9,27),(16,27)): d.line([(x,y),(x,y+3)],fill=(200,236,255,230)); d.point((x,y+4),fill=C((255,255,255)))
    return im

# ---------- RAK ----------
BOOKS=[(194,64,47),(47,111,179),(31,122,92),(232,161,58),(107,78,168),(220,220,210),(60,60,70)]
def shelf(W,H,col,rows,gold=False):
    im,d=new(W,H); shadow(d,1,H-5,W-2,H-1); box(d,1,0,W-2,4,H-5,col)
    rh=(H-8)//rows; k=0
    for r in range(rows):
        y=5+r*rh; d.rectangle([3,y,W-4,y+rh-3],fill=C(col,-55))
        x=4
        while x<W-6:
            bw=2+(k*7)%3; bh=rh-4-(k*5)%4; c=BOOKS[k%len(BOOKS)]; k+=1
            if (k*11)%9==0: x+=4; continue
            d.rectangle([x,y+rh-3-bh,x+bw-1,y+rh-4],fill=C(c)); x+=bw+1
        d.line([3,y+rh-3,W-4,y+rh-3],fill=C(GOLD) if gold else C(col,10))
    if gold: d.polygon([(1,0),(W//2,-1),(W-2,0),(W-2,3),(1,3)],fill=C(GOLD)); gold_trim(d,1,0,W-2,H-2)
    return im

# ---------- ELEKTRONIK ----------
def crt():
    im,d=new(30,36); shadow(d,2,31,27,35); box(d,2,20,26,4,10,KAYU)
    d.rounded_rectangle([4,2,25,20],3,fill=C((96,92,86))); d.rounded_rectangle([6,4,20,17],2,fill=C((60,90,100))); d.line([8,6,12,6],fill=C((160,200,210)))
    d.rectangle([22,6,23,7],fill=C((200,60,50))); d.rectangle([22,10,23,11],fill=C((40,40,40))); d.line([(12,2),(8,-2)],fill=C((40,40,40))); d.line([(16,2),(20,-2)],fill=C((40,40,40)))
    return im
def oled():
    im,d=new(92,50); shadow(d,3,45,88,49); marble(d,4,30,87,34); d.rectangle([4,35,87,44],fill=C((40,40,48))); gold_trim(d,4,30,87,44)
    d.rectangle([22,38,40,40],fill=C((70,70,80))); d.rectangle([50,38,68,40],fill=C((70,70,80)))
    d.rectangle([8,0,83,27],fill=C((18,18,22))); d.rectangle([10,2,81,25],fill=C((24,40,90)))
    for y in range(2,26): d.line([10,y,81,y],fill=(30+y,40+y*2,110+y*3,A))
    d.polygon([(30,25),(50,10),(66,25)],fill=C((40,60,120))); d.ellipse([60,6,66,12],fill=C((255,230,160))); d.rectangle([43,27,48,30],fill=C((30,30,36)))
    return im
def minifridge():
    im,d=new(24,32); shadow(d,1,27,22,31); box(d,1,0,22,4,26,(220,224,228)); d.rectangle([17,8,18,18],fill=C((120,120,130))); d.rectangle([4,22,8,23],fill=C((60,140,200))); return im
def fridge2():
    im,d=new(58,62); shadow(d,1,57,56,61); box(d,1,0,56,5,54,CHROME,tk=20)
    d.line([29,6,29,58],fill=C(CHROME,-60));
    for x in (25,32): d.rectangle([x,16,x+1,40],fill=C(GOLD))
    d.rectangle([6,12,18,24],fill=C((30,40,60))); d.rectangle([8,14,16,16],fill=C((90,220,250))); d.line([3,8,26,8],fill=C(CHROME,30))
    return im
def radio():
    im,d=new(26,20); shadow(d,2,15,23,19); d.rounded_rectangle([1,3,24,16],2,fill=C((150,40,36))); d.rectangle([3,5,13,14],fill=C((70,40,30)))
    for y in range(6,14,2): d.line([4,y,12,y],fill=C((40,24,20)))
    d.ellipse([16,6,21,11],fill=C((230,220,190))); d.rectangle([15,13,22,14],fill=C((230,220,190))); d.line([(18,3),(23,-2)],fill=C((120,120,130))); return im
def pcgaming():
    im,d=new(60,46); shadow(d,2,41,57,45); box(d,1,20,58,6,10,HITAM);
    for x in (4,53): d.rectangle([x,36,x+2,42],fill=C(HITAM,10))
    for x0 in (4,24):
        d.rectangle([x0,4,x0+18,18],fill=C((20,20,26))); d.rectangle([x0+1,5,x0+17,16],fill=C((40,60,120))); d.rectangle([x0+8,18,x0+10,21],fill=C((50,50,60)))
    d.rectangle([7,8,15,9],fill=C((120,240,180))); d.rectangle([27,8,38,13],fill=C((200,90,220)))
    d.rectangle([45,6,56,26],fill=C((26,26,32))); d.rectangle([47,8,54,24],outline=None,fill=C((40,40,48)))
    for i,c in enumerate([(255,60,90),(255,180,40),(80,240,140),(60,160,255),(180,90,255)]): d.line([47,9+i*3,54,9+i*3],fill=C(c))
    d.rectangle([12,22,30,24],fill=C((60,60,70))); d.ellipse([34,22,38,25],fill=C((200,60,220)))
    return im

# ---------- TANAMAN ----------
def pot(d,x0,y0,x1,y1,col): d.polygon([(x0,y0),(x1,y0),(x1-2,y1),(x0+2,y1)],fill=C(col)); d.line([x0,y0,x1,y0],fill=C(col,30))
def cactus():
    im,d=new(18,26); shadow(d,2,21,15,25); pot(d,3,15,14,23,(196,96,58)); g=(70,150,80)
    d.rounded_rectangle([7,2,11,16],2,fill=C(g)); d.rounded_rectangle([3,6,6,11],1,fill=C(g)); d.rectangle([5,10,7,11],fill=C(g)); d.rounded_rectangle([12,4,15,9],1,fill=C(g)); d.rectangle([11,8,12,9],fill=C(g))
    d.point((9,1),fill=C((240,120,170))); d.line([8,4,8,14],fill=C(g,30)); return im
def monstera():
    im,d=new(32,46); shadow(d,5,41,27,45); pot(d,9,32,23,44,(230,226,214)); g=(40,130,70)
    for cx,cy,r in ((10,14,8),(22,12,8),(16,6,7),(8,24,7),(24,24,7),(16,20,8)):
        d.ellipse([cx-r,cy-r//1.3,cx+r,cy+r//1.3],fill=C(g,(cx*3)%20-10)); d.line([(cx-r+2,cy),(cx+r-2,cy)],fill=C(g,-30)); d.point((cx-2,cy-2),fill=(0,0,0,0)); d.point((cx+3,cy+2),fill=(0,0,0,0))
    d.line([(16,32),(16,22)],fill=C((50,100,50))); return im
def bonsai():
    im,d=new(32,38); shadow(d,3,33,28,37); box(d,4,24,24,3,8,JATI); gold_trim(d,4,24,27,34)
    d.rectangle([9,19,22,24],fill=C((40,90,120))); d.line([9,19,22,19],fill=C((80,140,170)))
    d.line([(15,19),(13,13),(17,9),(20,6)],fill=C((90,60,40)),width=2); d.line([(14,13),(8,11)],fill=C((90,60,40)))
    for cx,cy,r in ((8,9,5),(20,5,6),(14,5,4),(24,10,4)): d.ellipse([cx-r,cy-r//1.5,cx+r,cy+r//1.5],fill=C((50,120,60),(cx%7)*3))
    return im

# ---------- MUSIK ----------
def guitar():
    im,d=new(20,42); shadow(d,3,37,17,41); d.line([(4,40),(10,30),(16,40)],fill=C((60,60,70)))
    d.rectangle([9,1,11,20],fill=C((80,50,30))); d.rectangle([8,0,12,3],fill=C((40,30,20)))
    d.ellipse([3,18,17,30],fill=C((200,120,50))); d.ellipse([4,25,16,37],fill=C((210,130,56))); d.ellipse([8,24,12,28],fill=C((40,24,16))); d.line([10,3,10,34],fill=C((230,230,230)))
    return im
def epiano():
    im,d=new(60,34); shadow(d,2,29,57,33); d.rectangle([1,6,58,16],fill=C((30,30,36))); d.rectangle([3,9,56,15],fill=C((246,246,240)))
    for x in range(5,56,4): d.line([x,9,x,15],fill=C((170,170,170)))
    for x in range(6,55,4):
        if (x//4)%7 not in (2,6): d.rectangle([x,9,x+1,12],fill=C((20,20,24)))
    d.rectangle([5,6,12,7],fill=C((90,220,140))); d.line([(6,16),(10,30)],fill=C((60,60,70)),width=2); d.line([(53,16),(49,30)],fill=C((60,60,70)),width=2); d.line([(10,30),(49,30)],fill=C((60,60,70)))
    return im
def grandpiano():
    im,d=new(62,62); shadow(d,4,54,58,61,80); B=(18,18,24)
    d.polygon([(4,30),(58,30),(58,14),(48,4),(26,2),(12,8),(4,18)],fill=C(B)); d.polygon([(8,28),(54,28),(54,16),(46,8),(28,6),(15,11),(8,20)],fill=C((180,140,70)))
    for x in range(14,52,3): d.line([(x,10+abs(x-30)//4),(x,27)],fill=C((220,200,150)))
    d.line([(4,18),(26,2)],fill=C((60,60,70))); d.rectangle([4,30,58,44],fill=C(B,8)); d.rectangle([6,32,56,38],fill=C((246,246,240)))
    for x in range(8,56,3): d.line([x,32,x,38],fill=C((170,170,170)))
    for x in range(9,55,3):
        if (x//3)%7 not in (2,6): d.rectangle([x,32,x+1,35],fill=C(B))
    d.line([4,30,58,30],fill=C((90,90,100))); d.rectangle([4,30,58,44],outline=C(GOLD))
    for x in (7,54): d.rectangle([x,44,x+2,56],fill=C(B,10)); d.rectangle([x,55,x+2,56],fill=C(GOLD))
    d.rectangle([24,48,38,51],fill=C(B,10)); d.rectangle([22,51,40,53],fill=C((120,30,40)))
    return im

# ---------- PENDINGIN ----------
def fan():
    im,d=new(24,46); shadow(d,4,41,20,45); d.ellipse([4,40,20,44],fill=C((60,60,70))); d.rectangle([11,18,12,41],fill=C((200,200,206)))
    d.ellipse([1,0,22,20],fill=C((120,170,210))); d.ellipse([1,0,22,20],outline=C((80,120,160)))
    for a in ((11,2,13,9),(13,10,21,12),(10,11,12,18),(2,8,10,10)): d.rectangle(a,fill=C((200,226,246)))
    d.ellipse([9,8,14,13],fill=C((60,60,70))); return im
def acport(col=PUTIH,H=40,gold=False):
    im,d=new(24,H); shadow(d,2,H-5,21,H-1); d.rounded_rectangle([2,0,21,H-4],4,fill=C(col)); d.rounded_rectangle([2,0,21,H-4],4,outline=C(col,-40))
    for y in range(6,16,2): d.line([5,y,18,y],fill=C(col,-35))
    d.rectangle([6,19,17,22],fill=C((30,40,60))); d.rectangle([8,20,11,21],fill=C((90,220,250)))
    if gold: d.line([2,H//2+6,21,H//2+6],fill=C(GOLD)); d.rectangle([9,H-12,14,H-10],fill=C(GOLD))
    return im

# ---------- MINUM / DAPUR ----------
def galon():
    im,d=new(20,36); shadow(d,2,31,17,35); d.rectangle([4,20,15,32],fill=C((90,90,100))); d.rectangle([4,20,15,32],outline=C((60,60,70)))
    d.rounded_rectangle([3,2,16,20],4,fill=(120,190,230,220)); d.line([5,6,5,16],fill=(230,250,255,230)); d.rectangle([7,0,12,3],fill=C((40,90,200))); return im
def espresso():
    im,d=new(30,38); shadow(d,1,33,28,37); marble(d,1,18,28,22); d.rectangle([1,23,28,33],fill=C(HITAM)); d.rectangle([1,18,28,33],outline=C(GOLD))
    d.rectangle([5,2,24,16],fill=C(CHROME)); d.rectangle([5,2,24,4],fill=C(CHROME,30)); d.rectangle([9,9,13,12],fill=C((40,40,46))); d.rectangle([16,7,21,9],fill=C((200,60,50)))
    d.rectangle([10,14,14,17],fill=C((240,240,236))); d.point((12,13),fill=C((90,50,30))); return im
def stove():
    im,d=new(28,24); shadow(d,2,19,25,23); box(d,1,8,26,8,6,(180,184,190)); d.ellipse([5,9,13,14],outline=C((60,60,70))); d.ellipse([15,9,23,14],outline=C((60,60,70)))
    d.rectangle([4,1,14,9],fill=C((150,60,50))); d.rectangle([3,1,15,2],fill=C((180,90,70))); d.line([15,4,20,4],fill=C((40,40,40))); d.point((7,-1),fill=C((240,240,240))); return im
def microwave():
    im,d=new(28,36); shadow(d,1,31,26,35); box(d,1,16,26,4,14,KAYU); d.rectangle([3,1,24,15],fill=C((236,236,232))); d.rectangle([5,4,17,13],fill=C((40,40,48))); d.rectangle([19,4,22,8],fill=C((60,200,120))); d.rectangle([3,1,24,15],outline=C((160,160,164))); return im
def island():
    im,d=new(92,48); shadow(d,2,43,89,47); marble(d,1,6,90,16); d.rectangle([1,17,90,38],fill=C((40,46,58))); d.rectangle([1,6,90,38],outline=C(GOLD))
    for x in (12,40,68): d.rectangle([x,22,x+18,34],outline=C((70,78,92))); d.rectangle([x+7,27,x+11,28],fill=C(GOLD))
    d.rectangle([60,4,74,8],fill=C(CHROME)); d.ellipse([20,2,30,9],fill=C((230,200,80))); d.ellipse([33,3,40,9],fill=C((200,60,50)))
    for x in (14,70): d.ellipse([x,40,x+10,46],fill=C((30,30,36))); d.rectangle([x+4,38,x+6,43],fill=C(GOLD))
    return im

# ---------- MEJA TAMU / DEKOR ----------
def corkboard():
    im,d=new(30,36); shadow(d,3,31,27,35); d.rectangle([0,0,29,24],fill=C((150,100,56))); d.rectangle([2,2,27,22],fill=C((206,160,104)))
    for x,y,c in ((4,4,(250,240,120)),(14,3,(240,240,240)),(6,13,(140,220,250)),(17,12,(250,160,180))): d.rectangle([x,y,x+8,y+7],fill=C(c)); d.point((x+4,y),fill=C((200,40,40)))
    for x in (5,24): d.line([(x,25),(x+(-3 if x<15 else 3),34)],fill=C((90,60,40)),width=2)
    return im
def painting():
    im,d=new(30,40); shadow(d,3,35,27,39); d.line([(15,10),(15,38)],fill=C((110,70,40)),width=2); d.line([(15,10),(4,38)],fill=C((110,70,40)),width=2); d.line([(15,10),(26,38)],fill=C((110,70,40)),width=2)
    d.rectangle([2,2,27,24],fill=C((176,120,50))); d.rectangle([4,4,25,22],fill=C((150,200,230))); d.rectangle([4,15,25,22],fill=C((70,140,80))); d.polygon([(6,15),(13,7),(20,15)],fill=C((110,120,130))); d.ellipse([19,6,23,10],fill=C((255,220,120)))
    d.rectangle([2,25,27,26],fill=C((110,70,40))); return im
def trophy():
    im,d=new(24,44); shadow(d,2,39,21,43); box(d,2,24,20,4,14,MARB); marble(d,2,24,21,27)
    d.rectangle([8,19,15,24],fill=C(GOLD,-20)); d.rectangle([10,14,13,19],fill=C(GOLD)); d.pieslice([4,-2,19,16],0,180,fill=C(GOLD)); d.rectangle([4,1,19,7],fill=C(GOLD))
    d.arc([0,2,7,11],90,270,fill=C(GOLD,-20),width=2); d.arc([16,2,23,11],270,90,fill=C(GOLD,-20),width=2); d.line([7,3,7,9],fill=C(GOLD,60)); d.rectangle([7,30,16,33],fill=C((40,40,46))); return im
def poster():
    im,d=new(30,40); d.rectangle([0,0,29,39],fill=(20,32,43,A)); d.rectangle([2,2,27,37],fill=(15,91,69,A)); d.rectangle([5,6,24,20],fill=(232,161,58,A)); d.rectangle([5,24,24,26],fill=(244,239,228,A)); d.rectangle([5,29,18,31],fill=(244,239,228,A)); return im

# ---------- AKUARIUM ----------
def fishbowl():
    im,d=new(22,32); shadow(d,3,27,19,31); box(d,4,18,14,3,8,KAYU); d.ellipse([2,2,19,19],fill=(150,210,240,170)); d.ellipse([2,2,19,19],outline=(200,236,255,230))
    d.rectangle([4,13,17,17],fill=(120,180,220,180)); d.polygon([(9,10),(13,8),(13,12)],fill=C((250,140,40))); d.polygon([(13,10),(15,8),(15,12)],fill=C((250,170,60))); d.line([6,5,8,4],fill=C((255,255,255))); return im
def tank(W,H,gold=False):
    im,d=new(W,H); shadow(d,1,H-5,W-2,H-1); th=H-18
    box(d,1,th,W-2,3,H-th-5,JATI if gold else (60,60,70))
    if gold: gold_trim(d,1,th,W-2,H-3)
    d.rectangle([2,2,W-3,th-1],fill=(70,150,200,200)); d.rectangle([2,2,W-3,5],fill=C((40,40,48))); d.rectangle([2,th-5,W-3,th-1],fill=C((220,200,150)))
    for x in range(6,W-6,9): d.line([(x,th-5),(x+1,th-14-(x%5))],fill=C((40,150,70)),width=2)
    fish=[(250,140,40),(240,240,250),(250,80,120),(90,200,250),(250,220,60)]
    for i,x in enumerate(range(10,W-10,13)):
        y=10+(i*7)%(max(4,th-20)); c=fish[i%5]; d.ellipse([x,y,x+5,y+3],fill=C(c)); d.polygon([(x,y+1),(x-3,y-1),(x-3,y+4)],fill=C(c))
    d.rectangle([2,2,W-3,th-1],outline=C(GOLD) if gold else C((40,40,48))); d.line([5,8,5,th-8],fill=(255,255,255,140))
    return im

# ---------- OLAHRAGA ----------
def bike():
    im,d=new(30,38); shadow(d,2,33,27,37); d.rectangle([3,32,26,34],fill=C((50,50,60)))
    d.line([(8,32),(12,14),(22,14),(24,32)],fill=C((200,60,50)),width=2); d.ellipse([16,18,26,28],outline=C((60,60,70)),width=2)
    d.rectangle([7,10,14,12],fill=C(HITAM)); d.line([(22,14),(24,5)],fill=C((80,80,90)),width=2); d.rectangle([21,3,28,5],fill=C(HITAM)); d.rectangle([23,6,27,9],fill=C((40,40,48))); d.point((25,7),fill=C((90,240,140)))
    return im
def treadmill():
    im,d=new(30,62); shadow(d,1,57,28,61); d.rectangle([3,18,26,58],fill=C((40,40,48))); d.rectangle([6,20,23,56],fill=C((24,24,30)))
    for y in range(22,56,5): d.line([7,y,22,y],fill=C((40,40,48)))
    d.rectangle([1,6,4,30],fill=C(CHROME)); d.rectangle([25,6,28,30],fill=C(CHROME)); d.rectangle([3,0,26,9],fill=C(HITAM)); d.rectangle([6,2,23,6],fill=C((30,60,120))); d.rectangle([8,3,14,4],fill=C((90,220,250))); d.line([3,9,26,9],fill=C(GOLD))
    return im

# ---------- SANTAI ----------
def console():
    im,d=new(30,22); shadow(d,2,17,27,21); d.rounded_rectangle([3,4,26,12],2,fill=C(PUTIH)); d.rectangle([3,8,26,9],fill=C(HITAM)); d.point((22,6),fill=C((60,160,255)))
    d.rounded_rectangle([5,13,15,19],3,fill=C(HITAM)); d.point((8,15),fill=C((200,200,210))); d.point((12,15),fill=C((90,200,255))); d.rounded_rectangle([17,14,25,19],3,fill=C((200,40,60))); return im
def billiard():
    im,d=new(92,62); shadow(d,3,56,88,61,80)
    d.rectangle([1,2,90,48],fill=C(JATI)); d.rectangle([1,2,90,48],outline=C(GOLD)); d.rectangle([6,7,85,43],fill=C((24,110,70)))
    for y in range(8,43,4): d.line([7,y,84,y],fill=C((28,120,76)))
    for x,y in ((5,6),(45,5),(85,6),(5,43),(45,44),(85,43)): d.ellipse([x-2,y-2,x+2,y+2],fill=C((10,10,12)))
    cols=[(250,220,60),(40,80,200),(200,40,40),(110,40,140),(250,120,40),(30,130,60),(130,30,30),(20,20,20)]
    k=0
    for r in range(4):
        for j in range(r+1): d.ellipse([60+r*4,23-r*2+j*4,62+r*4,25-r*2+j*4],fill=C(cols[k%8])); k+=1
    d.ellipse([26,24,29,27],fill=C((250,250,246))); d.line([(8,40),(25,27)],fill=C((210,170,110)),width=2)
    d.rectangle([1,48,90,54],fill=C(JATI,-20)); d.line([1,48,90,48],fill=C(GOLD))
    for x in (3,44,85): d.rectangle([x,54,x+3,58],fill=C(GOLD,-30))
    return im
