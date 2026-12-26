import sys,os,math
sys.path.insert(0,'/home/claude/hf/tools/hf');os.chdir('/home/claude/hf/tools/hf')
import cairo,json,opens,render as RR,rig as R,scene as S
from render import W,H,pop,ease
st=RR.load_story('/home/claude/hf/tools/stories/46.py');cast=RR.make_cast(st.CAST);print(list(cast))
cid=list(cast)[0]
for k,v in st.CAST.items(): print(k,v[0])
sp,kw=cast[cid]
N=150
import voice as V,os
os.makedirs('/tmp/claude-0/s/372052600955/scratchpad/gpu/tts',exist_ok=True)
_,_,ws=V.narrate(['This man sold the Eiffel Tower. He did not own the Eiffel Tower.'],'/tmp/claude-0/s/372052600955/scratchpad/gpu/tts',serious=False,speed=1.0)
caps=RR.chunk_words(ws);print('line end',ws[-1][2])
CAP=[('This man sold',0.05,.62),('the Eiffel Tower.',.62,1.75),('He did not own',1.95,2.75),('the Eiffel Tower.',2.75,3.9)]
for i in range(N):
    t=i/30;s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s)
    ex='grin' if t<1.95 else 'smug' if t<3.4 else 'laugh'; pose='cheer' if t<1.95 else 'shrug' if t<3.4 else 'cheer'
    k=dict(kw);k['hold']=None
    sq=1+.1*math.exp(-((t if t<1.95 else t-1.9 if t<3.4 else t-3.6))*9)*math.cos(t*32)
    c.push_group();c.save();c.translate(330,1330);c.translate(0,300);c.scale(1.02*(2-sq),1.02*sq);c.translate(0,-300);R.character(c,sp,t=t,seed=1,expr=ex,pose=pose,blink=1 if 2.9<t<3.02 else 0,**k);c.restore();g=c.pop_group();c.set_source(g);c.paint()
    for x0,x1,a,b in ((0,760,(.20,.06,.42,.22),(.20,.06,.42,0)),(250,820,(1,.55,.25,0),(1,.62,.30,.24))):
        q=cairo.LinearGradient(x0,900,x1,820);q.add_color_stop_rgba(0,*a);q.add_color_stop_rgba(1,*b);c.save();c.set_operator(cairo.OPERATOR_ATOP);c.set_source(q);c.mask(g);c.restore()
    c.push_group();c.set_source_rgb(1,.80,.45);c.mask(g);c.set_operator(cairo.OPERATOR_DEST_OUT);c.translate(-9,6);c.set_source_rgb(0,0,0);c.mask(g);rim=c.pop_group();c.set_source(rim);c.paint_with_alpha(.85)
    if t<1.95: S.sfx(c,'SOLD!',560,330,300,rot=-.07+math.sin(t*30)*.01,scale=pop(t+.12,.2),color='#ffcd3a')
    for txt,key,a,b in caps:
        if a<=t<b: S.caption(c,txt,key,pop=.9+.1*min(1,(t-a)/.09))
    s.flush();s.write_to_png(f'{sys.argv[1]}/{i:04d}.png')
