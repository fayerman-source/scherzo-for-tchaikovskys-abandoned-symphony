#!/usr/bin/env python3
"""python3 build.py <scratch folder>  ->  ../index.html : one file, works offline (score picture, sound and fonts inside).
Engraves draft 4 as one long line, reads where each bar begins from the engraving, and refuses to build if a quotation
or a bar of notes on the page is not in the file it names."""
import sys,os,re,json,base64,html,subprocess,io
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..'); W=sys.argv[1]; os.makedirs(W,exist_ok=True)
sys.path.insert(0,HERE); sys.path.insert(0,ROOT+'/scherzo/tools'); import content as D, score
from PIL import Image
LILY=ROOT+'/tools/lilypond/bin/lilypond'; PIECE=ROOT+'/scherzo/minute/M4.py'; SOUND=ROOT+'/scherzo/minute/sound/Scherzo, first minute, draft 4.mp3'; TIMES=ROOT+'/scherzo/minute/sound/draft-4-bar-times.json'
e=lambda s:html.escape(s,quote=True); b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def show(s): return re.sub(r'\*+','',s)          # the record is in Markdown; the page shows the words without the asterisks
# ---------- 1. the record must hold what the page says ----------
def must(phrase,f):
    t=open(f'{ROOT}/{f}',encoding='utf-8').read()
    if phrase not in t: raise SystemExit(f'NOT IN THE RECORD: {f}: {phrase[:90]}')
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
        for lab,p,f,b,txt,_ in s.get('notes',[]):
            if bar(f,p,b).strip()!=txt: raise SystemExit(f'{f} {p} bar {b} is {bar(f,p,b)!r}, the page says {txt!r}')
for v in D.VOTES: must(*v[4])
for m in D.MISTAKES: must(*m[1])
must(*D.PLAN_PROOF); must(D.GOAL.split('. ')[0], 'README.md'); assert D.GOAL in open(ROOT+'/README.md').read().replace('> ','')
# ---------- 2. engrave draft 4 as one line ----------
M=score.load(PIECE)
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
E0=score.load(PIECE); fold(E0); score.engrave(E0,W+'/full')
t=open(W+'/full.ly').read(); t=re.sub(r'\\header \{[^}]*\}','\\\\header { tagline=##f }',t)
a='\\paper { #(set-paper-size "a3") indent=20\\mm short-indent=14\\mm }'; assert a in t
t=t.replace(a,'#(set! paper-alist (cons \'("strip" . (cons (* 1500 mm) (* 400 mm))) paper-alist))\n\\paper { #(set-paper-size "strip") indent=16\\mm ragged-right=##t top-margin=4\\mm bottom-margin=4\\mm left-margin=4\\mm right-margin=4\\mm }')
i=t.rfind('\\layout {'); t=t[:i]+t[i:].replace('\\context { \\Score','\\context { \\Score \\override NonMusicalPaperColumn.line-break-permission = ##f \\override BarNumber.font-size = #1 ',1)
if not os.path.exists(W+'/strip.png') or open(W+'/strip.ly').read()!=t:
    open(W+'/strip.ly','w').write(t)
    for fmt in (['--svg'],['--png','-dresolution=150']):
        r=subprocess.run([LILY,*fmt,'-o',W+'/strip',W+'/strip.ly'],capture_output=True,text=True)
        if r.returncode: raise SystemExit(r.stderr[-800:])
svg=open(W+'/strip.svg').read(); vb=[float(x) for x in re.search(r'viewBox="([^"]+)"',svg)[1].split()]
nums={int(n):float(x) for x,y,n in re.findall(r'<g transform="translate\(([-\d.]+), ([-\d.]+)\)"[^>]*>\s*<text[^>]*>\s*<tspan>(\d+)</tspan>',svg) if float(y)<14}
assert sorted(nums)==list(range(1,M.BARS+1)),sorted(nums)
lines=[(float(x),float(h)) for x,h in re.findall(r'<g transform="translate\(([-\d.]+), [-\d.]+\)">\s*<rect x="[-\d.]+" y="[-\d.]+" width="0\.\d+" height="([\d.]+)"',svg)]
end=max(x for x,h in lines if h>3)                                            # the last bar line
X=[nums[b]+2.25 for b in range(1,M.BARS+1)]; X[0]=nums[1]+11; X.append(end)   # a bar number sits just left of its bar line; bar 1 begins after the time signature
assert all(X[i]<X[i+1] for i in range(M.BARS)),X
im=Image.open(W+'/strip.png').convert('L'); bb=im.point(lambda v:255 if v<200 else 0).getbbox(); top=max(0,bb[1]-14); bot=min(im.height,bb[3]+14)
full_w=im.width; right=min(im.width,bb[2]+24); im=im.crop((0,top,right,bot)); nw=int((nums[1]-.6)/vb[2]*full_w); nm=im.crop((0,0,nw,im.height)).quantize(16); nb=io.BytesIO(); nm.save(nb,'PNG',optimize=True); NAMES=base64.b64encode(nb.getvalue()).decode(); NF=nw/im.width
im=im.quantize(16); buf=io.BytesIO(); im.save(buf,'PNG',optimize=True); PNG=base64.b64encode(buf.getvalue()).decode()
FX=[round(x/vb[2]*full_w/im.width,5) for x in X]; assert FX[-1]<1
J=json.load(open(TIMES)); BT=[J['bars'][str(b)] for b in range(1,M.BARS+1)]+[J['end']]
# ---------- 3. the page ----------
def step(s):
    o=f'<li class="st"><div class="k">{e(s["k"])}</div><div class="b"><h4>{e(s["h"])}</h4>'
    if 'quote' in s:
        q,f=s['quote']; ru=' lang="ru"' if s.get('ru') else ''; o+=f'<blockquote{ru} data-proof="{e(q)}" data-file="{e(f)}">{e(show(q))}</blockquote>{cite(f,q)}'
    if 'notes' in s:
        o+='<table class="nt">'+''.join(f'<tr data-file="{e(f)}" data-part="{p}" data-bar="{b}"><th>{e(lab)}</th><td><code>{e(txt)}</code></td><td>{e(say)}</td></tr>' for lab,p,f,b,txt,say in s['notes'])+'</table>'
    o+=f'<p>{e(s["t"])}</p>'
    if 'img' in s: o+=f'<figure><img alt="{e(s["cap"])}" src="data:image/png;base64,{b64(ROOT+"/"+s["img"])}"><figcaption>{e(s["cap"])}</figcaption></figure>'
    return o+'</div></li>'
cases=''.join(f'<article class="case" id="case-{c["id"]}" data-a="{c["bars"][0]}" data-b="{c["bars"][1]}" hidden><h3>{e(c["title"])}</h3><p class="lead">{e(c["line"])}</p>'
              f'<p class="act"><button class="pb" data-a="{c["bars"][0]}" data-b="{c["bars"][1]}">{e(c.get("play") or "Play bars %d to %d"%c["bars"])}</button></p><ol class="steps">{"".join(step(s) for s in c["steps"])}</ol></article>' for c in D.CASES)
tabs=''.join(f'<button role="tab" data-case="{c["id"]}" aria-selected="false"><b>{i}</b><span>{e(c["title"].split(":")[0])}</span><small>{e(c["who"])}</small></button>' for i,c in enumerate(D.CASES,1))
flags=''.join(f'<button class="flag" data-case="{c["id"]}" style="left:{FX[c["bars"][0]-1]*100:.3f}%;width:{(FX[c["bars"][1]]-FX[c["bars"][0]-1])*100:.3f}%"><span>{i}</span></button>' for i,c in enumerate(D.CASES,1) if c['id']!='draft2')
flags+=''.join(f'<i class="tint" style="left:{FX[c["bars"][0]-1]*100:.3f}%;width:{(FX[c["bars"][1]]-FX[c["bars"][0]-1])*100:.3f}%"></i>' for c in D.CASES if c['id']!='draft2')
secs=''.join(f'<button data-bar="{b}" style="left:{(BT[b-1]-BT[0])/(BT[-1]-BT[0])*100:.2f}%">{e(n)}<small>bar {b}</small></button>' for b,n in D.SECTIONS)
votes=''.join(f'<tr data-proof="{e(p)}" data-file="{e(f)}"><th>{e(r)}</th><td>{e(w)}</td><td><b>{e(res)}</b></td><td>{e(n)}{cite(f,p)}</td></tr>' for r,w,res,n,(p,f) in D.VOTES)
mist=''.join(f'<li data-proof="{e(p)}" data-file="{e(f)}">{e(t)}{cite(f,p)}</li>' for t,(p,f) in D.MISTAKES)
lim=''.join(f'<li>{e(t)}</li>' for t in D.LIMITS)
face=lambda fam,f,w,st='normal':f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b64(HERE+'/fonts/'+f+'.woff2')}) format('woff2');font-weight:{w};font-style:{st};font-display:swap}}"
h=open(HERE+'/page.html').read()
put={'/*FONTS*/':face('Sofia','sofia','400 800')+face('Sofia Condensed','sofia-xc','500 900')+face('Display','display-italic','400','italic'),'<!--CASES-->':cases,'<!--TABS-->':tabs,'<!--FLAGS-->':flags,'<!--SECS-->':secs,
     '<!--VOTES-->':votes,'<!--MISTAKES-->':mist,'<!--LIMITS-->':lim,'<!--GOAL-->':e(D.GOAL),'/*DATA*/':json.dumps(dict(BT=BT,FX=FX,bars=M.BARS,REC=REC),ensure_ascii=False).replace('</','<\\/'),'/*APP*/':open(HERE+'/app.js').read(),
     'NAMES_PNG':'data:image/png;base64,'+NAMES,'NAMES_W':f'{NF*100:.3f}%','SCORE_PNG':'data:image/png;base64,'+PNG,'SCORE_RATIO':f'{im.width}/{im.height}','SOUND_MP3':'data:audio/mpeg;base64,'+b64(SOUND)}
for a,b in put.items(): assert a in h,a; h=h.replace(a,b)
assert '/home/' not in h and '\u2014' not in re.sub(r'<blockquote lang="ru".*?</blockquote>|const DATA=.*?;\n|data-p="[^"]*"','',h,flags=re.S)       # a dash only inside a Russian quotation, as printed, and in the record files carried inside the page
open(HERE+'/../index.html','w').write(h); print('index.html',len(h)//1024,'KB; score',im.size,'bars at',FX[:3],'...')
