#!/usr/bin/env python3
"""podium.py <stems folder> out.wav [report.txt] : the same recording, heard from the conductor's place. For headphones only.

The notes, the samples, the loudness of every part and the time of every bar are those of render.py: the stems come from
`STEMS=<folder> python render.py piece.py flat.wav`. Only the place of each part changes. Each part is put on its seat of the plan
shown in Watch on page 3 and reaches the two ears as it would reach a head standing at the conductor's desk:
- straight from the seat, through the ear measurements of a dummy head (MIT Media Lab KEMAR, Gardner and Martin 1994, the set
  equalised for a diffuse field; free of usage restrictions, the authors ask to be cited);
- by 24 early reflections from the walls, floor and ceiling of a plain box of a hall, each through the measurement for the
  direction it comes from;
- and by the same long tail of room as render.py, of which far desks get more.
Kept as it was: every part has the same energy as in the flat recording, so the balance does not move; the straight sound of every
part arrives at the same moment as before, so the ensemble and the bar times do not move.
Nobody has heard this. The builder cannot hear. What is checked is printed: for every part, which ear is louder and by how much."""
import sys,os,glob,zipfile,io,wave,math,numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import render as R
SR=R.SR; C=343.0
KEMAR=os.path.abspath(HERE+'/../../tools/sounds/kemar/diffuse.zip')
# the seats: angle on the page-3 plan (180 = far left, 90 = straight ahead, 0 = far right), radius on the plan, height of the riser in metres.
# Two angles: a section, spread between them. Same numbers as PLAN in page3/src/build.py.
SEAT=dict(vn1=((176,143),104,0),vn2=((131,99),104,0),va=((87,57),104,0),vc=((45,20),104,0),cb=((30,9),214,.3),
 hn1=(167,198,.3),hn2=(153,198,.3),hn3=(167,222,.3),hn4=(153,222,.3),picc=(138,187,.3),fl1=(123,187,.3),fl2=(115,187,.3),ob1=(72,187,.3),ob2=(64,187,.3),
 cl1=(113,231,.45),cl2=(106,231,.45),fg1=(79,231,.45),fg2=(72,231,.45),bd=(152,272,.6),cym=(144.5,272,.6),tri=(137,272,.6),timp=(121,272,.6),
 tp1=(104,272,.6),tp2=(97.5,272,.6),tb1=(83,272,.6),tb2=(76.5,272,.6),tb3=(70,272,.6),tu=(55,272,.6))
for p in ('vn1','vn2','va','vc','cb'): SEAT[p+'pz']=SEAT[p]
METRE=1/34.0                    # plan units to metres: the first desks 2.4 m from the conductor, the back row 8 m
EAR=(0.0,0.0,1.75); SIT=1.15    # the conductor's ears; a seated player's instrument
BOX=dict(x=(-11.0,11.0),y=(-22.0,12.0),z=(0.0,14.0))                       # the hall: x to the right, y ahead, z up; the conductor at 0,0
COEF={('x',0):.75,('x',1):.75,('y',0):.45,('y',1):.8,('z',0):.3,('z',1):.6}   # how much each wall gives back; the floor little (players, stands)
def kemar():
    z=zipfile.ZipFile(KEMAR); H={}
    for n in z.namelist():
        if not n.endswith('.wav'): continue
        b=os.path.basename(n); el=int(b[1:b.index('e')]); az=int(b[b.index('e')+1:b.index('a')])
        w=wave.open(io.BytesIO(z.read(n))); assert w.getframerate()==SR and w.getnchannels()==2
        H.setdefault(el,{})[az]=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768.0
    return H
HR=kemar()
def hrir(az,el):
    "left and right ear for a sound from az degrees to the right of straight ahead, el degrees up; the set is measured on one side and mirrored"
    e=min(HR,key=lambda k:abs(k-el)); az=(az+180)%360-180; a=min(HR[e],key=lambda k:abs(k-abs(az))); h=HR[e][a]
    return h[:,::-1] if az<0 else h
def place(ang,rad,rise): a=math.radians(ang); d=rad*METRE; return (d*math.cos(a),d*math.sin(a),SIT+rise)
def images(s):
    "the source and its mirror images in the six walls, to the second order: (position, strength, order)"
    out={tuple(round(v,4) for v in s):(1.0,0)}; ax='xyz'
    def mirror(pt,k,side): q=list(pt); q[k]=2*BOX[ax[k]][side]-q[k]; return tuple(round(v,4) for v in q)
    for k in range(3):
        for side in (0,1):
            p1=mirror(s,k,side); g1=COEF[(ax[k],side)]; out.setdefault(p1,(g1,1))
            for k2 in range(3):
                for s2 in (0,1):
                    if (k2,s2)==(k,side): continue
                    out.setdefault(mirror(p1,k2,s2),(g1*COEF[(ax[k2],s2)],2))
    return [(p,g,o) for p,(g,o) in out.items()]
def brir(s):
    "what the two ears get from one seat: straight sound at time 0, then the reflections, each later, weaker, duller and from its own direction"
    d0=math.dist(s,EAR); L=int(.32*SR); h=np.zeros((L,2)); soft=np.array([.25,.5,.25])
    for p,g,o in images(s):
        v=[p[i]-EAR[i] for i in range(3)]; d=math.sqrt(sum(x*x for x in v)); az=math.degrees(math.atan2(v[0],v[1])); el=math.degrees(math.asin(v[2]/d))
        k=hrir(az,el)*(g/d)
        for _ in range(o): k=np.stack([np.convolve(k[:,c],soft) for c in (0,1)],1)
        i=int(round((d-d0)/C*SR)); assert 0<=i and i+len(k)<=L,(p,i)
        h[i:i+len(k)]+=k
    v=[s[i]-EAR[i] for i in range(3)]
    return h,d0,math.degrees(math.atan2(v[0],v[1])),math.degrees(math.asin(v[2]/d0))
def main(stems,dst,report=None):
    files=sorted(glob.glob(stems+'/*.npy')); parts={}
    for f in files: parts.setdefault(os.path.basename(f).split('_')[0],[]).append(f)
    assert parts and set(parts)<=set(SEAT),set(parts)-set(SEAT)
    n=max(np.load(f,mmap_mode='r').shape[0] for f in files); F=1<<int(np.ceil(np.log2(n+int(.32*SR))))
    def one(p):
        a=np.zeros((n,2))
        for f in parts[p]: x=np.load(f); a[:len(x)]+=x
        pan,wet=R.INS[p][2],R.INS[p][4]; l,r=np.cos((pan+1)*np.pi/4)*1.41,np.sin((pan+1)*np.pi/4)*1.41; mid=a.mean(1)
        flat=np.stack([(a[:,0]*.5+mid*.5)*l,(a[:,1]*.5+mid*.5)*r],1)                    # the part as render.py mixes it: the measure of its loudness
        ang,rad,rise=SEAT[p]
        if isinstance(ang,tuple): a1,a2=ang; subs=[(a[:,0],place(a1+.25*(a2-a1),rad,rise)),(a[:,1],place(a1+.75*(a2-a1),rad,rise))]   # a section: its left and right halves
        else: subs=[(mid,place(ang,rad,rise))]
        out=np.zeros((n,2)); info=[]
        for x,s in subs:
            h,d,az,el=brir(s); X=np.fft.rfft(x,F); info.append((d,az,el))
            for c in (0,1): out[:,c]+=np.fft.irfft(X*np.fft.rfft(h[:,c],F),F)[:n]
        ef,eo=(flat**2).sum(),(out**2).sum()
        if eo>0: out*=math.sqrt(ef/eo)
        d=sum(i[0] for i in info)/len(info); az=sum(i[1] for i in info)/len(info); el=sum(i[2] for i in info)/len(info)
        e=(out**2).sum(0)+1e-20; lag=0
        if ef>0:
            m=int(.002*SR); A=np.fft.rfft(out[:,0],F); B=np.fft.rfft(out[:,1],F); A[int(1500*F/SR):]=0; cc=np.fft.irfft(A*np.conj(B),F); cc=np.concatenate([cc[-m:],cc[:m+1]]); lag=(int(cc.argmax())-m)/SR*1e3
        return p,out,flat*wet*min(1.6,max(.6,d/5.0)),dict(d=d,az=az,el=el,ild=10*np.log10(e[0]/e[1]),lag=lag,db=10*np.log10(ef/n+1e-20))
    dry=np.zeros((n,2)); send=np.zeros((n,2)); rep=[]
    with ThreadPoolExecutor(int(os.environ.get('THREADS','4'))) as ex:
        for p,out,snd,inf in ex.map(one,sorted(parts)): dry+=out; send+=snd; rep.append((p,inf))
    r2=np.random.default_rng(7); L=int(2.6*SR); t=np.arange(L)/SR                      # the long tail: as in render.py
    ir=np.stack([np.convolve(r2.standard_normal(L),np.ones(9)/9,'same')*np.exp(-6.9*t/1.9)*np.minimum(1,t/.02) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0))
    F2=1<<int(np.ceil(np.log2(n+L))); wetm=np.stack([np.fft.irfft(np.fft.rfft(send[:,c],F2)*np.fft.rfft(ir[:,c],F2),F2)[:n] for c in (0,1)],1)
    mix=dry+.55*np.roll(wetm,int(.03*SR),0)
    if os.environ.get('RAW'): np.save(os.environ['RAW'],mix)        # RAW=<file>: the sum before any scaling, for tools/podium_hall.py
    sc=float(os.environ.get('SCALE') or .84/max(1e-9,np.abs(mix).max())); mix*=sc; print('scale',repr(sc),'peak',round(float(np.abs(mix).max()),4)); assert np.abs(mix).max()<1   # SCALE=: the scale of an earlier run, as in render.py
    fade=int(1.5*SR); mix[-fade:]*=np.linspace(1,0,fade)[:,None]
    w=wave.open(dst,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
    lines=['part   metres  degrees right  degrees up  left ear louder by (dB)  left ear earlier by (ms)']
    for p,i in sorted(rep,key=lambda x:x[1]['az']):
        if i['db']<-150: lines.append(f'{p:6} silent in this piece'); continue
        lines.append(f"{p:6} {i['d']:6.1f} {i['az']:13.0f} {i['el']:11.0f} {i['ild']:23.1f} {-i['lag']:24.2f}")
    bad=[p for p,i in rep if i['db']>-150 and abs(i['az'])>12 and (i['ild']>0)!=(i['az']<0)]
    lines.append('every part seated more than 12 degrees to one side is louder in the ear of that side: '+('TRUE' if not bad else 'FALSE: '+' '.join(bad)))
    print('\n'.join(lines))
    if report: open(report,'w').write('# podium.py: where each part is heard from\n'+'\n'.join(lines)+'\n')
if __name__=='__main__': main(*sys.argv[1:4])
