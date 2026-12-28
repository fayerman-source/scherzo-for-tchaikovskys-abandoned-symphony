#!/usr/bin/env python3
r"""One tool for new music.   score.py check X.py | score.py harmony X.py | score.py engrave X.py [out-without-extension]

A piece is a Python file:
  TITLE='...'; IDEA='one sentence'; TIME='6/8'; KEY=r'g \minor'; TEMPO=132 (beats a minute); BEAT='4.' (what TEMPO counts); BARS=16
  P={'vn1':[r"d''8\p( ef''8 d''8) r4.", ...one LilyPond string per bar...], ...}      a part you leave out is silent
Pitch: SOUNDING pitch everywhere (c' = middle C), English names (ef, fs), absolute octaves. Exceptions: cb and cbpz are written an octave
above sound, picc an octave below, as players read them.
'%' repeats the bar before; 'R' is an empty bar. One note at a time for each wind and brass player; <a c'> in strings = divisi or double stop.
Parts: picc fl1 fl2 ob1 ob2 cl1 cl2 fg1 fg2 hn1 hn2 hn3 hn4 tp1 tp2 tb1 tb2 tb3 tu timp(tuned) tri cym bd vn1 vn2 va vc cb
Pizzicato goes in its own part: vn1pz vn2pz vapz vcpz cbpz. tri/cym/bd: write any c'.
Allowed: note lengths with dots, ties ~, slurs ( ), -. -> -- -^ , \ppp..\fff \sfz \< \> \! , \tuplet 3/2 { }, \acciaccatura d''8 , ^\markup{ } _\markup{ }"""
import sys,re,os,importlib.util,subprocess
from fractions import Fraction as F
sys.dont_write_bytecode=True
STEP=dict(c=0,d=2,e=4,f=5,g=7,a=9,b=11); ACC={'':0,'f':-1,'ff':-2,'s':1,'ss':2}; N='C C# D Eb E F F# G Ab A Bb B'.split()
SHIFT={'cb':-12,'cbpz':-12,'picc':12}; UNP=('tri','cym','bd')
ORDER='picc fl1 fl2 ob1 ob2 cl1 cl2 fg1 fg2 hn1 hn2 hn3 hn4 tp1 tp2 tb1 tb2 tb3 tu timp tri cym bd vn1 vn1pz vn2 vn2pz va vapz vc vcpz cb cbpz'.split()
RNG=dict(picc=(74,108),fl=(60,96),ob=(58,89),cl=(50,91),fg=(34,72),hn=(38,77),tp=(54,82),tb=(40,72),tu=(28,58),timp=(40,53),vn=(55,100),va=(48,88),vc=(36,79),cb=(28,60))
MARK=re.compile(r"\\(fff|ff|fp|f|sfz|sf|ppp|pp|p|mp|mf|cresc|dim|<|>|!)(?![a-zA-Z])")
TOK=re.compile(r"\\tuplet (\d+)/(\d+) \{|(\})|<([^<>]+)>(\d+)(\.*)|(?<![\\a-zA-Z])([a-g](?:ss|ff|f|s)?[,']*|r|s|R)(\d+)(\.*)")
def load(path):
    s=importlib.util.spec_from_file_location('piece',path); M=importlib.util.module_from_spec(s); s.loader.exec_module(M)
    num,den=map(int,M.TIME.split('/')); M.LEN=F(4*num,den); M.S={}; M.ERR=[]
    for p,bars in M.P.items():
        if p not in ORDER: M.ERR.append(f'{p}: unknown part'); continue
        if len(bars)!=M.BARS: M.ERR.append(f'{p}: {len(bars)} bars, should be {M.BARS}')
        out=[]
        for b in bars: out.append(out[-1] if b.strip()=='%' and out else b)
        M.S[p]=out
    return M
def pitch(t):
    m=re.fullmatch(r"([a-g])(ss|ff|f|s)?([,']*)",t)
    if not m: raise ValueError('cannot read pitch '+t)
    return 12*(4+m[3].count("'")-m[3].count(','))+STEP[m[1]]+ACC[m[2] or '']
def mask(s):
    b=lambda m:' '*len(m[0])
    s=re.sub(r"[_^]?\\markup\s*\{(?:[^{}]|\{[^{}]*\})*\}",b,s); return re.sub(r"\\(?:acciaccatura|appoggiatura|grace) (?:\{[^{}]*\}|[a-g][a-z]*[,']*\d*\.*)",b,s)
def events(s):
    "-> [(start,length,[midi],tied,position,articulation text)] in quarters"
    if s.strip()=='R': return []
    s=re.sub(MARK,lambda m:' '*len(m[0]),mask(s)); out=[];t=F(0);k=F(1);ms=list(TOK.finditer(s))
    for i,m in enumerate(ms):
        if m[1]: k=F(int(m[2]),int(m[1])); continue
        if m[3]: k=F(1); continue
        num,dots=(m[5],m[6]) if m[4] else (m[8],m[9]); d=F(4,int(num))*(2-F(1,2**len(dots)))*k
        ps=m[4].split() if m[4] else ([] if m[7] in 'rsR' else [m[7]]); tail=s[m.end():ms[i+1].start() if i+1<len(ms) else None]
        out.append((t,d,[pitch(p) for p in ps],'~' in tail,m.start(),tail)); t+=d
    return out
def leftovers(s):
    s=re.sub(MARK,' ',mask(s)); s=TOK.sub(' ',s); s=re.sub(r"-[.>^_!-]|[()~\[\]|]",' ',s); return s.split()
def all_notes(M,parts=None):
    return [(b,t,d,m+SHIFT.get(p,0),p,tie) for p in (parts or M.S) if p not in UNP for b,s in enumerate(M.S[p],1) for t,d,ns,tie,_,_ in events(s) for m in ns]
nm=lambda m:N[m%12]+str(m//12-1); bt=lambda t:f'{float(t)*2+1:g}'
def check(M):
    fail=list(M.ERR);rem=[]
    for p,bars in M.S.items():
        r=RNG.get(p) or RNG.get(p[:2]); run=F(0); pend=set()
        for b,s in enumerate(bars,1):
            if s.strip()=='R':
                if pend: fail.append(f'{p} {b}: tie leads into silence'); pend=set()
                run=0; continue
            try: e=events(s)
            except Exception as x: fail.append(f'{p} {b}: {x}'); continue
            if leftovers(s): fail.append(f'{p} {b}: cannot read {leftovers(s)}')
            if sum(x[1] for x in e)!=M.LEN: fail.append(f'{p} {b}: lasts {float(sum(x[1] for x in e))} quarters, should be {float(M.LEN)}')
            for t,d,ns,tie,_,_ in e:
                if pend and not pend<=set(ns): fail.append(f'{p} {b}: tie leads nowhere ({[nm(x) for x in pend-set(ns)]})')
                pend=set(ns) if tie else set()
                if len(ns)>1 and p not in UNP and not re.match('v|cb',p): fail.append(f'{p} {b}: two notes for one player')
                for m in ns:
                    x=m+SHIFT.get(p,0)
                    if p not in UNP and not r[0]<=x<=r[1]: fail.append(f'{p} {b}: {nm(x)} out of range')
                if ns: run+=d
                else: run=F(0)
                if run*60/M.TEMPO/{'4.':F(3,2),'4':1,'2':2,'2.':3,'8':F(1,2)}[M.BEAT]>9 and re.match('picc|fl|ob|cl|fg|hn|t[bpu]',p) and (p,'breath') not in rem: rem.append((p,'breath'))
        for q in (p+'pz',):
            if q in M.S:
                on=sorted([(b*M.LEN+t,t+0,d,z) for z in(p,q) for b,t,d,_,_,_ in all_notes(M,[z])])
                for x,y in zip(on,on[1:]):
                    if x[3]!=y[3] and y[0]-x[0]-x[2]<F(1,2): fail.append(f'{p} {int(y[0]//M.LEN)}: no time to change between bow and pizzicato')
    rem=[f'{r[0]}: over 9 seconds without a rest' for r in rem]
    A=all_notes(M)
    for b in range(1,M.BARS+1):
        ts=sorted({t for bb,t,*_ in A if bb==b})
        for t in ts:
            z=sorted({(m,p) for bb,t0,d,m,p,_ in A if bb==b and t0<=t<t0+d}); struck={(m,p) for bb,t0,d,m,p,_ in A if bb==b and t0==t}
            for i,(m,p) in enumerate(z):
                for m2,p2 in z[i+1:]:
                    if m2-m==1 and ((m,p) in struck or (m2,p2) in struck): rem.append(f'bar {b} eighth {bt(t)}: semitone rub {nm(m)} {p} against {nm(m2)} {p2}')
    print('FAILURES',len(fail),*fail,sep='\n'); print('REMARKS (explain or fix)',len(rem),*rem[:60],sep='\n'); return not fail
def harmony(M):
    A=all_notes(M); beat={'4.':F(3,2),'4':F(1),'2':F(2),'2.':F(3),'8':F(1,2)}[M.BEAT]
    print('Top line, bass and all pitches sounding within each beat')
    for b in range(1,M.BARS+1):
        o=[]; t=F(0)
        while t<M.LEN:
            z=[m for bb,t0,d,m,p,_ in A if bb==b and t0<t+beat and t0+d>t]; o.append(f'bass {nm(min(z))} top {nm(max(z))} {{{" ".join(N[i] for i in sorted({m%12 for m in z}))}}}' if z else 'silence'); t+=beat
        print(b,' | '.join(o))
def engrave(M,out):
    keep=[p for p in ORDER if p in M.S and any(s.strip()!='R' for s in M.S[p])]; rows=''
    fams=[('W','picc fl1 fl2 ob1 ob2 cl1 cl2 fg1 fg2'),('B','hn1 hn2 hn3 hn4 tp1 tp2 tb1 tb2 tb3 tu'),('P','timp tri cym bd'),('S','vn1 vn1pz vn2 vn2pz va vapz vc vcpz cb cbpz')]
    num=M.LEN; rest='s'+str((M.LEN/4).denominator)+'*'+str((M.LEN/4).numerator); full=f'R1*{(M.LEN/4).numerator}/{(M.LEN/4).denominator}'
    for f,ps in fams:
        r=''
        for p in ps.split():
            if p not in keep: continue
            clef='bass' if re.match('fg|tb|tu|timp|vc|cb',p) else 'alto' if p[:2]=='va' else 'treble'
            name=dict(picc='Picc.',timp='Timp.',tri='Tri.',cym='Cym.',bd='B.D.',tu='Tuba',cb='Cb.',va='Vla.',vc='Vc.').get(p.replace('pz','')) or dict(fl='Fl.',ob='Ob.',cl='Cl.',fg='Bn.',hn='Hn.',tp='Tpt.',tb='Tbn.',vn='Vn.')[p[:2]]+' '+p[2]
            key=M.KEY if p not in UNP else 'c \\major'; label=name+(' pizz.' if p.endswith('pz') else '')
            body='\n'.join((full if s.strip()=='R' else s)+f' | %{i}' for i,s in enumerate(M.S[p],1))
            r+=f'\\new Staff \\with {{ instrumentName="{label}" shortInstrumentName="{name}" }} {{ \\clef {clef} \\key {key} \\time {M.TIME} \\tempo {M.BEAT} = {M.TEMPO}\n'+body+'\n\\bar "|." }\n'
        if r: rows+='\\new StaffGroup << '+r+'>>\n'
    q=lambda s:s.replace('\\','\\\\').replace('"',"'")
    open(out+'.ly','w').write('\\version "2.26.0"\n\\language "english"\n#(set-global-staff-size 14)\n\\header { title="'+q(M.TITLE)+'" subtitle="Sounding pitch (C score)" tagline=##f }\n\\paper { #(set-paper-size "a3") indent=20\\mm short-indent=14\\mm }\n\\score { << '+rows+' >> \\layout { \\context { \\Score \\override BarNumber.break-visibility=##(#f #t #t) barNumberVisibility=#all-bar-numbers-visible } \\context { \\Staff \\RemoveEmptyStaves } } }\n')
    L=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../tools/lilypond/bin/lilypond')
    r=subprocess.run([L,'--png','-dresolution=110','-o',out,out+'.ly'],capture_output=True,text=True); bad=[l for l in r.stderr.splitlines() if re.search('warning|error',l)]
    print('\n'.join(bad[:20]) or 'engraved '+out)
if __name__=='__main__':
    if len(sys.argv)<3: sys.exit(__doc__)
    M=load(sys.argv[2]); c=sys.argv[1]
    if c=='check': sys.exit(not check(M))
    if c=='harmony': harmony(M)
    if c=='engrave': engrave(M,sys.argv[3] if len(sys.argv)>3 else sys.argv[2][:-3])
