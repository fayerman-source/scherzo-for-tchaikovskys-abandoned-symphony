#!/usr/bin/env python3
"""Copy the themes to court/round1/ under letters, in a shuffled order, with the authors' names removed. The key stays in court/KEY-round1.json (judges must not open it)."""
import os,re,json,random,glob,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__))+'/..'; src=sorted(glob.glob(H+'/themes/*-[12].py')); random.Random(1893).shuffle(src)
out=H+'/court/round1'; os.makedirs(out,exist_ok=True); key={}
NAMES='balakirev|borodin|cui|mussorgsky|musorgsky|rimsky|korsakov|taneyev|taneev'
for i,f in enumerate(src):
    L='ABCDEFGHIJKLMNOP'[i]; s=open(f,encoding='utf-8').read(); key[L]=os.path.basename(f)
    s=re.sub(r"^TITLE\s*=.*$",f"TITLE='Theme {L}'",s,count=1,flags=re.M)
    hits=re.findall(NAMES,s,flags=re.I)
    if hits: print('NAME LEFT IN',f,hits)
    open(f'{out}/{L}.py','w',encoding='utf-8').write(s)
    subprocess.run([sys.executable,H+'/tools/score.py','engrave',f'{out}/{L}.py'],capture_output=True)
    with open(f'{out}/{L}-harmony.txt','w') as o: subprocess.run([sys.executable,H+'/tools/score.py','harmony',f'{out}/{L}.py'],stdout=o)
json.dump(key,open(H+'/court/KEY-round1.json','w'),indent=1); print(len(key),'themes ->',out)
