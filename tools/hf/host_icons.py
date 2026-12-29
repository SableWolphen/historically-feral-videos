"""Long-form speaker badges using the owner's new host portraits.
Shorts never import this module. Existing animated character rigs remain intact.
"""
from functools import lru_cache
from pathlib import Path
import math
import os
from PIL import Image
try:
    import cairo
except ImportError:
    import cairocffi as cairo
from paths import ROOT

ART = ROOT / 'studio' / 'host-art'
@lru_cache(maxsize=12)
def expression_tile(who, expression, speaking=False):
    if who not in ('her','him'): raise ValueError('Unknown host')
    col=2 if expression in ('laugh','shock','shout','gag') else 1 if speaking else 0
    row=0 if who=='her' else 1
    with Image.open(ART/'expressions.jpg') as im:
        w,h=im.size; tile=im.crop((w*col//3,h*row//2,w*(col+1)//3,h*(row+1)//2)).convert('RGBA')
    return tile

@lru_cache(maxsize=16)
def portrait(who, expression, speaking=False):
    if who not in ('her','him'): raise ValueError('Unknown host')
    if (ART/'expressions.jpg').is_file():
        tile=expression_tile(who,expression,speaking)
        w,h=tile.size; cx=.53*w; cy=.39*h; side=.57*h
        im=tile.crop((int(cx-side/2),int(cy-side/2),int(cx+side/2),int(cy+side/2))).resize((160,160),Image.Resampling.LANCZOS)
        data=bytearray(im.tobytes('raw','BGRA'))
        return cairo.ImageSurface.create_for_data(data,cairo.FORMAT_ARGB32,160,160)
    name = 'reaction.jpg'  if expression in ('laugh','shock','worried','smug') else 'neutral.jpg'
    with Image.open(ART / name) as img:
        w,h=img.size; cx=(.29 if who=='her' else .78)*w; cy=.39*h; side=.43*h
        # Crop the original illustration around the face for the video badge, not a replacement animated rig.
        im=img.crop((int(cx-side/2),int(cy-side/2),int(cx+side/2),int(cy+side/2))).convert('RGBA').resize((160,160),Image.Resampling.LANCZOS)
    data=bytearray(im.tobytes('raw','BGRA'))
    return cairo.ImageSurface.create_for_data(data,cairo.FORMAT_ARGB32,160,160)

def draw(c, speaker, expression='neutral', amplitude=0):
    if speaker not in ('her','him') or os.getenv('HF_HOST_ICONS','1')=='0': return
    for who,x in (('her',1735),('him',1849)):
        y=79; r=48; active=who==speaker
        c.save()
        c.arc(x,y,r+5,0,math.tau)
        c.set_source_rgba(.08,.05,.12,.8); c.fill()
        c.arc(x,y,r,0,math.tau); c.clip()
        c.translate(x-r,y-r); c.scale(2*r/160,2*r/160)
        c.set_source_surface(portrait(who,expression if active else 'neutral',active and amplitude>.16),0,0); c.paint()
        c.restore()
        c.save(); c.arc(x,y,r+2,0,math.tau)
        c.set_line_width(5+max(0,min(1,amplitude))*3 if active else 2)
        c.set_source_rgb(*( (1,.79,.24) if active else (.6,.52,.65) )); c.stroke(); c.restore()

@lru_cache(maxsize=12)
def tile_surface(who, expression, speaking):
    im=expression_tile(who,expression,speaking)
    data=bytearray(im.tobytes('raw','BGRA'))
    return cairo.ImageSurface.create_for_data(data,cairo.FORMAT_ARGB32,im.width,im.height)

def artwork_host(c, who, x, y, t, expression, amplitude, scale=1.):
    """Illustrated PNGtuber mode: matching art poses with speech-driven expression changes."""
    amp=max(0,min(1,amplitude))
    mode=expression if expression in ('laugh','shock','shout','gag') else 'neutral'
    sf=tile_surface(who,mode,amp>.17)
    width=750*scale; height=width*sf.get_height()/sf.get_width()
    top=y-height+math.sin(t*2+(0 if who=='her' else 1.4))*5-amp*8
    c.save();c.translate(x-width/2,top);c.scale(width/sf.get_width(),height/sf.get_height())
    c.set_source_surface(sf,0,0);c.paint();c.restore()
