"""Every part-bar that differs between N7 and N8. Run from scherzo/: python3 section7/compare-N7-N8.py"""
def P(f):
    ns={}; exec(open(f).read(),ns); return ns
a=P('section6/N7.py'); b=P('section7/N8.py'); n=0
assert list(a['P'])==list(b['P']) and all(a[k]==b[k] for k in('IDEA','TIME','KEY','TEMPO','BEAT','BARS'))
for p in a['P']:
    assert len(a['P'][p])==len(b['P'][p])==217
    for i,(x,y) in enumerate(zip(a['P'][p],b['P'][p]),1):
        if x!=y: n+=1; print(f'{p:5} {i}: {x}   ->   {y}')
print(n,'part-bars differ; title:',a['TITLE']==b['TITLE'] and 'same' or b['TITLE'])
