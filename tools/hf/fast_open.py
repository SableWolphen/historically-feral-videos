import sys; sys.path.insert(0,'.')
import subprocess,numpy as np,soundfile as sf,cv2,tracks as K
P='/tmp/claude-0/s/372052600955/scratchpad/'; V,out=sys.argv[1:3]
W,H,FPS,N=1080,1920,30,int(3.6*30)
c=cv2.VideoCapture(V); W=int(c.get(3));H=int(c.get(4));print(W,H,c.get(5))
# (start, zoom from, zoom to, centre x, centre y): a new picture about every half second
S=[(0,1.6,1.8,.50,.40),(.45,1.0,1.04,.5,.5),(1.05,1.17,1.21,.5,.62),(1.65,1.05,1.0,.5,.5),(2.2,1.14,1.2,.5,.45),(2.8,1.05,1.0,.5,.5)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',P+'op.mp4'],stdin=subprocess.PIPE)
r=np.random.default_rng(3)
for i in range(N):
    ok,f=c.read(); t=i/FPS; k=max(j for j in range(len(S)) if S[j][0]<=t+1e-6); a,z0,z1,cx,cy=S[k]; e=S[k+1][0] if k+1<len(S) else N/FPS
    u=(t-a)/(e-a); z=z0+(z1-z0)*u; q=t-a; z*=1+.10*np.exp(-q*16); sh=16*np.exp(-q*11); w,h=W/z,H/z
    x=np.clip(cx*W-w/2+r.normal()*sh/2,0,W-w); y=np.clip(cy*H-h/2+r.normal()*sh/2,0,H-h)
    M=np.float32([[z,0,-x*z],[0,z,-y*z]]); p.stdin.write(cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close();p.wait()
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-vn','-ar',str(K.SR),'-ac','2',P+'op.wav'],check=True); a,_=sf.read(P+'op.wav')
def add(x,t,g): i=int(t*K.SR); n=min(len(x),len(a)-i); a[i:i+n]+=x[:n,None]*g
add(K.kick(),0,.5); add(K.clap(),0,.22)
for s in S[1:]: add(K.kick(),s[0],.28); add(K.snap(),s[0],.16)
sf.write(P+'op.wav',a/max(1,np.abs(a).max()/.97),K.SR)
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(N/FPS),'-i',V,'-an','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-t','10',P+'op2.mp4'],check=True)
open(P+'op.txt','w').write(f"file '{P}op.mp4'\nfile '{P}op2.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',P+'op.txt','-i',P+'op.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True)
