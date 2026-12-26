import sys; sys.path.insert(0,'.')
import songs, tracks as K, numpy as np, soundfile as sf
from songs import Song, T, SR, filt, _pbass, _boom, _C
def b808(m,d,to=None):
    t=T(d); f0=K.hz(m); f=f0*2**(12*np.exp(-t*60)/12); 
    if to: f=f*2**((to-m)/12*np.clip((t-d*.55)/(d*.25),0,1))
    ph=np.cumsum(f)/SR; return np.tanh(2.6*np.sin(2*np.pi*ph)+.5*np.sin(4*np.pi*ph))*np.exp(-t*1.6)*np.minimum(1,(d-t)/.03).clip(0)
def one():   # fast dance + drop
    s=Song(136,17,51); st=s.st
    s.part('drums','drums',.85,0,.05).part('harp',6,.9,-.1,.14,hp=170,lp=5500,duck=.2).part('mar',12,.9,.2,.16).part('pizz',45,.7,.3,.16).part('clar',71,.5,-.15,.2,lp=4000).part('uke',24,.4,.35,.1,hp=260,duck=.45).part('str',48,.4,0,.25,hp=220,lp=5000,duck=.6)
    rf=lambda *m:[(t,n,l) for (t,l),n in zip(((0,1.3),(2,1),(3,2),(6,1.3),(8,1.4),(10,1.4),(12,2.4)),m)]
    F=[rf(69,69,72,69,76,72,69),rf(67,67,71,67,74,71,67),rf(65,65,69,65,72,69,65),rf(64,64,68,71,69,69,69)[:5]]
    H=[[(0,76,2),(2,76,1.6),(4,79,2),(6,76,2),(8,74,2),(10,72,2),(12,74,3)],[(0,74,2),(2,74,1.6),(4,76,2),(6,74,2),(8,71,2),(10,69,2),(12,67,3)],[(0,72,2),(2,72,1.6),(4,77,2),(6,72,2),(8,77,3),(12,72,3)],[(0,76,2),(2,76,1.6),(4,74,2),(6,71,2),(8,69,6)]]; R=[(45,45),(43,43),(41,41),(40,45)]
    for b in range(9):
        a=b*16
        if b==8: s.hit(36,a,118); s.synth(_pbass(45,3*st,0,5),a,.34); s.chord('harp',(57,64,69),a,3,104); break
        k=b%4; drop=b>=4; L=F[k] if b!=3 else F[k][:4]
        s.line('harp',L,a,100,-12 if not drop else 0); s.line('pizz',L,a,92)
        if drop: s.line('mar',H[k],a,106); s.line('clar',H[k],a,92,-12,0,.85); [s.chord('str',_C[k][h],a+h*8,7.6,72) for h in (0,1)]
        if b==4: s.synth(_boom(1.),a,.22); s.hit(49,a,84)
        if b==3: [s.hit(38,a+j,56+j*5) for j in range(8)]; s.synth(K.snap(),a+12,.2,0,.3); s.synth(K.snap(),a+14,.2,0,.3); continue
        for j in range(0,16,4):
            s.hit(36,a+j,116); s.synth(K.hat(1),a+j+2,.055,.2,.03); s.synth(K.hat(),a+j+3,.024,-.2,.03); r=R[k][j//8]; s.chord('uke',[m+12 for m in _C[k][j//8]],a+j+2,1.,80,.06)
            if drop: s.synth(_pbass(r,1.6*st,0,7),a+j+2,.34); s.synth(_pbass(r+12,.8*st),a+j+(1 if j%8 else 3),.17)
        for j in (4,12): s.synth(K.clap(),a+j,.2 if drop else .12,0,.2)
    return s.out(.7)
def two():   # hip hop bounce, 808
    s=Song(150,17.5,52); st=s.st
    s.part('drums','drums',.9,0,.05).part('pizz',45,1.,-.1,.2).part('bell',10,.6,.2,.3,lp=5000).part('piano',0,.6,-.2,.15,hp=120).part('choir',52,.35,0,.35,hp=200,lp=3500).part('bsn',70,.6,.15,.2)
    A=[[(0,62,2),(4,65,2),(6,64,2),(8,62,2),(12,57,2),(14,58,2)],[(0,57,2),(4,62,2),(6,61,2),(8,62,5)],[(0,62,2),(4,65,2),(6,64,2),(8,62,2),(12,67,2),(14,65,2)],[(0,64,2),(4,61,2),(6,57,2),(8,62,3)]]
    B=[(26,26,None),(34,33,None),(31,31,None),(33,26,38)]; Ch=[(57,62,65),(58,62,65),(58,62,67),(57,61,64)]
    for b in range(11):
        a=b*16
        if b==10: s.synth(b808(38,1.6),a,.4); s.hit(36,a,118); s.n('pizz',a,62,4,110); s.n('piano',a,50,4,110); break
        k=b%4; go=b>=2; s.line('pizz',A[k],a,106); s.line('bsn',A[k],a,84,-12)
        if b>=6: s.line('bell',A[k],a,84,12); s.chord('choir',Ch[k],a,15,76)
        if not go: s.synth(K.snap(),a+8,.2,.1,.3); b==1 and s.synth(K.riser(14*st),a,.045); continue
        r,r2,to=B[k]; s.synth(b808(r+12,6*st),a,.42); s.synth(b808(r2+12,5*st,to),a+10,.38); s.chord('piano',Ch[k],a,5,84)
        for j in (0,6 if k%2 else 3,10): s.hit(36,a+j,116)
        s.synth(K.clap(),a+8,.3,0,.22); s.hit(38,a+8,92)
        for j in range(0,16,2): s.synth(K.hat(),a+j,.06 if j%4==0 else .04,.15,.03)
        if k%2: [s.synth(K.hat(),a+12+j*(2/3),.03+.006*j,.2,.03) for j in range(6)]
    return s.out(.8)
def three(): # funk
    s=Song(112,18,53); st=s.st
    s.part('drums','drums',1.,0,.08).part('slap',36,1.,0,.04).part('clav',7,.55,-.3,.1,hp=250,lp=5500).part('brass',61,.7,.1,.18,hp=180).part('sax',66,.6,.2,.2,lp=5000).part('gtr',27,.45,.35,.1,hp=300).part('org',16,.35,-.15,.15,hp=200,lp=4000)
    BL=[[(0,40,1.5),(3,40,.7),(4,52,.8),(6,50,1),(7,52,1),(10,43,1),(11,45,1.4),(14,47,1.4)],[(0,40,1.5),(3,40,.7),(4,52,.8),(6,50,1),(7,47,1),(10,45,1),(12,43,1.2),(14,42,1)],[(0,45,1.5),(3,45,.7),(4,57,.8),(6,55,1),(7,57,1),(10,48,1),(11,50,1.4),(14,52,1.4)],[(0,47,1.4),(2,47,.7),(4,45,1.4),(6,43,1.4),(8,40,2)]]
    M=[[(0,64,1),(2,67,1),(3,69,1.6),(6,67,1),(8,71,3)],[(2,69,1),(3,67,1.6),(6,64,1),(8,62,1),(9,64,3)],[(0,64,1),(2,67,1),(3,69,1.6),(6,71,1),(8,74,3)],[(0,71,1.4),(2,71,.8),(4,69,1.4),(6,67,1.4),(8,64,2)]]; Ch=[(59,62,67),(59,62,67),(60,64,67),(57,62,66)]
    for b in range(9):
        a=b*16
        if b==8: s.hit(36,a,118); s.hit(49,a,80); s.n('slap',a,40,3,118); s.chord('brass',(59,64,67),a,3,112); break
        k=b%4; s.line('slap',BL[k],a,110)
        if b>=2: s.line('sax',M[k],a,102); s.line('brass',M[k],a,92,-12)
        else: [s.chord('brass',Ch[k],a+j,.9,108) for j in ((14,) if k==0 else (12,14))]
        if b>=4: [s.chord('org',Ch[k],a,12,80)]
        for j in (2,3,6,10,11,14): s.chord('clav',[m+0 for m in Ch[k]],a+j,.6,92 if j%4==2 else 70)
        for j in (4,12): s.chord('gtr',[m+12 for m in Ch[k]],a+j,.5,88,.05); s.hit(38,a+j,108); s.synth(K.clap(),a+j,.14,0,.2)
        for j in ((0,6,7,10) if k!=3 else (0,4,8)): s.hit(36,a+j,112)
        for j in range(16): s.hit(42,a+j,72 if j%4==0 else 44)
        if k==3: [s.hit(38,a+11+j,70+j*9) for j in range(5)]
    return s.out(.7)
def four():  # sneaky swing with fat bass
    s=Song(120,17,54); st=s.st; w=.62
    s.part('drums','drums',.9,0,.05).part('clar',71,.8,-.1,.2,lp=5000).part('mute',59,.7,.25,.2,hp=200).part('piano',3,.6,-.3,.14,hp=200,duck=.3).part('pizz',45,.7,.3,.18).part('bone',57,.55,.1,.2)
    M=[[(0,65,1.4),(2,64,1.4),(4,65,1.4),(6,69,3),(10,68,1.4),(12,69,3)],[(0,65,1.4),(2,64,1.4),(4,62,1.4),(6,57,3),(12,60,1.4),(14,61,1.4)],[(0,62,1.4),(2,65,1.4),(4,69,1.4),(6,72,3),(10,70,1.4),(12,67,3)],[(0,69,1.4),(2,67,1.4),(4,64,1.4),(6,61,1.4),(8,62,3)]]
    R=[(38,45),(38,33),(43,46),(45,38)]; Ch=[(57,62,65),(57,62,65),(58,62,67),(57,61,67)]
    for b in range(9):
        a=b*16
        if b==8: s.hit(36,a,118); s.synth(_pbass(38,3*st,0,5),a,.34); s.chord('mute',(62,65,69),a,3,112); break
        k=b%4; go=b>=2; s.line('clar',M[k],a,104,0,w); go and s.line('mute',M[k],a,96,0,w); s.line('pizz',M[k],a,90,0,w)
        for j in range(0,16,4):
            r=R[k][j//8]; ch=Ch[k] if not(k==3 and j>=8) else (57,62,65); s.chord('piano',ch,a+j+2+w,.8,92)
            if go: s.hit(36,a+j,114); s.synth(_pbass(r,2.*st,0,7),a+j,.26); s.synth(_pbass(r+(7 if j%8 else 12),1.*st),a+j+2+w,.26); s.synth(K.hat(1),a+j+2+w,.05,.2,.03)
            elif j in (4,12): s.synth(K.snap(),a+j,.18,.1,.3)
        if go: [s.synth(K.clap(),a+j,.22,0,.2) for j in (4,12)]; k==1 and s.chord('bone',(57,62,65),a+10+w,1,108)
        if b==1: [s.hit(38,a+8+j,54+j*7) for j in range(8)]
    return s.out(.7)
for i,(f,n) in enumerate(((one,'fast-dance-with-drops'),(two,'hip-hop-bounce'),(three,'funky-groove'),(four,'sneaky-swing')),1):
    m=f(); m=m/np.abs(m).max()*.9; w=f'/tmp/claude-0/s/372052600955/scratchpad/id{i}.wav'; sf.write(w,m,SR)
    x=m.mean(1); db=lambda y:round(float(20*np.log10(np.sqrt((y**2).mean())+1e-9)),1); print(n,[db(x[int(q*2*SR):int((q*2+2)*SR)]) for q in range(9)],'harsh',round(db(filt(x,[2500,5500],'band'))-db(x),1))
    import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af',f'loudnorm=I=-14:TP=-1.5,afade=t=out:st={len(x)/SR-1.2}:d=1.2','-ar','44100','-b:a','192k',f'/mnt/user-data/outputs/song-ideas/{i}-{n}.mp3'],check=True)
