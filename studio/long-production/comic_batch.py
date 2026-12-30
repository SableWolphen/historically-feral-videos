"""Render private, silent chapter animatics from the approved original comic engine.
No narration synthesis, publication, or invented audio timecodes.
"""
import os,sys,math,json,subprocess,random,multiprocessing as mp
from pathlib import Path
os.environ['HF_WIDE']='1'
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path[:0]=[str(ROOT/'tools/hf')]
import cairo,numpy as np
from PIL import Image
import draw as D, rig as R, scene as S, maps as MP, expressive_duo as duo
MP.YEAR=0
FPS=12;W=960;H=540;SECONDS=1.85
BOARDS={int(l.split('|',1)[0]):l.split('|',1)[1].split(';') for l in (HERE/'boards.txt').read_text().splitlines() if l.strip()}
OUT=None
def rgb(c,s):c.set_source_rgb(*D.col(s))
INK='#2c2732'
def rect(c,x,y,w,h,fill,outline=INK,lw=8):
    c.rectangle(x,y,w,h);rgb(c,fill)
    if outline:c.fill_preserve();rgb(c,outline);c.set_line_width(lw);c.stroke()
    else:c.fill()
def line(c,points,fill=INK,lw=11):
    c.move_to(*points[0]);[c.line_to(*p) for p in points[1:]];rgb(c,fill);c.set_line_width(lw);c.set_line_cap(cairo.LINE_CAP_ROUND);c.stroke()
def circle(c,x,y,r,fill,outline=INK,lw=8):
    c.arc(x,y,r,0,math.tau);rgb(c,fill)
    if outline:c.fill_preserve();rgb(c,outline);c.set_line_width(lw);c.stroke()
    else:c.fill()
def poly(c,pts,fill,outline=INK,lw=8):
    c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();rgb(c,fill)
    if outline:c.fill_preserve();rgb(c,outline);c.set_line_width(lw);c.stroke()
    else:c.fill()
def surface(im):
    a=np.empty((im.height,im.width,4),np.uint8);a[:,:,:3]=np.asarray(im.convert('RGB'))[:,:,::-1];a[:,:,3]=255
    return cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,im.width,im.height)
ART=Image.open(duo.ART).convert('RGB')
ICONS=[surface(ART.crop(b).resize((200,200))) for b in [(245,180,635,570),(1010,185,1400,575)]]
# Preview is silent. No speaking cue is presented as though dialogue has been recorded.
def icons(c):
    for i,x in enumerate((2070,2280)):
        c.save();circle(c,x,374,93,('#e856d2','#56cced')[i],INK,7);c.arc(x,374,85,0,math.tau);c.clip();c.translate(x-90,284);c.scale(.9,.9);c.set_source_surface(ICONS[i],0,0);c.paint();c.restore()
def text(c,s,x,y,size=50,fill='#ffffff',align='center'):
    S.text(c,s,x,y,size,fill,font='DejaVu Sans',stroke=8,align=align,shadow=False)
def title(c,s):
    # Up to two lines, with room for badges.
    S.tag(c,s,900,395,size=72,rot=-.025)
def bg(c,mode,t):
    if mode in ('room','office','hall'):
        S.interior(c,wall={'room':'#9b8069','office':'#81717a','hall':'#c9b391'}[mode],features=('window','shelf') if mode=='office' else ('columns',) if mode=='hall' else ('window',),t=t)
    elif mode=='night':
        S.grad(c,'#24243e','#534d75');S.stars(c,t=t);S.ground(c,'grass',1160,'night',t)
    else:
        S.grad(c,'#81bdd9','#d1e8ed',y0=250,y1=1450);S.clouds(c,t,n=4,y0=450,y1=700)
        if mode=='sea': S.ground(c,'sea',1070,t=t)
        elif mode=='desert':S.mountains(c,1050,c='#c99d78',seed=2,big=.7);S.ground(c,'sand',1070,t=t)
        elif mode=='forest':S.ground(c,'grass',1100,t=t);S.trees(c,1100,'round',n=5,t=0) if False else S.trees(c,1100,'round',n=5)
        elif mode=='town':S.buildings(c,1080,'euro',n=8);S.ground(c,'street',1080,t=t)
        else:S.hills(c,1100);S.ground(c,'grass',1100,t=t)
def desk(c,t):bg(c,'office',t)
def actor(c,x,y,t,seed,outfit='coat',expr='neutral',pose='point',hold=None,scale=.75):
    c.save();c.translate(x,y);c.scale(scale,scale)
    R.character(c,D.spec(['fox','bear','rabbit','wolf','deer','cat'][seed%6]),outfit_=outfit,oc=['#4b6179','#8a5841','#646d58','#755b73'][seed%4],oc2='#dcc9a4',expr=expr,pose=pose,t=t,blink=.85 if math.sin(t*2.4+seed)>.98 else 0,hold=hold,seed=seed)
    c.restore()
def arch(c,x,y,w,h,water=False):
    c.save();c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.rectangle(x,y,w,h)
    r=w/5*.35
    for k in range(5):
        cx=x+w*(k+.5)/5;c.move_to(cx-r,y+h);c.line_to(cx-r,y+h*.6);c.arc(cx,y+h*.6,r,math.pi,math.tau);c.line_to(cx+r,y+h);c.close_path()
    rgb(c,'#c5b9a4');c.fill_preserve();rgb(c,INK);c.set_line_width(8);c.stroke();c.restore()
    rect(c,x-12,y-45,w+24,54,'#ded4be')
def wheel(c,x,y,r,t,boat=False):
    line(c,[(x-r*.68,y+r*1.32),(x,y),(x+r*.68,y+r*1.32)],'#535a68',28)
    circle(c,x,y,r,'#e4e6e3','#41494f',20);circle(c,x,y,r-28,'#8bc5dc','#41494f',6)
    for k in range(8 if not boat else 2):
        a=t*.25+k*math.tau/(8 if not boat else 2);xx=x+math.cos(a)*r;yy=y+math.sin(a)*r
        line(c,[(x,y),(xx,yy)],'#566878',15)
        rect(c,xx-72,yy-12,144,70,'#e5bea1' if not boat else '#4d9cb5')
    circle(c,x,y,45,'#d5bc79',INK,9)
def gear(c,x,y,r,t,n):
    pts=[]
    for i in range(4*n):
        a=t+i*math.tau/(4*n);rr=r if i%4 in (1,2) else r*.84;pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    poly(c,pts,'#bc9359');circle(c,x,y,r*.6,'#e2c48e');circle(c,x,y,r*.2,'#635548')
def clock(c,x,y,r,t,div=12,offset=0):
    circle(c,x,y,r,'#f6e9c9')
    for k in range(div):
        a=(k/div)*math.tau;line(c,[(x+math.sin(a)*r*.8,y-math.cos(a)*r*.8),(x+math.sin(a)*r*.93,y-math.cos(a)*r*.93)],INK,10)
    a=t*.12+offset;line(c,[(x,y),(x+math.sin(a)*r*.65,y-math.cos(a)*r*.65)],'#a84546',13);line(c,[(x,y),(x+math.sin(a*.4)*r*.48,y-math.cos(a*.4)*r*.48)],INK,20);circle(c,x,y,19,INK)
def diagram(c,mode,label,t,id):
    if mode in ('bridge','bridgewater'):
        bg(c,'desert' if id==23 else 'town',t)
        if mode=='bridgewater' or id==38:rect(c,0,1190,2400,500,'#4b9bb6',None)
        if id==38:
            # Distinct suspension bridge, illustrative, no precision geometry.
            rect(c,200,1060,2000,80,'#908b84')
            for x in (650,1750):
                rect(c,x-90,625,180,520,'#978a78');rect(c,x-50,735,100,220,'#6e8da2')
            for x in (650,1750):
                c.move_to(x-490,1055);c.curve_to(x-300,960,x-100,650,x,665);c.curve_to(x+150,710,x+300,985,x+540,1055);rgb(c,'#4c555f');c.set_line_width(16);c.stroke()
        elif id==23 and 'bridge' in label.lower() and 'desert' not in label.lower():
            # Two distinct schematic silhouettes; do not depict the wrong bridge as purchased.
            arch(c,160,875,960,300)
            rect(c,1300,1040,930,70,'#a19b8a')
            for x in (1510,2020):
                rect(c,x-95,700,190,470,'#b9b2a1');poly(c,[(x-115,700),(x,570),(x+115,700)],'#738295')
                rect(c,x-35,795,70,120,'#506877')
            line(c,[(1510,790),(2020,790)],'#6d7683',17)
            text(c,'LONDON BRIDGE',640,1240,46);text(c,'TOWER BRIDGE',1760,1240,46)
        else:arch(c,240,785,1920,430)
        if id==23:actor(c,275,1075,t,id,'jacket',scale=.48)
    elif mode=='glass':
        bg(c,'field',t);rect(c,330,740,1740,495,'#bddde7')
        poly(c,[(310,740),(1200,460),(2090,740)],'#b6ddeb')
        for x in range(350,2080,160):line(c,[(x,730),(x,1230)],'#6e8596',14)
        for y in (870,1010,1140):line(c,[(335,y),(2065,y)],'#6e8596',12)
        S.prop(c,'tree',1200,1150,.63,t); 
    elif mode in ('gear','clock','calendar','book','tablet','fax','wave','stars','grid'):
        bg(c,'office',t);rect(c,270,495,1800,820,'#f4e6c6')
        if mode=='gear':
            gear(c,900,905,295,t*.4,16);gear(c,1475,900,260,-t*.45,14)
        elif mode=='clock':clock(c,800,900,280,0 if '12:00' in label else t,12,0);clock(c,1550,900,280,0 if '12:00' in label else t,10 if id==34 else 12,1.1 if id!=34 else math.pi)
        elif mode=='calendar':
            rect(c,490,580,1420,580,'#fff8e7');rect(c,490,580,1420,140,'#a8454d');text(c,label,1200,685,55)
            for j in range(4):
                for i in range(7):
                    x=550+i*188;y=760+j*95;rect(c,x,y,170,76,'#e9dfcc','#bcbaa1',4)
                    if (j*7+i)==int(t*3)%28:rect(c,x,y,170,76,'#f4c653','#a56a3e',6)
        elif mode in ('book','tablet'):
            if mode=='book':
                poly(c,[(500,690),(1165,620),(1200,1210),(500,1150)],'#f2e1b9');poly(c,[(1200,1210),(1235,620),(1900,690),(1900,1150)],'#f8eccc')
                for i in range(7):line(c,[(600,760+i*48),(1070,720+i*48)],'#9b8065',5)
                S.prop(c,'flower',1530,1050,1.5,t)
            else:
                poly(c,[(750,600),(1650,565),(1700,1200),(700,1170)],'#a49983')
                for j,n in enumerate(('HIEROGLYPHIC','DEMOTIC','GREEK') if id==41 else ('ILLUSTRATIVE','FRAGMENT','RECONSTRUCTION')):
                    text(c,n,1200,750+j*165,46,'#382d28')
                    for k in range(3):line(c,[(840,785+j*165+k*18),(1560,785+j*165+k*18)],'#726455',6)
        elif mode=='fax':
            for x in (650,1450):
                rect(c,x,645,390,520,'#fffaf0');circle(c,x+195,875,70,'#53505c',None)
                for k in range(5):circle(c,x+90+k*50,760+abs(k-2)*16,26,'#53505c',None)
            y=690+(t*180)%450;line(c,[(650,y),(1040,y)],'#e75c58',10);line(c,[(1040,905),(1450,905)],'#4d94ba',13)
        elif mode=='wave':
            for j,k in enumerate((.8,1.5)):
                yy=770+j*325;line(c,[(500,yy),(1900,yy)],'#a29887',5)
                points=[(500+i*14,yy+math.sin(i*.08*k-t*3)*110) for i in range(101)]
                line(c,points,('#4b91bb','#a54d6b')[j],12)
        elif mode=='stars':
            for i in range(3):
                for j in range(i+1):S.prop(c,'bigstar',720+i*470+(j-i/2)*130,900,1,t)
        elif mode=='grid':
            for i in range(5):line(c,[(600+i*310,650),(600+i*310,1160)],'#8f6950',22)
            for j in range(4):line(c,[(600,650+j*170),(1840,650+j*170)],'#8f6950',22)
    elif mode in ('globe','starfield','comet','film','travel','tea'):
        if mode in ('globe','starfield','comet'):
            S.grad(c,'#202344','#434575');S.stars(c,seed=id,n=80,t=t)
            if mode=='globe':
                S.prop(c,'earth',1200,950,1.55,t)
                line(c,[(1200,580),(1200,1280)],'#ffc94f',13)
                text(c,'DATE BOUNDARY — SCHEMATIC',1200,1360,45)
            elif mode=='starfield':
                for j,(x,r) in enumerate(((760,70),(1640,125))):
                    for k in range(3,0,-1):circle(c,x,900,r+k*35,('#433f68','#6e6482','#aaa1a2')[3-k],None)
                    circle(c,x,900,r,'#f7e6b1',None)
                text(c,'APPARENT BRIGHTNESS',1200,1230,50)
            else:
                circle(c,935,930,105,'#f9ce65',None)
                c.save();c.translate(1200,925);c.scale(1,.52);c.arc(0,0,680,0,math.tau);rgb(c,'#9096ad');c.set_line_width(10);c.stroke();c.restore()
                a=t*.3+1.4;x=1200+680*math.cos(a);y=925+350*math.sin(a)
                poly(c,[(x,y-50),(x+470,y-135),(x+370,y+100),(x,y+50)],'#86bccd',None)
                circle(c,x,y,45,'#faf2da',None);circle(c,1500,940,55,'#70aed5',INK,6)
        elif mode=='travel':
            bg(c,'sea',t);c.save();c.rectangle(1200,230,1200,1350);c.clip();bg(c,'field',t);c.restore()
            S.prop(c,'ship',620,1120,1.1,t);S.prop(c,'train',1740,1140,.95,t)
            line(c,[(1200,230),(1200,1580)],INK,10)
            text(c,'OCEAN',620,1380,46);text(c,'LAND',1740,1380,46)
        elif mode=='tea':
            bg(c,'office',t);actor(c,450,950,t,id,'coat',scale=.8)
            for j in range(3):
                x=950+j*370;rect(c,x,850,330,300,'#b99a69')
                line(c,[(x+20,880),(x+310,1120)],'#8c7046',12)
                text(c,'TEA',x+165,1030,62,'#30332b')
        else:
            bg(c,'office',t);rect(c,260,650,1880,570,'#312d35')
            for j in range(4):
                x=310+j*450;rect(c,x,725,410,420,'#e0d6bd',None)
                yy=900-60*math.sin(j*.9+t*2);poly(c,[(x+70,yy),(x+180,yy-70),(x+210,yy),(x+330,yy-40),(x+240,yy+60),(x+170,yy+35)],'#566a82')
                for k in range(3):rect(c,x+30+k*140,670,70,24,'#d8d0bc',None)
    elif mode=='orbit':
        S.grad(c,'#202344','#434575');S.stars(c,seed=id,n=80,t=t);circle(c,1200,930,92,'#f9cd65',None)
        for k,r in enumerate((225,360,505)):
            c.save();c.translate(1200,930);c.scale(1,.63);c.arc(0,0,r,0,math.tau);rgb(c,'#8992b2');c.set_line_width(7);c.stroke();c.restore();a=t*.10+k*1.5;circle(c,1200+r*math.cos(a),930+r*.63*math.sin(a),45+k*12,('#c5b5a2','#70aadd','#67a2c4')[k],INK,5)
    elif mode in ('wheel','river','rail','tunnel','port','flood','volcano','cave','palace'):
        bg(c,'sea' if mode in ('river','port','volcano','flood') else 'field',t)
        if mode=='wheel':wheel(c,1200,870,345,t,id==62)
        elif mode=='rail':
            for j in range(3):
                y=730+j*170;rect(c,350,y,1700,110,('#d0b49a','#a9b2b1','#8fabb7')[j])
                line(c,[(360,y+23),(2040,y+23)],'#514e55',14);line(c,[(360,y+87),(2040,y+87)],'#514e55',14)
                for i in range(12):line(c,[(400+i*142,y+8),(400+i*142,y+100)],'#674a3c',12)
            if id==31:
                for j,lab in enumerate(('1,067 mm','1,435 mm','1,600 mm')):
                    text(c,lab,1200,800+j*170,48)
            elif id==25:S.prop(c,'train',1180,1000,.85,t)
        elif mode=='tunnel':
            rect(c,200,650,2000,550,'#94745f')
            c.save();c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.rectangle(330,660,1740,485);c.rectangle(400,740,1600,325);rgb(c,'#d5c0a7');c.fill_preserve();rgb(c,INK);c.set_line_width(9);c.stroke();c.restore()
            rect(c,400,740,1600,325,'#4b4d58',None)
            x=690+(t*260)%950
            rect(c,x,815,365,170,'#d2c8af');circle(c,x+80,980,42,'#625b58');circle(c,x+280,980,42,'#625b58')
            for q in range(3):line(c,[(490+q*530,780),(650+q*530,780)],'#76c6eb',12)
        elif mode=='river':
            rect(c,210,780,1980,400,'#b69a74');rect(c,450,855,1510,270,'#74b7d2')
            rect(c,1120,730,140,450,'#a49d92');S.prop(c,'boat',850,980,.95,t)
            line(c,[(620,930),(1060,930)],'#f9dc71',18);poly(c,[(1060,900),(1130,930),(1060,960)],'#f9dc71',None)
        elif mode=='port':
            S.prop(c,'ship',1450,1110,1.3,t,opt='steam');rect(c,0,1230,2400,350,'#bda58b')
            for i in range(3):
                if label=='Break-bulk cargo':S.prop(c,'barrel',550+i*380,1210,.8,t)
                else:
                    rect(c,380+i*380,1040,350,180,('#cc744c','#477d90','#8d9058')[i]);line(c,[(400+i*380,1070),(690+i*380,1070)],'#f1dfb7',8)
            line(c,[(370,1030),(370,570),(1200,570)],'#5a6872',24);line(c,[(1200,570),(1200,870)],'#50545c',12)
            actor(c,280,1120,t,id,'jacket',scale=.45)
        elif mode=='flood':
            for i in range(4):S.prop(c,'house',450+i*500,1190,.84,t)
            y=1260-220*min(1,t/1.8);rect(c,0,y,2400,600,'#529db8',None)
        elif mode=='volcano':
            poly(c,[(320,1140),(850,760),(1060,570),(1260,700),(1510,575),(1980,1140)],'#9c826a')
            poly(c,[(1060,570),(1260,700),(1510,575),(1390,810),(1170,825)],'#d6c9b5')
            for i in range(7):circle(c,1270+(i-3)*65,500-i*24-(t*14)%60,55+i*9,'#a5a0a0',None)
            if id in (47,48):rect(c,0,1120,2400,450,'#509ab7',None)
        elif mode=='cave':
            rect(c,170,620,2060,680,'#a88b65');rect(c,170,580,2060,80,'#d6bd87')
            for j in range(2):
                for i in range(3):rect(c,450+i*540,740+j*245,360,145,'#594d55','#7a6254',9)
            for i in range(2):rect(c,620+i*540,880,90,100,'#594d55',None)
        elif mode=='palace':
            for i in range(5):S.prop(c,'house',400+i*400,1200,.9 if i%2 else 1.2,t,opt='#bca994')
            for i in range(4):S.prop(c,'stone',520+i*420,1200,.7,t)
    text(c,'SCHEMATIC • NOT TO SCALE',1200,1390,33)
def map_obj(arg):
    labs=[]
    for b in arg.split('/'):
        n,lo,la=b.rsplit(',',2);labs.append((n,float(lo),float(la),1))
    lo=[q[1] for q in labs];la=[q[2] for q in labs]
    cx=(max(lo)+min(lo))/2;cy=(max(la)+min(la))/2
    deg=max(21,(max(lo)-min(lo))*.88,(max(la)-min(la))*1.75)
    return MP.GeoMap((cx,cy,min(190,deg),labs,None))
def props(c,arg,mode,t,id,idx):
    bg(c,mode,t)
    objects=[p for p in arg.split(',') if p]
    # one clothed generic actor, not a claimed historical likeness.
    if mode not in ('sea','night'):
        era='tunic' if id in (39,41,53,54,59,61) else 'coat'
        actor(c,465,940,t,id+idx,era,expr='happy' if idx%3==0 else 'neutral',pose='point',scale=.8)
    for j,o in enumerate(objects):
        p,_,opt=o.partition('@');x=(1320 if len(objects)==1 else 1000+j*(1000/max(1,len(objects)-1))) if mode not in ('sea','night') else 650+j*1050/max(1,len(objects)-1)
        if p in ('wheel','rail','bridge','gear'):
            if p=='wheel':wheel(c,x,925,240,t)
            elif p=='bridge':arch(c,x-300,950,600,210)
            elif p=='gear':gear(c,x,965,210,t*.3,14)
            else:
                rect(c,x-280,970,560,110,'#bca78a');line(c,[(x-260,985),(x+260,985)],INK,9);line(c,[(x-260,1060),(x+260,1060)],INK,9)
        else:
            # existing engine props; choose readable, conservative size.
            scale=.95 if p in ('ship','train','eiffel','car','house','telescope') else 1.65
            if p in ('house','train','car'):scale=1.05
            S.prop(c,p,x,1140 if p not in ('telescope','clock') else 1030,scale,t,opt=opt or None)
def load(id):
    t=json.loads((HERE/'episodes'/f'HF-L{id:03}'/'TIMELINE.json').read_text());choices=BOARDS[id]
    assert len(t['chapters'])==len(choices)
    return t,choices
def frame(id,t,tl,choices,maps,stage):
    ss=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(ss)
    if t<1.6:
        c.set_source_surface(stage,0,0);c.paint();c.scale(W/2400,W/2400);c.translate(0,-230)
        lines=S.wrap(c,tl['title'].upper(),78,2100,'DejaVu Sans')
        for j,l in enumerate(lines):text(c,l,1200,1380+j*83,70,'#ffffff')
    else:
        idx=min(len(choices)-1,int((t-1.6)/SECONDS));u=(t-1.6)-idx*SECONDS;ch=tl['chapters'][idx];mode,_,arg=choices[idx].partition(':')
        if mode=='two':c.set_source_surface(stage,0,0);c.paint();c.scale(W/2400,W/2400);c.translate(0,-230)
        else:
            c.scale(W/2400,W/2400);c.translate(0,-230)
            if mode=='map':maps[idx].paint(c,u*2,S.text,S.text_width)
            elif mode in ('room','office','hall','field','forest','sea','town','night','desert'):props(c,arg,mode,u,id,idx)
            else:diagram(c,mode,arg,u,id)
            icons(c)
        title(c,ch['title'])
    text(c,tl['id']+'  •  SILENT CHAPTER ANIMATIC',48,1550,32,align='left')
    ss.flush();return bytes(ss.get_data())
def render(id):
    tl,choices=load(id)
    maps={i:map_obj(v.split(':',1)[1]) for i,v in enumerate(choices) if v.startswith('map:')}
    stage=surface(duo.frame(.6,{},None,'neutral',0,0,(1280,720)).resize((W,H),Image.Resampling.LANCZOS))
    path=OUT/f'HF-L{id:03}-Comic-Chapter-Animatic.mp4'
    n=math.ceil((1.6+len(choices)*SECONDS)*FPS)
    with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-threads','1','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE) as p:
        for i in range(n):p.stdin.write(frame(id,i/FPS,tl,choices,maps,stage))
        p.stdin.close();assert p.wait()==0
    subprocess.run(['ffmpeg','-v','error','-i',str(path),'-f','null','-'],check=True)
    print(id,n,path.stat().st_size,flush=True);return str(path)
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', required=True, type=Path)
    parser.add_argument('episode', nargs='*', type=int)
    args=parser.parse_args(); OUT=args.output_dir.resolve()
    if OUT.is_relative_to(ROOT): parser.error('Private preview output must be outside the repository')
    OUT.mkdir(parents=True,exist_ok=True)
    ids=args.episode or sorted(BOARDS)
    if any(i not in BOARDS for i in ids):parser.error('Unknown episode ID')
    with mp.get_context('fork').Pool(min(5,len(ids))) as p:
        for _ in p.imap_unordered(render,ids):pass
