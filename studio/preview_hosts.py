"""Create a private, 30fps full-HD VTuber visual audition from supplied speech-only WAVs."""
import argparse,os,sys,subprocess,tempfile
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools/hf'))
from speech_motion import speaker_envelopes

def preview(her,him,out,style):
    if out.exists(): raise FileExistsError(out)
    if style=='expressive':
        from preview_duo import preview as fixed_preview
        return fixed_preview([{'speaker':'her','wav':str(her.resolve()),'expression':'happy','gap':.35},{'speaker':'him','wav':str(him.resolve()),'expression':'shock','gap':.15}],out)
    import soundfile as sf
    from smoke_visuals import cairo_compat
    os.environ['HF_WIDE']='1';os.environ['HF_HOST_STYLE']=style
    cairo=cairo_compat()
    import show
    a,sa=sf.read(her,dtype='float32');b,sb=sf.read(him,dtype='float32')
    if sa!=24000 or sb!=24000 or a.ndim!=1 or b.ndim!=1: raise ValueError('Use mono 24kHz WAV files')
    gap=np.zeros(9600,dtype=np.float32); audio=np.concatenate([a,gap,b]); start=(len(a)+len(gap))/sa
    spans=[(0,len(a)/sa),(start,len(audio)/sa)]
    fps=30; env=speaker_envelopes(audio,spans,['her','him'],fps,sa)
    with tempfile.TemporaryDirectory() as d:
        wav=Path(d)/'audition.wav';sf.write(wav,audio,sa)
        cmd=['ffmpeg','-v','error','-f','rawvideo','-pixel_format','bgra','-video_size','1920x1080','-framerate',str(fps),'-i','pipe:0','-i',str(wav),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-shortest','-n',str(out)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            for i in range(int(len(audio)/sa*fps)):
                t=i/fps; active='her' if t<start else 'him'
                canvas=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080);c=cairo.Context(canvas)
                c.set_source_rgb(.145,.025,.19);c.paint()
                for who,x,flip in [('her',500,False),('him',1420,True)]:
                    local=t if active=='her' else t-start
                    reaction=who!=active and .8<=local<=2.15
                    show.host(c,who,x,t,'shock' if reaction else 'neutral', 'down',
                              float(env[who][i]),flip,1.12,local-.8 if reaction else 9.)
                show.host_icons.draw(c,active,'neutral',float(env[active][i]));canvas.flush();proc.stdin.write(bytes(canvas.get_data()))
            proc.stdin.close()
            if proc.wait()!=0: raise RuntimeError('FFmpeg preview failed')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('her',type=Path);p.add_argument('him',type=Path);p.add_argument('out',type=Path);p.add_argument('--style',choices=['expressive','live','artwork'],default='expressive')
    a=p.parse_args();preview(a.her,a.him,a.out,a.style)

