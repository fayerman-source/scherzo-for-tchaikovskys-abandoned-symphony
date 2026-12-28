"""Fifths and octaves ACROSS rests, which tools/partwriting.py cannot see. Each part's last note is taken to stand until its next note
(top and bottom of chords both read). Prints every pair of parts that moves in the same direction from a fifth to a fifth or an octave
to an octave. Usage, from scherzo/: python3 section7/across-rests.py piece.py FIRST LAST [MAXGAP in bars, default 1.5]
Exact doublings (same interval held through three or more moves) are still printed: read them."""
import sys,itertools
from fractions import Fraction as F
sys.path.insert(0,'tools'); sys.dont_write_bytecode=True
import score
M=score.load(sys.argv[1]); b0,b1=int(sys.argv[2]),int(sys.argv[3]); gap=F(sys.argv[4]) if len(sys.argv)>4 else F(3,2)
L=M.LEN
def lines(p):
    top=[];bot=[]
    for b in range(b0,b1+1):
        for t,d,ns,tie,_,_ in score.events(M.S[p][b-1]):
            if ns:
                s=score.SHIFT.get(p,0); T=(b-1)*L+t
                top.append((T,d,max(ns)+s)); bot.append((T,d,min(ns)+s))
    return top,bot
parts=[p for p in M.S if p not in score.UNP]
V={}
for p in parts:
    t,b=lines(p)
    if t: V[p]=t
    if b and b!=t: V[p+'/low']=b
def at(l,T):
    last=None
    for s,d,m in l:
        if s<=T: last=(s,d,m)
        else: break
    if last and T-(last[0]+last[1])<=gap*L: return last[2],(T>=last[0]+last[1])
    return None,False
out=[]
for a,b in itertools.combinations(V,2):
    if a.split('/')[0]==b.split('/')[0]: continue
    la,lb=V[a],V[b]; prev=None
    for T in sorted({s for s,_,_ in la}|{s for s,_,_ in lb}):
        (pa,ra),(pb,rb)=at(la,T),at(lb,T)
        if pa is None or pb is None: prev=None; continue
        cur=(pa,pb)
        if prev and prev[0]!=pa and prev[1]!=pb:
            i0=abs(prev[0]-prev[1])%12; i1=abs(pa-pb)%12
            if i0==i1 and i1 in(0,7) and (pa-prev[0])*(pb-prev[1])>0:
                out.append((int(T//L)+1,float(T%L*2+1),a,b,'5th' if i1==7 else '8ve',score.nm(prev[0]),score.nm(pa),score.nm(prev[1]),score.nm(pb)))
        if prev!=cur: prev=cur
out.sort()
for o in out: print(*o)
print(len(out),'lines;',sum(o[4]=='5th' for o in out),'marked 5th')
