#!/usr/bin/env python3
"""python3 build.py <scratch folder>  ->  ../index.html : one file, works offline (score, sound and fonts inside).
Engraves the whole scherzo (N8, 217 bars) as one long line, reads where each bar begins from the engraving, cuts the line into
tiles of equal height, and refuses to build if a quotation or a bar of notes on the page is not in the file it names."""
import sys,os,re,json,base64,html,subprocess,io
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..'); W=sys.argv[1]; os.makedirs(W,exist_ok=True)
sys.path.insert(0,HERE); sys.path.insert(0,ROOT+'/scherzo/tools'); import content as D, score
from PIL import Image
Image.MAX_IMAGE_PIXELS=None                       # the strip is our own picture, and long
LILY=ROOT+'/tools/lilypond/bin/lilypond'; PIECE=ROOT+'/scherzo/section7/N8.py'; SOUND=ROOT+'/scherzo/whole/sound/Scherzo, whole, draft 1, VSCO samples, top notes mended.mp3'; TIMES=ROOT+'/scherzo/whole/sound/draft-1-times.json'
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
# ---------- 3. the sound, encoded again for the page only (the original is not touched) ----------
MP3=W+'/sound-vsco-128k.mp3'
if not os.path.exists(MP3) or os.path.getmtime(MP3)<os.path.getmtime(SOUND):
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SOUND,'-codec:a','libmp3lame','-b:a','128k','-ac','2','-ar','44100','-map_metadata','-1',MP3],capture_output=True,text=True)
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
tabs=''.join(f'<button role="tab" data-case="{c["id"]}" aria-selected="false"><b>{i}</b><span>{e(c["title"].split(":")[0])}</span><small>{e(c["who"])}</small></button>' for i,c in enumerate(D.CASES,1))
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
face=lambda fam,f,w,st='normal':f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b64(HERE+'/fonts/'+f+'.woff2')}) format('woff2');font-weight:{w};font-style:{st};font-display:swap}}"
h=open(HERE+'/page.html').read()
put={'/*FONTS*/':face('Sofia','sofia','400 800')+face('Sofia Condensed','sofia-xc','500 900')+face('Display','display-italic','400','italic'),'<!--CASES-->':cases,'<!--TABS-->':tabs,'<!--FLAGS-->':flags,'<!--SECS-->':secs,'<!--MAP-->':smap,
     '<!--VOTES-->':votes,'<!--MISTAKES-->':mist,'<!--LIMITS-->':lim,'<!--GOAL-->':e(D.GOAL),'/*DATA*/':json.dumps(dict(BT=BT,FX=FX,TL=TL,bars=M.BARS,REC=REC),ensure_ascii=False).replace('</','<\\/'),'/*APP*/':open(HERE+'/app.js').read(),
     'NAMES_PNG':'data:image/png;base64,'+NAMES,'NAMES_W':f'{NF*100:.4f}%','<!--TILES-->':tiles,'SCORE_RATIO':f'{im.width}/{im.height}','SOUND_MP3':'data:audio/mpeg;base64,'+b64(MP3)}
for a,b in put.items(): assert a in h,a; h=h.replace(a,b)
assert '/home/' not in h and '\u2014' not in re.sub(r'<blockquote lang="ru".*?</blockquote>|const DATA=.*?;\n|data-p="[^"]*"','',h,flags=re.S)       # a dash only inside a Russian quotation, as printed, and in the record files carried inside the page
open(HERE+'/../index.html','w').write(h)
print(f'index.html {len(h.encode())/1048576:.2f} MB: sound {os.path.getsize(MP3)*4//3//1024} KB, score {kb//1024} KB in {len(cuts)-1} tiles of {TILE} px (picture {im.size}), record {len(json.dumps(REC))//1024} KB; bars at',FX[:3],'...',FX[-2:])
