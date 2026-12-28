#!/usr/bin/env python3
"""Play a piece (see score.py) with the Sonatina Symphonic Orchestra.
usage: TMPDIR=<scratch> ../tools/mamba/envs/snd/bin/python3 -W ignore tools/render.py X.py out.wav [out.json]
Every player is a separate line. Loudness follows the printed dynamics. Short and staccato notes use the short samples,
slurred and long notes the sustained ones. Grace notes are not played yet. LEVELS=1 prints loudness per player."""
import sys,re,os,json,subprocess,tempfile,wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np, mido
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import score
T=HERE+'/../../tools'; SSO=os.path.abspath(T+'/sounds/sso/repo/Sonatina Symphonic Orchestra')+'/'; RENDER=T+'/sfizz/b/library/bin/sfizz_render'
SR=44100; LEAD=1.0; THREADS=int(os.environ.get('THREADS','6'))
LEV=dict(ppp=.25,pp=.36,p=.5,mp=.61,mf=.72,f=.86,ff=.97,fff=1.0)
W='Woodwinds - Performance/';B='Brass - Performance/';S='Strings - Performance/';PC='Percussion/'
# part: (sustained patch, short patch, pan -1..1, early start s, room send, loudness at mf relative to the first violins, dB)
INS={'picc':(W+'Piccolo Solo Legato.sfz',W+'Piccolo Solo Staccato.sfz',-.05,.05,.5,-7),
 'fl1':(W+'Flute Solo 1 Legato.sfz',W+'Flute Solo 1 Staccato.sfz',-.12,.05,.5,-6),'fl2':(W+'Flute Solo 2 Legato.sfz',W+'Flute Solo 2 Staccato.sfz',-.2,.05,.5,-6),
 'ob1':(W+'Oboe Solo Legato.sfz',W+'Oboe Solo Staccato.sfz',.12,.04,.5,-6),'ob2':(W+'Oboe Solo Legato.sfz',W+'Oboe Solo Staccato.sfz',.2,.055,.5,-7),
 'cl1':(W+'Clarinet Solo Legato.sfz',W+'Clarinet Solo Staccato.sfz',-.1,.05,.5,-6),'cl2':(W+'Clarinet Solo Legato.sfz',W+'Clarinet Solo Staccato.sfz',-.18,.065,.5,-6),
 'fg1':(W+'Bassoon Solo Legato.sfz',W+'Bassoon Solo Staccato.sfz',.12,.05,.5,-6),'fg2':(W+'Bassoon Solo Legato.sfz',W+'Bassoon Solo Staccato.sfz',.2,.065,.5,-6),
 **{f'hn{i}':(B+'Horn Solo Legato.sfz',B+'Horn Solo Staccato.sfz',-.35-.06*i,.06+.005*i,.7,-5) for i in (1,2,3,4)},
 'tp1':(B+'Trumpet Solo Legato.sfz',B+'Trumpet Solo Staccato.sfz',.3,.04,.6,-4),'tp2':(B+'Trumpet Solo Legato.sfz',B+'Trumpet Solo Staccato.sfz',.36,.05,.6,-4),
 'tb1':(B+'Tenor Trombone Solo Legato.sfz',B+'Tenor Trombone Solo Staccato.sfz',.45,.05,.6,-4),'tb2':(B+'Tenor Trombone Solo Legato.sfz',B+'Tenor Trombone Solo Staccato.sfz',.5,.06,.6,-4),
 'tb3':(B+'Bass Trombone Solo Legato.sfz',B+'Bass Trombone Solo Staccato.sfz',.55,.055,.6,-4),'tu':(B+'Tuba Legato.sfz',B+'Tuba Staccato.sfz',.6,.06,.6,-4),
 'vn1':(S+'1st Violins Legato.sfz',S+'1st Violins Staccato.sfz',-.55,.12,.45,0),'vn2':(S+'2nd Violins Legato.sfz',S+'2nd Violins Staccato.sfz',-.25,.12,.45,-1),
 'va':(S+'Violas Legato.sfz',S+'Violas Staccato.sfz',.2,.12,.45,-1),'vc':(S+'Celli Legato.sfz',S+'Celli Staccato.sfz',.45,.1,.45,-1),'cb':(S+'Basses Sustain.sfz',S+'Basses Staccato.sfz',.6,.1,.45,-1),
 'vn1pz':(None,S+'1st Violins Pizzicato.sfz',-.55,.02,.45,-4),'vn2pz':(None,S+'2nd Violins Pizzicato.sfz',-.25,.02,.45,-4),'vapz':(None,S+'Violas Pizzicato.sfz',.2,.02,.45,-4),
 'vcpz':(None,S+'Celli Pizzicato.sfz',.45,.02,.45,-4),'cbpz':(None,S+'Basses Pizzicato.sfz',.6,.02,.45,-3),
 'timp':(None,'TIMP',-.1,.0,.7,2),'tri':(None,PC+'All Unpitched Percussion.sfz',-.3,.0,.6,-12),'cym':(None,PC+'All Unpitched Percussion.sfz',.1,.0,.7,2),'bd':(None,PC+'All Unpitched Percussion.sfz',0,.0,.7,2)}
FIXKEY=dict(tri=57,cym=45,bd=38)
LIB=os.environ.get('LIB','sso')            # LIB=vsco: VSCO 2 Community Edition (CC0) for winds, brass, strings and timpani; percussion stays
VS=os.path.abspath(T+'/samples-vsco2/x/VSCO-2-CE-SFZ')+'/'
def vsco(name,sus):
    """a copy of a VSCO patch that this player can drive: absolute sample path; for held notes loudness follows CC1 and velocity only picks the sample layer"""
    d=os.path.abspath(T+'/samples-vsco2/patched'); os.makedirs(d,exist_ok=True); out=f'{d}/{name}{"-cc" if sus else ""}.sfz'
    if not os.path.exists(out):
        t=open(VS+name+'.sfz',errors='replace').read(); m=re.search(r'default_path=([^\r\n]*)',t); dp=VS+m[1].strip().replace('\\','/')
        t=t.replace(m[0],'default_path='+dp)
        hi=max(int(x) for x in re.findall(r'hikey=(\d+)',t)); t=re.sub(rf'hikey={hi}\b',f'hikey={hi+4}',t)      # the top sample may be stretched four semitones up
        if sus: t=t.replace('<global>','<global>\namp_veltrack=0\namplitude_oncc1=100\n',1); assert 'amplitude_oncc1' in t
        open(out,'w').write(t)
    return out
if LIB=='vsco':
    V={'picc':'Piccolo','fl':'Flute','ob':'Oboe','cl':'Clarinet','fg':'Bassoon','hn':'FHorn','tp':'Trumpet','tb':'Trombone','tu':'Tuba','vn':'ViolinEns','va':'ViolaEns','vc':'CelloEns','cb':'Contrabass'}
    SUSN={'Piccolo':'Sus','Flute':'SusVib','Oboe':'SusVib','Clarinet':'Sus','Bassoon':'Sus','FHorn':'Sus','Trumpet':'Sus','Trombone':'Sus','Tuba':'Sus','ViolinEns':'SusVib','ViolaEns':'SusVib','CelloEns':'SusVib','Contrabass':'SusVB'}
    for k,v in list(INS.items()):
        if k in ('tri','cym','bd','picc'): continue      # the VSCO piccolo stops a sixth below ours
        if k=='timp': INS[k]=(None,vsco('Timpani',False))+v[2:]; continue
        b=V.get(k.replace('pz','')) or V[k[:2]]
        if k.endswith('pz'): INS[k]=(None,vsco(b+'Pizz',False))+v[2:]
        else: INS[k]=(vsco(b+SUSN[b],True),vsco(b+('Spic' if b in('ViolinEns','ViolaEns','CelloEns','Contrabass') else 'Stac'),False))+v[2:]
def full(f,TIMP): return TIMP if f=='TIMP' else f if f.startswith('/') else SSO+f
# A sampler gives no error for a note above what a patch holds: it gives nothing. Every render now lists such notes (ranges() below).
# MEND=1 also plays them: from another patch that has those pitches recorded (OVER), or from the same patch with its top sample
# allowed a little further (EXTEND). Without MEND the sound is what it was, note for note.
MEND=os.environ.get('MEND')=='1'
OVER={'vn1':(S+'1st Violins Legato.sfz',S+'1st Violins Staccato.sfz')} if LIB=='vsco' else {}   # the VSCO violin section is recorded up to d''' and stretched to f-sharp'''; the Sonatina first violins are recorded at g''' and b-flat''' and reach c''''
EXTEND={W+'Piccolo Solo Legato.sfz':104}                                                        # the Sonatina piccolo: top sample f-sharp'''' reaches g''''; one semitone more for the a-flat''''
def ext_sfz(raw,d):
    """a copy of a Sonatina patch whose top sample may go up to the key in EXTEND"""
    base=os.path.dirname(SSO+raw)+'/'; t=open(SSO+raw,errors='replace').read().replace('\r','')
    t=re.sub(r'#include "([^"]+)"',lambda m:open(base+m[1],errors='replace').read().replace('\r',''),t).replace('sample=../','sample='+SSO)
    N='c c# d d# e f f# g g# a a# b'.split(); nm=lambda k:N[k%12]+str(k//12-1); key=lambda x:N.index(x[:-1])+12*(int(x[-1])+1)
    top=max(key(x) for x in re.findall(r'hikey=([a-g]#?\d)',t)); t2=re.sub(rf'hikey={re.escape(nm(top))}(?!\d)','hikey='+nm(EXTEND[raw]),t); assert t2!=t
    out=d+'/ext_'+os.path.basename(raw).replace(' ','_'); open(out,'w').write(t2); return out
MID=dict(picc=86,fl=77,ob=72,cl=67,fg=53,hn=58,tp=67,tb=55,tu=41,vn=72,va=62,vc=52,cb=40,timp=43)
def timp_sfz(d):
    """the library's timpani, with the top drum allowed up to F"""
    s=open(SSO+PC+'Timpani.sfz').read().replace('..\\Samples\\',SSO+'Samples/').replace('\\','/').replace('hikey=c3','hikey=f3'); p=d+'/timp.sfz'; open(p,'w').write(s); return p
def write(tr,path,cents=0,tune=None):
    ev=sorted(tr,key=lambda e:(e[0],e[1]!='cc',e[1]!='off')); m=mido.MidiFile(ticks_per_beat=1000); t=mido.MidiTrack(); m.tracks.append(t)
    t.append(mido.MetaMessage('set_tempo',tempo=1000000)); t.append(mido.Message('pitchwheel',pitch=max(-8191,min(8191,int(8192*cents/200))))); last=0
    for x,k,a,b in ev:
        tk=int(max(0,x)*1000); dt=max(0,tk-last); last=max(last,tk)
        if k=='on' and tune and str(a) in tune: t.append(mido.Message('pitchwheel',pitch=max(-8191,min(8191,int(8192*tune[str(a)]/200))),time=dt)); dt=0   # every note brought to pitch
        t.append(mido.Message('control_change',control=a,value=b,time=dt) if k=='cc' else mido.Message('note_on' if k=='on' else 'note_off',note=a,velocity=b,time=dt))
    t.append(mido.Message('control_change',control=119,value=0,time=5000)); t.append(mido.MetaMessage('end_of_track',time=10)); m.save(path)   # the tail rings out
def sfizz(sfz,mid,wav):
    r=subprocess.run(['timeout','300',RENDER,'--sfz',sfz,'--midi',mid,'--wav',wav,'-s',str(SR),'--use-eot','-p','128'],capture_output=True,text=True)
    if r.returncode or not os.path.exists(wav): raise SystemExit(mid+': '+r.stdout+r.stderr)
    w=wave.open(wav); sw=w.getsampwidth(); raw=w.readframes(w.getnframes())
    return (np.frombuffer(raw,np.int16)/32768 if sw==2 else np.frombuffer(raw,np.int32)/2**31).reshape(-1,w.getnchannels()).astype(float)
def loud(a,win=.1):
    n=int(win*SR); m=a.mean(1) if a.ndim>1 else a
    if len(m)<n: return -99.
    c=np.cumsum(np.concatenate([[0],m**2])); return float(10*np.log10(((c[n:]-c[:-n])/n).max()+1e-12))
def cents_off(a,f0):
    a=a.mean(1); a=a-a.mean(); F=1<<16; Sp=np.abs(np.fft.rfft(a[:F]*np.hanning(min(len(a),F)) if len(a)>=F else a*np.hanning(len(a)),F)); fr=np.fft.rfftfreq(F,1/SR)
    m=(fr>f0*.96)&(fr<f0*1.04); return float(1200*np.log2(fr[m][Sp[m].argmax()]/f0)) if Sp[m].max()>0 else 0.
CAL=HERE+('/calibration.json' if LIB=='sso' else f'/calibration-{LIB}.json')
def vel_of(l): return int(max(8,min(127,127*l**1.15)))
def calibrate(tmp,TIMP):
    """gain (dB) and tuning (cents) for every patch, so that mf sounds at the level in INS. Measured once, kept in calibration.json"""
    if os.path.exists(CAL): return json.load(open(CAL))
    out={};ref=None
    def one(key):
        p,kind=key; sus,sho,*_=INS[p]; f=sus if kind=='sus' else sho; f=full(f,TIMP)
        m=FIXKEY.get(p) or MID.get(p) or MID[p[:2]]; L=[];C=[]
        for dm in (0,) if p in FIXKEY else (-4,0,5):
            tr=[(1.0,'on',m+dm,(118 if LIB=='sso' else vel_of(.72)) if kind=='sus' else vel_of(.72)),(2.2 if kind=='sus' else 1.25,'off',m+dm,0)]
            if kind=='sus': tr+=[(.5,'cc',1,int(127*.72))]
            nm=f'{tmp}/cal_{p}_{kind}_{dm}'; write(tr,nm+'.mid'); a=sfizz(f,nm+'.mid',nm+'.wav')
            if kind=='sus': seg=a[int(1.5*SR):int(2.1*SR)]; L.append(loud(seg,.3)); C.append(cents_off(seg,440*2**((m+dm-69)/12)))
            else: L.append(loud(a)); 
        return key,float(np.mean(L)),float(np.median(C)) if C else 0.
    keys=[(p,k) for p,v in INS.items() for k,f in (('sus',v[0]),('sho',v[1])) if f]
    with ThreadPoolExecutor(THREADS) as ex: R={k:(l,c) for k,l,c in ex.map(one,keys)}
    ref=R[('vn1','sus')][0]
    for (p,k),(l,c) in R.items():
        target=ref+INS[p][5]+(2 if k=='sho' and INS[p][0] else 0)       # a short note peaks a little above a held one at the same dynamic
        out[p+'/'+k]=dict(gain=round(target-l,2),cents=round(-c,1) if abs(c)>3 and abs(c)<45 else 0,measured=round(l,1))
    json.dump(out,open(CAL,'w'),indent=1); return out
TUN=HERE+('/tuning.json' if LIB=='sso' else f'/tuning-{LIB}.json')
def pitch_off(a,f0):
    """cents away from f0, read from the strongest of the first eight harmonics (above 200 Hz where there is one), within 95 cents"""
    a=a.mean(1) if a.ndim>1 else a; a=a-a.mean()
    if len(a)<2048 or np.abs(a).max()<1e-4: return None
    F=1<<18; Sp=np.abs(np.fft.rfft(a*np.hanning(len(a)),F)); fr=np.fft.rfftfreq(F,1/SR); best=[]
    for h in range(1,9):
        if f0*h>SR/2.2: break
        m=np.where((fr>f0*h*2**(-95/1200))&(fr<f0*h*2**(95/1200)))[0]; i=m[Sp[m].argmax()]
        if 0<i<len(Sp)-1:
            y0,y1,y2=np.log(Sp[i-1:i+2]+1e-12); d=.5*(y0-y2)/(y0-2*y1+y2) if y0-2*y1+y2 else 0; best.append((Sp[i],f0*h,(i+d)*SR/F/h))
    if not best: return None
    top=max(b[0] for b in best); good=[b for b in best if b[0]>top*.1 and b[1]>200] or [max(best)]
    return float(1200*np.log2(max(good)[2]/f0))
def pitch_acf(a,f0):
    """the same by a second method (autocorrelation), to check the first"""
    x=a.mean(1) if a.ndim>1 else a; x=x-x.mean()
    if len(x)<2048 or np.abs(x).max()<1e-4: return None
    rr=np.fft.irfft(np.abs(np.fft.rfft(x*np.hanning(len(x)),1<<18))**2); lo=int(SR/(f0*2**(95/1200))); hi=int(SR/(f0*2**(-95/1200)))+1
    i=lo+int(rr[lo:hi+1].argmax()); y0,y1,y2=rr[i-1:i+2]; q=y0-2*y1+y2; d=.5*(y0-y2)/q if q else 0; c=1200*np.log2(SR/(i+d)/f0)
    return float(c) if np.isfinite(c) else None
def tuning(tmp,TIMP):
    """how far every note of every patch is from equal temperament at A = 440, in cents to add. Measured once, kept in tuning.json.
    The libraries are not in tune with themselves. A note is corrected only where two methods of measuring agree within 8 cents
    and it is at least 5 cents out; the kettledrums are left alone (their pitch cannot be read this way)."""
    if os.path.exists(TUN): return json.load(open(TUN))
    raw=sorted({f for p,v in INS.items() if p not in FIXKEY for f in v[:2] if f and f!='TIMP'})
    def one(f0_):
        short=any(f0_==v[1] for v in INS.values()); f=full(f0_,TIMP); gap=1.0 if short else 2.4; tr=[]; N=list(range(24,104))
        for i,m in enumerate(N):
            tr+=[(1+i*gap,'on',m,118 if (LIB=='sso' and not short) else vel_of(.72)),(1+i*gap+(.3 if short else 1.9),'off',m,0)]
            if not short: tr.append((1+i*gap-.2,'cc',1,int(127*.72)))
        nm=f'{tmp}/tun_{abs(hash(f0_))}'; write(tr,nm+'.mid'); a=sfizz(f,nm+'.mid',nm+'.wav'); d={}
        for i,m in enumerate(N):
            s=1+i*gap; seg=a[int((s+(.04 if short else .5))*SR):int((s+(.3 if short else 1.8))*SR)]
            if len(seg) and loud(seg,.05)>-60:
                c=pitch_off(seg,440*2**((m-69)/12)); c2=pitch_acf(seg,440*2**((m-69)/12))
                if c is not None and c2 is not None and abs(c-c2)<=8 and abs(c+c2)/2>=5 and abs(c)<80: d[str(m)]=round(-(c+c2)/2,1)
                elif c is not None and c2 is not None and abs(c-c2)>8: d['?'+str(m)]=[round(c),round(c2)]
        return f0_,d
    with ThreadPoolExecutor(THREADS) as ex: out=dict(ex.map(one,raw))
    json.dump(out,open(TUN,'w'),indent=0); return out
RNG=HERE+('/ranges.json' if LIB=='sso' else f'/ranges-{LIB}.json')
def ranges(tmp,TIMP):
    """the keys every patch really plays, found by playing each key in turn. Measured once, kept in ranges.json"""
    TA=os.path.abspath(T)+'/'                                   # kept without the home folder: paths inside tools/ are written from '@tools/'
    if os.path.exists(RNG): return {k.replace('@tools/',TA):v for k,v in json.load(open(RNG)).items()}
    raw=sorted({f for p,v in INS.items() if p not in FIXKEY for f in v[:2] if f}|{f for v in OVER.values() for f in v}); N=list(range(21,110))
    def one(f0_):
        ok=set(N); db=lambda x:10*np.log10((x**2).mean()+1e-14) if len(x) else -140.
        for vel in (20,64,127):                       # soft, middle and loud: a patch may hold a key at one loudness and not at another
            tr=[(0,'cc',1,110)]+[e for i,k in enumerate(N) for e in ((.5+2*i,'on',k,vel),(1.+2*i,'off',k,0))]
            nm=f'{tmp}/rng_{abs(hash(f0_))}_{vel}'; write(tr,nm+'.mid'); a=sfizz(full(f0_,TIMP),nm+'.mid',nm+'.wav').mean(1); a=a-a[0]
            ok&={k for i,k in enumerate(N) if db(a[int((.5+2*i)*SR):int((1.1+2*i)*SR)])>max(-95,db(a[int((.2+2*i)*SR):int((.48+2*i)*SR)])+3)}     # louder than just before the key went down: the ring of the key before does not count
        ok=sorted(ok)
        return f0_,ok
    with ThreadPoolExecutor(THREADS) as ex: out=dict(ex.map(one,raw))
    json.dump({k.replace(TA,'@tools/'):v for k,v in out.items()},open(RNG,'w')); return out
def main(src,dst,meta=None):
    M=score.load(src); LEN=M.LEN; bq={'4.':1.5,'4':1,'2':2,'2.':3,'8':.5}[M.BEAT]; TEMPI=getattr(M,'TEMPI',{})
    barsec=[LEAD];tp=M.TEMPO
    for b in range(1,M.BARS+1):
        tp=TEMPI.get(b,tp); barsec.append(barsec[-1]+float(LEN)*60/tp/bq)
    def sec(x):
        i=min(int(x//float(LEN)),M.BARS-1); i=max(i,0); return barsec[i]+(x-i*float(LEN))*(barsec[i+1]-barsec[i])/float(LEN)
    END=float(LEN)*M.BARS
    tmp=tempfile.mkdtemp(prefix='sch',dir=os.environ.get('TMPDIR')); TIMP=timp_sfz(tmp); G=calibrate(tmp,TIMP); TN=tuning(tmp,TIMP); rng=np.random.default_rng(11); RG=ranges(tmp,TIMP); MISS=[]; SWAP={}; overjobs=[]
    def curve(p):
        pts=[];cur=None;ramp=0;x0=0
        for b,s in enumerate(M.S[p]):
            if s.strip()=='R': continue
            clean=score.mask(s); pos=[(e[4],e) for e in score.events(s)]
            for m in score.MARK.finditer(clean):
                t=[e for st,e in pos if st<=m.start()]; x=b*float(LEN)+float(t[-1][0] if t else 0); k=m[1]
                if k in('sfz','sf'): continue
                if k=='fp': k='p'
                if k in LEV:
                    if cur is None: pts.append((0,LEV[k]))
                    elif not ramp: pts.append((x-.02,cur))
                    cur=LEV[k]; pts.append((x,cur)); ramp=0
                elif k=='!':
                    if ramp and cur is not None: cur=min(1,max(.25,cur+ramp*.13)); pts.append((x,cur)); ramp=0
                else:
                    if cur is None: cur=.72; pts.append((0,cur))
                    pts.append((x,cur)); ramp=1 if k in('cresc','<') else -1
        if ramp: pts.append((END,min(1,max(.25,cur+ramp*.13))))
        return pts or [(0,.72)]
    def lin(c,x): return float(np.interp(x,[a for a,_ in c],[b for _,b in c]))
    jobs=[]
    for p in M.S:
        sus,sho,pan,early,wet,_=INS[p]; c=curve(p); lines={}; slur=False; held={}
        for b,s in enumerate(M.S[p]):
            ev=score.events(s)
            for i,(t,d,ns,tie,_,tail) in enumerate(ev):
                x=b*float(LEN)+float(t); opens='(' in tail; closes=')' in tail; frm=slur; to=(slur or opens) and not closes; slur=to
                if not ns: continue
                secs=sec(x+float(d))-sec(x); stac='-.' in tail; acc=('->' in tail)+2*('-^' in tail)+2*bool(re.search(r"\\s?fz?|\\fp",s[ev[i][4]:ev[i+1][4] if i+1<len(ev) else None]) and re.search(r"\\(sfz|sf|fp)(?![a-z])",s[ev[i][4]:ev[i+1][4] if i+1<len(ev) else None]) is not None)
                short=sus is None or stac or (not frm and not to and not tie and secs<.3 and '--' not in tail)
                for k,m in enumerate(sorted(ns,reverse=True)):
                    m+=score.SHIFT.get(p,0); key=(k,m); s0=held.pop(m,None)
                    if tie: held[m]=s0 if s0 is not None else (x,short,acc,frm); continue
                    st=s0 or (x,short,acc,frm); lines.setdefault((k,'sho' if st[1] else 'sus'),[]).append((st[0],x+float(d),m,st[2],st[3],to))
        for (k,kind),ns in lines.items():
            ns.sort(); tr=[]; g=G[p+'/'+kind]; f=sus if kind=='sus' else sho; raw=f; tn=TN.get(f) if os.environ.get('TUNE','1')=='1' else None; f=full(f,TIMP); mono='Legato' in f
            for i,(a,e,m,acc,frm,to) in enumerate(ns):
                j=rng.normal(0,.006) if p[:1] in 'vc' else rng.normal(0,.004); l=min(1,lin(c,a)+.07*acc); m2=FIXKEY.get(p,m); cc=[]
                if kind=='sho':
                    ne=[(sec(a)-early+j,'on',m2,vel_of(l)),(sec(a)-early+j+max(.08,min(.5,(sec(e)-sec(a))*.8)),'off',m2,0)]; ne2=ne
                else:
                    nxt=ns[i+1][0] if i+1<len(ns) else 1e9; joined=nxt<=e+.01
                    off=sec(e)-.05 if joined and ns[i+1][2]==m else sec(e)+.03 if joined and mono and to else sec(e)-min(.08,.12*(sec(e)-sec(a)))
                    ne=[(sec(a)-early+j,'on',m2,(118 if not acc else 127) if LIB=='sso' else vel_of(l)),(off-early,'off',m2,0)]; ne2=[ne[0][:3]+(118 if not acc else 127,),ne[1]]   # ne2: as the Sonatina patches are driven
                    for z in np.arange(a,e,.125):
                        u=(z-a)/(e-a); arch=.03*np.sin(np.pi*u) if sec(e)-sec(a)>=1.2 else 0; bump=.08*acc*max(0,1-(sec(z)-sec(a))/.25)
                        cc.append((sec(z)-early,'cc',1,int(127*max(.05,min(1,lin(c,z)+arch+bump-(.05*u if not joined else 0))))))
                how=None
                if p not in FIXKEY and m2 not in RG[raw]:            # the patch has no sound for this key
                    how='silent'
                    if MEND and m2<=EXTEND.get(raw,0): how='the top sample of its own patch, allowed further'; SWAP[f]=raw
                    elif MEND and p in OVER and m2 in RG[OVER[p][kind=='sho']]: how='from '+os.path.basename(OVER[p][kind=='sho'])[:-4]; overjobs.append((p,k,kind,raw,f,g,ne,ne2,cc,m2))
                    MISS.append([f'{p}_{k}_{kind}',int(a//float(LEN))+1,round(sec(a)-LEAD,2),m2,how])
                tr+=(ne if how is None or not how.startswith('from ') else [])+cc     # the dynamics of a note sent elsewhere stay in the line: they shape the ring of the note before, as they did
            jobs.append((f'{p}_{k}_{kind}',f,tr,g['gain'],pan,wet,g['cents'],tn))
    if overjobs:
        # each such note is a line of its own in the other patch. Its loudness: what its own patch gives for this very note two keys under its top,
        # so the dynamic follows the same law as the rest of the line; the other patch is measured on the same key, driven as it will be.
        G2=json.load(open(HERE+'/calibration.json')); T2=json.load(open(HERE+'/tuning.json'))
        def lev(f_,ev,cc_,kref,kind,ct,tn_,tag,least=0):
            ev=[ev[0],(max(ev[1][0],ev[0][0]+least),)+tuple(ev[1][1:])]; t0=ev[0][0]-.6; tr_=[(x-t0,kk,kref if kk!='cc' else a_,b_) for x,kk,a_,b_ in ev+[c_ for c_ in cc_ if c_[0]>=t0]]+[(0,'cc',1,max([c_[3] for c_ in cc_ if c_[0]<=ev[0][0]] or [91]))]
            nm=f'{tmp}/lev_{tag}'; write(tr_,nm+'.mid',ct,tn_); a_=sfizz(f_,nm+'.mid',nm+'.wav').mean(1); d=ev[1][0]-ev[0][0]
            a_=a_-a_[0]; w=int(.01*SR); env=np.sqrt(np.convolve(a_**2,np.ones(w)/w,'same'))[int(.6*SR):int((.8+max(d,.3))*SR)]; t25=float(np.argmax(env>.25*env.max())/SR)   # when the note has come to a quarter of its loudest
            return (loud(a_[:,None]) if kind=='sho' else float(10*np.log10((a_[int(.65*SR):int((.6+max(d,.15))*SR)]**2).mean()+1e-14))),t25
        for n,(p,k,kind,raw,f,g,ne,ne2,cc,m2) in enumerate(overjobs):
            raw2=OVER[p][kind=='sho']; f2=full(raw2,TIMP); kref=max(set(RG[raw])&set(RG[raw2]))-2; g2=G2[p+'/'+kind]; tn2=T2.get(raw2) if os.environ.get('TUNE','1')=='1' else None
            (l1,t1),(l2,t2)=lev(f,ne,cc,kref,kind,g['cents'],None,f'{n}a'),lev(f2,ne2,cc,kref,kind,g2['cents'],tn2,f'{n}b'); gain=round(g['gain']+l1-l2,2)
            late=round(min(.1,max(0,lev(f,ne,cc,kref,kind,g['cents'],None,f'{n}c',.4)[1]-lev(f2,ne2,cc,kref,kind,g2['cents'],tn2,f'{n}d',.4)[1])),3) if kind=='sus' else 0      # a held note speaks sooner in the other patch: held back, at most a tenth of a second, to speak with its line (measured on the note made at least 0.4 s long: on a shorter one the slow patch has no clear start)
            jobs.append((f'{p}_{90+n}_{kind}',f2,[(x+late,)+tuple(r_) for x,*r_ in ne2]+cc,gain,INS[p][2],INS[p][4],g2['cents'],tn2))
            for x in MISS:
                if x[0]==f'{p}_{k}_{kind}' and x[3]==m2 and abs(x[2]-(ne[0][0]+INS[p][3]-LEAD))<.05: x[4]+=f', gain {gain:+.1f} dB, held back {late*1000:.0f} ms'
    for raw_ in set(SWAP.values()): SWAP[full(raw_,TIMP)]=ext_sfz(raw_,tmp)
    print('notes above what their patch can play:',len(MISS),'' if MISS else '(every note has a sound)')
    for x in sorted(MISS,key=lambda x:x[2]): print(f'   {x[0]:12} bar {x[1]:3}  {int(x[2]//60)}:{x[2]%60:04.1f}  key {x[3]:3}  {x[4]}')
    if os.environ.get('EVENTS'):       # the notes as this player would send them, written out for another player (tools/inhall.py); nothing is rendered
        json.dump(dict(bars={b+1:round(barsec[b],3) for b in range(M.BARS)},end=round(barsec[-1],3),jobs=[dict(name=nm,early=INS[nm.split('_')[0]][3],events=[[round(float(t),5),k,int(a),int(b)] for t,k,a,b in tr]) for nm,f,tr,*_ in jobs]),open(os.environ['EVENTS'],'w')); return
    def run(j):
        nm,f,tr,g,pan,wet,ct,tn=j; write(tr,f'{tmp}/{nm}.mid',ct,tn); a=sfizz(SWAP.get(f,f) if MEND else f,f'{tmp}/{nm}.mid',f'{tmp}/{nm}.wav')
        if int(nm.split('_')[1])>=90: a=a-a[0]      # a line added by MEND: the sampler's silence is one step under zero; taken away, so that such a line adds nothing where its note is not
        return nm,a*10**(g/20),pan,wet
    n=int((barsec[-1]+4)*SR); dry=np.zeros((n,2)); send=np.zeros((n,2)); LV={}; print(len(jobs),'lines,',round(barsec[-1]-LEAD,1),'seconds of music')
    with ThreadPoolExecutor(THREADS) as ex:
        for nm,a,pan,wet in ex.map(run,jobs):
            a=a[:n]
            if os.environ.get('STEMS'): np.save(os.environ['STEMS']+'/'+nm+'.npy',a.astype(np.float32))   # each line before panning and room, for tools/podium.py
            l,r=np.cos((pan+1)*np.pi/4)*1.41,np.sin((pan+1)*np.pi/4)*1.41; mid=a.mean(1); st=np.stack([(a[:,0]*.5+mid*.5)*l,(a[:,-1]*.5+mid*.5)*r],1)
            dry[:len(st)]+=st; send[:len(st)]+=st*wet
            st=np.concatenate([st,np.zeros((n-len(st),2))]); LV[nm]=[round(float(10*np.log10((st[int(barsec[b]*SR):int(barsec[b+1]*SR)]**2).mean()+1e-10)),1) for b in range(M.BARS)]
    if os.environ.get('LEVELS'):
        fam={}
        for nm,v in LV.items(): fam.setdefault(nm.split('_')[0],[]).append(v)
        print('loudness by bar (dB), per part'); 
        for p,v in fam.items(): print(f'{p:6}',' '.join(f'{10*np.log10(sum(10**(x[b]/10) for x in v)):4.0f}' if max(x[b] for x in v)>-80 else '   .' for b in range(M.BARS)))
    r2=np.random.default_rng(7); L=int(2.6*SR); t=np.arange(L)/SR
    ir=np.stack([np.convolve(r2.standard_normal(L),np.ones(9)/9,'same')*np.exp(-6.9*t/1.9)*np.minimum(1,t/.02) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0))
    F=1<<int(np.ceil(np.log2(n+L))); wetm=np.stack([np.fft.irfft(np.fft.rfft(send[:,c],F)*np.fft.rfft(ir[:,c],F),F)[:n] for c in(0,1)],1)
    mix=dry+.55*np.roll(wetm,int(.018*SR),0); sc=float(os.environ.get('SCALE') or .84/max(1e-9,np.abs(mix).max())); mix*=sc; print('scale',repr(sc),'peak',round(float(np.abs(mix).max()),4)); assert np.abs(mix).max()<1   # SCALE=: the scale of an earlier render, so that a mended one differs from it only where it was mended
    fade=int(1.5*SR); mix[-fade:]*=np.linspace(1,0,fade)[:,None]
    w=wave.open(dst,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
    if meta: json.dump(dict(bars={b+1:round(barsec[b],3) for b in range(M.BARS)},end=round(barsec[-1],3),levels=LV),open(meta,'w'))
if __name__=='__main__': main(*sys.argv[1:4])
