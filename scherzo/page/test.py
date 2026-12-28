#!/usr/bin/env python3
"""python3 test.py  ->  checks index.html against the record and in a real browser; pictures go to shots/.
It reads the finished page, not the code that built it, and has its own small reader for the note files."""
import os,re,sys,html,importlib.util
sys.dont_write_bytecode=True
os.environ.pop('DISPLAY',None); os.environ.pop('WAYLAND_DISPLAY',None)
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(H+'/../..'); PAGE=H+'/index.html'; h=open(PAGE,encoding='utf-8').read(); BAD=[]; N={}
def ok(group,cond,what=''):
    N[group]=N.get(group,0)+1
    if not cond: BAD.append(f'{group}: {what}')
un=html.unescape; strip=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
# 1. every quotation and proof phrase is in the file named beside it, word for word
for m in re.finditer(r'<(blockquote|tr|li)([^>]*?)data-proof="([^"]*)" data-file="([^"]*)"[^>]*>(.*?)</\1>',h,re.S):
    tag,_,proof,f,body=m.groups(); proof=un(proof); f=un(f); path=f'{ROOT}/{f}'
    ok('proof in record',os.path.exists(path) and proof in open(path,encoding='utf-8').read(),f'{f}: {proof[:70]}')
    if tag=='blockquote': ok('quotation shown as recorded',un(strip(body))==re.sub(r'\*+','',proof),proof[:60]); ok('file named under quotation',f'<button class="src" data-f="{html.escape(f)}' in h[m.end():m.end()+200],f)
    if tag=='tr':
        res=un(strip(re.findall(r'<td>(.*?)</td>',body,re.S)[1])); ok('vote figures in record',all(d in re.sub(r'\*','',proof) for d in re.findall(r'\d+|REVISE|CONTINUE|YES',res.replace('stands','YES'))),(res,proof))
ok('there are quotations',N.get('quotation shown as recorded',0)>=14,N)
import json
REC=json.loads(re.search(r'const DATA=(\{.*?\});\n',h,re.S)[1].replace('<\\/','</'))['REC']
for f,p in re.findall(r'<button class="src" data-f="([^"]*)" data-p="([^"]*)">',h):
    f=un(f); p=un(p); log=f.startswith('build/DECISIONS.md'); real=open(f'{ROOT}/'+f.split(',')[0],encoding='utf-8').read()
    ok('record inside the page is the file',(p in real and p in REC[f] and len(REC[f])<6000) if log else REC[f]==real,f); ok('marked words are in it',p in REC[f],p[:50])
for f,t in REC.items(): ok('no private word in an embedded file',not re.search(r'(?!x)x',t),f)
# 2. every bar of notes shown is that bar in that file
def bars(f,p):
    sp=importlib.util.spec_from_file_location('x',f'{ROOT}/{f}'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); out=[]
    for s in m.P[p]: out.append(out[-1] if s.strip()=='%' and out else s)
    return out
for f,p,b,code in re.findall(r'<tr data-file="([^"]*)" data-part="(\w+)" data-bar="(\d+)"><th>.*?</th><td><code>(.*?)</code>',h,re.S):
    ok('notes as in the file',bars(un(f),p)[int(b)-1].strip()==un(code),(f,p,b,un(code)))
ok('there are note rows',N.get('notes as in the file',0)>=10,N)
# 3. the goal is the locked one; hard limits on wording
goal=un(strip(re.search(r'<section id="goal">.*?<blockquote>(.*?)</blockquote>',h,re.S)[1])); ok('goal as locked',goal in open(ROOT+'/README.md').read().replace('> ',''),goal[:60])
text=un(strip(re.sub(r'<(script|style)\b.*?</\1>|src="data:[^"]*"','',h,flags=re.S)))
for w in ('no sketch survives','by Tchaikovsky himself','the first AI','world premiere','/home/'): ok('forbidden wording',w.lower() not in text.lower(),w)
ok('says it is not by Tchaikovsky','not by Tchaikovsky' in text); ok('credits Dan Price','Dan Price' in text and 'No code or text of his' in text)
ok('one file, nothing fetched',not re.search(r'(src|href)="(?!data:|#)[^"]+"',h),re.findall(r'(?:src|href)="(?!data:|#)[^"]{0,60}',h)[:3])
# 4. a real browser, phone and desktop
from playwright.sync_api import sync_playwright
os.makedirs(H+'/shots',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for name,w,hh in (('desktop',1366,768),('phone',390,844)):
        pg=b.new_page(viewport=dict(width=w,height=hh)); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.goto('file://'+PAGE); pg.wait_for_timeout(500); pg.screenshot(path=f'{H}/shots/{name}-1-open.png')
        ok(name+': no sideways scroll',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        ok(name+': sound loaded',pg.evaluate('au.duration>49&&au.duration<56'),pg.evaluate('au.duration'))
        ok(name+': score picture loaded',pg.evaluate('pic.naturalWidth>3000&&names.naturalWidth>20'))
        pg.click('#play'); pg.wait_for_timeout(2500); t=pg.evaluate('au.currentTime'); ok(name+': plays',2<t<3.2 and not pg.evaluate('au.paused'),t)
        x1=pg.evaluate('cur.getBoundingClientRect().left+sc.scrollLeft'); pg.wait_for_timeout(1500); x2=pg.evaluate('cur.getBoundingClientRect().left+sc.scrollLeft'); ok(name+': cursor moves',x2>x1+5,(x1,x2))
        ok(name+': bar shown',pg.inner_text('#nb') in ('Bar 3','Bar 4','Bar 5'),pg.inner_text('#nb'))
        pg.evaluate('au.currentTime=33.6'); pg.wait_for_timeout(900); ok(name+': bar 36 at 34 s',pg.inner_text('#nb')=='Bar 36',pg.inner_text('#nb'))
        r=pg.evaluate('(()=>{const c=cur.getBoundingClientRect(),s=sc.getBoundingClientRect();return [c.left-s.left,s.width]})()'); ok(name+': cursor kept in view',0<r[0]<r[1],r)
        pg.screenshot(path=f'{H}/shots/{name}-2-playing.png'); pg.click('#play'); ok(name+': pauses',pg.evaluate('au.paused'))
        for i,cid in enumerate(('taneyev','trap','draft2')):
            pg.click(f'#tabs button[data-case={cid}]'); vis=pg.evaluate('[...document.querySelectorAll(".case")].filter(c=>!c.hidden).map(c=>c.id)'); ok(name+': case opens',vis==['case-'+cid],vis)
            ok(name+': case has steps',pg.locator(f'#case-{cid} .st').count()>=5)
            pg.locator(f'#case-{cid}').scroll_into_view_if_needed(); pg.evaluate(f'document.getElementById("case-{cid}").scrollIntoView()'); pg.wait_for_timeout(250); pg.screenshot(path=f'{H}/shots/{name}-3-case-{cid}.png')
            ok(name+': no sideways scroll with case open',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),cid)
        ok(name+': evidence picture loaded',pg.evaluate('document.querySelector("#case-draft2 figure img").naturalWidth>500'))
        pg.click('#case-taneyev >> xpath=preceding::button[@data-case="taneyev"][1]'); pg.click('#case-taneyev .pb'); pg.wait_for_timeout(1200); t=pg.evaluate('au.currentTime'); ok(name+': "play bars 35 to 36" starts a bar early',32<t<35,t)
        pg.wait_for_timeout(2600); ok(name+': and stops after bar 36',pg.evaluate('au.paused') and 35<pg.evaluate('au.currentTime')<36.5,pg.evaluate('au.currentTime'))
        pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(200); pg.evaluate('sc.scrollLeft=1e6'); pg.wait_for_timeout(100)
        if pg.locator('.flag[data-case=taneyev]').is_visible(): pg.locator('.flag[data-case=taneyev]').click(); ok(name+': flag in the score opens its case',pg.evaluate('!document.getElementById("case-taneyev").hidden'))
        pg.locator('#case-taneyev button.src').first.click(); pg.wait_for_timeout(300); ok(name+': a file opens with the words marked',pg.evaluate('rec.open') and 'Меня привлекает' in pg.inner_text('#rt mark'),pg.inner_text('#rf'))
        mk=pg.evaluate('(()=>{const m=document.querySelector("#rt mark").getBoundingClientRect();return [m.top,innerHeight]})()'); ok(name+': the marked words are in view',0<mk[0]<mk[1],mk); pg.screenshot(path=f'{H}/shots/{name}-5-record-open.png'); pg.click('#rx'); ok(name+': the file closes',not pg.evaluate('rec.open'))
        pg.screenshot(path=f'{H}/shots/{name}-4-whole-page.png',full_page=True); ok(name+': no script errors',not errs,errs); pg.close()
    b.close()
for g in sorted(N): print(f'{N[g]:4} {g}')
print('\n'.join(['FAILED:']+BAD) if BAD else f'ALL PASS: {sum(N.values())} checks'); sys.exit(bool(BAD))
