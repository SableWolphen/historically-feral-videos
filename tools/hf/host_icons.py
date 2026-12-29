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
@lru_cache(maxsize=8)
def portrait(who, expression):
    if who not in ('her','him'): raise ValueError('Unknown host')
    name = 'reaction.jpg' if expression in ('laugh','shock','worried','smug') else 'neutral.jpg'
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
        c.set_source_surface(portrait(who,expression if active else 'neutral'),0,0); c.paint()
        c.restore()
        c.save(); c.arc(x,y,r+2,0,math.tau)
        c.set_line_width(5+max(0,min(1,amplitude))*3 if active else 2)
        c.set_source_rgb(*( (1,.79,.24) if active else (.6,.52,.65) )); c.stroke(); c.restore()
