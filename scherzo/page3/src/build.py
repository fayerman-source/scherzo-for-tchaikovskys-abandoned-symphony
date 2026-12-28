#!/usr/bin/env python3
"""python3 build.py <scratch folder>  ->  ../index.html : one file, works offline (score, sound and fonts inside).
Page 3: the whole scherzo in three views. Watch (a plan of the orchestra), Listen (every note as a line), Read (the full score, as on page 2).
Engraves the whole scherzo (N8, 217 bars) as one long line, reads where each bar begins from the engraving, cuts the line into
tiles of equal height, and refuses to build if a quotation or a bar of notes on the page is not in the file it names.
Watch and Listen are drawn from the notes of the piece file only; the build counts them again in the finished page and refuses if they differ."""
import sys,os,re,json,base64,html,subprocess,io,math
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..'); W=sys.argv[1]; os.makedirs(W,exist_ok=True)
sys.path.insert(0,HERE); sys.path.insert(0,ROOT+'/scherzo/tools'); import content as D, score
from PIL import Image
Image.MAX_IMAGE_PIXELS=None                       # the strip is our own picture, and long
LILY=ROOT+'/tools/lilypond/bin/lilypond'; PIECE=ROOT+'/scherzo/section7/N8.py'; SOUND=ROOT+'/scherzo/whole/sound/Scherzo, whole, draft 1, VSCO samples, top notes mended.mp3'; TIMES=ROOT+'/scherzo/whole/sound/draft-1-times.json'
SOUND6=ROOT+'/scherzo/whole/sound/Scherzo, whole, draft 1, Berlin Free Orchestra, turned round the podium, for headphones.mp3'   # the Berlin recording, directions only (tools/podium_hall.py)
SOUND5=ROOT+'/scherzo/whole/sound/Scherzo, whole, draft 1, BBC Symphony Orchestra Discover, turned round the podium, for headphones.mp3'   # the BBC recording, directions only (tools/podium_hall.py)
SOUND4=ROOT+'/scherzo/whole/sound/Scherzo, whole, draft 1, Berlin Free Orchestra.mp3'   # and through a third (tools/inhall.py)
SOUND3=ROOT+'/scherzo/whole/sound/Scherzo, whole, draft 1, BBC Symphony Orchestra Discover.mp3'   # the same notes and bar times through another sample library (tools/inhall.py)
SOUND2=ROOT+'/scherzo/whole/sound/Scherzo, whole, draft 1, VSCO samples, from the podium, for headphones, top notes mended.mp3'   # the same notes and bar times, heard from the conductor's place
TILE=2048; LAP=2                                  # tile width in pixels of the engraving; each tile also carries the first LAP columns of the next, so no seam can open
e=lambda s:html.escape(s,quote=True); b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def show(s): return re.sub(r'\*+','',s)          # the record is in Markdown; the page shows the words without the asterisks
# ---------- 1. the record must hold what the page says ----------
def must(phrase,f):
    t=open(f'{ROOT}/{f}',encoding='utf-8').read()
    if phrase not in t: raise SystemExit(f'NOT IN THE RECORD: {f}: {phrase[:90]}')
def txt(s):
    "plain text; a short quotation marked with content.Q is checked against its file and shown as a quotation"
    def q(m):
        ph,f=html.unescape(m[1]),html.unescape(m[2]); must(ph,f); return f'<q data-proof="{e(ph)}" data-file="{e(f)}">{e(show(ph))}</q>'
    out=re.sub('\x01(.*?)\x02(.*?)\x03',q,e(s)); assert '\x01' not in out and '\x02' not in out; return out
REC={}
sys.path.insert(0,ROOT+'/build'); import public_candidate as PUB
def cite(f,phrase):
    "the file goes into the page, so the reader can open it; of the decision log only the one entry, with private names replaced by roles as in the public edition"
    t=open(f'{ROOT}/{f}',encoding='utf-8').read(); key=f
    if f=='build/DECISIONS.md':
        t=next(l for l in t.split('\n') if phrase in l); key=f+', entry of '+t[2:12]+', "'+re.sub(r'^- [\d-]+[^.]*\. ','',t)[:28].strip()+'..."'
        for a,b in PUB.REPL: t=re.sub(a,b,t)
        t='(One entry of the decision log; private names replaced by roles.)\n\n'+t
    assert phrase in t and not PUB.FORBID.search(t.replace('README.md','')),(f,PUB.FORBID.search(t))
    assert REC.get(key,t)==t; REC[key]=t; return f'<button class="src" data-f="{e(key)}" data-p="{e(phrase)}">{e(key)}</button>'
PIECES={}
def bar(f,p,b):
    if f not in PIECES: PIECES[f]=score.load(f'{ROOT}/{f}')
    return PIECES[f].S[p][b-1]
for c in D.CASES:
    for s in c['steps']:
        if 'quote' in s: must(*s['quote'])
        if 'scan' in s:
            f,n,ph=s['scan']; L=open(f'{ROOT}/{f}',encoding='utf-8',errors='replace').read().split('\n')
            if ph not in ' '.join(L[n-3:n+2]): raise SystemExit(f'scan line {n} of {f} does not hold: {ph}')
        for lab,p,f,b,t,_ in s.get('notes',[]):
            if bar(f,p,b).strip()!=t: raise SystemExit(f'{f} {p} bar {b} is {bar(f,p,b)!r}, the page says {t!r}')
for f,p,b,t in D.FACTS:
    if bar(f,p,b).strip()!=t: raise SystemExit(f'{f} {p} bar {b} is {bar(f,p,b)!r}, the page relies on {t!r}')
for v in D.VOTES: must(*v[4])
for m in D.MISTAKES: must(*m[1])
for t,pf in D.KEY:
    if pf: must(*pf)
for x in D.SECTIONS_PROOF+D.LIMITS_PROOF: must(*x)
must(*D.PLAN_PROOF); must(D.GOAL.split('. ')[0], 'README.md'); assert D.GOAL in open(ROOT+'/README.md').read().replace('> ','')
# ---------- 2. engrave the whole scherzo as one line ----------
M=score.load(PIECE); assert M.BARS==217 and all(1<=b<=M.BARS for b,_ in D.SECTIONS) and all(1<=c['bars'][0]<=c['bars'][1]<=M.BARS for c in D.CASES)
def fold(M):
    "for the page only: a pizzicato line is shown on its bowed staff, marked pizz. and arco, where the two never play in the same bar"
    has=lambda s:s.strip()!='R' and any(x[2] for x in score.events(s))
    for pz in [p for p in M.S if p.endswith('pz')]:
        a=pz[:-2]
        if a not in M.S or any(has(M.S[a][b]) and has(M.S[pz][b]) for b in range(M.BARS)): continue
        out=[];state=False
        for b in range(M.BARS):
            s=M.S[a][b]; want=state
            if has(M.S[pz][b]): s=M.S[pz][b]; want=True
            elif has(s): want=False
            if want!=state and has(s):
                m=next(m for m in score.TOK.finditer(score.mask(s)) if (m[4] or (m[7] and m[7] not in 'rsR'))); s=s[:m.end()]+('^\\markup{ \\italic pizz. }' if want else '^\\markup{ \\italic arco }')+s[m.end():]; state=want
            out.append(s)
        M.S[a]=out; del M.S[pz]
if not os.path.exists(W+'/full.ly') or os.path.getmtime(W+'/full.ly')<os.path.getmtime(PIECE):
    E0=score.load(PIECE); fold(E0); score.engrave(E0,W+'/full')
t=open(W+'/full.ly').read(); t=re.sub(r'\\header \{[^}]*\}','\\\\header { tagline=##f }',t)
a='\\paper { #(set-paper-size "a3") indent=20\\mm short-indent=14\\mm }'; assert a in t
t=t.replace(a,'#(set! paper-alist (cons \'("strip" . (cons (* 4400 mm) (* 560 mm))) paper-alist))\n\\paper { #(set-paper-size "strip") indent=16\\mm ragged-right=##t top-margin=4\\mm bottom-margin=4\\mm left-margin=4\\mm right-margin=4\\mm }')
i=t.rfind('\\layout {'); t=t[:i]+t[i:].replace('\\context { \\Score','\\context { \\Score \\override NonMusicalPaperColumn.line-break-permission = ##f \\override BarNumber.font-size = #1 ',1)
if not os.path.exists(W+'/strip.png') or not os.path.exists(W+'/strip.svg') or open(W+'/strip.ly').read()!=t:
    open(W+'/strip.ly','w').write(t)
    for fmt in (['--svg'],['--png','-dresolution=150']):
        r=subprocess.run([LILY,*fmt,'-o',W+'/strip',W+'/strip.ly'],capture_output=True,text=True)
        if r.returncode: raise SystemExit(r.stderr[-800:])
svg=open(W+'/strip.svg').read(); vb=[float(x) for x in re.search(r'viewBox="([^"]+)"',svg)[1].split()]
found=[(int(n),float(x)) for x,y,n in re.findall(r'<g transform="translate\(([-\d.]+), ([-\d.]+)\)"[^>]*>\s*<text[^>]*>\s*<tspan>(\d+)</tspan>',svg) if float(y)<14]
nums=dict(found); assert len(found)==M.BARS and sorted(nums)==list(range(1,M.BARS+1)),sorted(nums)      # one printed number for every bar
rects=[(round(float(x),2),float(h)) for x,h in re.findall(r'<g transform="translate\(([-\d.]+), [-\d.]+\)">\s*<rect x="[-\d.]+" y="[-\d.]+" width="0\.\d+" height="([\d.]+)"',svg)]
count={}
for x,h in rects:
    if 4.0<h<4.2: count[x]=count.get(x,0)+1          # a bar line crosses every staff, each staff four spaces high; a stem does not stand at one place on twenty staves
lines=sorted(x for x,n in count.items() if n>=20); assert len(lines)==M.BARS+1,len(lines)                   # 216 inner bar lines and the double one at the end
assert all(abs(lines[b-2]-nums[b])<.5 for b in range(2,M.BARS+1))                                           # each printed bar number stands at the bar line that opens its bar
end=lines[-1]; assert end<vb[2]*.97,(end,vb)                                                               # the line was not squeezed to fit the paper
X=[nums[b]+2.25 for b in range(1,M.BARS+1)]; X[0]=nums[1]+11; X.append(end)   # a bar's first note stands a little right of its bar line; bar 1 begins after the time signature
assert all(X[i]<X[i+1] for i in range(M.BARS)),X
im=Image.open(W+'/strip.png').convert('L'); bb=im.point(lambda v:255 if v<200 else 0).getbbox(); top=max(0,bb[1]-14); bot=min(im.height,bb[3]+14)
full_w=im.width; right=min(im.width,bb[2]+24); im=im.crop((0,top,right,bot)).point([(v+8)//17 for v in range(256)]).convert('P'); im.putpalette([c for g in range(16) for c in (g*17,)*3]+[0]*720)       # sixteen even greys, white stays white; one palette for the whole line, so the tiles agree
def png(x):
    buf=io.BytesIO(); x.save(buf,'PNG',optimize=True); return base64.b64encode(buf.getvalue()).decode()
nw=int((nums[1]-.6)/vb[2]*full_w); NAMES=png(im.crop((0,0,nw,im.height))); NF=nw/im.width
cuts=list(range(0,im.width,TILE))
if im.width-cuts[-1]<TILE//4 and len(cuts)>1: cuts.pop()                                         # no sliver at the end
cuts.append(im.width); TL=[c/im.width for c in cuts]; tiles=''; kb=0
for k in range(len(cuts)-1):
    a,b=cuts[k],min(im.width,cuts[k+1]+LAP); p=png(im.crop((a,0,b,im.height))); kb+=len(p)
    alt='Engraved full score, 217 bars, one long line' if k==0 else ''
    tiles+=f'<img class="tile" data-k="{k}" alt="{alt}" width="{b-a}" height="{im.height}" decoding="async" loading="{"eager" if k==0 else "lazy"}" style="left:{a/im.width*100:.5f}%;width:{(b-a)/im.width*100:.5f}%" src="data:image/png;base64,{p}">'
FX=[round(x/vb[2]*full_w/im.width,6) for x in X]; assert FX[-1]<1
J=json.load(open(TIMES)); BT=[J['bars'][str(b)] for b in range(1,M.BARS+1)]+[J['end']]; assert all(BT[i]<BT[i+1] for i in range(M.BARS))
# ---------- 2b. Watch and Listen: every note of every part, counted from the piece file ----------
Q=24                                              # ticks to the quarter note while counting
FAMILY={'S':'vn1 vn2 va vc cb','W':'picc fl1 fl2 ob1 ob2 cl1 cl2 fg1 fg2','B':'hn1 hn2 hn3 hn4 tp1 tp2 tb1 tb2 tb3 tu','P':'timp tri cym bd'}
desk=lambda p:p[:-2] if p.endswith('pz') else p   # a pizzicato part belongs to the desk of the bowed part
FAM={p:next(f for f,ps in FAMILY.items() if desk(p) in ps.split()) for p in M.S}
def notes(p):
    "-> [[start, length, sounding pitch (0 = no pitch), written notes tied into this one]], in ticks from the beginning; a tie makes one note"
    out=[];held={}
    for b,s in enumerate(M.S[p]):
        for t,d,ns,tie,_,_ in score.events(s):
            a=(b*M.LEN+t)*Q; z=d*Q; assert a.denominator==1 and z.denominator==1,(p,b+1)
            if held and not set(held)<=set(ns): raise SystemExit(f'{p} bar {b+1}: a tie leads nowhere')
            for m in ns:
                if m in held: n=held.pop(m); assert n[0]+n[1]==a,(p,b+1); n[1]+=int(z); n[3]+=1
                else: n=[int(a),int(z),0 if p in score.UNP else m+score.SHIFT.get(p,0),1]; out.append(n)
                if tie: held[m]=n
    if held: raise SystemExit(f'{p}: a tie is left open at the end')
    return sorted(out)
EV={p:notes(p) for p in score.ORDER if p in M.S}; assert set(EV)==set(M.S)
U=math.gcd(*[x for ns in EV.values() for n in ns for x in n[:2]],int(M.LEN*Q)); TPB=int(M.LEN*Q)//U          # the largest tick that still holds every note
EV={p:[[n[0]//U,n[1]//U,n[2]]+([n[3]] if n[3]>1 else []) for n in ns] for p,ns in EV.items()}
def counted(ev,tpb):
    "the page's own note data against score.py, part by part: how many written notes, how long they sound in all, and at which sounding pitches"
    if set(ev)!=set(M.S): raise SystemExit(f'NOT FROM THE NOTE FILE: parts {sorted(set(ev)^set(M.S))}')
    for p in M.S:
        if p in score.UNP: A=[(d,0) for s in M.S[p] for t,d,ns,*_ in score.events(s) for _ in ns]
        else: A=[(d,m) for _,_,d,m,_,_ in score.all_notes(M,[p])]
        k=lambda n:n[3] if len(n)>3 else 1
        if sum(k(n) for n in ev[p])!=len(A): raise SystemExit(f'NOT FROM THE NOTE FILE: {p} has {len(A)} written notes, the page counts {sum(k(n) for n in ev[p])}')
        if sum(n[1] for n in ev[p])*M.LEN!=sum(d for d,_ in A)*tpb: raise SystemExit(f'NOT FROM THE NOTE FILE: {p}: the notes do not last as long as in the file')
        if sorted(m for n in ev[p] for m in [n[2]]*k(n))!=sorted(m for _,m in A): raise SystemExit(f'NOT FROM THE NOTE FILE: {p}: pitches differ')
        if any(n[0]<0 or n[0]+n[1]>M.BARS*tpb or n[1]<=0 for n in ev[p]): raise SystemExit(f'NOT FROM THE NOTE FILE: {p}: a note outside the piece')
counted(EV,TPB)
# the plan of the orchestra: who sits where is ours; who is in it comes from the piece file. String sections are drawn as groups, not as a count of players
CX,CY,KX=250,310,.8
def at(r,a): return CX+KX*r*math.cos(math.radians(a)),CY-r*math.sin(math.radians(a))
def rows(rs,a,b,ns): return [at(r,a+(b-a)*j/(n-1)) for r,n in zip(rs,ns) for j in range(n)]
PLAN=[('Violins I',['vn1'],rows([80,104,128],176,143,[3,4,5]),(150,179,141)),('Violins II',['vn2'],rows([80,104,128],131,99,[3,4,5]),(150,133,97)),
      ('Violas',['va'],rows([80,104,128],87,57,[3,4,4]),(150,90,58)),('Cellos',['vc'],rows([80,104,128],45,20,[3,3,4]),(150,48,16)),('Basses',['cb'],rows([202,226],30,9,[3,3]),(246,33,4)),
      ('Horns',['hn1','hn2','hn3','hn4'],rows([198,222],167,153,[2,2]),(241,178,142)),('Piccolo',['picc'],[at(187,138)],(203,151,127)),('Flutes',['fl1','fl2'],[at(187,123),at(187,115)],(203,131,107)),
      ('Oboes',['ob1','ob2'],[at(187,72),at(187,64)],(203,80,56)),('Clarinets',['cl1','cl2'],[at(231,113),at(231,106)],(247,125,94)),('Bassoons',['fg1','fg2'],[at(231,79),at(231,72)],(247,91,60)),
      ('Percussion',['bd','cym','tri'],[at(272,152),at(272,144.5),at(272,137)],(288,159,129)),('Timpani',['timp'],[at(272,121)],(288,132,110)),('Trumpets',['tp1','tp2'],[at(272,104),at(272,97.5)],(288,113,88)),
      ('Trombones',['tb1','tb2','tb3'],[at(272,83),at(272,76.5),at(272,70)],(288,90,62)),('Tuba',['tu'],[at(272,55)],(288,63,47))]
SHAPE={'timp':'<circle r="8"/>','bd':'<circle r="9.5"/>','cym':'<circle r="7.5"/><circle class="hole" r="1.8"/>','tri':'<path d="M0 -8.5L8 5.5H-8Z" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round"/>'}
ring=lambda r,f:f'<path d="M{CX-KX*r:.1f} {CY}A{KX*r:.1f} {r} 0 0 1 {CX+KX*r:.1f} {CY}V{CY+12}H{CX-KX*r:.1f}Z" fill="{f}"/>'
HALL=ring(304,'#0b4c6e')+ring(260,'#0d5378')+ring(216,'#0e5a80')+ring(167,'#1a7299'); defs=''; seated=[]
for i,(name,want,seats,(lr,la,lb)) in enumerate(PLAN):
    here=[p for p in want if p in M.S or p+'pz' in M.S]                                         # only what the piece file has
    if not here: continue
    group=len(want)==1 and len(seats)>1; (x0,y0),(x1,y1)=at(lr,la),at(lr,lb)
    defs+=f'<path id="q{i}" d="M{x0:.1f} {y0:.1f}A{KX*lr:.1f} {lr} 0 0 1 {x1:.1f} {y1:.1f}"/>'
    HALL+=f'<g class="sec" data-n="{name}" data-f="{FAM[here[0]] if here[0] in FAM else FAM[here[0]+"pz"]}"><text text-anchor="middle"><textPath href="#q{i}" startOffset="50%">{name}<tspan class="pz"> pizz.</tspan></textPath></text>'
    for j,(x,y) in enumerate(seats):
        if group: ps=[p for p in (want[0],want[0]+'pz') if p in M.S]
        elif want[j] in M.S: ps=[want[j]]
        else: continue
        shape=SHAPE.get(ps[0]) or f'<ellipse rx="{6 if group else 7.2}" ry="{4.3 if group else 5.1}" transform="rotate(-24)"/>'
        HALL+=f'<g class="hd" data-p="{" ".join(ps)}" data-f="{FAM[ps[0]]}" transform="translate({x:.1f} {y:.1f})"><g class="z">{shape}</g></g>'
        if not group or j==0: seated+=ps
    HALL+='</g>'
if sorted(seated)!=sorted(M.S): raise SystemExit(f'NOT FROM THE NOTE FILE: the plan seats {sorted(set(seated)^set(M.S))} differently from the piece file')
# the conductor: at the middle of the front edge, facing the players. Drawn so that the plan can be read by somebody who has not sat in a hall, and so that the seat "Conductor's place" can be found
HALL+=f'<g id="cond" transform="translate({CX} {CY-14})"><rect x="-17" y="3" width="34" height="13" rx="2.5"/><circle r="7" cy="-3"/><path d="M-7 -1L-21 -13M7 -1L21 -13"/><text y="-22" text-anchor="middle">Conductor</text></g>'
HALL=f'<svg id="hall" viewBox="0 0 {2*CX} {CY+12}" role="img" aria-label="Plan of the orchestra, seen from above, with the conductor at the front"><defs>{defs}</defs>{HALL}</svg>'
FLAGGED=[[c['id'],i,c['bars'][0],c['bars'][1]] for i,c in enumerate(D.CASES,1) if c['id']!='draft2']
# ---------- 3. the sound, encoded again for the page only (the original is not touched) ----------
MP3=W+'/sound-vsco-128k.mp3'
if not os.path.exists(MP3) or os.path.getmtime(MP3)<os.path.getmtime(SOUND):
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SOUND,'-codec:a','libmp3lame','-b:a','128k','-ac','2','-ar','44100','-map_metadata','-1',MP3],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
MP3B=W+'/sound-podium-128k.mp3'
if not os.path.exists(MP3B) or os.path.getmtime(MP3B)<os.path.getmtime(SOUND2):
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SOUND2,'-codec:a','libmp3lame','-b:a','128k','-ac','2','-ar','44100','-map_metadata','-1',MP3B],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
MP3C=W+'/sound-bbc-128k.mp3'
if not os.path.exists(MP3C) or os.path.getmtime(MP3C)<os.path.getmtime(SOUND3):
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SOUND3,'-codec:a','libmp3lame','-b:a','128k','-ac','2','-ar','44100','-map_metadata','-1',MP3C],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
MP3D=W+'/sound-berlin-128k.mp3'
if not os.path.exists(MP3D) or os.path.getmtime(MP3D)<os.path.getmtime(SOUND4):
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SOUND4,'-codec:a','libmp3lame','-b:a','128k','-ac','2','-ar','44100','-map_metadata','-1',MP3D],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
MP3F=W+'/sound-berlin-podium-128k.mp3'
if not os.path.exists(MP3F) or os.path.getmtime(MP3F)<os.path.getmtime(SOUND6):
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SOUND6,'-codec:a','libmp3lame','-b:a','128k','-ac','2','-ar','44100','-map_metadata','-1',MP3F],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
MP3E=W+'/sound-bbc-podium-128k.mp3'
if not os.path.exists(MP3E) or os.path.getmtime(MP3E)<os.path.getmtime(SOUND5):
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SOUND5,'-codec:a','libmp3lame','-b:a','128k','-ac','2','-ar','44100','-map_metadata','-1',MP3E],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-800:])
# ---------- 4. the page ----------
import barpic
def eng(f,p,b,lab,t):
    "the bar engraved: the same text that stands under it, through LilyPond, with the clef, key and time the full score gives the part"
    d,w,h=barpic.pic(LILY,W,ROOT+'/'+f,p,t); return f'<img class="eng" alt="{e(lab)}, in notation" width="{round(w*.5)}" height="{round(h*.5)}" src="data:image/png;base64,{base64.b64encode(d).decode()}">'
def step(s):
    o=f'<li class="st"><div class="k">{e(s["k"])}</div><div class="b"><h4>{e(s["h"])}</h4>'
    if 'quote' in s:
        q,f=s['quote']; ru=' lang="ru"' if s.get('ru') else ''; o+=f'<blockquote{ru} data-proof="{e(q)}" data-file="{e(f)}">{e(show(q))}</blockquote>{cite(f,q)}'
    if 'notes' in s:
        o+='<table class="nt">'+''.join(f'<tr data-file="{e(f)}" data-part="{p}" data-bar="{b}"><th>{e(lab)}</th><td>{eng(f,p,b,lab,t)}<code>{e(t)}</code></td><td>{e(say)}</td></tr>' for lab,p,f,b,t,say in s['notes'])+'</table>'
    o+=f'<p>{txt(s["t"])}</p>'
    if 'img' in s: o+=f'<figure><img alt="{e(s["cap"])}" loading="lazy" src="data:image/png;base64,{b64(ROOT+"/"+s["img"])}"><figcaption>{e(s["cap"])}</figcaption></figure>'
    return o+'</div></li>'
cases=''.join(f'<article class="case" id="case-{c["id"]}" data-a="{c["bars"][0]}" data-b="{c["bars"][1]}" hidden><h3>{e(c["title"])}</h3><p class="lead">{txt(c["line"])}</p>'
              f'<p class="act"><button class="pb" data-a="{c["bars"][0]}" data-b="{c["bars"][1]}">{e(c.get("play") or "Play bars %d to %d"%c["bars"])}</button></p><ol class="steps">{"".join(step(s) for s in c["steps"])}</ol></article>' for c in D.CASES)
WHY=['A historical source followed to a single note','A joke that was there on paper and could not be heard','A likeness to another piece, caught against the printed score','The one round where the court split, 5 to 4','A fault our own script missed']   # why each of the five was chosen, shown on its tab
assert len(WHY)==len(D.CASES)
tabs=''.join(f'<button role="tab" data-case="{c["id"]}" aria-selected="false"><b>{i}</b><span>{e(c["title"].split(":")[0])}</span><small>{e(c["who"])}</small><i>{e(WHY[i-1])}</i></button>' for i,c in enumerate(D.CASES,1))
span=lambda c:f'left:{FX[c["bars"][0]-1]*100:.4f}%;width:{(FX[c["bars"][1]]-FX[c["bars"][0]-1])*100:.4f}%'
flags=''.join(f'<button class="flag" data-case="{c["id"]}" aria-label="Case {i}" style="{span(c)}"><span>{i}</span></button>' for i,c in enumerate(D.CASES,1) if c['id']!='draft2')
flags+=''.join(f'<i class="tint" style="{span(c)}"></i>' for c in D.CASES if c['id']!='draft2')
tf=lambda b:(BT[b-1]-BT[0])/(BT[-1]-BT[0])*100                                                   # where a bar begins, in hundredths of the playing time
secs=''.join(f'<button data-bar="{b}">{e(n)}<small>bar {b}</small></button>' for b,n in D.SECTIONS)
nxt=[b for b,_ in D.SECTIONS[1:]]+[M.BARS+1]
smap=''.join(f'<i style="left:{tf(b):.3f}%;width:{tf(n)-tf(b):.3f}%"></i>' for (b,_),n in zip(D.SECTIONS,nxt))
smap+=''.join(f'<b style="left:{tf(c["bars"][0]):.3f}%;width:{tf(c["bars"][1]+1)-tf(c["bars"][0]):.3f}%"></b>' for c in D.CASES if c['id']!='draft2')
votes=''.join(f'<tr data-proof="{e(p)}" data-file="{e(f)}"><th>{e(r)}</th><td>{e(w)}</td><td><b>{e(res)}</b></td><td>{txt(n)}{cite(f,p)}</td></tr>' for r,w,res,n,(p,f) in D.VOTES)
mist=''.join(f'<li data-proof="{e(p)}" data-file="{e(f)}">{txt(t)}{cite(f,p)}</li>' for t,(p,f) in D.MISTAKES)
lim=''.join(f'<li>{txt(t)}</li>' for t in D.LIMITS)
key=''.join((f'<li data-proof="{e(pf[0])}" data-file="{e(pf[1])}">{txt(t)}{cite(pf[1],pf[0])}</li>' if pf else f'<li>{txt(t)}</li>') for t,pf in D.KEY)
face=lambda fam,f,w,st='normal':f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b64(HERE+'/fonts/'+f+'.woff2')}) format('woff2');font-weight:{w};font-style:{st};font-display:swap}}"
h=open(HERE+'/page.html').read()
put={'/*FONTS*/':face('Sofia','sofia','400 800')+face('Sofia Condensed','sofia-xc','500 900')+face('Display','display-italic','400','italic'),'<!--CASES-->':cases,'<!--TABS-->':tabs,'<!--FLAGS-->':flags,'<!--SECS-->':secs,'<!--MAP-->':smap,
     '<!--HALL-->':HALL,'<!--VOTES-->':votes,'<!--MISTAKES-->':mist,'<!--LIMITS-->':lim,'<!--KEY-->':key,'N_MIST':str(len(D.MISTAKES)),'N_LIM':str(len(D.LIMITS)),'<!--GOAL-->':e(D.GOAL),'/*DATA*/':json.dumps(dict(BT=BT,FX=FX,TL=TL,bars=M.BARS,TPB=TPB,FAM=FAM,CS=FLAGGED,EV=EV,REC=REC),ensure_ascii=False,separators=(',',':')).replace('</','<\\/'),'/*APP*/':open(HERE+'/app.js').read(),
     'NAMES_PNG':'data:image/png;base64,'+NAMES,'NAMES_W':f'{NF*100:.4f}%','<!--TILES-->':tiles,'SCORE_RATIO':f'{im.width}/{im.height}','SOUND_MP3':'data:audio/mpeg;base64,'+b64(MP3),'SOUND2_MP3':'data:audio/mpeg;base64,'+b64(MP3B),'SOUND3_MP3':'data:audio/mpeg;base64,'+b64(MP3C),'SOUND4_MP3':'data:audio/mpeg;base64,'+b64(MP3D),'SOUND5_MP3':'data:audio/mpeg;base64,'+b64(MP3E),'SOUND6_MP3':'data:audio/mpeg;base64,'+b64(MP3F)}
for a,b in put.items(): assert a in h,a; h=h.replace(a,b)
assert '/home/' not in h and '\u2014' not in re.sub(r'<blockquote lang="ru".*?</blockquote>|const DATA=.*?;\n|data-p="[^"]*"','',h,flags=re.S)       # a dash only inside a Russian quotation, as printed, and in the record files carried inside the page
back=json.loads(re.search(r'const DATA=(\{.*?\});\n',h,re.S)[1].replace('<\\/','</')); counted(back['EV'],back['TPB'])                 # the finished page's notes, counted once more against the piece file
if sorted(p for g in re.findall(r'<g class="sec".*?</g></g></g>',h,re.S) for p in dict.fromkeys(' '.join(re.findall(r'class="hd" data-p="([^"]+)"',g)).split()))!=sorted(M.S): raise SystemExit('NOT FROM THE NOTE FILE: the plan in the page')
open(HERE+'/../index.html','w').write(h)
print(f'index.html {len(h.encode())/1048576:.2f} MB: sound {os.path.getsize(MP3)*4//3//1024} KB, score {kb//1024} KB in {len(cuts)-1} tiles of {TILE} px (picture {im.size}), record {len(json.dumps(REC))//1024} KB, notes for Watch and Listen {len(json.dumps(EV))//1024} KB ({sum(len(v) for v in EV.values())} notes in {len(EV)} parts, {TPB} ticks to the bar); bars at',FX[:3],'...',FX[-2:])
