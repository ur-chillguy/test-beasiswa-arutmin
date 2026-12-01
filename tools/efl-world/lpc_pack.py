import json,os,shutil,subprocess
from PIL import Image
R=json.load(open('lpc_resolved.json')); OUT='/home/claude/test-beasiswa-arutmin/portal/assets/lpc/'; os.makedirs(OUT,exist_ok=True)
names={}; man={}
def nm(f):
    if f not in names:
        n=f.replace('spritesheets/','').replace('.png','').replace('/walk','').replace('/','_').replace(' ','-')
        names[f]=n+'.png'
        im=Image.open('/home/claude/ref/lpc/'+f).convert('RGBA').crop((0,0,576,256))
        im.save(OUT+names[f],optimize=True)
    return names[f]
for k,it in R['items'].items():
    man[k]={'c':it['ch'],'m':[[z,nm(f)] for z,f in it['layers']['male']],'f':[[z,nm(f)] for z,f in it['layers']['female']]}
json.dump(man,open('/home/claude/build/lpc_manifest.json','w'),separators=(',',':'))
tot=sum(os.path.getsize(OUT+n) for n in names.values()); print(len(names),'files',tot//1024,'KB')
