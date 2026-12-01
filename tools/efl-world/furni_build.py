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
# id: (sprite, w, h, nama, harga, lantai)
F=[
 ('kasur',vivid('bed_gray'),1,2,'Kasur kayu',0,0),
 ('meja_lesehan',lowtable(),2,1,'Meja lesehan',0,0),
 ('rak_buku',vivid('bookshelf'),1,1,'Rak buku',250,0),
 ('lemari',vivid('cabinet_tall'),1,1,'Lemari pakaian',300,0),
 ('laci',vivid('cabinet'),3,1,'Lemari laci',350,0),
 ('meja_belajar',vivid('desk'),3,1,'Meja belajar',400,0),
 ('kursi',vivid('chair'),1,1,'Kursi',80,0),
 ('kursi_gaming',gaming(),1,1,'Kursi gaming',450,0),
 ('kulkas',vivid('fridge'),1,1,'Kulkas',500,0),
 ('laptop',vivid('laptop'),1,1,'Laptop',600,0),
 ('tanaman',vivid('plant'),1,1,'Tanaman hias',120,0),
 ('tv',vivid('tv'),3,1,'Televisi',700,0),
 ('papan_tulis',vivid('whiteboard'),2,1,'Papan tulis',250,0),
 ('dispenser',vivid('cooler'),1,1,'Dispenser',200,0),
 ('kardus',vivid('boxes'),1,1,'Tumpukan kardus',30,0),
 ('sofa_hijau',sofa((31,122,92)),2,1,'Sofa hijau',650,0),
 ('sofa_ungu',sofa((107,78,168)),2,1,'Sofa ungu',650,0),
 ('beanbag_oranye',beanbag((232,161,58)),1,1,'Beanbag oranye',220,0),
 ('beanbag_biru',beanbag((47,111,179)),1,1,'Beanbag biru',220,0),
 ('lampu_berdiri',floorlamp(),1,1,'Lampu berdiri',180,0),
 ('poster_efl',poster(),1,1,'Poster EFL',90,0),
 ('karpet_merah',rug((176,58,46),(232,195,90)),2,2,'Karpet merah',150,1),
 ('karpet_biru',rug((36,70,122),(127,208,230)),2,2,'Karpet biru',150,1),
 ('karpet_hijau',rug((31,122,92),(216,255,196)),2,2,'Karpet hijau',150,1),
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
for fid,im,w,h,nama,harga,lantai in F: S['f_'+fid]=im; meta[fid]={'w':w,'h':h,'n':nama,'p':harga,'l':lantai}
names=sorted(S,key=lambda n:-S[n].height); AW=512; x=y=rh=0; rects={}
for n in names:
    im=S[n]
    if x+im.width>AW: x=0; y+=rh+2; rh=0
    rects[n]=[x,y,im.width,im.height]; x+=im.width+2; rh=max(rh,im.height)
at=Image.new('RGBA',(AW,y+rh))
for n,(ax,ay,aw,ah) in rects.items(): at.alpha_composite(S[n],(ax,ay))
os.makedirs(OUT,exist_ok=True); at.save(OUT+'furni.png',optimize=True)
json.dump({'atlas':rects,'furni':meta,'rooms':{'asrama':[3,3,'kayu'],'kost':[3,6,'keramik'],'eksklusif':[6,6,'parket']}},open(OUT+'furni.json','w'),separators=(',',':'))
# SQL toko
rows=[f"('furni:{fid}','{nama}','furni',{harga},{100+i},{w},{h})" for i,(fid,im,w,h,nama,harga,l) in enumerate(F) if harga>0]
open('/tmp/furni.sql','w').write(',\n'.join(rows)); print(at.size, len(F))
