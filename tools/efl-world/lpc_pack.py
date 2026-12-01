import json,os,sys
from PIL import Image
sys.path.insert(0,'/home/claude/build'); from make_custom import slick, aviator
R=json.load(open('lpc_resolved.json')); ROOT='/home/claude/ref/lpc/'
OUT='/home/claude/test-beasiswa-arutmin/portal/assets/lpc/'; os.makedirs(OUT,exist_ok=True)
ANIMS={'e':'emote','s':'sit','c':'spellcast','h':'halfslash','u':'hurt'}
SKIP={'hair_slick_base','hair_slick_top','hair_slick_top2','hair_slick_top3','hacc_aviator_src'}
FILES=set(l.strip() for l in open('/tmp/lpcfiles.txt'))
def alt(f,a): return f.replace('/walk.png','/%s.png'%a).replace('/walk/','/%s/'%a)
names={}
def save(src,dst):
    im=Image.open(src).convert('RGBA') if isinstance(src,str) else src
    im.save(OUT+dst,optimize=True)
def nm(f):
    if f in names: return names[f]
    n=f.replace('spritesheets/','').replace('.png','').replace('/walk','').replace('/','_').replace(' ','-')
    save(ROOT+f,n+'.png'); fl=''
    for k,a in ANIMS.items():
        g=alt(f,a)
        if g in FILES and os.path.exists(ROOT+g): save(ROOT+g,n+'@'+a+'.png'); fl+=k
    names[f]=(n,fl); return names[f]
man={}
for k,it in R['items'].items():
    if k in SKIP: continue
    man[k]={'c':it['ch']}
    for sx,key in (('male','m'),('female','f')):
        man[k][key]=[[z,*nm(f)] for z,f in it['layers'][sx]]
# turunan buatan sendiri
def custom(name,fn,srcs,z,ch):
    fl=''
    fn(*[s for s in srcs],out='/tmp/_c.png'); save('/tmp/_c.png',name+'.png')
    for k,a in ANIMS.items():
        ss=[alt('spritesheets/'+s,a).replace('spritesheets/','') for s in srcs]
        if all(os.path.exists(ROOT+'spritesheets/'+s) for s in ss):
            fn(*ss,out='/tmp/_c.png'); save('/tmp/_c.png',name+'@'+a+'.png'); fl+=k
    man[name.replace('custom_','')]={'c':ch,'m':[[z,name,fl]],'f':[[z,name,fl]]}
custom('custom_hair_slickback',lambda t,b,out:slick(t,b,out),['hair/parted/adult/walk.png','hair/high_and_tight/adult/walk.png'],120,'hair')
custom('custom_hacc_aviator',lambda s,out:aviator(s,out),['facial/glasses/sunglasses/adult/walk/black.png'],140,'fixed')
json.dump(man,open('/home/claude/build/lpc_manifest.json','w'),separators=(',',':'))
tot=sum(os.path.getsize(OUT+f) for f in os.listdir(OUT)); print(len(os.listdir(OUT)),'files',tot//1024,'KB')
