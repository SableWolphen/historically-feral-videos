import subprocess,json,sys; sys.path.insert(0,'/tmp/claude-0/s/372052600955/scratchpad/art')
from hosts_art import *
EX=dict(calm=dict(lid=.24,smile=.7),smirk=dict(lid=.44,smile=1.15,brow=.2),happy=dict(lid=.12,smile=1.1,brow=-.5),shock=dict(lid=-.12,smile=.1,brow=-1.6),worry=dict(lid=.10,smile=-.4,brow=-1.1))
V=dict(her=['calm','smirk','happy'],him=['calm','happy','shock','worry'])
js=[]
for fn in (her,him):
    for e in V[fn.__name__]:
        for k,o in enumerate((0,.28,.62,.95)):
            for b in ((0,1) if k==0 else (0,)):
                x=dict(EX[e],open=o); 
                if b: x['lid']=1
                n=f'{fn.__name__}_{e}_{k}{"b" if b else ""}'; open(f'sp/{n}.svg','w').write(page([(fn,x,60,60,1,False)],1130,1240)); js.append(n)
open('sp/list.json','w').write(json.dumps(js))
