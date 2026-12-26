import sys,math,random,subprocess
sys.path.insert(0,'/home/claude/hf/tools/hf')
import cairo, paint as PT
from paint import *
import paint12
PT.SP['sable']=dict(fur='#6fb2f2',dk='#3a3aa8',hi='#dff4ff',light='#ffffff',ldk='#a79ae6',hair='#8fd0ff',hdk='#4a4cc4',hhi='#ffffff',mark='#4a86dc',nose='#1c1230',inner='#ff9ad0',iris=('#142a9a','#3a9aff','#c8f8ff'),ear='pointy',sn=.86)
PT.SP['zizah']=dict(fur='#4a3454',dk='#1c0f34',hi='#c08ae0',light='#e9cfe6',ldk='#8a5aa8',hair='#2c1838',hdk='#120722',hhi='#ff58e0',mark='#33203f',nose='#d85a9a',inner='#ff7ac8',iris=('#7a0a6a','#ff4ad0','#ffc8f4'),ear='pointy',sn=.60)
PT.LIGHTS['neon']=('#ff4ae0','#ffd0ff','#7a30d8',.13)
PT.EXPR.update(wow='shock')
def bg_paris(ctx):
    grad(ctx,(0,'#160a3c'),(.35,'#4a1e8c'),(.58,'#a03cc0'),(.68,'#ff86c8'),(1,'#1c0c3a')); r=random.Random(2)
    for _ in range(170): x,y,q=r.uniform(0,W),r.uniform(0,900),r.uniform(1.4,4.4); fill(ctx,ell(x,y,q,q),'#ffeaff',r.uniform(.4,1))
    glow(ctx,240,330,420,'#d8a8ff',.7); fill(ctx,ell(240,330,92,92),'#fff2ff'); soft(ctx,ell(210,355,60,54),'#c8a0f0',.55,26)
    for i in range(7): soft(ctx,ell(r.uniform(0,W),r.uniform(520,1000),r.uniform(160,320),r.uniform(16,38)),'#ffa8e8',.38,22)
    cx=560; T=lambda c:(c.move_to(cx-10,250),c.line_to(cx+10,250),c.curve_to(cx+26,620,cx+60,860,cx+215,1240),c.line_to(cx+120,1240),c.curve_to(cx+100,1080,cx-100,1080,cx-120,1240),c.line_to(cx-215,1240),c.curve_to(cx-60,860,cx-26,620,cx-10,250),c.close_path())
    glow(ctx,cx,760,640,'#ff7ae0',.5); soft(ctx,T,'#ff6ae0',.9,46); fill(ctx,T,'#3a1468'); soft(ctx,lambda c:c.rectangle(cx,250,30,1000),'#ff8ae8',.55,20,T)
    ctx.save();T(ctx);ctx.clip()
    for k in range(26):
        y=300+k*38; tline(ctx,[(cx-240,y),(cx,y+34),(cx+240,y)],4,'#ff9cf0'); tline(ctx,[(cx-240,y+34),(cx,y),(cx+240,y+34)],3,'#a050e0')
    ctx.restore()
    for y,w in ((640,56),(900,112)): shape(ctx,lambda c,y=y,w=w:c.rectangle(cx-w,y,2*w,24),'#ffb0f4',[],0); glow(ctx,cx,y,170,'#ffb0f4',.5)
    stroke(ctx,T,'#ffb8f6',4)
    for sd,x0 in ((3,-40),(9,700)):
        r=random.Random(sd); x=x0
        while x<x0+440:
            w=r.uniform(90,140);h=r.uniform(230,390);y=1250-h; shape(ctx,lambda c,x=x,y=y,w=w,h=h:c.rectangle(x,y,w,h),'#2a1258',[(ell(x+w,y+h/2,24,h),'#8a3ac8',.6,16)],0); shape(ctx,lambda c,x=x,y=y,w=w:(c.move_to(x-6,y),c.line_to(x+16,y-44),c.line_to(x+w-16,y-44),c.line_to(x+w+6,y),c.close_path()),'#1c0a44',[],0)
            for yy in range(int(y)+26,1210,58):
                for xx in range(int(x)+16,int(x+w)-24,36):
                    if r.random()<.62: ctx.rectangle(xx,yy,18,30); ctx.set_source_rgb(*C(r.choice(('#ffd27a','#ffb0e8','#ffe8a8')))); ctx.fill(); glow(ctx,xx+9,yy+15,40,'#ffb0d0',.3)
            x+=w+4
    grad_floor(ctx,'#4a2080','#12062c',1240); soft(ctx,ell(cx,1400,360,130),'#ff7ae0',.5,60)
    for x in (70,1010):
        shape(ctx,lambda c,x=x:c.rectangle(x-9,760,18,560),'#160632',[],0); shape(ctx,ell(x,720,42,54),'#fff0c0',[(ell(x,740,36,36),'#ffc060',.8,12)],7,'#160632'); glow(ctx,x,720,300,'#ffc890',.75)
PT.BGS['paris']=(bg_paris,'neon')
def wave(ctx,pts,w,c,dk,hi):
    p,_=tube(pts,[w*.55,w,w*.92,w*.6,8]); mid=[(x-w*.12,y) for x,y in pts]; q,_=tube([(x+w*.22,y) for x,y in pts],[w*.2,w*.45,w*.4,w*.25,4]); h,_=tube(mid[1:4],[4,w*.13,4])
    shape(ctx,p,c,[(q,dk,.75,16),(h,hi,.85,7)],5)
def longhair(ctx,P,front):
    K,KD,KH='#38204a','#160828','#b65ad8'; M,MD,MH='#d030e0','#5a1090','#ffc0ff'
    if not front:
        m=fur([(20,-205),(-110,-190),(-215,-90),(-285,60),(-330,230),(-345,400),(-300,560),(-200,650),(-60,640),(80,560),(210,420),(200,200),(150,0),(120,-150)],[(2.0,8.2,9,46,.35)],11)
        shape(ctx,m,K,[(ell(-300,380,110,320),KD,.8,60),(ell(-150,560,220,130),KD,.7,60),(ell(-190,-40,60,130),KH,.45,36)],6.5)
        for pts,w,hot in (([(-120,-150),(-250,-20),(-250,160),(-350,330),(-300,520)],84,0),([(-90,-120),(-200,40),(-190,230),(-280,400),(-220,610)],78,1),([(-60,0),(-120,180),(-90,340),(-160,500),(-90,650)],80,0),([(100,60),(170,200),(140,330),(200,450),(140,570)],66,1)):
            wave(ctx,pts,w,*((M,MD,MH) if hot else (K,KD,KH)))
    else:
        for pts,w,hot in (([(-84,-150),(-170,-40),(-150,110),(-215,250),(-170,430)],62,1),([(-120,-120),(-214,10),(-206,170),(-268,310),(-236,470)],56,0),([(-70,-120),(-120,0),(-112,120),(-150,230),(-120,350)],38,0)):
            wave(ctx,pts,w,*((M,MD,MH) if hot else (K,KD,KH)))
_head=PT.head
def head2(ctx,P,ex='open',hat=None,blink=False,glasses=False):
    _head(ctx,P,ex,hat,blink,glasses)
    if P is PT.SP['zizah']:
        for a in ((-20,-176,10,-46,30,-.12),(74,-160,122,-70,24,-.2),(-70,-168,-112,-30,30,.12)): hair(ctx,*a,'#d030e0','#5a1090','#ffc0ff')
PT.head=head2
_sp=PT.sprites; _hc={}
def sprites(kind,kw,ex,pose,hold,light,flip):
    r=_sp(kind,kw,ex,pose,hold,light,flip)
    if kind=='zizah' and 'lh' not in r:
        P=PT.SP[kind]; r['lh']=PT.layer(lambda c:longhair(c,P,False),light,flip); r['lf']=PT.layer(lambda c:longhair(c,P,True),light,flip)
    return r
PT.sprites=sprites
def who(ctx,kind,kw,ex,pose,hold,t,x,y,s,f,seed):
    ctx.save(); ctx.translate(x,y+300*s); ctx.scale(f*s,s); ctx.translate(0,-300)
    r=PT.sprites(kind,kw,'+'.join(PT.EXPR.get(q,'open') for q in ex.split('+')),pose,hold,'neon',f); bl=(t+seed*.77)%2.6<.11
    if 'lh' in r:
        tt=t+seed*1.37
        def put(n,a):ctx.save();ctx.scale(.92,.92);ctx.translate(0,-190);ctx.translate(0,150);ctx.rotate(a);ctx.translate(0,-150);ctx.scale(1/PT.CS,1/PT.CS);ctx.translate(-PT.OX,-PT.OY);ctx.set_source_surface(r[n]);ctx.paint();ctx.restore()
        put('lh',math.sin(tt*1.4)*.03); PT.character(ctx,kind,kw,ex,pose,hold,t,'neon',f,seed,bl); put('lf',.01+math.sin(tt*1.5)*.028)
    else: PT.character(ctx,kind,kw,ex,pose,hold,t,'neon',f,seed,bl)
    ctx.restore()
def text(ctx,parts,cx,y,size,font,rot=0,ink='#160628',lw=22,glowc=None):
    ctx.save();ctx.translate(cx,y);ctx.rotate(rot);ctx.select_font_face(font,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if 'Comic' in font else cairo.FONT_WEIGHT_NORMAL);ctx.set_font_size(size);ws=[ctx.text_extents(p[0]).x_advance for p in parts];x=-sum(ws)/2;ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if glowc:
        for w,a in ((70,.10),(48,.18),(34,.28)): ctx.move_to(x,0); ctx.text_path(''.join(p[0] for p in parts)); ctx.set_source_rgba(*C(glowc),a); ctx.set_line_width(w); ctx.stroke()
    ctx.move_to(x,0);ctx.text_path(''.join(p[0] for p in parts));ctx.set_source_rgb(*C(ink));ctx.set_line_width(lw);ctx.stroke()
    for (s,c),w in zip(parts,ws): ctx.move_to(x,0);ctx.set_source_rgb(*C(c));ctx.show_text(s);x+=w
    ctx.restore()
Wt,Y='#ffffff','#ffd84a'
CAPS=((.25,1.0,[('This man ',Wt),('sold',Y),(' the',Wt)]),(1.0,2.0,[('Eiffel ',Wt),('Tower.',Y)]),(2.0,3.0,[('He did not ',Wt),('own',Y)]),(3.0,4.2,[('the ',Wt),('Eiffel',Y),(' Tower.',Wt)]))
WK=dict(coat='#2f3fa0',coatdk='#120a4a',trim='#ff4ad0'); ZK=dict(coat='#7a2a9a',coatdk='#260a4c',trim='#ffc84a',scarf=True)
def frame(ctx,t):
    z=1.04+.05*min(1,t/4.2); ctx.save();ctx.translate(W/2,H*.45);ctx.scale(z,z);ctx.translate(-W/2,-H*.45)
    ctx.set_source_surface(PT.background('paris',2),0,0);ctx.paint()
    sh=t>2.0
    who(ctx,'zizah',ZK,'shock' if sh else 'happy','cover' if sh else 'down',None,t,775,1130,.80,-1,3)
    who(ctx,'sable',WK,'smug' if sh else 'laugh','shrug' if t>3 else 'hold','scroll',t,330,1165,.84,1,1)
    r=random.Random(8)
    for i in range(40):
        q=r.choice((5,8,12,18));s=PT.dot(r.choice(('#ff7ae8','#b08aff','#ffd0ff','#ffd890')),q);x=(r.uniform(0,W)+math.sin(t*.8+i)*30)%W;y=(r.uniform(0,H)-t*r.uniform(14,50))%H;ctx.set_source_surface(s,x,y);ctx.paint_with_alpha(.35+.3*math.sin(t*2.4+i))
    ctx.restore(); PT.vignette(ctx)
    w='SOLD!' if not sh else 'WAIT, WHAT?!'; k=1+.35*math.exp(-(t if not sh else t-2.0)*9); text(ctx,[(w,'#fff0ff')],540,330,(190 if not sh else 128)*k,'Bangers',-.07,'#5a0f8a',26,'#ff4ae0')
    for a,b,p in CAPS:
        if a<=t<b: text(ctx,p,540,1470,78,'Comic Relief')
if __name__=='__main__':
    P='/tmp/claude-0/s/372052600955/scratchpad/neon/'
    if sys.argv[1]=='still':
        for i,t in enumerate((.6,2.6)):
            s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);frame(cairo.Context(s),t);s.write_to_png(P+f's{i}.png')
    else:
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-ss','0','-t','4.2','-i','/mnt/user-data/outputs/upload/final/46-eiffel-tower-con.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','afade=t=out:st=3.9:d=0.3','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(126): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);frame(cairo.Context(s),i/30);s.flush();ff.stdin.write(bytes(s.get_data()))
        ff.stdin.close();print(ff.wait())
