#!/usr/bin/env python3
"""Does every note sound? For a recording made by tools/render.py. A sampler gives no error for a key outside a patch: it gives nothing.
python3 tools/everynote.py events.json stemsdir
Two tests belong together. The first is in render.py itself: it plays every key of every patch once (ranges.json) and lists at each
render the notes whose key the patch does not hold. This file is the second, by the sound: the notes as sent (EVENTS=events.json)
against each line's own sound (STEMS=dir). A note counts as silent if from its start to its end (at least 0.2 s)
 - its line is below -80 dB, or
 - its own pitch (first three partials, 3% either side) holds less than a thousandth of the line's sound there.
Unpitched lines and kettledrums get the first of the two only. What this second test cannot see: a missing note under the ring of a
note of the same name just before it (its pitch is in the ring). The first test has no such gap for the fault it looks for."""
import sys,json,numpy as np
SR=44100; N='c c# d eb e f f# g ab a bb b'.split()
def name(k): o=k//12-1; return N[k%12]+("'"*(o-3) if o>=4 else '' if o==3 else ','*(3-o) if o<3 else '')   # Helmholtz from the small octave up; lower octaves with commas
def main(evf,stems):
    E=json.load(open(evf)); bars=[E['bars'][str(i)] for i in range(1,len(E['bars'])+1)]; total=0; silent=[]
    for j in E['jobs']:
        a=np.load(f"{stems}/{j['name']}.npy",mmap_mode='r'); p=j['name'].split('_')[0]; ons={}; notes=[]
        for t,k,x,y in j['events']:
            if k=='on': ons.setdefault(x,[]).append(t)
            elif k=='off': notes.append((ons[x].pop(0),t,x))
        for on,off,k in notes:
            total+=1; T=on     # the sound begins at the key-press, which the player sends a little before the beat
            seg=np.array(a[max(0,int(T*SR)):int((T+max(off-on,.2))*SR)]).astype(float).mean(1); lev=10*np.log10((seg**2).mean()+1e-14); why=None
            if lev<-80: why=f'line at {lev:.0f} dB'
            elif p not in('tri','cym','bd','timp'):
                seg=seg-seg.mean(); F=1<<15; S_=np.abs(np.fft.rfft(seg[:F]*np.hanning(min(len(seg),F)),F))**2; fr=np.fft.rfftfreq(F,1/SR); f0=440*2**((k-69)/12)
                band=lambda X:sum(X[(fr>f0*h*.97)&(fr<f0*h*1.03)].sum() for h in (1,2,3)); own=band(S_)
                if own<1e-3*S_.sum(): why=f'its pitch holds {10*np.log10(own/S_.sum()+1e-12):.0f} dB of the line there'
            if why: silent.append((j['name'],int(np.searchsorted(bars,T+j['early']+.02,'right')),round(T+j['early'],2),k,name(k),why))
    print(f'{total} notes in {len(E["jobs"])} lines; silent: {len(silent)}')
    for s in sorted(silent,key=lambda s:s[2]): print(f'  {s[0]:12} bar {s[1]:3}  {s[2]:7.2f} s  key {s[3]:3} {s[4]:8} {s[5]}')
    return silent
if __name__=='__main__': main(*sys.argv[1:3])
