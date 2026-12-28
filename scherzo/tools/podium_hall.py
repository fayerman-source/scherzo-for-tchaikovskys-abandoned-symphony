#!/usr/bin/env python3
"""podium_hall.py <lines> <our stems> <hall recording> out.wav report.txt : a hall-library recording turned round the conductor's head.
For headphones only. DIRECTIONS ONLY: it is not the podium of podium.py, and the page must not call it that without saying so.

  lines           the balanced lines of the library recording, as they go into its mix:  KEEP=<lines> python3 tools/inhall.py finish ...
  our stems       the lines of our own player (STEMS=...), for triangle, cymbals and bass drum, which the library recording takes from us
  hall recording  the finished library recording, to match in loudness

What podium.py can do and this cannot. Our own samples are dry: podium.py sets the direction of each part, its distance (straight sound
against reflections) and the room. A hall library has its seat on the stage and its hall inside every note. Here each part's two channels,
hall and all, are heard as from two points SPREAD degrees either side of its seat on the plan (a string section: its left and right half,
as in podium.py), each through the ear measurements of the dummy head for that direction. Nothing is added: no reflection, no room.
So the parts stand round the head where the plan puts them. What does not change: how far away each sounds (the hall in the note says that),
and where the hall's own echo comes from (now from the instrument's place, not from all round).
Kept as it was: every part has the same energy as in the hall recording, so the balance does not move; nothing is delayed.

MODE=mono puts the sum of the two channels at the seat instead (one point). The report gives, for both, what the adding of the two
channels does to the tone of each part: in every third of an octave, the level reached against the level two unrelated channels
would reach. 0 dB: nothing. Far below 0 in some bands and not in their neighbours: a hollow tone."""
import sys,os,glob,math,wave,tempfile,shutil,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import podium as P, inhall as H
SR=P.SR; SPREAD=float(os.environ.get('SPREAD','8')); MODE=os.environ.get('MODE','pair'); OURS=('tri','cym','bd')
EDGES=[88*2**(k/3) for k in range(21)]            # thirds of an octave, 88 Hz to 9 kHz
def direction(s):
    v=[s[i]-P.EAR[i] for i in range(3)]; d=math.sqrt(sum(x*x for x in v)); return math.degrees(math.atan2(v[0],v[1])),math.degrees(math.asin(v[2]/d)),d
def main(lines,stems,ref,dst,report):
    files=sorted(glob.glob(lines+'/*.npy')); parts={}
    for f in files: parts.setdefault(os.path.basename(f).split('_')[0],[]).append(f)
    assert parts and set(parts)<=set(P.SEAT) and not set(parts)&set(OURS),set(parts)-set(P.SEAT)
    n=max(np.load(f,mmap_mode='r').shape[0] for f in files); F=1<<int(np.ceil(np.log2(n+2048))); fr=np.fft.rfftfreq(F,1/SR)
    band=[(np.searchsorted(fr,a),np.searchsorted(fr,b)) for a,b in zip(EDGES,EDGES[1:])]
    def one(p):
        a=np.zeros((n,2))
        for f in parts[p]: x=np.load(f); a[:len(x)]+=x
        ang,rad,rise=P.SEAT[p]; a1,a2=(ang[0]+.25*(ang[1]-ang[0]),ang[0]+.75*(ang[1]-ang[0])) if isinstance(ang,tuple) else (ang+SPREAD,ang-SPREAD)
        XL,XR=np.fft.rfft(a[:,0],F),np.fft.rfft(a[:,1],F); res={}
        for mode in ('pair','mono'):
            if mode=='pair': src=[(XL,P.place(a1,rad,rise)),(XR,P.place(a2,rad,rise))]
            else: src=[((XL+XR)*.5,P.place((a1+a2)/2,rad,rise))]
            Y=[0,0]; inc=np.zeros(len(fr))
            for X,s in src:
                az,el,d=direction(s); h=P.hrir(az,el)
                for c in (0,1): Z=X*np.fft.rfft(h[:,c],F); Y[c]=Y[c]+Z; inc+=np.abs(Z)**2 if mode=='pair' else 0
            coh=np.abs(Y[0])**2+np.abs(Y[1])**2
            if mode=='mono': inc=(np.abs(XL)**2+np.abs(XR)**2)*.25*coh/np.maximum(np.abs((XL+XR)*.5)**2,1e-30)       # the two channels through the same ears, as if unrelated
            tot=coh.sum()+1e-30; tone=[(10*np.log10((coh[i:j].sum()+1e-30)/(inc[i:j].sum()+1e-30)),coh[i:j].sum()/tot) for i,j in band]
            res[mode]=(Y,tone)
        Y,tone=res[MODE]; out=np.stack([np.fft.irfft(Y[c],F)[:n] for c in (0,1)],1); ef,eo=(a**2).sum(),(out**2).sum()
        if eo>0: out*=math.sqrt(ef/eo)
        e=(out**2).sum(0)+1e-20; lag=0.; az,el,d=direction(P.place((a1+a2)/2,rad,rise))
        if ef>0:
            m=int(.002*SR); A=np.fft.rfft(out[:,0],F); B=np.fft.rfft(out[:,1],F); A[int(1500*F/SR):]=0; cc=np.fft.irfft(A*np.conj(B),F); cc=np.concatenate([cc[-m:],cc[:m+1]]); lag=(int(cc.argmax())-m)/SR*1e3
        corr=float((a[:,0]*a[:,1]).sum()/math.sqrt((a[:,0]**2).sum()*(a[:,1]**2).sum()+1e-30)); src_ild=10*np.log10(((a[:,0]**2).sum()+1e-20)/((a[:,1]**2).sum()+1e-20))
        worst={m:min((t for t,w in res[m][1] if w>.01),default=0.) for m in res}; best={m:max((t for t,w in res[m][1] if w>.01),default=0.) for m in res}
        return p,out,dict(az=az,el=el,d=d,ild=10*np.log10(e[0]/e[1]),lag=lag,db=10*np.log10(ef/n+1e-20),corr=corr,src=src_ild,worst=worst,best=best)
    mix=np.zeros((n,2)); rep=[]
    with ThreadPoolExecutor(int(os.environ.get('THREADS','3'))) as ex:
        for p,out,inf in ex.map(one,sorted(parts)): mix+=out; rep.append((p,inf))
    tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(dst))); ours=[]            # the three that are ours: seated and roomed by podium.py itself
    for p in OURS:
        for f in glob.glob(f'{stems}/{p}_*.npy'): shutil.copy(f,tmp); ours.append(p)
    if ours:
        r=subprocess.run([sys.executable,HERE+'/podium.py',tmp,tmp+'/x.wav'],env=dict(os.environ,RAW=tmp+'/raw.npy',SCALE='1'),capture_output=True,text=True)
        if r.returncode: raise SystemExit(r.stderr[-800:])
        x=np.load(tmp+'/raw.npy'); mix[:len(x)]+=x[:n]
    shutil.rmtree(tmp)
    # the loudness of the hall recording; single peaks held at -1.5 dBFS as inhall.py does; then one fixed gain
    def write(path,m):
        w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m,-1,1)*32767).astype(np.int16).tobytes()); w.close()
    t=dst+'.tmp.wav'; write(t,mix*(.5/np.abs(mix).max())); I,_=H.lufs(t); Iref,pkref=H.lufs(ref); os.remove(t); mix*=.5/np.abs(mix).max()*10**((Iref-I)/20)
    TOP=10**(-1.5/20); pk=np.abs(mix).max(1); k=int(.005*SR); touched=0; most=0.
    if pk.max()>TOP:
        from numpy.lib.stride_tricks import sliding_window_view as V
        mx=V(np.pad(pk,(k,k)),2*k+1).max(1); g=np.minimum(1,TOP/np.maximum(mx,1e-9)); h=np.hanning(2*k+1); h/=h.sum()
        g=np.minimum(g,np.convolve(np.pad(g,(k,k),mode='edge'),h,'valid')); g=V(np.pad(g,(k,k),mode='edge'),2*k+1).min(1); g=np.convolve(np.pad(g,(k,k),mode='edge'),h,'valid')
        touched=int((g<.999).sum()); most=float(-20*np.log10(g.min())); mix*=g[:,None]
    fade=int(1.5*SR); mix[-fade:]*=np.linspace(1,0,fade)[:,None]; write(dst,mix); I2,pk2=H.lufs(dst); a=H.readwav(ref); W=10*SR
    L=[f'# podium_hall.py: a hall-library recording turned round the head. Directions only. Mode: {MODE}; a single part is two points {SPREAD:g} degrees either side of its seat.',
       f'loudness: this {I2:.1f} LUFS, peak {pk2:.1f} dBFS; the hall recording {Iref:.1f} LUFS, peak {pkref:.1f} dBFS',
       f'peaks held at -1.5 dBFS: {touched/SR*1e3:.0f} ms in all, by at most {most:.1f} dB',f'length: this {len(mix)/SR:.1f} s, the hall recording {len(a)/SR:.1f} s',
       'from our own player, seated and roomed by podium.py: '+' '.join(ours),'',
       'part   degrees right  up  left ear louder by (dB)  left earlier (ms)  in the library: left channel louder by (dB), likeness of its two channels  tone, worst and best third of an octave (dB): two points | one point']
    for p,i in sorted(rep,key=lambda x:x[1]['az']):
        if i['db']<-150: L.append(f'{p:6} silent in this piece'); continue
        L.append(f"{p:6} {i['az']:13.0f} {i['el']:3.0f} {i['ild']:23.1f} {-i['lag']:18.2f} {i['src']:44.1f} {i['corr']:10.2f}        {i['worst']['pair']:+5.1f} {i['best']['pair']:+5.1f} | {i['worst']['mono']:+5.1f} {i['best']['mono']:+5.1f}")
    bad=[p for p,i in rep if i['db']>-150 and abs(i['az'])>12 and (i['ild']>0)!=(i['az']<0)]
    L.append('every part seated more than 12 degrees to one side is louder in the ear of that side: '+('TRUE' if not bad else 'FALSE: '+' '.join(bad)))
    hollow=[p for p,i in rep if i['db']>-150 and i['worst'][MODE]<-3]; L.append(f'parts with a third of an octave more than 3 dB below what two unrelated channels would give (bands holding over 1% of the part): '+(' '.join(hollow) or 'none'))
    L+=['','loudness in 10-second windows, dB: this, the hall recording, difference']
    for j in range(0,min(len(a),len(mix)),W):
        x=10*np.log10((mix[j:j+W]**2).mean()+1e-12); y=10*np.log10((a[j:j+W]**2).mean()+1e-12); L.append(f'{j//SR:6d} s {x:7.1f} {y:6.1f} {x-y:+5.1f}')
    open(report,'w').write('\n'.join(L)+'\n'); print('\n'.join(L))
if __name__=='__main__': main(*sys.argv[1:6])
