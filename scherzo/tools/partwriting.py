"""Consecutive fifths and octaves, every pair of parts. usage: python3 tools/partwriting.py piece.py FIRSTBAR LASTBAR
Written by the judge agent modelled on Taneyev in round 5 for its own check; kept here by the builder so that the check is not lost again.
Octave and unison lines include plain doublings: read the lines marked 5th first."""
import re,sys,itertools,importlib.util
from fractions import Fraction as F
path=sys.argv[1]; b0=int(sys.argv[2]); b1=int(sys.argv[3])
ns={}; exec(open(path).read(),ns); P=ns['P']
PC={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def pitch(s):
    m=re.match(r"([a-g])((?:s|f)*)([',]*)$",s)
    n,acc,o=m.groups()
    p=48+PC[n]
    # 'ef' : e + f ; 'f' alone is note f. acc string after first letter
    for ch in acc: p+= 1 if ch=='s' else -1
    p+=12*o.count("'")-12*o.count(",")
    return p
NAMES=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
def nm(p): return NAMES[p%12]+str(p//12-1)
def dur(d):
    base={'8':F(1,8),'4':F(1,4),'2':F(1,2),'16':F(1,16)}[d.rstrip('.')]
    return base*F(3,2) if d.endswith('.') else base
tok=re.compile(r"<([^>]+)>(\d+\.?)|([a-g](?:s|f)*[',]*)(\d+\.?)|r(\d+\.?)|R")
def events(part):
    ev=[] # (start(in bars as fraction of whole-note*?), dur, [pitches])
    for bi,bar in enumerate(P[part]):
        t=F(0)
        bar2=re.sub(r"\\markup\s*\{[^}]*\}","",bar)
        bar2=re.sub(r"\\[a-zA-Z<>!]+","",bar2)
        for m in tok.finditer(bar2):
            if m.group(0)=='R': t+=F(3,4); continue
            if m.group(1): ps=[pitch(x) for x in m.group(1).split()]; d=dur(m.group(2))
            elif m.group(3): ps=[pitch(m.group(3))]; d=dur(m.group(4))
            else: ps=[]; d=dur(m.group(5))
            if ps: ev.append((bi+1,t,d,ps))
            t+=d
        assert t==F(3,4),(part,bi+1,t,bar)
    return ev
E={p:events(p) for p in P}
# top/bottom note line per part as sequence of onsets (abs time)
def line(part,top=True):
    out=[]
    for b,t,d,ps in E[part]:
        if b0<=b<=b1:
            out.append(((b-1)*F(3,4)+t,d,max(ps) if top else min(ps)))
    return out
def at(l,T):
    for s,d,p in l:
        if s<=T<s+d: return p
    return None
parts=[p for p in P if any(b0<=e[0]<=b1 for e in E[p])]
found=[]
for a,b in itertools.combinations(parts,2):
    la,lb=line(a),line(b)
    times=sorted(set([s for s,_,_ in la]+[s for s,_,_ in lb]))
    prev=None
    for T in times:
        pa,pb=at(la,T),at(lb,T)
        if pa is None or pb is None: prev=None; continue
        cur=(pa,pb)
        if prev and prev!=cur and prev[0]!=pa and prev[1]!=pb:
            i0=abs(prev[0]-prev[1])%12; i1=abs(pa-pb)%12
            if i0==i1 and i1 in (0,7) and (pa-prev[0])*(pb-prev[1])>0:
                # skip exact doubling? report kind
                bar=int(T/F(3,4))+1; pos=(T%F(3,4))/F(1,8)
                found.append((bar,float(pos),a,b,'8ve/unis' if i1==0 else '5th',nm(prev[0]),nm(pa),nm(prev[1]),nm(pb)))
        prev=cur
found.sort()
for f in found: print(*f)
