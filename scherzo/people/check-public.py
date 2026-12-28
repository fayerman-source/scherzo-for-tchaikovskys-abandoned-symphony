#!/usr/bin/env python3
"""Checks every «quotation» in the people files against whatever source texts are present in ../../primary/.
Made for a copy of the project that holds only the sources free to pass on: a quotation whose source is not
there is reported as NOT HERE, not as a failure. The six check-NAME.py scripts are stricter (they tie each
quotation to its stated file and line) and need every source.
Text is reduced to letters, old Russian spelling folded, so spacing, punctuation and scan dirt do not matter.
EXACT = found letter for letter. CLOSE = found with at least 85% of letters agreeing (bad scan).
Run: python3 -I check-public.py [-v]"""
import re,sys,os,glob
from collections import Counter
from difflib import SequenceMatcher
HERE=os.path.dirname(os.path.abspath(__file__)); PRIM=os.path.normpath(HERE+'/../../primary')
def norm(s):
    s=s.lower().translate(str.maketrans({'ё':'е','ѣ':'е','і':'и','ѳ':'ф','ѵ':'и','ъ':None}))
    return re.sub(r'[^a-zа-яà-ÿ]','',s)
SRC={os.path.basename(f):norm(open(f,encoding='utf-8',errors='replace').read()) for f in sorted(glob.glob(PRIM+'/*.txt'))}
def close(k,t):
    votes=Counter()
    for i in range(0,len(k)-4,2):
        j=t.find(k[i:i+5])
        while j>=0: votes[(j-i)//10]+=1; j=t.find(k[i:i+5],j+1)
    best=0
    for b,_ in votes.most_common(6):
        for a in range(max(0,b*10-12),b*10+22,3): best=max(best,SequenceMatcher(None,k,t[a:a+len(k)],autojunk=False).ratio())
    return best
def find(k):
    for f,t in SRC.items():
        if k in t: return 'EXACT',f
    if len(k)<25: return 'NOT HERE',None
    b=max(((close(k,t),f) for f,t in SRC.items()),default=(0,None))
    return ('CLOSE',b[1]) if b[0]>=.85 else ('NOT HERE',None)
v='-v' in sys.argv; tot=Counter()
for md in sorted(glob.glob(HERE+'/*.md')):
    if os.path.basename(md)=='BRIEF.md': continue
    text=re.sub(r'(?m)^> ?','',open(md,encoding='utf-8').read()); c=Counter()
    for q in re.findall(r'«([^»]+)»',text):
        pieces=[norm(p) for p in re.split(r'\s*(?:…|\.\.\.|\[\.\.\.\])\s*',q)]; pieces=[p for p in pieces if len(p)>=8]
        if not pieces or not re.search('[а-яà-ÿ]',q.lower()): c['skipped (too short or not Russian/French)']+=1; continue
        r=[find(p) for p in pieces]; kind='NOT HERE' if any(x[0]=='NOT HERE' for x in r) else 'CLOSE' if any(x[0]=='CLOSE' for x in r) else 'EXACT'; c[kind]+=1
        if v: print(f'  {kind:8} {q[:70]!r} {r[0][1] or ""}')
    tot+=c; print(f'{os.path.basename(md):22}', ', '.join(f'{c[k]} {k}' for k in ('EXACT','CLOSE','NOT HERE','skipped (too short or not Russian/French)') if c[k]))
print(f'ALL: {tot["EXACT"]} exact, {tot["CLOSE"]} close, {tot["NOT HERE"]} whose source is not in this copy; {len(SRC)} source texts present')
