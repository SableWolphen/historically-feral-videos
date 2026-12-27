import sys,os;sys.path.insert(0,'/home/claude/hf/tools/hf');os.chdir('/home/claude/hf/tools/hf');sys.argv=['x']
import doc as X, cairo, math, numpy as np
from PIL import Image, ImageFilter
P='/tmp/claude-0/s/372052600955/scratchpad/'; W,S=X.W,X.S
rng=np.random.default_rng(3)
def shot(fn):
    s=X.surface();c=cairo.Context(s);fn(c);s.flush();return Image.frombuffer('RGBA',(1920,1080),bytes(s.get_data()),'raw','BGRA',0,1).convert('RGB')
def noise(a,b=1920,h=1080): return np.asarray(Image.fromarray((rng.random((h//a+2,b//a+2))*255).astype('uint8')).resize((b,h),Image.BICUBIC),float)/255
yy,xx=np.mgrid[0:1080,0:1920]; vig=np.clip(1-(((xx-960)/1250)**2+((yy-540)/760)**2)*.55,0,1)
def parchment():
    n=noise(240)*.5+noise(60)*.3+noise(6)*.12+noise(2)*.08; b=np.array([236,217,176.])[None,None]*(0.80+.34*n)[...,None]; b*= (0.55+.45*vig)[...,None]**.8; return np.clip(b,0,255)
PAR=parchment()
def engrave(im,per=7.,amt=1.):
    g=np.asarray(im.convert('L'),float)/255; g=np.clip((g-.05)/.9,0,1); w=noise(120)*26
    l1=.5+.5*np.sin((yy+xx*.12+w)*2*math.pi/per); l2=.5+.5*np.sin((yy*.7-xx*.72+w)*2*math.pi/per)
    ink=np.clip((l1-(g*1.25-.02))*5,0,1); ink=np.maximum(ink,np.clip((l2-(g*1.9-.05))*5,0,1)); ink=np.maximum(ink,np.clip((.24-g)*9,0,1)); return ink*amt
def onto(base,ink,col=(58,36,24),mask=None):
    a=(ink if mask is None else ink*mask)[...,None]*.92; return base*(1-a)+np.array(col,float)*a
def soft(x0,y0,x1,y1,f=60): 
    m=np.clip(np.minimum(np.minimum(xx-x0,x1-xx),np.minimum(yy-y0,y1-yy))/f+ (noise(24)-.5)*.9,0,1); return m
def over(arr,fn):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080);c=cairo.Context(s);fn(c);s.flush();o=Image.frombuffer('RGBA',(1920,1080),bytes(s.get_data()),'raw','BGRA',0,1); r=np.asarray(o,float); a=r[...,3:]/255; return arr*(1-a)+r[...,:3]*a
def tx(c,s,x,y,z,font,col=(.2,.12,.08),al='c',it=False,rot=0,bold=False):
    c.save();c.translate(x,y);c.rotate(rot);c.select_font_face(font,cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL);c.set_font_size(z);e=c.text_extents(s);c.move_to(-e.x_advance/2 if al=='c' else 0 if al=='l' else -e.x_advance,0);c.set_source_rgb(*col);c.show_text(s);c.new_path();c.restore()
def img(c,im,x,y,w,h):
    a=np.asarray(im.convert('RGBA').resize((int(w),int(h)),Image.LANCZOS)).copy();a=a[...,[2,1,0,3]].copy();s=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,int(w),int(h));c.set_source_surface(s,x,y);c.paint();c.new_path()
# ---- raw pictures
def ship(c): X.scene(c,3,.3,dict(bg='sky:day:sea',props=[('ship',560,1240,1.15,'#f0e6d4')]),3,ch=[('rab',.19,1330,.74,1,'happy','cheer'),('ott',.83,1340,.76,-1,'happy','wave')])
def fox(c): X.scene(c,3,.3,dict(bg='room:9a8a7a:floor:window,curtain'),3,soft=1,ch=[('caz',.47,1380,1.3,1,'smug','hold','scroll')])
def shore(c): X.scene(c,3,.3,dict(bg='sky:day:sand:jungle:palms'),3,ch=[('rab',.26,1380,.9,1,'shock','down'),('ott',.52,1400,.92,1,'worried','chin'),('mou',.77,1390,.86,-1,'sad','down')])
def city(c):
    ep=X.RR.load_story('/home/claude/hf/tools/long/ep01.py');v=[l['view'] for l in ep.script(X) if l['view']][2];v(c,1,.5,.2,{},lambda q:0)
mp=X.Map(-45,34,95,[('Poyais',-85,15.9,1),('Scotland',-3.2,56,0)],[(-3.2,57),(-9,57),(-22,42),(-45,24),(-66,19),(-84,16.2)])
R0={k:shot(f) for k,f in dict(ship=ship,fox=fox,shore=shore,city=city,map=lambda c:mp(c,9)).items()}
hosts=shot(lambda c:X.study(c,2,.5,dict(her=.6),'two',ex={'him':'neutral'}))
# ================= LOOK 1: old book
B='IM Fell English'
a1=onto(PAR.copy(),engrave(R0['ship']),mask=soft(60,70,1860,880))
a1=over(a1,lambda c:(tx(c,'The Kennersley Castle leaves Scotland, January 1823',960,955,58,B,it=True),tx(c,'Almost two hundred people on board',960,1015,40,B)))
def circ(c):
    c.set_source_rgba(.72,.1,.1,.9);c.set_line_width(9)
    for k in (0,1): c.save();c.translate(1405,250);c.rotate(-.05);c.scale(1,.36+.02*k);c.arc(0,0,330+k*9,.2+k,6.6+k);c.restore();c.stroke()
fm=np.clip(1-(((xx-600)/390)**2+((yy-520)/440)**2-1)*9,0,1)
a2=onto(PAR.copy(),engrave(R0['fox'].crop((230,0,1690,1080)).resize((1460,1080)).crop((0,0,1460,1080)).transform((1920,1080),Image.AFFINE,(1,0,130,0,1,0)),6.5),mask=fm)
def cz(c):
    c.set_source_rgb(.23,.14,.09);c.save();c.translate(600,520);c.scale(1,440/390);c.set_line_width(5);c.arc(0,0,398,0,7);c.stroke();c.set_line_width(14);c.arc(0,0,416,0,7);c.stroke();c.restore()
    tx(c,'His Highness',1405,170,70,B,it=True);tx(c,'GREGOR',1405,290,130,B);tx(c,'Prince of Poyais',1405,440,84,B,it=True)
    c.move_to(1130,490);c.line_to(1680,490);c.set_line_width(4);c.stroke();tx(c,'also a Knight',1405,570,52,B);tx(c,'and a Baronet',1405,632,52,B)
    tx(c,'He made this up',1420,800,110,'Caveat' if False else B,(.74,.1,.1),it=True,rot=-.07);c.set_source_rgb(.74,.1,.1);c.set_line_width(8);c.move_to(1130,858);c.curve_to(1300,820,1500,800,1700,812);c.stroke()
a2=over(a2,cz)
m=np.asarray(R0['map'],float); g=m.mean(2,keepdims=True); sep=np.clip(PAR*(.42+.72*g/255),0,255); red=((m[...,0]>170)&(m[...,1]<90)&(m[...,2]<100))[...,None]; a3=np.where(red,np.array([176,30,28.]),sep)
a3=over(a3,lambda c:(tx(c,'Two months at sea',1010,960,96,B,it=True)))
A=Image.new('RGB',(1920,1080)); 
for i,x in enumerate((a1,a2,a3)): A.paste(Image.fromarray(np.clip(x,0,255).astype('uint8')).resize((960,540),Image.LANCZOS),(i%2*960,i//2*540))
A.paste(hosts.resize((960,540)),(960,540)); A.save(P+'lookA.png')
# ================= LOOK 2: case file wall
T='Special Elite'
wall=np.array([58,40,46.])[None,None]*(.7+.5*(noise(3)*.5+noise(40)*.5))[...,None]
def light(cx,cy,r): return np.clip(1.25-np.sqrt(((xx-cx)/r)**2+((yy-cy)/(r*.72))**2),.16,1.18)[...,None]*np.array([1.32,1.12,.86])
def old(im): 
    q=np.asarray(im.convert('L'),float)/255; q=np.clip((q-.08)*1.08,0,1)[...,None]; return Image.fromarray(np.clip(np.array([62,38,30.])*(1-q)+np.array([238,220,186.])*q,0,255).astype('uint8'))
def photo(c,im,x,y,w,rot,cap=None,cs=34):
    h=w*9/16;c.save();c.translate(x,y);c.rotate(rot);c.rectangle(-w/2-8,-h/2-4,w+44,h+(100 if cap else 48));c.set_source_rgba(0,0,0,.45);c.fill();c.rectangle(-w/2-20,-h/2-20,w+40,h+(92 if cap else 40));c.set_source_rgb(.95,.92,.85);c.fill();img(c,im,-w/2,-h/2,w,h)
    if cap: tx(c,cap,0,h/2+48,cs,T)
    c.restore();pin(c,x+math.sin(rot)*h/2,y-h/2-6)
def pin(c,x,y,k=1): c.new_path();c.arc(x+5*k,y+7*k,13*k,0,7);c.set_source_rgba(0,0,0,.4);c.fill();c.arc(x,y,13*k,0,7);c.set_source_rgb(.82,.14,.16);c.fill();c.arc(x-4*k,y-4*k,4*k,0,7);c.set_source_rgba(1,1,1,.8);c.fill()
def string(c,*p):
    for a,b in zip(p,p[1:]):
        for o,col,w in ((6,(0,0,0,.35),6),(0,(.80,.13,.15,1),6)): c.move_to(a[0],a[1]+o);c.curve_to(a[0]+(b[0]-a[0])*.35,a[1]+(b[1]-a[1])*.35+24+o,a[0]+(b[0]-a[0])*.65,a[1]+(b[1]-a[1])*.65+24+o,b[0],b[1]+o);c.set_source_rgba(*col);c.set_line_width(w);c.stroke()
def card(c,x,y,lines,rot=0,z=40,col=(.96,.92,.8)):
    w=max(len(l) for l in lines)*z*.62+60;h=len(lines)*z*1.35+46;c.save();c.translate(x,y);c.rotate(rot);c.rectangle(-w/2+10,-h/2+12,w,h);c.set_source_rgba(0,0,0,.45);c.fill();c.rectangle(-w/2,-h/2,w,h);c.set_source_rgb(*col);c.fill()
    for i,l in enumerate(lines): tx(c,l,0,-h/2+z*1.2+i*z*1.35,z,T,(.7,.08,.08) if l.startswith('!') else (.16,.1,.1)) if not l.startswith('!') else tx(c,l[1:],0,-h/2+z*1.2+i*z*1.35,z,T,(.75,.08,.08))
    c.restore();pin(c,x,y-h/2+6)
O={k:old(v) for k,v in R0.items()}
def w1(c):
    photo(c,O['map'],430,330,560,-.04,'the "country"');photo(c,O['ship'],1490,300,600,.045,'Leith, 1823');photo(c,O['fox'],960,560,560,-.015,'GREGOR MACGREGOR',40);photo(c,O['city'],420,800,480,.05,'what they were sold');photo(c,O['shore'],1500,800,480,-.05,'what they found')
    string(c,(420,170),(964,398),(1474,128));string(c,(434,660),(964,398),(1486,660))
b1=over(wall,w1)*light(960,520,1050)
def w2(c):
    photo(c,O['fox'],590,520,960,-.03);card(c,1500,250,['NAME: Gregor MacGregor','BORN: 1786, Scotland','JOB: soldier'],.03,46);card(c,1500,560,['SAYS HE IS:','Sir. Baronet. Prince.'],-.03,50);card(c,1520,830,['!ALL THREE','!MADE UP'],.04,92,(1,.95,.85));string(c,(582,240),(1500,160));string(c,(1500,475),(1520,690))
b2=over(wall,w2)*light(900,480,1150)
def split(c):
    photo(c,O['city'],520,500,820,-.03,'"about 20,000 people"',44);photo(c,O['shore'],1410,540,820,.03,'what was really there',44);string(c,(526,262),(1404,302))
b3=over(wall,split)*light(1250,500,950)
# hosts in front of the wall
def fg(c): 
    c.push_group();X.who(c,'her',W*.17,1330,1.2,1,2.,'neutral',talk=.6);X.who(c,'him',W*.86,1330,1.2,-1,2.,'worried');c.set_source(c.pop_group());c.paint();X.desk(c);X.lamp(c,W*.5,1500,.8)
s=X.surface();c=cairo.Context(s);fg(c);s.flush();o=np.asarray(Image.frombuffer('RGBA',(1920,1080),bytes(s.get_data()),'raw','BGRA',0,1),float);al=o[...,3:]/255
bb=np.asarray(Image.fromarray(np.clip(over(wall,w1)*light(960,420,900),0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)),float);b4=bb*(1-al)+o[...,:3]*al*np.array([1.04,.95,.9])*np.clip(.45+.62*light(960,560,1050).mean(2,keepdims=True),0,1.05)
Bm=Image.new('RGB',(1920,1080))
for i,x in enumerate((b1,b2,b3,b4)): Bm.paste(Image.fromarray(np.clip(x,0,255).astype('uint8')).resize((960,540),Image.LANCZOS),(i%2*960,i//2*540))
Bm.save(P+'lookB.png')
