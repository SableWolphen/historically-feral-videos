import re
src=open('/tmp/claude-0/s/372052600955/scratchpad/looks.py').read()
exec(src[:src.index('# ================= LOOK 1')])
from PIL import ImageDraw
def layer(fn):
    s=X.surface();c=cairo.Context(s);fn(c);s.flush();return Image.frombuffer('RGBA',(1920,1080),bytes(s.get_data()),'raw','BGRA',0,1).copy()
def unpre(im):
    a=np.asarray(im,float);al=a[...,3:]/255;r=np.where(al>0,a[...,:3]/np.maximum(al,1e-3),0);return Image.fromarray(np.clip(np.concatenate([r,a[...,3:]],2),0,255).astype('uint8'))
def cut(base,ly,edge=11,col=(255,255,255),glow=None):
    ly=unpre(ly);al=ly.split()[3]; big=al.filter(ImageFilter.GaussianBlur(edge*.75)).point(lambda v:255 if v>40 else 0).filter(ImageFilter.GaussianBlur(1.6))
    if glow: g=al.filter(ImageFilter.GaussianBlur(46)).point(lambda v:min(255,int(v*1.5)));base.paste(Image.new('RGB',base.size,glow),(0,0),g)
    sh=big.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.6));base.paste(Image.new('RGB',base.size,(8,4,12)),(14,16),sh)
    if edge: base.paste(Image.new('RGB',base.size,col),(0,0),big)
    base.paste(ly.convert('RGB'),(0,0),al);return base
def tint(im,a,b,blur=0,dark=1.):
    q=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(blur)) if blur else im.convert('L'),float)[...,None]/255;return Image.fromarray(np.clip((np.array(a,float)*(1-q)+np.array(b,float)*q)*dark*(.45+.65*vig[...,None]),0,255).astype('uint8'))
def words(im,rows):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080);c=cairo.Context(s);c.select_font_face('Anton')
    for t,x,y,z,col,al in rows:
        c.set_font_size(z);e=c.text_extents(t);x0=x-e.x_advance*{'l':0,'c':.5,'r':1}[al];c.move_to(x0,y);c.text_path(t);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgb(.04,.03,.05);c.set_line_width(z*.17);c.stroke_preserve();c.set_source_rgb(*[v/255 for v in col]);c.fill()
    s.flush();o=Image.frombuffer('RGBA',(1920,1080),bytes(s.get_data()),'raw','BGRA',0,1).copy();return cut(im,o,0)
H=lambda **k:layer(lambda c:[X.who(c,*v) for v in k['w']])
Y=(255,206,58);WH=(255,255,255);RD=(240,58,50)
mapim=R0['map']
# 1 thumbnail
t1=tint(mapim,(24,14,40),(168,146,190),2,.95)
t1=cut(t1,layer(lambda c:X.who(c,'caz',W*.70,1090,1.12,-1,3.,'smug')),10,(255,226,120),(255,190,60))
t1=cut(t1,layer(lambda c:X.who(c,'him',W*.20,1330,1.28,1,2.,'shock')),12)
t1=words(t1,[('HE SOLD A',1310,846,150,WH,'c'),('FAKE COUNTRY',1300,1036,196,Y,'c')])
# 2 her, talking to you, map behind
t2=tint(mapim,(30,20,34),(222,196,150),0,.92)
t2=Image.composite(R0['map'],t2,Image.fromarray(((np.asarray(R0['map'],float)[...,0]>170)&(np.asarray(R0['map'],float)[...,1]<90)).astype('uint8')*255));t2=cut(t2,layer(lambda c:X.who(c,'her',W*.78,1330,1.28,-1,2.,'neutral','point',None,.75)),9)
# 3 him with a big picture beside him
t3=tint(R0['shore'],(18,20,34),(110,124,150),9,.8)
def pic(c): 
    c.save();c.translate(690,500);c.rotate(-.012);c.rectangle(-590,-345,1180,690);c.set_source_rgb(.96,.93,.86);c.fill();img(c,Image.fromarray(np.clip(onto(PAR.copy(),engrave(R0['ship'],6.)),0,255).astype('uint8')),-565,-318,1130,636);c.restore()
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080);c=cairo.Context(s);pic(c);s.flush();t3=cut(t3,Image.frombuffer('RGBA',(1920,1080),bytes(s.get_data()),'raw','BGRA',0,1).copy(),0)
t3=cut(t3,layer(lambda c:X.who(c,'him',W*.80,1340,1.22,-1,2.,'worried','down',None,.0)),9)
t3=words(t3,[('JANUARY 1823',690,1010,112,Y,'c')])
# 4 both hosts, for the back and forth
t4=tint(R0['fox'],(28,14,30),(196,150,120),7,.78)
t4=cut(t4,layer(lambda c:(X.who(c,'her',W*.27,1330,1.2,1,2.,'smug'),X.who(c,'him',W*.75,1330,1.2,-1,2.,'laugh'))),9)
o=Image.new('RGB',(1920,1080))
for i,t in enumerate((t1,t2,t3,t4)): o.paste(t.resize((960,540),Image.LANCZOS),(i%2*960,i//2*540))
o.save(P+'stak.png');t1.save(P+'stak_thumb.png')
