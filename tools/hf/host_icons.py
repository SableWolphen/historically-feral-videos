"""Long-form speaker badges using the owner's new host portraits.
Shorts never import this module. Existing animated character rigs remain intact.
"""
from functools import lru_cache
from pathlib import Path
import math
import os
from PIL import Image
import numpy as np
from artwork_motion import PoseMorph, reaction_amount, STEPS, clamp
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

def draw(c, speaker, expression='neutral', amplitude=0, elapsed=.45, t=None, progress=.5):
    if speaker not in ('her','him') or os.getenv('HF_HOST_ICONS','1')=='0': return
    if os.getenv('HF_HOST_STYLE','expressive') == 'expressive':
        from speaker_cues import badges
        return badges(c,speaker,expression,amplitude,elapsed,elapsed if t is None else t,progress)
    for who,x in (('her',1735),('him',1849)):
        y=79; r=48; active=who==speaker
        c.save()
        c.arc(x,y,r+5,0,math.tau)
        c.set_source_rgba(.08,.05,.12,.8); c.fill()
        c.arc(x,y,r,0,math.tau); c.clip()
        surface=smooth_surface(who,round(clamp(amplitude)*STEPS) if active else 0,
                               round(reaction_amount(expression,elapsed)*STEPS) if active else 0)
        w,h=surface.get_width(),surface.get_height(); side=.57*h
        c.translate(x,y); c.scale(2*r/side,2*r/side)
        c.set_source_surface(surface,-.53*w,-.39*h)
        c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
        c.restore()
        c.save(); c.arc(x,y,r+2,0,math.tau)
        c.set_line_width(5+max(0,min(1,amplitude))*3 if active else 2)
        c.set_source_rgb(*( (1,.79,.24) if active else (.6,.52,.65) )); c.stroke(); c.restore()

@lru_cache(maxsize=2)
def morph(who):
    return PoseMorph([np.asarray(expression_tile(who,expression,speaking).convert('RGB'))
                      for expression,speaking in [('neutral',False),('neutral',True),('shock',False)]], who)

@lru_cache(maxsize=96)
def smooth_surface(who, speech_step, reaction_step):
    im=Image.fromarray(morph(who).frame(speech_step,reaction_step)).convert('RGBA')
    data=bytearray(im.tobytes('raw','BGRA'))
    return cairo.ImageSurface.create_for_data(data,cairo.FORMAT_ARGB32,im.width,im.height)

def artwork_host(c, who, x, y, t, expression, amplitude, scale=1., elapsed=9.):
    """Motion-compensated faces, continuous mouth opening, breathing and head sway."""
    amp=clamp(amplitude)
    react=reaction_amount(expression,elapsed)
    sf=smooth_surface(who,round(amp*STEPS),round(react*STEPS))
    phase=0. if who=='her' else 1.4
    width=750*scale; height=width*sf.get_height()/sf.get_width()
    breathe=1.+.006*math.sin(t*2.+phase)
    bob=3.*math.sin(t*1.8+phase)+3.*react
    tilt=.008*math.sin(t*1.1+phase)+(.008 if who=='her' else -.008)*react
    c.save(); c.translate(x,y+bob); c.rotate(tilt)
    c.scale(width/sf.get_width(),height/sf.get_height()*breathe)
    c.set_source_surface(sf,-sf.get_width()/2,-sf.get_height())
    c.get_source().set_filter(cairo.FILTER_BEST)
    c.paint();c.restore()
