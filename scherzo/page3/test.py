#!/usr/bin/env python3
"""python3 test.py  ->  checks index.html (the whole scherzo, three views) against the record and in a real browser; pictures go to shots/.
It reads the finished page, not the code that built it, and has its own small reader for the note files.
Every check of page 2 is here unchanged (the score is the Read view). After them: Watch and Listen against the piece file, read by this file's own reader."""
import os,re,sys,io,json,html,base64,importlib.util,collections
from fractions import Fraction
sys.dont_write_bytecode=True
os.environ.pop('DISPLAY',None); os.environ.pop('WAYLAND_DISPLAY',None)
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(H+'/../..'); PAGE=H+'/index.html'; h=open(PAGE,encoding='utf-8').read(); BAD=[]; N={}
BARS=217; CASES=('taneyev','trap','draft2','return','fifth')
def ok(group,cond,what=''):
    N[group]=N.get(group,0)+1
    if not cond: BAD.append(f'{group}: {what}')
un=html.unescape; strip=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
read=lambda f:open(f'{ROOT}/{f}',encoding='utf-8').read() if os.path.exists(f'{ROOT}/{f}') else ''
# 1. every quotation and proof phrase is in the file named beside it, word for word
for m in re.finditer(r'<(blockquote|tr|li)([^>]*?)data-proof="([^"]*)" data-file="([^"]*)"[^>]*>(.*?)</\1>',h,re.S):
    tag,_,proof,f,body=m.groups(); proof=un(proof); f=un(f)
    ok('proof in record',proof and proof in read(f),f'{f}: {proof[:70]}')
    if tag=='blockquote': ok('quotation shown as recorded',un(strip(body))==re.sub(r'\*+','',proof),proof[:60]); ok('file named under quotation',f'<button class="src" data-f="{html.escape(f)}' in h[m.end():m.end()+200],f)
    if tag=='tr':
        res=un(strip(re.findall(r'<td>(.*?)</td>',body,re.S)[1])); ok('vote figures in record',all(d in re.sub(r'\*','',proof) for d in re.findall(r'\d+|REVISE|CONTINUE|ACCEPT|YES',res.replace('stands','YES'))),(res,proof))
for proof,f,body in re.findall(r'<q data-proof="([^"]*)" data-file="([^"]*)">(.*?)</q>',h,re.S):
    proof=un(proof); f=un(f); ok('short quotation in record',proof and proof in read(f),f'{f}: {proof[:70]}'); ok('short quotation shown as recorded',un(strip(body))==re.sub(r'\*+','',proof),proof[:60])
ok('there are quotations',N.get('quotation shown as recorded',0)>=27,N); ok('there are short quotations',N.get('short quotation in record',0)>=25,N)
ok('eleven rounds in the votes table',N.get('vote figures in record',0)==11,N.get('vote figures in record'))
DATA=json.loads(re.search(r'const DATA=(\{.*?\});\n',h,re.S)[1].replace('<\\/','</')); REC=DATA['REC']
for f,p in re.findall(r'<button class="src" data-f="([^"]*)" data-p="([^"]*)">',h):
    f=un(f); p=un(p); log=f.startswith('build/DECISIONS.md'); real=read(f.split(',')[0])
    ok('record inside the page is the file',(p in real and p in REC[f] and len(REC[f])<6000) if log else REC[f]==real,f); ok('marked words are in it',p in REC[f],p[:50])
PRIVATE=r'(?!x)x'      # the list of private words is kept out of the public copy
for f,t in REC.items(): ok('no private word in an embedded file',not re.search(PRIVATE,t),f)
# 2. every bar of notes shown is that bar in that file
def bars(f,p):
    sp=importlib.util.spec_from_file_location('x',f'{ROOT}/{f}'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); out=[]
    for s in m.P[p]: out.append(out[-1] if s.strip()=='%' and out else s)
    return out
for f,p,b,code in re.findall(r'<tr data-file="([^"]*)" data-part="(\w+)" data-bar="(\d+)"><th>.*?</th><td><img class="eng" alt="[^"]*, in notation" width="\d+" height="\d+" src="data:image/png;base64,[A-Za-z0-9+/=]{2000,}"><code>(.*?)</code>',h,re.S):
    ok('notes as in the file',bars(un(f),p)[int(b)-1].strip()==un(code),(f,p,b,un(code)))
ok('there are note rows',N.get('notes as in the file',0)>=24,N)
ok('every note row has its bar engraved above the text',h.count('<img class="eng"')==N.get('notes as in the file',0)==h.count('<tr data-file='),(h.count('<img class="eng"'),N.get('notes as in the file',0),h.count('<tr data-file=')))
ok('case 5 shows horn 4 before and after','data-file="scherzo/section6/N7.py" data-part="hn4" data-bar="171"' in h and 'data-file="scherzo/section7/N8.py" data-part="hn4" data-bar="171"' in h)
# 3. the goal is the locked one; hard limits on wording
goal=un(strip(re.search(r'<section id="goal">.*?<blockquote>(.*?)</blockquote>',h,re.S)[1])); ok('goal as locked',goal in open(ROOT+'/README.md').read().replace('> ',''),goal[:60])
body=re.sub(r'<(script|style)\b.*?</\1>|src="data:[^"]*"','',h,flags=re.S); text=un(strip(body))
for w in ('no sketch survives','by Tchaikovsky himself','the first AI','first AI','world premiere','courtship','/home/','first minute of new music'): ok('forbidden wording',w.lower() not in text.lower(),w)
ok('no private word on the page',not re.search(PRIVATE,text),re.findall(PRIVATE,text)[:3])
ok('says it is not by Tchaikovsky','not by Tchaikovsky' in text); ok('the three fold buttons share one style','#log summary,#who summary,#about summary{cursor:pointer;display:inline-block' in h); ok('the conductor is drawn on the plan, and the seat button names the conductor\'s place','<g id="cond"' in h and '>Conductor</text>' in h and "<b>Conductor's place</b> headphones" in h and 'From the podium' not in text); ok('the opening gives the count of quotations checked','274 quotations' in text and '227 exactly and 47 closely' in text); ok('the opening says no agent is modelled on him and it does not claim to be what he would have written, and owns that the composer was told to write in his manner','no agent is modelled on him' in text and 'does not claim to be what he would have written' in text and "told to write in Tchaikovsky's manner" in text and 'rounds 2 and 7' in text and 'The count is by demand, not by verdict' in text and 'separate agent from the composer' in text and text.index('no agent is modelled on him')<text.index('Press play')); ok('credits Dan Price','Dan Price' in text and 'No code or text of his' in text)
ok('says the agents cannot hear','The agents cannot hear' in text)
ok('never "by Tchaikovsky" without "not"',all(text[max(0,m.start()-4):m.start()]=='not ' for m in re.finditer(r'by Tchaikovsky(?! that)',text)),[text[max(0,m.start()-30):m.end()] for m in re.finditer('by Tchaikovsky',text)][:4])
ok('"reconstruction" only denied',all(text[max(0,m.start()-6):m.start()]=='not a ' for m in re.finditer('reconstruction',text)) and 'not a reconstruction' in text)
ok('"recovery" only denied',[text[max(0,m.start()-22):m.start()] for m in re.finditer(r'recover\w*',text)]==['We do not call this a '],[text[max(0,m.start()-22):m.end()] for m in re.finditer(r'recover\w*',text)])
ok('"accepted" always with "on paper"',all('on paper' in text[m.end():m.end()+45] for m in re.finditer(r'[Aa]ccepted',text)) and len(re.findall(r'[Aa]ccepted',text))>=4,[text[m.start():m.end()+45] for m in re.finditer(r'[Aa]ccepted',text)])
ok('round 8 is "on paper, unheard"','on paper, 9 to 0, unheard' in text and 'ACCEPT 9, REVISE 0: on paper, unheard' in text)
ok('"chase" only names the running figure, in case 1',re.search(r'chase',re.sub(r'<article class="case" id="case-taneyev".*?</article>','',body,flags=re.S),re.I) is None)
ok('the plain statement on C-sharp, D and Op. 72 no. 10','the theme still begins C-sharp, D, as the second theme of Op. 72 no. 10 does' in text and 'We do not call this a recovery of anything.' in text)
ok('the whole piece in words','217 bars' in text and 'G minor ending in G major' in text and '6/8' in text and '3 minutes 27 seconds' in text)
ok('no dash but in the Russian quotations','\u2014' not in un(strip(re.sub(r'<blockquote lang="ru".*?</blockquote>','',body,flags=re.S))))
ok('one file, nothing fetched',not re.search(r'(src|href)="(?!data:|#)[^"]+"',h),re.findall(r'(?:src|href)="(?!data:|#)[^"]{0,60}',h)[:3])
ok('five cases in order',re.findall(r'<article class="case" id="case-(\w+)"',h)==list(CASES))
ok('case 4 is bars 161 to 188, case 5 is 171 to 172','id="case-return" data-a="161" data-b="188"' in h and 'id="case-fifth" data-a="171" data-b="172"' in h)
# 4. the score: tiles, and bar positions read from the engraving
from PIL import Image
import numpy as np
Image.MAX_IMAGE_PIXELS=None
tl=re.findall(r'<img class="tile" data-k="(\d+)" alt="[^"]*" width="(\d+)" height="(\d+)" decoding="async" loading="(\w+)" style="left:([\d.]+)%;width:([\d.]+)%" src="data:image/png;base64,([^"]+)"',h)
ok('the score is in tiles',len(tl)>=8 and len(tl)==h.count('class="tile"'),len(tl)); T=[Image.open(io.BytesIO(base64.b64decode(t[6]))) for t in tl]
rw,rh=map(int,re.search(r'aspect-ratio:(\d+)/(\d+)',h).groups()); LAP=T[0].width-int(round(float(tl[1][4])/100*rw)); x=0
for k,(t,im) in enumerate(zip(tl,T)):
    ok('tile: size as declared',(im.width,im.height)==(int(t[1]),int(t[2])) and im.height==rh and int(t[0])==k,(k,im.size))
    ok('tile: stands where its pixels belong',abs(float(t[4])/100*rw-x)<.2 and abs(float(t[5])/100*rw-im.width)<.2,(k,t[4],x))
    ok('tile: only the first is loaded at once',t[3]==('eager' if k==0 else 'lazy'),(k,t[3])); ok('tile: small enough for a phone to decode',im.width*im.height<=6_000_000 and len(t[6])<400_000,(k,im.size,len(t[6])))
    x+=im.width-(LAP if k<len(T)-1 else 0)
ok('tiles add up to the whole line',x==rw and 0<LAP<=4,(x,rw,LAP))
A=[np.asarray(im.convert('L')) for im in T]
for k in range(len(A)-1): ok('tile: its last columns are the next one\'s first',np.array_equal(A[k][:,-LAP:],A[k+1][:,:LAP]),k)
strip_=np.concatenate([a[:,:(-LAP if k<len(A)-1 else None)] for k,a in enumerate(A)],axis=1); dark=(strip_<128).mean(axis=0)     # share of black in every column of the whole line
FX=DATA['FX']; BT=DATA['BT']; ok('a position and a time for every bar',len(FX)==BARS+1==len(BT) and DATA['bars']==BARS and all(a<b for a,b in zip(FX,FX[1:])) and all(a<b for a,b in zip(BT,BT[1:])) and FX[-1]<1)
miss=[b for b in range(2,BARS+1) if dark[int(FX[b-1]*rw)-30:int(FX[b-1]*rw)-6].max()<.6]; ok('each bar begins just right of a bar line in the picture (bars 2 to 217)',not miss,miss[:10])
ok('the last position is the final bar line',dark[int(FX[-1]*rw)-12:int(FX[-1]*rw)+6].max()>.6)
J=json.load(open(ROOT+'/scherzo/whole/sound/draft-1-times.json')); ok('bar times are those of the recording',BT==[J['bars'][str(b)] for b in range(1,BARS+1)]+[J['end']])
ok('the page is not heavier than it must be',len(h.encode())<30_500_000,len(h.encode()))     # six sounds inside since 28 December (was two, under 12.5 MB): each is 3.4 MB, a third more as text
# 4b. Watch and Listen: the notes inside the page against the piece file, read here by our own reader (not by tools/score.py)
N8='scherzo/section7/N8.py'; STEP=dict(c=0,d=2,e=4,f=5,g=7,a=9,b=11); OCTAVE=dict(cb=-12,cbpz=-12,picc=12); NOPITCH=('tri','cym','bd')
FAMILY=dict(S='vn1 vn1pz vn2 vn2pz va vapz vc vcpz cb cbpz',W='picc fl1 fl2 ob1 ob2 cl1 cl2 fg1 fg2',B='hn1 hn2 hn3 hn4 tp1 tp2 tb1 tb2 tb3 tu',P='timp tri cym bd'); FAM={p:f for f,ps in FAMILY.items() for p in ps.split()}
def midi(n):
    m=re.fullmatch(r"([a-g])(ss|ff|s|f)?([',]*)",n); return 12*(4+m[3].count("'")-m[3].count(','))+STEP[m[1]]+{None:0,'s':1,'ss':2,'f':-1,'ff':-2}[m[2]]
def read_bar(s):
    "one bar as written -> [(start, length, [note names], tied on)], counted in eighths; a bar of 6/8 must hold six"
    s=re.sub(r'[_^]\\markup\s*\{(?:[^{}]|\{[^{}]*\})*\}','',s).strip()
    if s=='R': return []
    s=re.sub(r'(?<!\\)<([^<>]*)>',lambda m:'<'+'+'.join(m[1].split())+'>',s); out=[]; t=Fraction(0)
    for w in s.split():
        if w[0]=='<': names,rest=w[1:w.index('>')].split('+'),w[w.index('>')+1:]
        elif w[0]=='r': names,rest=[],w[1:]
        else: m=re.match(r"[a-g](?:ss|ff|s|f)?[',]*",w); names,rest=[m[0]],w[m.end():]
        m=re.match(r'(\d+)(\.*)',rest); d=Fraction(8,int(m[1]))*(2-Fraction(1,2**len(m[2]))); out.append((t,d,names,'~' in rest)); t+=d
    assert t==6,(s,t); return out
def piece(f):
    "-> {part: (written notes, [[start, length, sounding pitch, written notes tied into one]])}, in eighths from the beginning"
    out={}
    sp=importlib.util.spec_from_file_location('x',f'{ROOT}/{f}'); mod=importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    for p in mod.P:
        notes=[];held={};n=0
        for b,s in enumerate(bars(f,p)):
            for t0,d,names,tie in read_bar(s):
                assert set(held)<=set(names),(p,b+1)
                for nm in names:
                    n+=1
                    if nm in held: x=held.pop(nm); x[1]+=d; x[3]+=1
                    else: x=[b*6+t0,d,0 if p in NOPITCH else midi(nm)+OCTAVE.get(p,0),1]; notes.append(x)
                    if tie: held[nm]=x
        assert not held,p; out[p]=(n,sorted(notes))
    return out
NOTES=piece(N8); EV=DATA['EV']; TPB=DATA['TPB']; ok('notes in the page: the parts of the piece file, no more and no fewer',set(EV)==set(NOTES) and len(NOTES)>=30,sorted(set(EV)^set(NOTES)))
for p,(n,ns) in NOTES.items():
    want=[[int(a*TPB/6),int(d*TPB/6),m]+([k] if k>1 else []) for a,d,m,k in ns]; ok('notes in the page: start, length and sounding pitch as in the piece file, part by part',all((a*TPB/6).denominator==1 and (d*TPB/6).denominator==1 for a,d,_,_ in ns) and EV.get(p)==want,p)
    ok('notes in the page: as many written notes as the piece file has, part by part',sum(x[3] if len(x)>3 else 1 for x in EV.get(p,[]))==n and n>0,(p,n))
ok('notes in the page: 4,232 written notes in 32 parts',sum(n for n,_ in NOTES.values())==sum(x[3] if len(x)>3 else 1 for v in EV.values() for x in v)==4232 and len(NOTES)==32,sum(n for n,_ in NOTES.values()))
ok('families in the page as the instruments are',DATA['FAM']=={p:FAM[p] for p in NOTES},DATA['FAM'])
ok('the marked bars of Watch and Listen are the cases with a flag in the score',DATA['CS']==[[c,i,int(a),int(b)] for i,(c,a,b) in enumerate(re.findall(r'<article class="case" id="case-(\w+)" data-a="(\d+)" data-b="(\d+)"',h),1) if f'class="flag" data-case="{c}"' in h] and len(DATA['CS'])==4,DATA['CS'])
HEADS=[(a.split(),f) for a,f in re.findall(r'<g class="hd" data-p="([^"]+)" data-f="(\w)"',h)]; SEATED=[p for ps,_ in HEADS for p in ps]
ok('the plan seats every part of the piece file, and nothing else',set(SEATED)==set(NOTES),sorted(set(SEATED)^set(NOTES)))
ok('the plan: a pizzicato part sits at the desk of the bowed part',all(p[:-2] in ps for ps,_ in HEADS for p in ps if p.endswith('pz')) and any(len(ps)>1 for ps,_ in HEADS))
ok('the plan: one shape for each wind, brass and percussion part; strings in groups',all(SEATED.count(p)==(1 if FAM[p]!='S' else SEATED.count(p)) and (FAM[p]!='S' or SEATED.count(p)>=6) for p in NOTES),collections.Counter(SEATED))
ok('the plan: each shape carries its family',all({FAM[p] for p in ps}=={f} for ps,f in HEADS))
ok('the plan names sixteen sections',re.findall(r'<g class="sec" data-n="([^"]+)"',h)==['Violins I','Violins II','Violas','Cellos','Basses','Horns','Piccolo','Flutes','Oboes','Clarinets','Bassoons','Percussion','Timpani','Trumpets','Trombones','Tuba'],re.findall(r'<g class="sec" data-n="([^"]+)"',h))
stage=un(strip(re.search(r'<div id="stage">.*?<div id="map"',h,re.S)[0]))
for w in ('melody','tune','theme','solo','leads','first'): ok('the views do not say who has the tune',w not in stage.lower(),w)
ok('limits: the pictures are computed, unchecked, and heads are no player count','The Watch and Listen pictures are computed from the note file. No musician has checked them.' in text and 'the number of heads is not a player count' in text)
KEYS=re.search(r'<ul class="plain" id="key">(.*?)</ul>',h,re.S)[1]; LOGB=re.search(r'<details id="log">(.*?)</details>',h,re.S)
ok('six things to know, and no more, before the build log',len(re.findall(r'<li',KEYS))==6,len(re.findall(r'<li',KEYS)))
ok('the six say: cannot hear, not nine independent votes, borrowing, second hand, samples not a performance, new music',all(w in un(strip(KEYS)) for w in ('The agents cannot hear','not nine independent votes','Borrowing','at second hand','not a performance by any orchestra','It is not by Tchaikovsky, not a reconstruction')))
ok('the full build log is on the page, closed, with all that went wrong and every limit',LOGB is not None and '<details id="log" open' not in h and len(re.findall(r'<li',re.search(r'<ul class="plain" id="mist">(.*?)</ul>',LOGB[1],re.S)[1]))==17 and len(re.findall(r'<li',re.search(r'<ul class="plain" id="lim">(.*?)</ul>',LOGB[1],re.S)[1]))==15)
ok('the button of the build log gives its counts','Full build log: 17 things that went wrong, 15 limits' in text)
ok('nothing of the two lists stands outside the build log but the six',h.count('<ul class="plain"')==5 and h.index('<section id="cases"')<h.index('<ul class="plain" id="howto">')<h.index('<div id="tabs"') and h.index('id="key"')<h.index('<details id="log">')<h.index('id="mist"')<h.index('id="lim"')<h.index('</details>',h.index('<details id="log">'))<h.index('<section id="how">'))
ok('the cases are explained before the first one: what a case is, and how to open a file','A case is one objection, followed to its end' in text and 'Click the file name to read it with the quoted words marked.' in text and text.index('A case is one objection')<text.index('Two octaves in a row'))
ok('the top says who composed, who judged and how a demand binds','An AI agent modelled on Rimsky-Korsakov composed it. Nine more agents judged it.' in text and 'AI agents wrote it' not in text and 'None of them was simply asked to write music' in text and 'A script looks up every quotation in its source' in text and all(n in text[:text.index('Bar 1')] for n in ('Balakirev','Borodin','Cui','Mussorgsky')) and h.index('It is not by Tchaikovsky, and no agent is modelled on him.')<h.index('Press play.')<h.index('<details id="about">')<h.index('It is not a reconstruction and does not claim')<h.index('The agents cannot hear. Every objection')<h.index('</details></div></header>') and 'When five of the nine demanded a change, the composer had to make it.' in text and all(n in text[:text.index('Bar 1')] for n in ('Mighty Five','Stasov','Taneyev','Siloti','Modest')))
ok('why these five cases is said, and each tab says why its case was chosen',re.search(r'Why these five\?\s*The record holds many more objections\.',text) is not None and all(w in h[h.index('<div id="tabs"'):h.index('<article class="case"')] for w in ('<i>A historical source followed to a single note</i>','<i>A joke that was there on paper and could not be heard</i>','<i>A likeness to another piece, caught against the printed score</i>','<i>The one round where the court split, 5 to 4</i>','<i>A fault our own script missed</i>')))
ok('the tabs carry plain titles, not bar numbers',re.findall(r'<button role="tab" data-case="\w+" aria-selected="false"><b>\d</b><span>(.*?)</span>',h)==['Two octaves in a row','A joke that stayed on paper','Too close to another piece','The scherzo did not come back','A fifth the tool could not see'])
ok('a folded list of who is who, closed, before the tabs',h.index('<details id="who">')<h.index('<div id="tabs"') and '<details id="who" open' not in h and h.count('<dt>')==17)
ok('three view buttons, pressed or not',re.findall(r'<button data-go="(\w+)" aria-pressed="(\w+)">',h)==[('watch','true'),('listen','false'),('read','false')])
ok('each view has a label',re.findall(r'<section class="view" id="v-(\w+)" aria-label="(\w+):',h)==[('watch','Watch'),('listen','Listen'),('read','Read')])
ok('reduced motion is respected','prefers-reduced-motion' in h and "matchMedia('(prefers-reduced-motion: reduce)')" in h)
def bar_at(t):
    if t<=BT[0]: return 0,0.
    for i in range(BARS):
        if t<BT[i+1]: return i,(t-BT[i])/(BT[i+1]-BT[i])
    return BARS-1,1.
def sounding(t):
    "the parts that have a note at this second of the recording, by our own reader"
    i,u=bar_at(t); k=(i+u)*6 if t>=BT[0] else -1; return {p for p,(_,ns) in NOTES.items() if any(a<=k<a+d for a,d,_,_ in ns)}          # the recording begins with a second of silence
def lines(t):
    "what Listen should show under its line: one line for each pitch and length sounding, and how many parts of each family are on it"
    i,u=bar_at(t); k=(i+u)*6 if t>=BT[0] else -1; g=collections.defaultdict(lambda:[0,0,0,0]); lanes=0
    for p,(_,ns) in NOTES.items():
        for a,d,m,_ in ns:
            if a<=k<a+d:
                if m: g[(a,d,m)]['SWBP'.index(FAM[p])]+=1
                else: lanes+=1
    return collections.Counter((m,' '.join(map(str,c))) for (a,d,m),c in g.items()),lanes
ok('our reader: bar 182 is silent, bar 181 has the bass drum alone, bar 206 brass alone',sounding(BT[181]+.4)==set() and sounding(BT[180]+(BT[181]-BT[180])*3.5/6)=={'bd'} and {FAM[p] for p in sounding(BT[205]+(BT[206]-BT[205])*4.5/6)}=={'B'})
# 5. a real browser, phone and desktop
from playwright.sync_api import sync_playwright
os.makedirs(H+'/shots',exist_ok=True)
CUR='(()=>{const c=cur.getBoundingClientRect(),r=roll.getBoundingClientRect(),s=sc.getBoundingClientRect();const f=(c.left+1-r.left)/r.width;const t=[...document.querySelectorAll(".tile")].find(i=>{const q=i.getBoundingClientRect();return q.left<=c.left+1&&c.left+1<=q.right});return {f,inview:c.left>s.left&&c.left<s.right,tile:!!t&&t.complete&&t.naturalWidth>0,k:t?+t.dataset.k:-1}})()'
GAPS='(()=>{const q=[...document.querySelectorAll(".tile")].map(i=>i.getBoundingClientRect()),r=roll.getBoundingClientRect();let bad=0;for(let k=0;k+1<q.length;k++){const d=q[k].right-q[k+1].left;if(d<0||d>3)bad++;if(Math.abs(q[k].height-r.height)>.5||Math.abs(q[k].top-r.top)>.5)bad++}return [bad,Math.abs(q[0].left-r.left),Math.abs(q[q.length-1].right-r.right),r.width/r.height]})()'
# the three views in the browser. Every expectation below comes from NOTES (our own reader) and from the bar times of the recording
VIS='[...document.querySelectorAll(".view")].filter(v=>!v.hidden&&v.getBoundingClientRect().height>0).map(v=>v.id.slice(2))'
PRESSED='[...document.querySelectorAll("#views button")].filter(b=>b.getAttribute("aria-pressed")==="true").map(b=>b.dataset.go)'
LIT='(()=>({t:drawn,on:[...document.querySelectorAll("#hall .hd.on")].map(e=>e.dataset.p),fam:[...document.querySelectorAll("#v-watch .fam li.on")].map(e=>e.dataset.fam).join(""),pizz:[...document.querySelectorAll("#hall .sec.pizz")].map(e=>e.dataset.n),live:[...document.querySelectorAll("#hall .sec.live")].map(e=>e.dataset.n),scale:[...document.querySelectorAll("#hall .hd")].map(e=>[e.classList.contains("on"),+e.querySelector(".z").style.scale]),label:hall.getAttribute("aria-label")}))()'
RULER=lambda box:'(()=>{const el=document.querySelector("%s"),s=el.getBoundingClientRect(),ph=el.querySelector(".ph").getBoundingClientRect(),vis=e=>!e.hidden&&e.style.visibility!=="hidden",R=e=>{const r=e.getBoundingClientRect();return {l:r.left,w:r.width,t:r.top,h:r.height,n:+e.textContent,id:e.dataset.case||""}};return {t:drawn,x:ph.left+ph.width/2,left:s.left,top:s.top,w:s.width,h:s.height,cells:[...el.querySelectorAll(".rc")].filter(vis).map(R),flags:[...el.querySelectorAll(".rf")].filter(vis).map(R),tints:[...el.querySelectorAll(".rt")].filter(vis).map(R),nb:nb.textContent}})()'%box
RIB='(()=>({ns:[...document.querySelectorAll("#rn .n")].map(e=>{const r=e.getBoundingClientRect();return {on:e.classList.contains("on"),m:+e.dataset.m,c:e.dataset.c,a:+e.dataset.a,b:+e.dataset.b,l:r.left,r:r.right,y:(r.top+r.bottom)/2}}),fam:[...document.querySelectorAll("#v-listen .fam li.on")].map(e=>e.dataset.fam).join(""),name:ln.textContent,sec:document.querySelector("#line button.on").firstChild.textContent,band:env.getAttribute("d").length,dots:[...document.querySelectorAll("#dots ellipse")].map(e=>{const r=e.getBoundingClientRect();return [(r.left+r.right)/2,(r.top+r.bottom)/2]})}))()'
SECS=[(n,set(re.findall(r'data-p="([^"]+)"',g)and ' '.join(re.findall(r'data-p="([^"]+)"',g)).split())) for n,g in re.findall(r'<g class="sec" data-n="([^"]+)" data-f="\w">(.*?)</g></g></g>',h,re.S)]
def seek(pg,bar,u=0.):
    pg.evaluate(f'au.currentTime={BT[bar-1]+u*(BT[bar]-BT[bar-1])}'); pg.wait_for_function('!au.seeking&&Math.abs(drawn-au.currentTime)<1e-6'); pg.wait_for_timeout(120)
def top(pg): pg.evaluate('scrollTo({top:document.getElementById("bar").offsetTop,behavior:"instant"})'); pg.wait_for_timeout(150)
def show(pg,v): pg.click(f'#views button[data-go={v}]'); pg.wait_for_timeout(250)
def watch_is(pg,name,calm=False):
    "the plan as it stands now, against the parts that have a note at the second it was drawn for"
    r=pg.evaluate(LIT); S=sounding(r['t']); b=bar_at(r['t'])[0]+1; W=name+': Watch: '
    ok(W+'the lit shapes are exactly the parts that have a note, by our own reader',r['on']==[' '.join(ps) for ps,_ in HEADS if set(ps)&S],(b,sorted(S),r['on'][:5]))
    ok(W+'the families named are the families playing',r['fam']==''.join(f for f in 'SWBP' if any(FAM[p]==f for p in S)),(b,r['fam']))
    ok(W+'section names are bold where somebody plays, and marked pizz. where the desk only plucks',r['live']==[n for n,ps in SECS if ps&S] and r['pizz']==[n for n,ps in SECS if ps&S and all(p.endswith('pz') for p in ps&S)],(b,r['live'],r['pizz']))
    ok(W+'a lit shape is larger than a silent one'+(', and does not pulse when motion is reduced' if calm else ''),all((1.139<s<1.57 and (not calm or s==1.14)) if on else s==.8 for on,s in r['scale']),(b,[x for x in r['scale'] if x[0]][:3]))
    ok(W+'the plan says in words which families play',r['label']=='Plan of the orchestra. Playing now: '+(', '.join(w for f,w in zip('SWBP',('strings','woodwind','brass','percussion')) if any(FAM[p]==f for p in S)) or 'nobody')+'.',r['label'])
    return S
def ruler_is(pg,name,box,what,r=None):
    "the row of bar numbers: the number under the line is the bar of the clock, and the line stands as far into the bar as the sound is"
    r=r or pg.evaluate(RULER(box)); i,u=bar_at(r['t']); c=next((c for c in r['cells'] if c['l']<=r['x']<c['l']+c['w']),None)
    ok(f'{name}: {what}: the bar number under the line is the bar of the clock',bool(c) and c['n']==i+1 and r['nb']==f'Bar {i+1}',(i+1,c,r['nb']))
    ok(f'{name}: {what}: the line stands as far into its bar as the sound is',bool(c) and abs((r['x']-c['l'])/c['w']-u)<.02,(i+1,u,c,r['x']))
    want=[(r['x']+(a-1-i-u)*c['w'],(z-a+1)*c['w']) for _,_,a,z in DATA['CS'] if r['x']+(z-i-u)*c['w']>r['left'] and r['x']+(a-1-i-u)*c['w']<r['left']+r['w']]
    ok(f'{name}: {what}: the orange bands cover the bars of the cases in view, and nothing else',len(r['tints'])==len(want) and all(any(abs(m['l']-l)<1.5 and abs(m['w']-w)<1.5 for l,w in want) for m in r['tints']),(i+1,r['tints'],want))
    ok(f'{name}: {what}: a flag shows while the bars of its case are in view, and only then',sorted(f['id'] for f in r['flags'])==sorted(cid for cid,_,a,z in DATA['CS'] if r['x']+(z-i-u)*c['w']>r['left'] and r['x']+(a-1-i-u)*c['w']<r['left']+r['w']),(i+1,[f['id'] for f in r['flags']]))
    ok(f'{name}: {what}: flags are large enough to touch and do not cover one another',all(f['w']>=44 and f['h']>=44 for f in r['flags']) and all(abs(f['l']-g['l'])>=36 for f in r['flags'] for g in r['flags'] if f is not g),r['flags'])
    return r,i,u,c
def listen_is(pg,name):
    "the ribbon as it stands now, against the notes sounding at the second it was drawn for"
    r,d=pg.evaluate('['+RULER('#lst')+','+RIB+']'); r,i,u,c=ruler_is(pg,name,'#lst','Listen',r); x=r['x']; q=i+u; BW=c['w']; ns=d['ns']; on=[n for n in ns if n['on']]; want,lanes=lines(r['t']); L=name+': Listen: '        # the row and the lines are read in one go, so that both belong to the same drawing
    ok(L+'the lines marked as sounding are the notes sounding, by our own reader, with the parts of each family counted',collections.Counter((n['m'],n['c']) for n in on if n['m']>0)==want and sum(1 for n in on if n['m']<0)==lanes,(i+1,sorted(want.items())[:4],[(n['m'],n['c']) for n in on][:4]))
    ok(L+'a line is marked as sounding exactly when the playing line is on it',all(n['on']==(r['t']>=BT[0] and n['a']<=q*TPB<n['b']) for n in ns) and all(n['l']-1<x<n['r']+3 for n in on),(i+1,len(on)))
    ok(L+'time runs left to right: every line begins where its time is and is as long as its note',len(ns)>3 and all(abs(n['l']-(x+(n['a']/TPB-q)*BW))<1.5 and 0<=(x+(n['b']/TPB-q)*BW)-n['r']<3.5 or n['b']-n['a']==1 and n['r']-n['l']>=2 for n in ns),(i+1,len(ns)))
    ys={}
    for n in ns:
        if n['m']>0: ys.setdefault(n['m'],[]).append(n['y'])
    ok(L+'pitch runs upward: a higher note is drawn higher',all(max(ys[a])-min(ys[a])<.6 for a in ys) and all(ys[a][0]>ys[b][0]+1 for a,b in zip(sorted(ys),sorted(ys)[1:])),(i+1,len(ys)))
    ok(L+'notes without pitch are drawn below every pitched note',all(n['y']>max(max(v) for v in ys.values()) for n in ns if n['m']<0) if ys else True)
    ok(L+'the families named are the families playing',d['fam']==''.join(f for f in 'SWBP' if any(FAM[p]==f for p in sounding(r['t']))),(i+1,d['fam']))
    ok(L+'the name over the ribbon is the section under the player',d['name']==d['sec']!='',(d['name'],d['sec']))
    ok(L+'a dot on the playing line for each line sounding, at its height',len(d['dots'])==len(on) and all(abs(a-x)<1.5 for a,_ in d['dots']) and all(abs(b-y)<1 for b,y in zip(sorted(b for _,b in d['dots']),sorted(n['y'] for n in on))),(i+1,len(d['dots']),len(on)))
    ok(L+'the pale band is drawn where something sounds',(d['band']>20)==any(n['m']>0 for n in ns),(i+1,d['band']))
MOMENTS=((1,.5/6),(20,2.5/6),(36,3.5/6),(110,1.5/6),(171,2.5/6),(181,3.5/6),(182,.5),(206,4.5/6),(210,2.5/6),(217,.5/6))      # pizzicato alone, a case, the trio, case 5, the bass drum alone, the silent bar, brass alone, everybody, the last chord
def views(pg,name,phone):
    V=name+': views: '
    # Watch and Listen at ten chosen moments, the recording standing still
    show(pg,'watch'); top(pg); ok(V+'Watch shows, and its button is the pressed one',pg.evaluate(VIS)==['watch'] and pg.evaluate(PRESSED)==['watch'] and pg.evaluate('document.body.dataset.view')=='watch')
    for bar,u in MOMENTS:
        seek(pg,bar,u); S=watch_is(pg,name); ruler_is(pg,name,'#strip','Watch')
        if bar in (36,210): pg.screenshot(path=f'{H}/shots/{name}-7-watch-bar-{bar}.png')
        if bar==182: ok(V+'the silent bar: nobody is lit',S==set())
        if bar==1: ok(V+'bar 1: violins bowed, cellos and basses plucked',S=={'vn1','vcpz','cbpz'},S)
    ok(V+'no sideways scroll in Watch',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    g=pg.evaluate('(()=>{const r=hall.getBoundingClientRect(),t=[...document.querySelectorAll("#hall .hd")].map(e=>e.getBoundingClientRect());return [r.left,r.width,r.height,innerWidth,Math.min(...t.map(q=>q.left)),Math.max(...t.map(q=>q.right)),Math.min(...[...document.querySelectorAll("#views button")].map(b=>b.offsetHeight))]})()')
    ok(V+'the plan fits the screen and its shapes are inside it',g[0]>=0 and g[0]+g[1]<=g[3]+.5 and g[4]>=g[0] and g[5]<=g[0]+g[1] and g[2]>200 and (not phone or g[1]>=g[3]-1),g); ok(V+'view buttons are large enough to touch',g[6]>=48,g[6])
    show(pg,'listen'); top(pg); ok(V+'Listen shows, and its button is the pressed one',pg.evaluate(VIS)==['listen'] and pg.evaluate(PRESSED)==['listen'])
    for bar,u in MOMENTS:
        seek(pg,bar,u); listen_is(pg,name)
        if bar in (36,171,210): pg.screenshot(path=f'{H}/shots/{name}-8-listen-bar-{bar}.png')
    ok(V+'no sideways scroll in Listen',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    for b0 in re.findall(r'<button data-bar="(\d+)">',h): seek(pg,int(b0),.01); ok(V+'every section name fits over the ribbon',pg.evaluate('ln.scrollWidth<=ln.clientWidth&&ln.textContent.length>3'),(b0,pg.inner_text('#ln')))
    show(pg,'read'); top(pg); seek(pg,171,.4); pg.wait_for_timeout(500); c=pg.evaluate(CUR); ok(V+'Read shows the score at the same bar, with the bar number large',pg.evaluate(VIS)==['read'] and pg.evaluate(PRESSED)==['read'] and FX[170]-.0003<=c['f']<=FX[171]+.0003 and c['inview'] and c['tile'] and pg.inner_text('#num')=='171' and pg.evaluate('num.getBoundingClientRect().height')>=50 and pg.inner_text('#rs')=='Theme at home',(c,pg.inner_text('#num')))
    ok(V+'Read: two beat boxes, one lit before the middle of the bar',pg.evaluate('[...document.querySelectorAll("#beats i")].map(e=>e.classList.contains("on"))')==[True,False]); pg.screenshot(path=f'{H}/shots/{name}-9-read-bar-171.png')
    # the view changes while the music plays; the music goes on from its place and the new picture is right
    show(pg,'watch'); seek(pg,50,.2); pg.click('#play'); pg.wait_for_timeout(900)
    for v in ('listen','read','watch','listen','watch'):
        t0=pg.evaluate('au.currentTime'); pg.click(f'#views button[data-go={v}]'); pg.wait_for_timeout(650); t1=pg.evaluate('au.currentTime')
        ok(V+'changing the view while it plays: the music goes on from its place',.55<t1-t0<1.4 and not pg.evaluate('au.paused') and pg.evaluate(VIS)==[v] and pg.evaluate(PRESSED)==[v],(v,t0,t1))
        if v=='watch': watch_is(pg,name)
        if v=='listen': listen_is(pg,name)
        if v=='read': r=pg.evaluate('[barAt(drawn)[0],'+CUR+',nb.textContent,num.textContent]'); ok(V+'changed to Read while it plays: cursor in the bar of the sound, in view, on a loaded tile',FX[r[0]]-.0003<=r[1]['f']<=FX[r[0]+1]+.0006 and r[1]['inview'] and r[1]['tile'] and r[2]==f'Bar {r[0]+1}' and r[3]==str(r[0]+1),r)
    pg.click('#play'); ok(V+'pauses in Watch',pg.evaluate('au.paused')); seek(pg,120,.5); t0=pg.evaluate('au.currentTime')
    for v in ('listen','read','watch'):
        show(pg,v); ok(V+'changing the view while it stands still: the same second, the same bar',pg.evaluate('au.currentTime')==t0 and pg.inner_text('#nb')=='Bar 120' and pg.evaluate('au.paused'),v)
    # a marked bar opens its case from Watch and from Listen; the row of bar numbers seeks
    for v,box in (('watch','#strip'),('listen','#lst')):
        show(pg,v)
        for cid,bar in [(c,a) for c,_,a,_ in DATA['CS']]+[('return',180)]:
            pg.click('#tabs button[data-case=draft2]'); top(pg); seek(pg,bar,.3)
            try: pg.locator(f'{box} .rf[data-case={cid}]').click(timeout=4000); pg.wait_for_timeout(700)
            except Exception as x: ok(f'{name}: a marked bar in {v.capitalize()} opens its case',False,(cid,bar,str(x)[:80])); continue
            ok(f'{name}: a marked bar in {v.capitalize()} opens its case',pg.evaluate(f'!document.getElementById("case-{cid}").hidden&&document.querySelectorAll(".case:not([hidden])").length===1&&cases.getBoundingClientRect().top<innerHeight*.6'),(cid,bar))
        top(pg); seek(pg,100,.3); r=pg.evaluate(RULER(box)); ok(f'{name}: far from the argued bars {v.capitalize()} shows no flag',r['flags']==[] and r['tints']==[],r['flags'])
        seek(pg,36,.5); pg.evaluate(f'document.querySelector("{box}").scrollIntoView({{block:"center",behavior:"instant"}})'); pg.wait_for_timeout(150); r=pg.evaluate(RULER(box)); c=next(c for c in r['cells'] if c['n']==38)
        pg.mouse.click(c['l']+c['w']/2,r['top']+r['h']-10); pg.wait_for_timeout(400); ok(f'{name}: a click on a bar in {v.capitalize()} goes to that bar and does not start the music',pg.inner_text('#nb')=='Bar 38' and pg.evaluate('au.paused'),pg.inner_text('#nb'))
        r=pg.evaluate(RULER(box)); y=r['top']+r['h']-12; x0=r['left']+r['w']*.8; pg.mouse.move(x0,y); pg.mouse.down()
        for k in range(1,11): pg.mouse.move(x0-k*.25*r['cells'][0]['w'],y)
        pg.mouse.up(); pg.wait_for_timeout(400); ok(f'{name}: dragging the row of bars in {v.capitalize()} moves the music under the line (two and a half bars)',pg.inner_text('#nb')=='Bar 40' and pg.evaluate('au.paused') and abs(pg.evaluate('au.currentTime')-(BT[39]+.5*(BT[40]-BT[39])))<.05,(pg.inner_text('#nb'),pg.evaluate('au.currentTime')))
    show(pg,'watch'); top(pg)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for name,w,hh in (('desktop',1366,768),('phone',390,844)):
        pg=b.new_page(viewport=dict(width=w,height=hh)); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.goto('file://'+PAGE); pg.wait_for_timeout(800); pg.screenshot(path=f'{H}/shots/{name}-1-open.png')
        ok(name+': opens in Watch, one view showing',pg.evaluate(VIS)==['watch'] and pg.evaluate(PRESSED)==['watch'] and pg.evaluate('document.body.dataset.view')=='watch',pg.evaluate(VIS))
        ok(name+': before the music begins nobody is lit',watch_is(pg,name)==set() and pg.evaluate('drawn')==0)
        ok(name+': while the score is not shown, its far tiles are not fetched',pg.evaluate('[...document.querySelectorAll(".tile")].filter(i=>i.loading==="lazy").length')==len(tl)-1)
        show(pg,'read'); ok(name+': Read shows the score of page 2; every check from here to the views is page 2\'s own',pg.evaluate(VIS)==['read'] and pg.evaluate('sc.clientWidth>300&&roll.offsetHeight>=430&&getComputedStyle(size).display!=="none"'))
        ok(name+': no sideways scroll',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        ok(name+': sound loaded, 3 minutes 31 with its lead-in and tail',pg.evaluate('au.duration>211&&au.duration<213'),pg.evaluate('au.duration'))
        ok(name+': first tile and the names loaded',pg.evaluate('document.querySelector(".tile").naturalWidth>2000&&names.naturalWidth>20'))
        ok(name+': the far tiles wait',pg.evaluate('[...document.querySelectorAll(".tile")].slice(-3).every(i=>i.loading==="lazy")'))
        g=pg.evaluate(GAPS); ok(name+': tiles lie side by side, no gap, full height',g[0]==0 and g[1]<.6 and g[2]<1.5 and abs(g[3]-rw/rh)<.02,g)
        pg.click('#play'); pg.wait_for_timeout(2500); t=pg.evaluate('au.currentTime'); ok(name+': plays',1.5<t<3.2 and not pg.evaluate('au.paused'),t)
        x1=pg.evaluate('cur.getBoundingClientRect().left+sc.scrollLeft'); pg.wait_for_timeout(1500); x2=pg.evaluate('cur.getBoundingClientRect().left+sc.scrollLeft'); ok(name+': cursor moves',x2>x1+5,(x1,x2))
        ok(name+': bar shown',pg.inner_text('#nb') in ('Bar 3','Bar 4','Bar 5'),pg.inner_text('#nb'))
        pg.click('#play'); ok(name+': pauses',pg.evaluate('au.paused'))
        for bar in (1,36,109,110,165,171,200,216,217):                       # the cursor against the sound, from the first bar to the last
            pg.evaluate(f'au.currentTime={BT[bar-1]+.45}'); pg.wait_for_timeout(700); c=pg.evaluate(CUR)
            ok(name+': bar number follows the sound',pg.inner_text('#nb')==f'Bar {bar}',(bar,pg.inner_text('#nb')))
            ok(name+': cursor inside that bar of the picture',FX[bar-1]-.0003<=c['f']<=FX[bar]+.0003,(bar,c['f'],FX[bar-1],FX[bar]))
            ok(name+': cursor kept in view, on a loaded tile',c['inview'] and c['tile'],(bar,c))
            if bar==36: pg.screenshot(path=f'{H}/shots/{name}-2-bar-36.png')
            if bar==171: pg.screenshot(path=f'{H}/shots/{name}-2-bar-171.png')
        ok(name+': the last bar is on the last tile',c['k']==len(tl)-1,c)
        pg.evaluate(f'au.currentTime={BT[213]-.3}'); pg.click('#play'); pg.wait_for_timeout(2700)        # playing, near the end
        r=pg.evaluate('(()=>{const [i]=barAt(au.currentTime);return [i+1,nb.textContent,au.paused]})()'); c=pg.evaluate(CUR); ok(name+': playing near the end, bar and cursor agree with the sound',r[0] in (215,216) and r[1]==f'Bar {r[0]}' and not r[2] and FX[r[0]-1]-.0003<=c['f']<=FX[r[0]]+.0006 and c['inview'] and c['tile'],(r,c))
        pg.screenshot(path=f'{H}/shots/{name}-2-near-the-end.png'); pg.wait_for_function('au.ended',timeout=12000); pg.wait_for_timeout(300); c=pg.evaluate(CUR)       # the sound rings on for four seconds after the last bar line
        ok(name+': stops at the end on bar 217',pg.evaluate('au.paused') and pg.inner_text('#nb')=='Bar 217' and c['f']<=FX[-1]+.0003,(pg.inner_text('#nb'),c))
        ok(name+': clock shows the playing time',pg.inner_text('#clock') in ('3:26','3:27','3:28','3:29','3:30'),pg.inner_text('#clock'))
        pg.click('#play'); pg.wait_for_timeout(600); ok(name+': play after the end starts again',pg.evaluate('au.currentTime')<3 and not pg.evaluate('au.paused')); pg.click('#play')
        pg.click('#line button[data-bar="161"]'); pg.wait_for_timeout(900); ok(name+': a section button goes to its bar and plays',pg.inner_text('#nb')=='Bar 161' and not pg.evaluate('au.paused') and pg.evaluate('document.querySelector("#line button.on").dataset.bar')=='161',pg.inner_text('#nb')); pg.click('#play')
        ok(name+': nineteen sections under the score',pg.locator('#line button').count()==19 and pg.locator('#map i').count()==19)
        bx=pg.locator('#map').bounding_box(); pg.mouse.click(bx['x']+bx['width']/2,bx['y']+bx['height']/2); pg.wait_for_timeout(500); ok(name+': the map of the piece seeks (its middle is bar 109)',pg.inner_text('#nb') in ('Bar 108','Bar 109','Bar 110'),pg.inner_text('#nb'))
        pg.click('#big'); pg.wait_for_timeout(500); pg.evaluate(f'au.currentTime={BT[170]+.45}'); pg.wait_for_timeout(900); c=pg.evaluate(CUR); g=pg.evaluate(GAPS)
        ok(name+': larger notes: tiles still joined, cursor still in its bar',g[0]==0 and FX[170]-.0003<=c['f']<=FX[171]+.0003 and c['tile'] and pg.evaluate('roll.offsetHeight')==1500,(g,c)); pg.screenshot(path=f'{H}/shots/{name}-6-larger-notes.png'); pg.click('#fit'); pg.wait_for_timeout(300)
        for i,cid in enumerate(CASES):
            pg.click(f'#tabs button[data-case={cid}]'); vis=pg.evaluate('[...document.querySelectorAll(".case")].filter(c=>!c.hidden).map(c=>c.id)'); ok(name+': case opens',vis==['case-'+cid],vis)
            ok(name+': case has steps',pg.locator(f'#case-{cid} .st').count()>=5)
            pg.locator(f'#case-{cid}').scroll_into_view_if_needed(); pg.evaluate(f'document.getElementById("case-{cid}").scrollIntoView()'); pg.wait_for_timeout(250); pg.screenshot(path=f'{H}/shots/{name}-3-case-{cid}.png')
            ok(name+': no sideways scroll with case open',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),cid)
            if cid=='draft2': pg.locator('#case-draft2 figure img').scroll_into_view_if_needed(); pg.wait_for_timeout(400); ok(name+': evidence picture loaded',pg.evaluate('document.querySelector("#case-draft2 figure img").naturalWidth>500'))
            if cid=='return': pg.screenshot(path=f'{H}/shots/{name}-3-case-return-whole.png',full_page=True)
        pg.click('#tabs button[data-case=taneyev]'); pg.click('#case-taneyev .pb'); pg.wait_for_timeout(1200); t=pg.evaluate('au.currentTime'); ok(name+': "play bars 35 to 36" starts a bar early',32<t<35,t)
        pg.wait_for_timeout(2600); ok(name+': and stops after bar 36',pg.evaluate('au.paused') and 35<pg.evaluate('au.currentTime')<36.5,pg.evaluate('au.currentTime'))
        pg.click('#tabs button[data-case=fifth]'); pg.click('#case-fifth .pb'); pg.wait_for_timeout(1200); t=pg.evaluate('au.currentTime'); ok(name+': "play bars 171 to 172" starts a bar early',BT[169]-.3<t<BT[171],t)
        pg.wait_for_timeout(2900); t=pg.evaluate('au.currentTime'); ok(name+': and stops after bar 172',pg.evaluate('au.paused') and BT[172]<t<BT[172]+1,t)
        pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(300)
        for cid,other in (('fifth','taneyev'),('return','taneyev'),('taneyev','fifth')):
            pg.click(f'#tabs button[data-case={other}]'); pg.evaluate('scrollTo(0,0)'); pg.evaluate('au.currentTime='+str(BT[dict(fifth=171,taneyev=35,**{'return':161})[cid]-1]+.1)); pg.wait_for_timeout(700)
            pg.locator(f'.flag[data-case={cid}]').click(position=dict(x=12,y=12)); ok(name+': flag in the score opens its case',pg.evaluate(f'!document.getElementById("case-{cid}").hidden'),cid)
        pg.click('#tabs button[data-case=return]'); pg.locator('#case-return button.src').first.click(); pg.wait_for_timeout(300); ok(name+': a file opens with the words marked',pg.evaluate('rec.open') and 'ends before it has returned' in pg.inner_text('#rt mark'),pg.inner_text('#rf'))
        mk=pg.evaluate('(()=>{const m=document.querySelector("#rt mark").getBoundingClientRect();return [m.top,innerHeight]})()'); ok(name+': the marked words are in view',0<mk[0]<mk[1],mk); pg.screenshot(path=f'{H}/shots/{name}-5-record-open.png'); pg.click('#rx'); ok(name+': the file closes',not pg.evaluate('rec.open'))
        # the two sounds: the same notes and bar times; the place is kept
        pressed='[...document.querySelectorAll("#snd button")].filter(b=>b.getAttribute("aria-pressed")==="true").map(b=>b.dataset.lib||b.dataset.seat).join()'
        ok(name+': at the start VSCO and the hall seat are pressed and the podium seat can be chosen',pg.evaluate(pressed)=='vsco,hall' and pg.evaluate('!document.querySelector("#snd button[data-seat=podium]").disabled&&document.getElementById("sndn").hidden'))
        pg.evaluate('au.pause()'); pg.evaluate('au.currentTime=100'); pg.wait_for_timeout(300); pg.click('#snd button[data-seat=podium]'); pg.wait_for_timeout(1200)
        ok(name+': the podium sound loads, same length, the place kept, still paused',pg.evaluate('au.dataset.k==="vsco/podium"&&au.duration>211&&au.duration<213&&Math.abs(au.currentTime-100)<.05&&au.paused'),pg.evaluate('[au.dataset.k,au.duration,au.currentTime,au.paused]'))
        ok(name+': the pressed buttons name the samples and the seat',pg.evaluate(pressed)=='vsco,podium',pg.evaluate(pressed))
        pg.click('#snd button[data-lib=bbc]'); pg.wait_for_timeout(1200)
        ok(name+': BBC from the podium seat loads, same length, the place kept, still paused',pg.evaluate('au.dataset.k==="bbc/podium"&&au.duration>211&&au.duration<213&&Math.abs(au.currentTime-100)<.05&&au.paused&&au.src===SND["bbc/podium"]'),pg.evaluate('[au.dataset.k,au.duration,au.currentTime,au.paused]'))
        ok(name+': BBC from the podium: both buttons pressed, and a line says it is directions only',pg.evaluate(pressed)=='bbc,podium' and pg.evaluate('!document.getElementById("sndn").hidden&&document.getElementById("sndn").textContent.includes("directions only")'),pg.evaluate(pressed))
        pg.click('#snd button[data-lib=berlin]'); pg.wait_for_timeout(1200)
        ok(name+': Berlin at the conductor\'s place loads, same length, the place kept, still paused',pg.evaluate('au.dataset.k==="berlin/podium"&&au.duration>211&&au.duration<213&&Math.abs(au.currentTime-100)<.05&&au.paused&&au.src===SND["berlin/podium"]'),pg.evaluate('[au.dataset.k,au.duration,au.currentTime,au.paused]'))
        ok(name+': Berlin at the conductor\'s place: both buttons pressed, and a line says it is directions only',pg.evaluate(pressed)=='berlin,podium' and pg.evaluate('!document.getElementById("sndn").hidden&&document.getElementById("sndn").textContent.includes("Berlin")&&document.getElementById("sndn").textContent.includes("directions only")'),pg.evaluate(pressed))
        pg.click('#snd button[data-seat=hall]'); pg.wait_for_timeout(1200)
        ok(name+': Berlin in the hall seat loads, the place kept, no note',pg.evaluate('au.dataset.k==="berlin/hall"&&au.src===SND["berlin/hall"]&&document.getElementById("sndn").hidden&&Math.abs(au.currentTime-100)<.05&&au.paused'),pg.evaluate('[au.dataset.k,au.currentTime]'))
        pg.click('#snd button[data-lib=bbc]'); pg.wait_for_timeout(1200)
        ok(name+': BBC in the hall seat: the podium seat can be chosen, no note',pg.evaluate('au.dataset.k==="bbc/hall"&&!document.querySelector("#snd button[data-seat=podium]").disabled&&document.getElementById("sndn").hidden&&Math.abs(au.currentTime-100)<.05'),pg.evaluate('[au.dataset.k,au.currentTime]'))
        pg.click('#snd button[data-lib=vsco]'); pg.wait_for_timeout(900); pg.click('#snd button[data-seat=podium]'); pg.wait_for_timeout(1200)
        ok(name+': back to VSCO the podium seat can be chosen again, no note',pg.evaluate('au.dataset.k==="vsco/podium"&&document.getElementById("sndn").hidden&&Math.abs(au.currentTime-100)<.05'),pg.evaluate('[au.dataset.k,au.currentTime]'))
        pg.evaluate('au.pause()'); pg.evaluate('au.currentTime=120'); pg.wait_for_timeout(300); pg.evaluate('document.querySelector("#snd button[data-lib=bbc]").click();document.querySelector("#snd button[data-lib=berlin]").click()'); pg.wait_for_timeout(1500)
        ok(name+': two changes of sound at once keep the place',pg.evaluate('(au.dataset.k==="berlin/hall"||au.dataset.k==="berlin/podium")&&Math.abs(au.currentTime-120)<.05&&au.paused'),pg.evaluate('[au.dataset.k,au.currentTime,au.paused]'))
        pg.evaluate('au.currentTime=100'); pg.click('#snd button[data-lib=vsco]'); pg.wait_for_timeout(900); pg.click('#snd button[data-seat=podium]'); pg.wait_for_timeout(1200)
        ok(name+': the six sounds are six recordings',pg.evaluate('new Set(Object.values(SND)).size===6&&Object.values(SND).every(x=>x.length>4000000)'))
        ok(name+': the sound buttons stay inside the page',pg.evaluate('[...document.querySelectorAll("#snd button")].every(b=>{const r=b.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth+1})'))
        pg.click('#play'); pg.wait_for_timeout(1200); pg.click('#snd button[data-seat=hall]'); pg.wait_for_timeout(1300); t=pg.evaluate('au.currentTime')
        ok(name+': changed back to the hall seat while it plays: it goes on from the same place',pg.evaluate('au.dataset.k==="vsco/hall"&&!au.paused') and 101<t<103.6,t); pg.click('#play'); pg.wait_for_timeout(200); ok(name+': and pauses',pg.evaluate('au.paused'))
        ok(name+': the build log is closed; its lists take no room',pg.evaluate('!document.getElementById("log").open&&document.getElementById("log").getBoundingClientRect().height<90'))
        pg.click('#log summary'); pg.wait_for_timeout(300); ok(name+': a click opens the build log; a file under one of its items opens with the words marked',pg.evaluate('document.getElementById("log").open&&document.getElementById("log").getBoundingClientRect().height>1500'))
        pg.locator('#mist button.src').first.click(); pg.wait_for_timeout(300); ok(name+': a file opens from the build log',pg.evaluate('rec.open&&!!document.querySelector("#rt mark")')); pg.click('#rx'); pg.screenshot(path=f'{H}/shots/{name}-10-build-log-open.png'); pg.click('#log summary'); pg.wait_for_timeout(200)
        views(pg,name,w<700)
        pg.evaluate('au.currentTime=0'); pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(300); pg.screenshot(path=f'{H}/shots/{name}-4-whole-page.png',full_page=True); ok(name+': no script errors',not errs,errs); pg.close()
    # motion reduced (a phone): nothing pulses, the ribbon moves bar by bar and the line moves inside the bar; what is lit stays right
    cx=b.new_context(viewport=dict(width=390,height=844),reduced_motion='reduce'); pg=cx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); name='reduced motion'
    pg.goto('file://'+PAGE+'#listen'); pg.wait_for_timeout(800); ok(name+': the address #listen opens the Listen view',pg.evaluate(VIS)==['listen'] and pg.evaluate(PRESSED)==['listen'])
    top(pg); listen_is(pg,name)                               # before the music begins: the ribbon stands at bar 1 and no line is marked
    for bar,u in ((36,3.5/6),(171,2.5/6),(210,4.5/6)):
        seek(pg,bar,u); listen_is(pg,name); r=pg.evaluate(RULER('#lst')); c=next(c for c in r['cells'] if c['n']==bar)
        ok(name+': the ribbon stands at the beginning of the bar, the line is inside the bar',abs(c['l']-(r['left']+r['w']*.35))<1.5 and abs(r['x']-c['l']-u*c['w'])<1.5,(bar,c,r['x']))
    pg.screenshot(path=f'{H}/shots/reduced-motion-listen-bar-210.png'); show(pg,'watch')
    for bar,u in ((1,.5/6),(36,3.5/6),(210,2/6+.01)): seek(pg,bar,u); watch_is(pg,name,calm=True); ruler_is(pg,name,'#strip','Watch')
    pg.click('#play'); pg.wait_for_timeout(1500); watch_is(pg,name,calm=True); pg.click('#play'); ok(name+': plays and pauses',pg.evaluate('au.paused&&au.currentTime>1'))
    ok(name+': no script errors',not errs,errs); cx.close()
    b.close()
for g in sorted(N): print(f'{N[g]:4} {g}')
print('\n'.join(['FAILED:']+BAD) if BAD else f'ALL PASS: {sum(N.values())} checks'); sys.exit(bool(BAD))
