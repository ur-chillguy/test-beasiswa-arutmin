# Membuat dua aset turunan: rambut high-fade slickback & kacamata aviator (dari layer LPC, lisensi ikut sumber)
from PIL import Image
L='/home/claude/ref/lpc/spritesheets/'
def slick(src_top,src_base,out):
    L2=L
    top=Image.open(L+src_top).convert('RGBA'); base=Image.open(L+src_base).convert('RGBA')
    W,H=top.size; tp=top.load(); res=base.copy(); rp=res.load()
    for fy in range(H//64):
        for fx in range(W//64):
            ox,oy=fx*64,fy*64; pts=[(x,y) for y in range(oy,oy+64) for x in range(ox,ox+64) if tp[x,y][3]]
            if not pts: continue
            t=min(y for x,y in pts); xs=[x for x,y in pts]; cx=(min(xs)+max(xs))/2
            fy2=2 if H==64 else fy
            for (x,y) in pts:
                dy=y-t
                cut=(fy2==2 and dy>6) or (fy2==1 and dy>6 and x<cx-1) or (fy2==3 and dy>6 and x>cx+1) or dy>11
                if cut: continue
                if rp[x,y][3]==0 or dy<=6: rp[x,y]=tp[x,y]
    res.save(out)
def aviator(src,out):
    im=Image.open(L+src).convert('RGBA'); px=im.load(); W,H=im.size
    for y in range(H):
        for x in range(W):
            r,g,b,a=px[x,y]
            if not a: continue
            l=(r+g+b)/3
            # bingkai (paling gelap) jadi emas, lensa jadi gradasi hijau-cokelat khas aviator
            if l<40: px[x,y]=(176,132,52,a)
            else: px[x,y]=(int(70+l*0.25),int(78+l*0.25),int(58+l*0.2),a)
    im.save(out)
