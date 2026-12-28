#!/usr/bin/env python3
"""python3 test.py  ->  checks index.html (the whole scherzo) against the record and in a real browser; pictures go to shots/.
It reads the finished page, not the code that built it, and has its own small reader for the note files."""
import os,re,sys,io,json,html,base64,importlib.util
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
ok('ten rounds in the votes table',N.get('vote figures in record',0)==10,N.get('vote figures in record'))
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
ok('says it is not by Tchaikovsky','not by Tchaikovsky' in text); ok('credits Dan Price','Dan Price' in text and 'No code or text of his' in text)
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
ok('the page is not heavier than it must be',len(h.encode())<7_500_000,len(h.encode()))
# 5. a real browser, phone and desktop
from playwright.sync_api import sync_playwright
os.makedirs(H+'/shots',exist_ok=True)
CUR='(()=>{const c=cur.getBoundingClientRect(),r=roll.getBoundingClientRect(),s=sc.getBoundingClientRect();const f=(c.left+1-r.left)/r.width;const t=[...document.querySelectorAll(".tile")].find(i=>{const q=i.getBoundingClientRect();return q.left<=c.left+1&&c.left+1<=q.right});return {f,inview:c.left>s.left&&c.left<s.right,tile:!!t&&t.complete&&t.naturalWidth>0,k:t?+t.dataset.k:-1}})()'
GAPS='(()=>{const q=[...document.querySelectorAll(".tile")].map(i=>i.getBoundingClientRect()),r=roll.getBoundingClientRect();let bad=0;for(let k=0;k+1<q.length;k++){const d=q[k].right-q[k+1].left;if(d<0||d>3)bad++;if(Math.abs(q[k].height-r.height)>.5||Math.abs(q[k].top-r.top)>.5)bad++}return [bad,Math.abs(q[0].left-r.left),Math.abs(q[q.length-1].right-r.right),r.width/r.height]})()'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for name,w,hh in (('desktop',1366,768),('phone',390,844)):
        pg=b.new_page(viewport=dict(width=w,height=hh)); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.goto('file://'+PAGE); pg.wait_for_timeout(800); pg.screenshot(path=f'{H}/shots/{name}-1-open.png')
        ok(name+': no sideways scroll',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        ok(name+': sound loaded, 3 minutes 31 with its lead-in and tail',pg.evaluate('au.duration>211&&au.duration<213'),pg.evaluate('au.duration'))
        ok(name+': first tile and the names loaded',pg.evaluate('document.querySelector(".tile").naturalWidth>2000&&names.naturalWidth>20'))
        ok(name+': the far tiles wait',pg.evaluate('[...document.querySelectorAll(".tile")].slice(-3).every(i=>i.loading==="lazy")'))
        g=pg.evaluate(GAPS); ok(name+': tiles lie side by side, no gap, full height',g[0]==0 and g[1]<.6 and g[2]<1.5 and abs(g[3]-rw/rh)<.02,g)
        pg.click('#play'); pg.wait_for_timeout(2500); t=pg.evaluate('au.currentTime'); ok(name+': plays',2<t<3.2 and not pg.evaluate('au.paused'),t)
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
        pg.evaluate('au.currentTime=0'); pg.wait_for_timeout(300); pg.screenshot(path=f'{H}/shots/{name}-4-whole-page.png',full_page=True); ok(name+': no script errors',not errs,errs); pg.close()
    b.close()
for g in sorted(N): print(f'{N[g]:4} {g}')
print('\n'.join(['FAILED:']+BAD) if BAD else f'ALL PASS: {sum(N.values())} checks'); sys.exit(bool(BAD))
