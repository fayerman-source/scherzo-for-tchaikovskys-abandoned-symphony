#!/usr/bin/env python3
"""Find every quotation of TCHAIKOVSKY.md in its source file.
Numbered quotes: text match (old spelling and OCR noise allowed) AND the raw find-string must be in the file.
All other «...» with 3+ words: searched in all sources. Usage: check-TCHAIKOVSKY.py [--fill] [-v]"""
import re,sys,os
from difflib import SequenceMatcher
from collections import Counter
H=os.path.dirname(os.path.abspath(__file__)); P=H+'/../../primary/'
S={'VM1':'chaikovsky-von-meck-correspondence-vol1-1934-ocr.txt','VM2':'chaikovsky-von-meck-correspondence-vol2-1935-ocr.txt',
'VM3':'chaikovsky-von-meck-correspondence-vol3-1936-ocr.txt','TAN':'chaikovsky-taneev-letters-1916-ocr.txt','BAL':'balakirev-chaikovsky-letters-1912-ocr.txt',
'LET':'chaikovsky-letters-eflat-symphony-concerto3-1889-1893-ru.txt','MOD1':'modest-chaikovsky-life-vol1-1840-1877-ru.txt',
'MOD3':'modest-chaikovsky-life-vol3-1902-ocr.txt','KLI':'klimov-2020-symphony-manuscripts.txt'}
M={'і':'и','i':'и','ї':'и','ѣ':'е','Ѣ':'е','ё':'е','ѳ':'ф','ө':'ф','й':'и','ъ':'','Ъ':'е'}
def norm(t):
    o=[];ix=[]
    for i,c in enumerate(t):
        c=M.get(c,c.lower()); c=M.get(c,c) if c!='е' else c
        if c.isalpha():
            o.append(c); ix.append(i)
    return ''.join(o),ix
T={};N={};G={}
def load(k):
    if k not in T:
        T[k]=open(P+S[k],errors='replace').read(); N[k]=norm(T[k])
        g={}; s=N[k][0]
        for i in range(len(s)-6): g.setdefault(s[i:i+7],[]).append(i)
        G[k]=g
def locate(q,k):
    load(k); n=norm(q)[0]; s,ix=N[k]; v=Counter()
    for i in range(len(n)-6):
        for p in G[k].get(n[i:i+7],())[:400]: v[(p-i)//25]+=1
    best=(0,0,0)
    for b,_ in v.most_common(4):
        a=max(0,b*25-40); w=s[a:a+len(n)+110]
        m=[x for x in SequenceMatcher(None,n,w,autojunk=False).get_matching_blocks() if x.size>2]
        if not m: continue
        lo=m[0].b;hi=m[-1].b+m[-1].size; r=2*sum(x.size for x in m)/(len(n)+hi-lo)
        if r>best[0]: best=(r,ix[a+lo],ix[a+hi-1]+1)
    return best
F=H+'/TCHAIKOVSKY.md'; md=open(F).read(); fill='--fill' in sys.argv; v='-v' in sys.argv
R=re.compile(r'(\*\*(Q\d+)\*\*.*?\n> «)(.+?)(»\n>\n.*?\n> (\w+) · find: )(\[\[find\]\]|`[^`\n]+`)',re.S)
rows=[]
def one(m):
    q,k,f=m[3],m[5],m[6]; load(k); r,a,b=locate(q,k); raw=T[k][a:b]
    if fill:
        c=[l.strip() for l in raw.split('\n')]; c=[l[j:j+45].strip() for l in c for j in (0,12) if len(l[j:j+45])>17 and '`' not in l]
        c=[x for x in c if T[k].count(x)==1]; f='`'+max(c,key=lambda x:(min(len(x),30),sum(ch.isalpha() or ch==' ' for ch in x)/len(x)))+'`'
    rows.append((m[2],k,r,f.strip('`') in T[k],q,raw)); return m[1]+m[3]+m[4]+f
new=R.sub(one,md)
if fill: open(F,'w').write(new)
ids=re.findall(r'^\*\*(Q\d+)\*\*',md,re.M)
bad=[r for r in rows if r[2]<.85 or not r[3]]
for r in rows:
    if v or r in bad: print(f'{r[0]} {r[1]} {r[2]:.3f} find={"ok" if r[3] else "MISSING"}'+(f'\n   MD : {r[4]}\n   RAW: '+re.sub(r'\s*\n\s*',' / ',r[5]) if v and r[2]<.97 or r in bad else ''))
print(f'numbered: {len(ids)} in text, {len(rows)} checked, {len(bad)} failed; exact {sum(r[2]>.995 for r in rows)}, close (97%+) {sum(.97<=r[2]<=.995 for r in rows)}, repaired (85-97%) {sum(.85<=r[2]<.97 for r in rows)}')
rest=R.sub('',md); fail=0; n=0
for q in re.findall(r'«([^»]+)»',rest):
    if len(q.split())<3: continue
    n+=1; r,k,raw=max(((lambda x:(x[0],k,T[k][x[1]:x[2]]))(locate(q,k)) for k in S),key=lambda x:x[0])
    if r<.85: fail+=1
    if v or r<.85: print(f'  inline {k} {r:.3f} {q[:90]}'+('' if r>.97 else '\n      RAW '+re.sub(r'\s+',' ',raw)))
print(f'inline quotes of 3+ words: {n} checked, {fail} failed')
sys.exit(bool(bad or fail or len(ids)!=len(rows)))
