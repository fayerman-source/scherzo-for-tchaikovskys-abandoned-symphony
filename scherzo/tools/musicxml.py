#!/usr/bin/env python3
"""Write a piece (see score.py) as MusicXML, so that a notation program can play it with its own sounds.
usage: python3 tools/musicxml.py X.py out.musicxml
Sounding pitch throughout (contrabass and piccolo with their octave transposition). A pizzicato part is folded into its bowed part,
bar by bar, with pizz. / arco. Grace notes and text marks are left out, as in the player."""
import sys,re,os
from fractions import Fraction as F
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import score
DIV=10080
# part: (name, short name, instrument sound id, clef sign, clef line, octave transposition)
def wind(n,ab,snd,cl=('G',2),oc=0): return lambda i:(f'{n} {i}' if i else n,f'{ab} {i}' if i else ab,snd,cl[0],cl[1],oc)
KIND=dict(picc=wind('Piccolo','Picc.','wind.flutes.flute.piccolo',oc=1),fl=wind('Flute','Fl.','wind.flutes.flute'),ob=wind('Oboe','Ob.','wind.reed.oboe'),
 cl=wind('B♭ Clarinet','B♭ Cl.','wind.reed.clarinet'),fg=wind('Bassoon','Bsn.','wind.reed.bassoon',('F',4)),hn=wind('Horn in F','F Hn.','brass.french-horn'),
 tp=wind('Trumpet','Tpt.','brass.trumpet'),tb=wind('Trombone','Tbn.','brass.trombone',('F',4)),tu=wind('Tuba','Tba.','brass.tuba',('F',4)),
 timp=wind('Timpani','Timp.','drum.timpani',('F',4)))
STR=dict(vn1=('Violins 1','Vlns. 1','strings.violin','G',2,0),vn2=('Violins 2','Vlns. 2','strings.violin','G',2,0),va=('Violas','Vlas.','strings.viola','C',3,0),
 vc=('Violoncellos','Vcs.','strings.cello','F',4,0),cb=('Contrabasses','Cbs.','strings.contrabass','F',4,-1))
# unpitched: (name, short, sound id, MIDI percussion key + 1); a bar marked tr is played as a roll (kettledrums too)
UNPITCHED=dict(tri=('Triangle','Tri.','metal.triangle',82),cym=('Cymbals','Cym.','metal.cymbal.crash',50),bd=('Bass Drum','B. D.','drum.bass-drum',37))
def info(p):
    if p in UNPITCHED: n,ab,snd,_=UNPITCHED[p]; return (n,ab,snd,'percussion',2,0)
    if p in STR: return STR[p]
    m=re.fullmatch(r'([a-z]+?)(\d?)',p); return KIND[m[1]](m[2])
TYPE={1:'whole',2:'half',4:'quarter',8:'eighth',16:'16th',32:'32nd',64:'64th'}
ART={'-.':'staccato','->':'accent','--':'tenuto','-^':'strong-accent','-!':'staccatissimo','-_':'detached-legato'}
FIFTHS={'c':0,'g':1,'d':2,'a':3,'e':4,'b':5,'fs':6,'f':-1,'bf':-2,'ef':-3,'af':-4,'df':-5,'gf':-6}
def key_fifths(k):
    t,mode=k.replace('\\','').split(); return FIFTHS[t]-(3 if mode=='minor' else 0),mode
def tokens(s):
    """-> [(nominal number, dots, tuplet (actual,normal) or None, [pitch names], tail text, position)]"""
    s2=re.sub(score.MARK,lambda m:' '*len(m[0]),score.mask(s)); out=[];tup=None;ms=list(score.TOK.finditer(s2))
    for i,m in enumerate(ms):
        if m[1]: tup=(int(m[1]),int(m[2])); continue
        if m[3]: tup=None; continue
        num,dots=(m[5],m[6]) if m[4] else (m[8],m[9]); ps=m[4].split() if m[4] else ([] if m[7] in 'rsR' else [m[7]])
        out.append((int(num),len(dots),tup,ps,s2[m.end():ms[i+1].start() if i+1<len(ms) else None],m.start()))
    return out
def pitch_xml(t):
    m=re.fullmatch(r"([a-g])(ss|ff|f|s)?([,']*)",t); alt=score.ACC[m[2] or '']; o=3+m[3].count("'")-m[3].count(',')
    return f'<pitch><step>{m[1].upper()}</step>'+(f'<alter>{alt}</alter>' if alt else '')+f'<octave>{o}</octave></pitch>'
def part_xml(M,p,pid):
    name,ab,snd,cs,cline,oc=info(p); pz=M.S.get(p+'pz'); num,den=map(int,M.TIME.split('/')); fifths,mode=key_fifths(M.KEY)
    has=lambda s:s.strip()!='R' and any(t[3] for t in tokens(s))
    out=[f'<part id="{pid}">']; pizz=False; slur=0; wedge=False; pend=set()
    for b in range(M.BARS):
        s=M.S[p][b]; want=False
        if pz and has(pz[b]) and not has(s): s=pz[b]; want=True
        x=[f'<measure number="{b+1}">']
        if b==0:
            x.append(f'<attributes><divisions>{DIV}</divisions><key><fifths>{fifths}</fifths><mode>{mode}</mode></key><time><beats>{num}</beats><beat-type>{den}</beat-type></time>'
                     f'<clef><sign>{cs}</sign><line>{cline}</line></clef>'+(f'<transpose><diatonic>0</diatonic><chromatic>0</chromatic><octave-change>{oc}</octave-change></transpose>' if oc else '')+'</attributes>')
        tp=getattr(M,'TEMPI',{}).get(b+1,M.TEMPO if b==0 else None)
        if tp:
            bu={'4.':('quarter',1),'4':('quarter',0),'2':('half',0),'2.':('half',1),'8':('eighth',0)}[M.BEAT]; q=tp*{'4.':1.5,'4':1,'2':2,'2.':3,'8':.5}[M.BEAT]
            x.append(f'<direction placement="above"><direction-type><metronome><beat-unit>{bu[0]}</beat-unit>{"<beat-unit-dot/>"*bu[1]}<per-minute>{tp}</per-minute></metronome></direction-type><sound tempo="{q:g}"/></direction>')
        if s.strip()=='R' or not has(s):
            x.append(f'<note><rest measure="yes"/><duration>{int(M.LEN*DIV)}</duration><voice>1</voice></note></measure>'); out.append(''.join(x)); pend=set(); continue
        if want!=pizz:
            pizz=want; x.append(f'<direction placement="above"><direction-type><words>{"pizz." if pizz else "arco"}</words></direction-type><sound pizzicato="{"yes" if pizz else "no"}"/></direction>')
        toks=tokens(s); clean=score.mask(s); marks={}; roll=(p in UNPITCHED or p=='timp') and bool(re.search(r'markup\s*\{\s*tr\s*\}',s))
        for m in score.MARK.finditer(clean):
            i=max([j for j,t in enumerate(toks) if t[5]<=m.start()],default=0); marks.setdefault(i,[]).append(m[1])
        for i,(n,dots,tup,ps,tail,_) in enumerate(toks):
            for k in marks.get(i,[]):
                if k not in('cresc','dim'):
                    if wedge: x.append('<direction><direction-type><wedge type="stop"/></direction-type></direction>'); wedge=False
                if k in('<','>'): x.append(f'<direction placement="below"><direction-type><wedge type="{"crescendo" if k=="<" else "diminuendo"}"/></direction-type></direction>'); wedge=True
                elif k in('cresc','dim'): x.append(f'<direction placement="below"><direction-type><words>{k}.</words></direction-type></direction>')
                elif k!='!': x.append(f'<direction placement="below"><direction-type><dynamics><{k}/></dynamics></direction-type></direction>')
            d=F(4,n)*(2-F(1,2**dots))*(F(tup[1],tup[0]) if tup else 1); dur=int(d*DIV); tie='~' in tail
            arts=[ART[a] for a in re.findall(r'-[.>^_!-]',tail) if a in ART]; op=tail.count('('); cl=tail.count(')')
            for j,pn in enumerate(ps or [None]):
                nt=['<note>']
                if j: nt.append('<chord/>')
                nt.append(('<unpitched><display-step>E</display-step><display-octave>4</display-octave></unpitched>' if p in UNPITCHED else pitch_xml(pn)) if pn else '<rest/>'); nt.append(f'<duration>{dur}</duration>')
                stop=pn is not None and score.pitch(pn) in pend
                if stop: nt.append('<tie type="stop"/>')
                if pn and tie: nt.append('<tie type="start"/>')
                nt.append(f'<voice>1</voice><type>{TYPE[n]}</type>'+'<dot/>'*dots)
                if tup: nt.append(f'<time-modification><actual-notes>{tup[0]}</actual-notes><normal-notes>{tup[1]}</normal-notes></time-modification>')
                no=[]
                if stop: no.append('<tied type="stop"/>')
                if pn and tie: no.append('<tied type="start"/>')
                if pn and not j:
                    for _ in range(cl):
                        if slur: no.append(f'<slur type="stop" number="{slur}"/>'); slur-=1
                    for _ in range(op): slur+=1; no.append(f'<slur type="start" number="{slur}"/>')
                    if roll: no.append('<ornaments><tremolo type="single">3</tremolo></ornaments>')
                    if arts: no.append('<articulations>'+''.join(f'<{a}/>' for a in arts)+'</articulations>')
                if no: nt.append('<notations>'+''.join(no)+'</notations>')
                nt.append('</note>'); x.append(''.join(nt))
            pend={score.pitch(pn) for pn in ps} if tie else set()
        x.append('</measure>'); out.append(''.join(x))
    out.append('</part>'); return '\n'.join(out)
def main(src,dst):
    M=score.load(src); parts=[p for p in score.ORDER if p in M.S and not p.endswith('pz')]
    for p in list(M.S):
        if p.endswith('pz') and p[:-2] not in M.S: raise SystemExit(p+': pizzicato part without its bowed part')
    pl=[];body=[]
    for i,p in enumerate(parts,1):
        name,ab,snd,*_=info(p); pid=f'P{i}'
        pl.append(f'<score-part id="{pid}"><part-name>{name}</part-name><part-abbreviation>{ab}</part-abbreviation><score-instrument id="{pid}-I1"><instrument-name>{name}</instrument-name><instrument-sound>{snd}</instrument-sound>'
                  +('<ensemble/>' if p in STR else '<solo/>')+'</score-instrument>'+(f'<midi-instrument id="{pid}-I1"><midi-channel>10</midi-channel><midi-unpitched>{UNPITCHED[p][3]}</midi-unpitched></midi-instrument>' if p in UNPITCHED else '')+'</score-part>')
        body.append(part_xml(M,p,pid))
    open(dst,'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">\n'
        f'<score-partwise version="4.0"><work><work-title>{M.TITLE}</work-title></work><part-list>'+'\n'.join(pl)+'</part-list>\n'+'\n'.join(body)+'\n</score-partwise>\n')
    print(dst,len(parts),'parts',M.BARS,'bars')
if __name__=='__main__': main(*sys.argv[1:3])
