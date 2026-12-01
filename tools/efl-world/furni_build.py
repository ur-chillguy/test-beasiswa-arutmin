# Atlas furnitur & lantai kamar EFL World.
# Sumber: props Cuarentena (LPC Revised The Office / node 96827 / Beds; CC-BY-SA 3.0) + gambar prosedural kami.
import json, os
from PIL import Image, ImageDraw, ImageEnhance
P='/home/claude/ref/cuar/juego/assets/tilesets/props/'
OUT='/home/claude/build/out/world/'
def vivid(n):
    im=Image.open(P+n+'.png').convert('RGBA'); a=im.split()[3]
    c=ImageEnhance.Color(im.convert('RGB')).enhance(1.6); c=ImageEnhance.Contrast(c).enhance(1.08).convert('RGBA'); c.putalpha(a); return c
def rug(c1,c2):
    im=Image.new('RGBA',(64,64)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([2,6,61,59],6,fill=c1+(255,)); d.rounded_rectangle([6,10,57,55],4,outline=c2+(255,),width=2)
    for i in range(10,56,6): d.point((32,i),fill=c2+(255,))
    d.rectangle([2,6,61,7],fill=tuple(max(0,v-40) for v in c1)+(255,)); return im
def sofa(col):
    im=Image.new('RGBA',(64,44)); d=ImageDraw.Draw(im); dk=tuple(max(0,v-50) for v in col); lt=tuple(min(255,v+35) for v in col)
    d.ellipse([4,38,60,43],fill=(20,20,30,70)); d.rounded_rectangle([2,4,61,24],5,fill=dk+(255,)); d.rounded_rectangle([4,16,59,36],4,fill=col+(255,))
    d.rectangle([6,17,30,20],fill=lt+(255,)); d.rectangle([33,17,57,20],fill=lt+(255,)); d.line([32,16,32,35],fill=dk+(255,))
    d.rounded_rectangle([0,12,8,38],3,fill=dk+(255,)); d.rounded_rectangle([55,12,63,38],3,fill=dk+(255,)); d.rectangle([6,37,9,41],fill=(60,40,30,255)); d.rectangle([54,37,57,41],fill=(60,40,30,255)); return im
def beanbag(col):
    im=Image.new('RGBA',(30,28)); d=ImageDraw.Draw(im); dk=tuple(max(0,v-55) for v in col); lt=tuple(min(255,v+40) for v in col)
    d.ellipse([2,22,28,27],fill=(20,20,30,70)); d.ellipse([1,6,28,25],fill=dk+(255,)); d.ellipse([3,5,26,21],fill=col+(255,)); d.ellipse([8,8,15,12],fill=lt+(255,)); return im
def floorlamp():
    im=Image.new('RGBA',(18,60)); d=ImageDraw.Draw(im)
    d.ellipse([3,55,15,59],fill=(20,20,30,80)); d.rectangle([8,14,9,56],fill=(50,50,58,255)); d.rectangle([4,55,13,57],fill=(40,40,48,255))
    d.polygon([(3,14),(14,14),(12,3),(5,3)],fill=(240,214,150,255)); d.line([(3,14),(14,14)],fill=(190,150,80,255)); d.line([(5,3),(12,3)],fill=(255,240,200,255)); return im
def lowtable():
    im=Image.new('RGBA',(60,26)); d=ImageDraw.Draw(im)
    d.ellipse([4,21,56,25],fill=(20,20,30,70)); d.rectangle([2,6,57,13],fill=(150,98,58,255)); d.line([2,6,57,6],fill=(186,132,84,255)); d.rectangle([2,13,57,15],fill=(110,70,40,255))
    for x in (5,52): d.rectangle([x,15,x+2,21],fill=(90,58,34,255))
    d.rectangle([20,3,27,6],fill=(240,240,232,255)); d.rectangle([34,2,38,6],fill=(200,80,60,255)); return im
def poster():
    im=Image.new('RGBA',(30,40)); d=ImageDraw.Draw(im); d.rectangle([0,0,29,39],fill=(20,32,43,255)); d.rectangle([2,2,27,37],fill=(15,91,69,255)); d.rectangle([5,6,24,20],fill=(232,161,58,255)); d.rectangle([5,24,24,26],fill=(244,239,228,255)); d.rectangle([5,29,18,31],fill=(244,239,228,255)); return im
def gaming():
    im=Image.new('RGBA',(26,40)); d=ImageDraw.Draw(im); d.ellipse([3,35,23,39],fill=(20,20,30,80)); d.rounded_rectangle([5,0,21,22],4,fill=(30,30,38,255)); d.rectangle([9,3,17,18],fill=(194,64,47,255)); d.rounded_rectangle([3,20,23,28],3,fill=(40,40,50,255)); d.rectangle([12,28,14,34],fill=(60,60,70,255)); d.line([(6,35),(20,35)],fill=(60,60,70,255),width=2); return im
S={}
from furni_more import *
import furni_more as FM
FM_gaming=gaming(); FM_low=lowtable()
# id: (sprite, w, h, nama, harga, lantai, tier)  tier 1=Murah 2=Menengah 3=Mewah
F=[
 # Ranjang
 ('kasur',vivid('bed_gray'),1,2,'Kasur kayu',0,0,1),
 ('ranjang_double',bed(60,64,(150,100,60),(244,240,230),(60,110,170)),2,2,'Ranjang double',650,0,2),
 ('ranjang_emas',bed(62,66,(236,190,80),(250,246,236),(130,24,44),head=14,gold=True,posts=True,trim=GOLD),2,2,'Ranjang double emas',2800,0,3),
 # Lemari
 ('lemari_plastik',wardrobe(28,50,(120,180,220),(60,60,70),'plastik'),1,1,'Lemari plastik',120,0,1),
 ('lemari',vivid('cabinet_tall'),1,1,'Lemari pakaian',400,0,2),
 ('lemari_ukir',wardrobe(30,56,JATI,GOLD,'ukir'),1,1,'Lemari jati ukir',1800,0,3),
 # Laci
 ('laci_kecil',dresser(26,30,(236,236,232),n=3,handle=(120,170,220)),1,1,'Laci plastik',90,0,1),
 ('laci',vivid('cabinet'),3,1,'Lemari laci',350,0,2),
 ('laci_marmer',dresser(60,34,(244,242,236),top='marmer',n=2,gold=True),2,1,'Laci marmer emas',1500,0,3),
 # Meja kerja
 ('meja_lipat',folding(),1,1,'Meja lipat',80,0,1),
 ('meja_belajar',vivid('desk'),3,1,'Meja belajar',400,0,2),
 ('meja_eksekutif',exec_desk(),3,1,'Meja eksekutif',2200,0,3),
 # Kursi
 ('kursi',vivid('chair'),1,1,'Kursi',80,0,1),
 ('kursi_gaming',FM_gaming,1,1,'Kursi gaming',450,0,2),
 ('kursi_raja',throne(),1,1,'Kursi singgasana',1600,0,3),
 # Sofa
 ('bangku_kayu',bench(),2,1,'Bangku kayu',150,0,1),
 ('sofa_hijau',sofa((31,122,92)),2,1,'Sofa hijau',650,0,2),
 ('sofa_ungu',sofa((107,78,168)),2,1,'Sofa ungu',650,0,2),
 ('sofa_kulit',sofa((112,60,34),W=92,feet=GOLD,trim=GOLD,tufted=True),3,1,'Sofa kulit chesterfield',2400,0,3),
 # Beanbag
 ('beanbag_oranye',beanbag((232,161,58)),1,1,'Beanbag oranye',180,0,1),
 ('beanbag_biru',beanbag((47,111,179)),1,1,'Beanbag biru',180,0,1),
 ('beanbag_jumbo',beanbag((194,64,47),W=60,H=34,dots=True),2,1,'Beanbag jumbo',500,0,2),
 ('beanbag_velvet',beanbag((92,40,130),W=32,H=30,piping=GOLD),1,1,'Beanbag velvet',1200,0,3),
 # Karpet
 ('tikar_pandan',rug(64,64,(206,176,110),(150,110,60),'anyam'),2,2,'Tikar pandan',60,1,1),
 ('karpet_merah',rug(64,64,(176,58,46),(232,195,90)),2,2,'Karpet merah',300,1,2),
 ('karpet_biru',rug(64,64,(36,70,122),(127,208,230)),2,2,'Karpet biru',300,1,2),
 ('karpet_hijau',rug(64,64,(31,122,92),(216,255,196)),2,2,'Karpet hijau',300,1,2),
 ('karpet_persia',rug(96,64,(140,30,40),(30,50,110),'persia'),3,2,'Karpet Persia',1900,1,3),
 # Lampu
 ('lampu_tidur',bedside_lamp(),1,1,'Nakas & lampu tidur',110,0,1),
 ('lampu_berdiri',floorlamp(),1,1,'Lampu berdiri',350,0,2),
 ('lampu_kristal',candelabra(),1,1,'Lampu kristal emas',2400,0,3),
 # Rak
 ('rak_kecil',shelf(28,34,KAYU,2),1,1,'Rak kecil',100,0,1),
 ('rak_buku',vivid('bookshelf'),1,1,'Rak buku',300,0,2),
 ('rak_perpustakaan',shelf(60,60,JATI,4,gold=True),2,1,'Rak perpustakaan',1600,0,3),
 # TV
 ('tv_tabung',crt(),1,1,'TV tabung',150,0,1),
 ('tv',vivid('tv'),3,1,'Televisi',700,0,2),
 ('tv_oled',oled(),3,1,'TV OLED 75 inci',2800,0,3),
 # Kulkas
 ('kulkas_mini',minifridge(),1,1,'Kulkas mini',200,0,1),
 ('kulkas',vivid('fridge'),1,1,'Kulkas',500,0,2),
 ('kulkas_2pintu',fridge2(),2,1,'Kulkas 2 pintu',2000,0,3),
 # Tanaman
 ('kaktus',cactus(),1,1,'Kaktus mini',50,0,1),
 ('tanaman',vivid('plant'),1,1,'Tanaman hias',120,0,1),
 ('monstera',monstera(),1,1,'Monstera',350,0,2),
 ('bonsai',bonsai(),1,1,'Bonsai',1500,0,3),
 # Elektronik
 ('radio',radio(),1,1,'Radio jadul',90,0,1),
 ('laptop',vivid('laptop'),1,1,'Laptop',600,0,2),
 ('pc_gaming',pcgaming(),2,1,'PC gaming RGB',2600,0,3),
 # Musik
 ('gitar',guitar(),1,1,'Gitar akustik',180,0,1),
 ('keyboard_piano',epiano(),2,1,'Keyboard piano',750,0,2),
 ('piano_grand',grandpiano(),2,2,'Grand piano',3000,0,3),
 # Pendingin
 ('kipas_angin',fan(),1,1,'Kipas angin',90,0,1),
 ('ac_portable',acport(),1,1,'AC portable',650,0,2),
 ('ac_premium',acport((40,44,54),H=56,gold=True),1,1,'AC menara premium',1800,0,3),
 # Minuman
 ('galon',galon(),1,1,'Galon & rak',60,0,1),
 ('dispenser',vivid('cooler'),1,1,'Dispenser',300,0,2),
 ('mesin_kopi',espresso(),1,1,'Mesin kopi espresso',1500,0,3),
 # Dapur
 ('kompor_portabel',stove(),1,1,'Kompor portabel',100,0,1),
 ('microwave',microwave(),1,1,'Microwave',450,0,2),
 ('kitchen_island',island(),3,1,'Kitchen island marmer',2600,0,3),
 # Meja tamu
 ('meja_lesehan',FM_low,2,1,'Meja lesehan',0,0,1),
 ('meja_tamu_kaca',table(60,26,(150,160,170),leg=(150,160,170),glass=True,top_h=6),2,1,'Meja tamu kaca',450,0,2),
 ('meja_marmer',table(60,28,MARB,leg=GOLD,marm=True,top_h=6),2,1,'Meja tamu marmer',1700,0,3),
 # Papan & dekor
 ('mading',corkboard(),1,1,'Mading gabus',70,0,1),
 ('poster_efl',poster(),1,1,'Poster EFL',90,0,1),
 ('papan_tulis',vivid('whiteboard'),2,1,'Papan tulis',300,0,2),
 ('lukisan',painting(),1,1,'Lukisan pemandangan',400,0,2),
 ('piala_emas',trophy(),1,1,'Piala emas',1500,0,3),
 # Akuarium
 ('toples_ikan',fishbowl(),1,1,'Toples ikan cupang',80,0,1),
 ('akuarium',tank(60,44),2,1,'Akuarium',600,0,2),
 ('akuarium_besar',tank(92,54,gold=True),3,1,'Akuarium jati besar',2400,0,3),
 # Olahraga
 ('matras_yoga',rug(30,62,(120,90,200),(160,130,230),'yoga'),1,2,'Matras yoga',70,1,1),
 ('sepeda_statis',bike(),1,1,'Sepeda statis',800,0,2),
 ('treadmill',treadmill(),1,2,'Treadmill',2800,0,3),
 # Santai
 ('kardus',vivid('boxes'),1,1,'Tumpukan kardus',50,0,1),
 ('konsol_game',console(),1,1,'Konsol game',700,0,2),
 ('meja_billiard',billiard(),3,2,'Meja biliar',3000,0,3),
]
# lantai & dinding prosedural
def floor(kind):
    im=Image.new('RGBA',(32,32)); d=ImageDraw.Draw(im)
    if kind=='kayu':
        for r in range(4):
            c=[(166,112,66),(156,104,60),(172,118,70),(160,108,63)][r]; d.rectangle([0,r*8,31,r*8+7],fill=c+(255,)); d.line([0,r*8,31,r*8],fill=(186,132,84,255)); off=(r*13)%32; d.line([off,r*8,off,r*8+7],fill=(118,76,42,255))
    elif kind=='keramik':
        d.rectangle([0,0,31,31],fill=(226,222,212,255)); d.rectangle([0,0,15,15],fill=(214,210,200,255)); d.rectangle([16,16,31,31],fill=(214,210,200,255)); d.line([0,0,31,0],fill=(180,176,166,255)); d.line([0,0,0,31],fill=(180,176,166,255)); d.line([16,0,16,31],fill=(196,192,182,255)); d.line([0,16,31,16],fill=(196,192,182,255))
    else:  # parket herringbone
        d.rectangle([0,0,31,31],fill=(120,74,42,255))
        for i in range(-32,32,8):
            d.polygon([(i,0),(i+8,0),(i+40,32),(i+32,32)],fill=(140,90,52,255)); d.line([(i,0),(i+32,32)],fill=(98,60,34,255))
        d.line([0,15,31,15],fill=(108,66,38,255))
    return im
def wall(kind):
    im=Image.new('RGBA',(32,64)); d=ImageDraw.Draw(im)
    base={'kayu':(232,220,196),'keramik':(214,230,236),'parket':(52,66,82)}[kind]; dk=tuple(max(0,v-30) for v in base)
    d.rectangle([0,0,31,63],fill=base+(255,)); d.rectangle([0,0,31,5],fill=dk+(255,)); d.rectangle([0,52,31,63],fill=dk+(255,)); d.line([0,52,31,52],fill=tuple(min(255,v+20) for v in base)+(255,))
    if kind=='parket':
        for y in range(10,50,10): d.line([0,y,31,y],fill=tuple(min(255,v+10) for v in base)+(255,))
    return im
def window():
    im=Image.new('RGBA',(30,30)); d=ImageDraw.Draw(im); d.rectangle([0,0,29,29],fill=(80,58,40,255)); d.rectangle([3,3,26,26],fill=(150,200,230,255)); d.rectangle([3,3,26,8],fill=(200,230,250,255)); d.line([14,3,14,26],fill=(80,58,40,255)); d.line([3,14,26,14],fill=(80,58,40,255)); return im
def door():
    im=Image.new('RGBA',(32,10)); d=ImageDraw.Draw(im); d.rectangle([0,0,31,9],fill=(96,62,36,255)); d.rectangle([2,2,29,7],fill=(140,96,58,255)); return im
for k in ('kayu','keramik','parket'): S['floor_'+k]=floor(k); S['wall_'+k]=wall(k)
S['window']=window(); S['door']=door()
meta={}
for fid,im,w,h,nama,harga,lantai,t in F: S['f_'+fid]=im; meta[fid]={'w':w,'h':h,'n':nama,'p':harga,'l':lantai,'t':t}
names=sorted(S,key=lambda n:-S[n].height); AW=640; x=y=rh=0; rects={}
for n in names:
    im=S[n]
    if x+im.width>AW: x=0; y+=rh+2; rh=0
    rects[n]=[x,y,im.width,im.height]; x+=im.width+2; rh=max(rh,im.height)
at=Image.new('RGBA',(AW,y+rh))
for n,(ax,ay,aw,ah) in rects.items(): at.alpha_composite(S[n],(ax,ay))
os.makedirs(OUT,exist_ok=True); at.save(OUT+'furni.png',optimize=True)
json.dump({'atlas':rects,'furni':meta,'rooms':{'asrama':[3,3,'kayu'],'kost':[3,6,'keramik'],'eksklusif':[6,6,'parket']}},open(OUT+'furni.json','w'),separators=(',',':'))
# SQL toko
rows=[f"('furni:{fid}','{nama}','furni',{harga},{100+i},{w},{h})" for i,(fid,im,w,h,nama,harga,l,t) in enumerate(F) if harga>0]
open('/tmp/furni.sql','w').write(',\n'.join(rows)); print(at.size, len(F))
