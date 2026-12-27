"""Detailed layered vector drawing of the two hosts. Every part is its own labelled <g> so it can be changed alone."""
import math, random, sys
INK='#2b1238'; R=random.Random(7)
def f(v): return f'{v:.1f}'
def smooth(p,closed=False,k=.17):
    """Smooth cubic path through points. A point with a third value True is a sharp corner."""
    n=len(p); d=f'M{f(p[0][0])} {f(p[0][1])}'; rng=range(n if closed else n-1)
    g=lambda i:p[i%n] if closed else p[max(0,min(n-1,i))]
    for i in rng:
        a,b,c,e=g(i-1),g(i),g(i+1),g(i+2); b0=len(b)>2 and b[2]; c0=len(c)>2 and c[2]
        x1,y1=(b[0]+(c[0]-b[0])*.3,b[1]+(c[1]-b[1])*.3) if b0 else (b[0]+(c[0]-a[0])*k,b[1]+(c[1]-a[1])*k)
        x2,y2=(c[0]-(c[0]-b[0])*.3,c[1]-(c[1]-b[1])*.3) if c0 else (c[0]-(e[0]-b[0])*k,c[1]-(e[1]-b[1])*k)
        d+=f'C{f(x1)} {f(y1)} {f(x2)} {f(y2)} {f(c[0])} {f(c[1])}'
    return d+('Z' if closed else '')
def bez(p,n=24):
    """Points along a smooth curve through control points."""
    out=[]; m=len(p)-1
    for i in range(n+1):
        u=i/n*m; j=min(int(u),m-1); q=u-j; a,b,c,d=(p[max(0,min(m,j+o))] for o in (-1,0,1,2))
        out.append(tuple(.5*((2*b[k])+(-a[k]+c[k])*q+(2*a[k]-5*b[k]+4*c[k]-d[k])*q*q+(-a[k]+3*b[k]-3*c[k]+d[k])*q**3) for k in (0,1)))
    return out
def ribbon(p,w0,wm,w1=0,peak=.4,n=22):
    c=bez(p,n); L=[];Q=[]
    for i,(x,y) in enumerate(c):
        a=c[max(0,i-1)];b=c[min(n,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;u=i/n
        w=(w0+(wm-w0)*math.sin(u/peak*math.pi/2)) if u<peak else w1+(wm-w1)*math.cos((u-peak)/(1-peak)*math.pi/2)**.85
        L.append((x-dy/l*w/2,y+dx/l*w/2));Q.append((x+dy/l*w/2,y-dx/l*w/2))
    L[-1]=(c[-1][0],c[-1][1],True); return L+Q[-2::-1]
def ink(p,w=6,col=INK,op=1,peak=.45): return f'<path d="{smooth(ribbon(p,w*.25,w,.6,peak,16),True)}" fill="{col}" opacity="{op}"/>'
def path(d,fill,stroke=INK,sw=4,extra=''): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
class Doc:
    def __init__(s): s.defs=[]; s.n=0
    def lin(s,stops,x1=0,y1=0,x2=0,y2=1,units='objectBoundingBox'):
        s.n+=1; s.defs.append(f'<linearGradient id="g{s.n}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" gradientUnits="{units}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a[0] if a else 1}"/>' for o,c,*a in stops)+'</linearGradient>'); return f'url(#g{s.n})'
    def rad(s,stops,cx=.5,cy=.5,r=.5,units='objectBoundingBox'):
        s.n+=1; s.defs.append(f'<radialGradient id="g{s.n}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="{units}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a[0] if a else 1}"/>' for o,c,*a in stops)+'</radialGradient>'); return f'url(#g{s.n})'
    def clip(s,d): s.n+=1; s.defs.append(f'<clipPath id="c{s.n}"><path d="{d}"/></clipPath>'); return f'clip-path="url(#c{s.n})"'
    def g(s,name,*b,extra=''): return f'<g id="{name}" {extra}>'+''.join(b)+'</g>'
BL=lambda n:f'filter="url(#b{n})"'
def fluff(p,n,L,lean=.5,seed=1,closed=False):
    """Fur edge: a row of curved tufts of uneven size along a line. Returns points with sharp tips."""
    r=random.Random(seed); c=bez(p,n); out=[]
    for i in range(n):
        a,b=c[i],c[i+1];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=dy/l,-dx/l;h=L*r.uniform(.65,1.25);q=lean+r.uniform(-.12,.12)
        out+= [(a[0],a[1],True),(a[0]+dx*.45+nx*h*.42,a[1]+dy*.45+ny*h*.42),(a[0]+dx*(.6+q)+nx*h,a[1]+dy*(.6+q)+ny*h,True)]
    return out+[(c[-1][0],c[-1][1],True)]
def tufts(pts,ang,L,col,op,w=9,seed=2):
    r=random.Random(seed); o=''
    for x,y in pts:
        a=ang+r.uniform(-.25,.25);l=L*r.uniform(.7,1.2);m=(x+math.cos(a+.25)*l*.5,y+math.sin(a+.25)*l*.5);o+=f'<path d="{smooth(ribbon([(x,y),m,(x+math.cos(a)*l,y+math.sin(a)*l)],1,w,0,.35,8),True)}" fill="{col}" opacity="{op}"/>'
    return o
def strand(p,w,w0=.12,n=26):
    """Hair shape: narrow at the root, widest a third of the way down, long clean point at the tip."""
    c=bez(p,n);L=[];Q=[]
    for i,(x,y) in enumerate(c):
        a=c[max(0,i-1)];b=c[min(n,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;u=i/n
        q=w*(w0+(1-w0)*math.sin(min(1,u/.34)*math.pi/2)) if u<.34 else w*(1-((u-.34)/.66))**.86
        L.append((x-dy/l*q/2,y+dx/l*q/2));Q.append((x+dy/l*q/2,y-dx/l*q/2))
    L[-1]=(*c[-1],True); return L+Q[-2::-1]
def hair(D,locks,line=INK,sw=11,inner='#12061c',dk=.30):
    """Many strands drawn as one head of hair: one outline around all of them, soft lines inside.
    locks: (points, width, fill, shine or None)"""
    P=[(p,w,fl,sh,strand(p,w)) for p,w,fl,sh in locks]; o=f'<g fill="{line}" stroke="{line}" stroke-width="{sw}" stroke-linejoin="round">'+''.join(f'<path d="{smooth(r,True)}"/>' for *_,r in P)+'</g>'
    for p,w,fl,sh,r in P:
        d=smooth(r,True);cl=D.clip(d);c=bez(p,20);n=26
        at=lambda k,a,b,st=3:[(c[i][0]+(r[min(n,int(i/20*n))][0]-c[i][0])*k,c[i][1]+(r[min(n,int(i/20*n))][1]-c[i][1])*k) for i in range(a,b+1,st)]
        o+=f'<path d="{d}" fill="{fl}"/><g {cl}><path d="{smooth(ribbon(at(.8,1,19),w*.16,w*.40,0,.4,14),True)}" fill="{inner}" opacity="{dk}"/>'+ink(at(.98,2,20),4.2,inner,.60)+ink(at(-.3,2,17),2.2,inner,.42)+ink(at(.25,3,18),2.2,inner,.36)
        if sh: o+=f'<path d="{smooth(ribbon(at(-.62,5,14),1,w*.13,0,.5,12),True)}" fill="{sh}" opacity=".60"/>'+ink(at(-.1,6,13),2.6,sh,.55)
        o+='</g>'
    return o
def eye(D,name,x,y,w,h,iris,lid,flip=1,look=0,lash=False,shadow='#7a4a8a',lower=.8):
    """Anime eye: shaped white, two-tone iris, pupil, light, thick tapered lash line and fold."""
    X=lambda u:x+u*w*flip; Y=lambda v:y+v*h; top=-.5+.62*lid
    if lid>=.95:
        o=ink([(X(-.56),Y(.02)),(X(-.30),Y(.26)),(X(.04),Y(.32)),(X(.34),Y(.22)),(X(.52),Y(.0))],11)
        if lash: o+=''.join(ink([(X(a),Y(b)),(X(a-.10),Y(b+.12)),(X(a-.22),Y(b+.14))],7) for a,b in ((-.48,.08),(-.32,.22),(-.12,.29)))
        return D.g(name,o+ink([(X(-.4),Y(-.18)),(X(0),Y(-.10)),(X(.36),Y(-.2))],3.4,shadow,.6))
    sh=[(X(-.52),Y(.02),True),(X(-.36),Y(top*.72)),(X(-.05),Y(top)),(X(.30),Y(top*.86)),(X(.50),Y(.0+top*.12)),(X(.42),Y(.34)),(X(.08),Y(.50)),(X(-.28),Y(.38))]
    d=smooth(sh,True,.19); cl=D.clip(d); ix,iy,rx,ry=x+look*w*.1+flip*w*.02,Y(.02),w*.355,h*.52
    ig=D.lin([(0,iris[0]),(.42,iris[1]),(.78,iris[2]),(1,iris[3])]); o=path(d,D.lin([(0,'#cdb7dc'),(.4,'#fdf8ff'),(1,'#ffffff')]),'none',0)
    s=f'<ellipse cx="{f(ix)}" cy="{f(iy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{iris[0]}"/><ellipse cx="{f(ix)}" cy="{f(iy)}" rx="{f(rx*.90)}" ry="{f(ry*.92)}" fill="{ig}"/>'
    for i in range(14): a=math.pi*(.08+.84*i/13); s+=f'<path d="M{f(ix+math.cos(a)*rx*.42)} {f(iy+math.sin(a)*ry*.42)}L{f(ix+math.cos(a)*rx*.80)} {f(iy+math.sin(a)*ry*.82)}" stroke="{iris[3]}" stroke-width="2.2" opacity=".55"/>'
    s+=f'<ellipse cx="{f(ix)}" cy="{f(iy-ry*.02)}" rx="{f(rx*.40)}" ry="{f(ry*.46)}" fill="#1a0824"/><path d="{smooth([(ix-rx,iy-ry*.9),(ix+rx,iy-ry*.9),(ix+rx*.92,iy-ry*.12),(ix,iy-ry*.30),(ix-rx*.92,iy-ry*.12)],True)}" fill="#22082e" opacity=".42"/>'
    s+=f'<ellipse cx="{f(ix+rx*.02)}" cy="{f(iy+ry*.60)}" rx="{f(rx*.58)}" ry="{f(ry*.24)}" fill="{iris[4]}" opacity=".75" {BL(3)}/>'
    s+=f'<ellipse cx="{f(ix+rx*.40)}" cy="{f(iy-ry*.40)}" rx="{f(rx*.30)}" ry="{f(ry*.25)}" fill="#fff" transform="rotate(-14 {f(ix)} {f(iy)})"/><circle cx="{f(ix-rx*.44)}" cy="{f(iy+ry*.36)}" r="{f(rx*.14)}" fill="#fff" opacity=".95"/><circle cx="{f(ix+rx*.18)}" cy="{f(iy+ry*.62)}" r="{f(rx*.07)}" fill="#fff"/>'
    s+=f'<path d="{smooth([(X(-.6),Y(-.7)),(X(.6),Y(-.7)),(X(.55),Y(top+.14)),(X(0),Y(top+.17)),(X(-.55),Y(top+.42))],True)}" fill="#5a2a78" opacity=".33"/>'
    o+=f'<g {cl}>{s}</g>'
    # lash line: thick in the middle, flicking up at the outer corner
    up=[(X(-.60),Y(.10),True),(X(-.42),Y(top*.80-.04)),(X(-.08),Y(top-.075)),(X(.32),Y(top*.9-.05)),(X(.56),Y(.06),True),(X(.34),Y(top*.80+.055)),(X(-.04),Y(top+.055)),(X(-.36),Y(top*.66+.10))]
    o+=path(smooth(up,True,.18),INK,INK,1.5)
    if lash:
        for a,b,c,e in ((-.56,.04,-.80,-.10),(-.50,-.08,-.74,-.27),(-.38,-.22,-.58,-.44)): o+=f'<path d="{smooth(ribbon([(X(a+.05),Y(b+top*.5+.16)),(X((a+c)/2),Y((b+e)/2+top*.5+.19)),(X(c),Y(e+top*.5+.14))],w*.07,w*.075,0,.2,8),True)}" fill="{INK}"/>'
    o+=ink([(X(-.30),Y(.45)),(X(.02),Y(.555)),(X(.36),Y(.42))],4.2,INK,.85)
    o+=ink([(X(-.44),Y(top*1.0-.10)),(X(-.06),Y(top-.24)),(X(.36),Y(top*.96-.17))],3.6,shadow,.75)
    return D.g(name,o)
def head_soft(D,cl,*b): return f'<g {cl}>'+''.join(b)+'</g>'
def blob(p,col,op,b): return f'<path d="{smooth(p,True)}" fill="{col}" opacity="{op}" {BL(b)}/>'
def ear(D,name,b0,tip,b1,out,inn,flo,seed,lit):
    """b0 and b1 are the two ends of the base."""
    mx,my=(b0[0]+b1[0])/2,(b0[1]+b1[1])/2; L=(b0[0]+(tip[0]-b0[0])*.5+(tip[1]-b0[1])*.13,b0[1]+(tip[1]-b0[1])*.5-(tip[0]-b0[0])*.13); Q=(b1[0]+(tip[0]-b1[0])*.5-(tip[1]-b1[1])*.13,b1[1]+(tip[1]-b1[1])*.5+(tip[0]-b1[0])*.13)
    d=smooth([(b0[0],b0[1],True),L,(tip[0],tip[1],True),Q,(b1[0],b1[1],True),(mx,my+34)],True,.2); cl=D.clip(d); S=lambda p,k,dx=0,dy=0:(mx+(p[0]-mx)*k+dx,my+(p[1]-my)*k+dy)
    i=smooth([(*S(b0,.62),True),S(L,.70),(*S(tip,.80),True),S(Q,.70),(*S(b1,.62),True),(mx,my+20)],True,.2); ci=D.clip(i); o=path(d,out,INK,4.5); o+=f'<g {cl}>'+ink([S(L,.93),S(tip,.93)],10,lit,.55)+'</g>'; o+=path(i,inn,INK,3)
    r=random.Random(seed); t=''
    for k in range(9):
        u=k/8; x=b0[0]+(b1[0]-b0[0])*(.14+.72*u); y=b0[1]+(b1[1]-b0[1])*(.14+.72*u)+12; h=.30+.34*math.sin(u*math.pi)*r.uniform(.8,1.15); q=S(tip,h,(x-mx)*.5); t+=path(smooth(ribbon([(x,y),((x+q[0])/2+(x-mx)*.22,(y+q[1])/2),q],18,24,0,.3,10),True),flo,'#c58ab4',1.6)
    return D.g(name,o+f'<g {ci}>{blob([S(tip,.8),S(L,.6),(mx,my-40),S(Q,.6)],"#8a2a5a",.35,8)}</g>'+t)
