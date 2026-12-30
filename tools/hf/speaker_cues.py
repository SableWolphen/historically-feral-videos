"""Approved long-form host cues, using the same local mesh as expressive_duo.

Never synthesizes audio or changes voice references. Speaker amplitude is supplied
by the existing independent audio envelopes. Draws in physical 1920x1080 pixels
even on the wide comic world surface (which has a device transform).
"""
from functools import lru_cache
import math
import numpy as np
from PIL import Image
import expressive_duo as duo
try:
    import cairo
except ImportError:
    import cairocffi as cairo

COLORS = ('#ff66e3', '#6bdeff')
CROPS = ((252, 175, 648, 571), (206, 174, 632, 600))

def rgb(s):
    return tuple(int(s[i:i+2], 16)/255 for i in (1,3,5))

@lru_cache(maxsize=1)
def parts():
    with Image.open(duo.ART) as source:
        im = source.convert('RGB')
    if im.size != (1536,1024):
        raise ValueError('Approved artwork dimensions changed')
    return (im.crop((0,0,768,1024)), im.crop((768,0,1536,1024)))

def face(who, t, active, amplitude, expression, elapsed, progress):
    k = duo.ROLES.index(who)
    amp = max(0., min(1., float(amplitude))) if who == active else 0.
    controls = duo.acting_controls(who,t,amp,active,expression,elapsed,progress)
    im = duo.face_mesh(duo.blink(duo.mouth(parts()[k],k,amp,t),k,t),k,controls)
    return im.crop(CROPS[k]).resize((300,300),Image.Resampling.LANCZOS)

def device_coordinates(c):
    c.identity_matrix()
    sx, sy = c.get_target().get_device_scale()
    ox, oy = c.get_target().get_device_offset()
    c.translate(-ox/sx,-oy/sy)
    c.scale(1/sx,1/sy)

def pill(c, x, y, text, color, size):
    c.save()
    c.select_font_face('DejaVu Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    ext=c.text_extents(text); w=ext[2]+30; h=size+17
    # Clamp the complete label within the 1920px-safe frame.
    x=max(w/2+12,min(1920-w/2-12,x))
    c.rectangle(x-w/2,y-h/2,w,h)
    c.set_source_rgb(*rgb('#23172c')); c.fill_preserve()
    c.set_source_rgb(*rgb(color)); c.set_line_width(3); c.stroke()
    c.move_to(x-ext[2]/2-ext[0],y-ext[3]/2-ext[1]);c.show_text(text)
    c.restore()

def full(c, speaker):
    if speaker not in duo.ROLES: return
    k=duo.ROLES.index(speaker)
    c.save();device_coordinates(c)
    pill(c,480 if k==0 else 1440,880,'NARRATOR' if k==0 else 'CO-HOST',COLORS[k],34)
    c.restore()

def badges(c, speaker, expression='neutral', amplitude=0., elapsed=0., t=0., progress=.5):
    if speaker not in duo.ROLES: return
    c.save();device_coordinates(c)
    for k,who in enumerate(duo.ROLES):
        active=who==speaker; amp=max(0.,min(1.,float(amplitude))) if active else 0.
        x=1664+164*k; y=109; r=72
        accent=COLORS[k]
        im=face(who,t,speaker,amp,expression,elapsed,progress)
        data=bytearray(im.convert('RGBA').tobytes('raw','BGRA'))
        surface=cairo.ImageSurface.create_for_data(data,cairo.FORMAT_ARGB32,300,300)
        c.save()
        if active:
            c.arc(x,y,r+13+amp*4,0,math.tau);c.set_source_rgba(*rgb(accent),.25);c.fill()
        c.arc(x,y,r+7,0,math.tau);c.set_source_rgb(*rgb('#211928'));c.fill()
        c.arc(x,y,r+3,0,math.tau);c.set_source_rgb(*rgb(accent if active else '#716679'));c.fill()
        c.arc(x,y,r-4,0,math.tau);c.clip()
        c.translate(x-r,y-r);c.scale(2*r/300,2*r/300)
        c.set_source_surface(surface,0,0);c.paint()
        if not active: c.set_source_rgba(.10,.07,.17,.32);c.paint()
        c.restore()
        if active: pill(c,x,y+r+34,'NARRATOR' if k==0 else 'CO-HOST',accent,22)
    c.restore()
