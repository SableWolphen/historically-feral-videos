"""Private, deterministic visual smoke tests. They never synthesize speech or music."""
import argparse
import collections
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools/hf'))
def cairo_compat():
    try:
        import cairo
    except ImportError:
        import cairocffi
        extents=collections.namedtuple('TextExtents','x_bearing y_bearing width height x_advance y_advance')
        orig=cairocffi.Context.text_extents
        cairocffi.Context.text_extents=lambda self,text:extents(*orig(self,text))
        cairocffi.install_as_pycairo()
        import cairo
    return cairo

def short(output):
    os.environ.pop('HF_WIDE',None); os.environ.pop('HF_STRICT_SHORTS',None); os.environ.pop('HF_HEAD',None)
    cairo_compat()
    import numpy as np
    import render as r
    from unittest.mock import patch
    from PIL import Image
    with tempfile.TemporaryDirectory() as td:
        p=Path(td);script=p/'fixture.md';story=p/'fixture.py'
        script.write_text('# Fixture\n\n| Time | On screen | Narrator |\n|---|---|---|\n| 1 | Badger at a window | "This is a private visual test." |\n')
        story.write_text("MOOD='playful'\nCAST={'mp':('badger',dict(outfit='suit',oc='#2a2638',oc2='#c62828',hat='tophat'))}\nROWS=[dict(bg='room:8a6a4a:floor:window,curtain',chars=['mp:gag:cover'],fx=['stink'],animate=True)]\n")
        def mock(rows,cache_dir,**kw): return np.zeros(8*r.V.SR,dtype=np.float32),[(.25,8)], [('This',.25,1.5,0),('is',1.5,2.5,0),('a',2.5,3.5,0),('test',3.5,5.5,0)]
        with patch.object(r.V,'narrate',mock):
            total,stills=r.render(str(script),str(story),str(p/'unused.mp4'),preview=True,workdir=str(p/'work'))
        if len(stills)<2: raise RuntimeError('No moving comic preview')
        with Image.open(stills[0][1]) as im:
            assert im.size==(1080,1920);im.save(output)
        print('Short comic preview:',len(stills),'stills; mock narration only')

def long(output):
    os.environ['HF_WIDE']='1';cairo=cairo_compat()
    import show
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080);c=cairo.Context(sf)
    if show.HOST_STYLE=='expressive':
        sample=object.__new__(show.View);sample.k='two';sample.ep={'accent':'#ffce3a'};sample.side=0
        sample.draw(c,1.2,1.2,.4,{'who':'her','ex':'happy','pose':'down'},0,1.2,.4,{'her':.7,'him':0.})
        sf.write_to_png(str(output));print('Fixed-camera expressive two-host show route: 1920x1080 preview, no narration')
    else:
        c.set_source_rgb(.15,.1,.2);c.paint()
        show.host(c,'her',520,1.2,'happy','wave',.7,False,.98,1)
        show.host(c,'him',1400,1.2,'shock','shrug',0,True,.98,1)
        show.host_icons.draw(c,'her','happy',.7)
        sf.write_to_png(str(output));print('Alternative long host rig and badges: 1920x1080 preview, no narration')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('format',choices=['short','long']);p.add_argument('output',type=Path);a=p.parse_args()
    if a.output.exists(): raise SystemExit('Use a new output filename')
    (short if a.format=='short' else long)(a.output)

