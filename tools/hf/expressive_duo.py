"""Fixed-camera illustrated co-host stage. Uses the approved original art.

Only local facial meshes, separate audio envelopes and smooth acting controls
are animated. No pose swapping, speaker-triggered zoom, or host entrances.
The module is independent of speech synthesis and never posts media.
"""
import math
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw,ImageFont

ART=Path(__file__).resolve().parents[2]/'studio/host-art/neutral-full.jpg'
ROLES=('her','him')

def bez(p0,p1,p2,p3,n=35):
 t=np.linspace(0,1,n)[:,None]; return (1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t*t*np.array(p2)+t**3*np.array(p3)
def poly(draw,points,fill,scale=3):
 draw.polygon([tuple(map(float,p*scale)) for p in points],fill=fill)
def mouth(im,role,amt,t):
 if amt<.075:return im
 # use the existing lip contour, and open only the interior and the lower lip;
 # preserve the nose, hair, eyes, chin, line work, and whole pose.
 if role==0:
  ox,oy=400,426
  p0=(18,15); p1=(44,46); p2=(77,48);p3=(105,40)
  dep=30*amt
  c1=(48,49+dep); c2=(83,61+dep)
  box=(ox,oy,ox+128,oy+106)
 else:
  ox,oy=284,446
  p0=(23,36);p1=(67,57);p2=(117,51);p3=(154,15)
  dep=41*amt
  c1=(67,69+dep);c2=(119,68+dep)
  box=(ox,oy,ox+167,oy+105)
 # Original upper lip path provides stable registration with existing art.
 upper=bez(p0,p1,p2,p3)
 lower=bez(p3,c2,c1,p0)
 width,height=box[2]-box[0],box[3]-box[1]
 S=3
 patch=im.crop(box).resize((width*S,height*S),Image.Resampling.BICUBIC)
 d=ImageDraw.Draw(patch)
 poly(d,np.concatenate([upper,lower]),'#180b1a')
 # shaded tongue follows the moving lower jaw, no rectangular sprites.
 if amt>.27:
  f=min(1,(amt-.27)/.5)
  if role==0:
   tongue=bez((48,47+dep*.40),(62,41+dep*.40),(82,50+dep*.50),(87,52+dep*.55))
   back=bez((87,52+dep*.55),(73,60+dep*.80),(60,52+dep*.75),(48,47+dep*.40))
  else:
   tongue=bez((65,53+dep*.42),(83,43+dep*.4),(113,48+dep*.4),(126,43+dep*.42))
   back=bez((126,43+dep*.42),(107,65+dep*.65),(83,68+dep*.67),(65,53+dep*.42))
  mask=Image.new('L',patch.size,0); md=ImageDraw.Draw(mask); poly(md,np.concatenate([upper,lower]),255)
  layer=Image.new('RGB',patch.size,'#dc658e'); lm=Image.new('L',patch.size,0); poly(ImageDraw.Draw(lm),np.concatenate([tongue,back]),int(230*f)); lm=Image.fromarray(np.minimum(np.array(lm),np.array(mask)));patch.paste(layer,(0,0),lm)
  d=ImageDraw.Draw(patch)
 # Narrow ivory tooth highlight, restrained and clipped to cavity.
 if amt>.16:
  mid=upper[6:-6]; depth=(2.3+amt*5)
  teeth=np.concatenate([mid+np.array([0,2]),mid[::-1]+np.array([0,depth])])
  md=Image.new('L',patch.size,0); poly(ImageDraw.Draw(md),np.concatenate([upper,lower]),255)
  tm=Image.new('L',patch.size,0); poly(ImageDraw.Draw(tm),teeth,255)
  patch.paste(Image.new('RGB',patch.size,'#fff3f4'),(0,0),Image.fromarray(np.minimum(np.array(md),np.array(tm))))
 result=im.copy();result.paste(patch.resize((width,height),Image.Resampling.LANCZOS),box[:2]);return result
def blink(im,role,t):
 # Quick, asymmetrical natural blink cycles, staggered by character.
 period=3.83 if role==0 else 4.27
 phase=1.24 if role==0 else 2.51
 z=abs(((t+phase+period/2)%period)-period/2)
 if z>.15:return im
 a=math.cos(z/.15*math.pi/2)**1.2
 # Individual eyelid shapes clipped to the visible eye aperture.
 if role==0:
  eyes=[((362,355),(379,350),(424,361),(443,397),(420,392),(383,390),'#e98eb7'),
        ((491,400),(507,376),(533,365),(545,364),(542,393),(515,401),'#f1a0bd')]
 else:
  eyes=[((296,347),(312,344),(335,359),(348,390),(327,398),(307,390),'#b5b2df'),
        ((405,375),(433,359),(479,364),(501,385),(492,409),(433,411),'#e8d6eb')]
 out=im.copy()
 for p0,p1,p2,p3,p4,p5,col in eyes:
  top=bez(p0,p1,p2,p3,40)
  low=bez(p0,p5,p4,p3,40)
  new=top*(1-a)+low*a
  box=(int(min(p[0] for p in (p0,p1,p2,p3,p4,p5)))-4,int(min(p[1] for p in (p0,p1,p2,p3,p4,p5)))-4,int(max(p[0] for p in (p0,p1,p2,p3,p4,p5)))+5,int(max(p[1] for p in (p0,p1,p2,p3,p4,p5)))+5)
  S=3; patch=out.crop(box).resize(((box[2]-box[0])*S,(box[3]-box[1])*S),Image.Resampling.BICUBIC);d=ImageDraw.Draw(patch)
  offset=np.array(box[:2])
  poly(d,np.concatenate([top,new[::-1]])-offset,col,S)
  d.line([tuple((p-offset)*S) for p in new],fill='#241224',width=round((1.4+1.1*a)*S))
  out.paste(patch.resize((box[2]-box[0],box[3]-box[1]),Image.Resampling.LANCZOS),box[:2])
 return out

# local meshes, never interpolate whole portraits or move the camera
# source geometry keyed against the exact original art.
spec=[dict(box=(315,270,555,532),eyes=[(400,374,44,26),(520,379,26,23)],brows=[(393,324,43,22),(519,318,30,25)],mouth=[(421,442,27,26),(505,465,25,22)]),dict(box=(274,275,521,549),eyes=[(314,374,30,30),(443,384,51,28)],brows=[(311,327,34,22),(445,323,52,25)],mouth=[(307,482,29,26),(439,460,32,26)])]
mesh=[]
for sp in spec:
 x0,y0,x1,y1=sp['box'];Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32)
 def field(cx,cy,sx,sy):
  return np.exp(-.5*(((X-cx)/sx)**2+((Y-cy)/sy)**2)).astype(np.float32)
 e=[((Y-cy)*field(cx,cy,sx,sy)) for cx,cy,sx,sy in sp['eyes']]
 b=[field(*v) for v in sp['brows']]
 m=[field(*v) for v in sp['mouth']]
 # Smooth ROI edges to avoid visible seams.
 ww=np.minimum(np.minimum(X-x0,x1-1-X),np.minimum(Y-y0,y1-1-Y));mask=np.clip(ww/18,0,1); mask=mask*mask*(3-2*mask)
 mesh.append((X-x0,Y-y0,e,b,m,mask))
def face_mesh(im,role,ctl):
 eo,bi,bo,smile,lean,_=ctl
 sp=spec[role];X,Y,e,b,m,mask=mesh[role]
 # Opening stretches the eye vertically; squint compresses it. Brow controls
 # operate independently so skeptical/asymmetric expressions remain readable.
 dy=-(eo*1.06)*(e[0]+e[1])+(20*bi*b[0]+21*bo*b[1])+(10*smile*m[0]+12*smile*m[1])
 dx=0.7*lean*(b[1]-b[0])
 patch=np.asarray(im.crop(sp['box']))
 coords=np.array([Y+dy*mask,X+dx*mask],dtype=np.float32)
 # interpolate at the source resolution, preserve ink detail
 remap=np.stack([map_coordinates(patch[:,:,c],coords,order=1,mode='nearest',prefilter=False) for c in range(3)],axis=-1).astype(np.uint8)
 result=im.copy();result.paste(Image.fromarray(remap),sp['box'][:2]);return result

# eye open/squint, inner brow, outer brow, smile, head lean, nod.
ACTING={
 'neutral':(.05,.12,.15,.12,0,0), 'happy':(-.20,.15,.45,.62,.6,-1),
 'laugh':(-.42,.08,.35,.80,1.10,-3), 'smug':(-.24,.04,.60,.45,.8,0),
 'shock':(.50,.85,.55,.06,-1.20,-3), 'worried':(.20,.75,.05,-.20,-.6,1),
 'sad':(-.15,.65,-.08,-.22,-.40,1), 'angry':(-.30,-.35,.10,-.25,.45,0),
 'determined':(-.17,.0,.26,-.1,.4,0), 'tired':(-.35,.0,.15,-.12,.4,1),
}
REACTIONS={'laugh':'happy','happy':'smug','shock':'shock','worried':'worried',
           'sad':'worried','angry':'worried','determined':'neutral','tired':'smug','smug':'shock'}
def smoothstep(x):
    x=max(0.,min(1.,float(x)))
    return x*x*(3-2*x)
def acting_controls(role,t,amp,active,expression='neutral',elapsed=0.,progress=0.):
    """Script emotion + staggered independently animated listener reaction.

    Fade reactions in/out at turn boundaries so a new line cannot jump faces.
    A neutral line has subtle expression beats rather than a static expression.
    """
    if role not in ROLES or active not in (*ROLES,None):
        raise ValueError('Use her and him only')
    k=ROLES.index(role)
    amp=max(0.,min(1.,float(amp)))
    p=max(0.,min(1.,progress))
    fade=smoothstep(elapsed/.32)*smoothstep((1-p)/.14)
    phase=t*(1.15 if k==0 else 1.03)+(0 if k==0 else 1.6)
    idle=np.array([.07*math.sin(phase),.10+.08*math.sin(phase*.8),
        .15+.10*math.sin(phase*.6+.5),.18+.10*math.sin(phase*.92),.30*math.sin(phase*.68),0.])
    speaker=role==active
    cue=expression if speaker else REACTIONS.get(expression,'smug' if k==0 else 'happy')
    if expression=='neutral' and not speaker:
        # A discrete acting beat varies smoothly within the turn, not between whole sprites.
        target=np.array(ACTING['smug' if k==0 else 'happy'])
        surprise=np.array(ACTING['shock'])
        u=.5+.5*math.sin(phase*1.25);u=u*u
        target=target*(1-u)+surprise*u
    else:
        target=np.array(ACTING.get(cue,ACTING['neutral']))
    if active is None: fade=0
    ctl=idle*(1-fade)+target*fade
    if speaker:
        ctl[1]+=.16*amp;ctl[4]+=.13*amp;ctl[5]-=1.1*amp
    return ctl

@lru_cache(maxsize=2)
def stage_assets(width,height):
    if (width,height) not in ((1280,720),(1920,1080)):
        raise ValueError('Use 1280x720 or 1920x1080')
    src=Image.open(ART).convert('RGB')
    if src.size!=(1536,1024): raise ValueError('Incorrect calibrated neutral art dimensions')
    parts=(src.crop((0,0,768,1024)),src.crop((768,0,1536,1024)))
    yy,xx=np.mgrid[0:height,0:width].astype(np.float32)
    scale=width/1280
    xx/=scale;yy/=scale
    base=np.zeros((height,width,3),np.float32)+[13,8,24]
    for cx,col in ((290,[53,9,49]),(990,[17,28,65])):
        g=np.exp(-(((xx-cx)/560)**2+((yy-310)/390)**2)*2.3)[...,None]
        base+=g*np.array(col)
    bg=Image.fromarray(np.uint8(np.clip(base,0,255)))
    bot=np.zeros((height,width,4),dtype=np.uint8);bot[:,:,:3]=[8,5,15]
    bot[:,:,3]=np.uint8(np.clip((yy-530)/190,0,1)**1.5*235)
    top=np.zeros((height,width,4),dtype=np.uint8);top[:,:,:3]=[10,5,19]
    top[:,:,3]=np.uint8(np.clip((90-yy)/90,0,1)*155)
    overlay=Image.alpha_composite(Image.fromarray(bot,'RGBA'),Image.fromarray(top,'RGBA'))
    masks=[]
    w,h=round(768*.8*scale),round(1024*.8*scale)
    for k in range(2):
        mx=np.ones(w,dtype=np.float32); fade=round(w*.12); edge=max(2,round(10*scale))
        if k==0: mx[-fade:]=np.linspace(1,0,fade);mx[:edge]=np.linspace(0,1,edge)
        else: mx[:fade]=np.linspace(0,1,fade);mx[-edge:]=np.linspace(1,0,edge)
        my=np.ones(h);edge=max(2,round(15*scale));my[:edge]=np.linspace(0,1,edge)
        masks.append(Image.fromarray(np.uint8(255*my[:,None]*mx[None,:])))
    return parts,bg,overlay,tuple(masks),(w,h)

def frame(t,amps,active,expression='neutral',elapsed=0.,progress=0.,size=(1920,1080)):
    """Return one RGB frame. Both portraits remain at fixed scale and positions.

    amps is {'her': float, 'him': float}; non-speaking mouths stay closed.
    """
    width,height=size;scale=width/1280
    parts,bg,overlay,masks,wh=stage_assets(width,height)
    out=bg.copy()
    for k,role in enumerate(ROLES):
        amp=max(0.,min(1.,float(amps.get(role,0)))) if role==active else 0.
        ctl=acting_controls(role,t,amp,active,expression,elapsed,progress)
        im=face_mesh(blink(mouth(parts[k],k,amp,t),k,t),k,ctl)
        # Only actor lean changes; camera, framing and independent scale stay fixed.
        angle=.25*math.sin(t*1.1+k)+ctl[4]*.8
        im=im.rotate(angle,Image.Resampling.BICUBIC,center=(384,512),
                     fillcolor=(25,10,33) if k==0 else (18,15,32))
        im=im.resize(wh,Image.Resampling.BICUBIC)
        dx=1.3*math.sin(t*.9+k)
        dy=2*math.sin(t*1.8+k*.8)+ctl[5]
        out.paste(im,(round(((5 if k==0 else 660)+dx)*scale),round((-12+dy)*scale)),masks[k])
    return Image.alpha_composite(out.convert('RGBA'),overlay).convert('RGB')

def paint(c,t,amps,active,expression='neutral',elapsed=0.,progress=0.):
    """Paint onto an existing Cairo 1920×1080 surface; no host icons over the duo."""
    try: import cairo
    except ImportError: import cairocffi as cairo
    rgb=np.asarray(frame(t,amps,active,expression,elapsed,progress))
    bgra=np.empty((1080,1920,4),dtype=np.uint8)
    bgra[:,:,:3]=rgb[:,:,::-1];bgra[:,:,3]=255
    surface=cairo.ImageSurface.create_for_data(bgra,cairo.FORMAT_ARGB32,1920,1080)
    from speaker_cues import device_coordinates, full
    c.save();device_coordinates(c);c.set_source_surface(surface,0,0);c.paint();c.restore()
    full(c,active)
