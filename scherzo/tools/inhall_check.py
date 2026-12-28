import numpy as np, json, sys, subprocess
W,wav,ref=sys.argv[1:4]; SR=44100
P=json.load(open(W+'/plan.json'))
def pitch(x,near):
    x=x-x.mean(); F=1<<17; S_=np.abs(np.fft.rfft(x[:F]*np.hanning(min(len(x),F)),F)); fr=np.fft.rfftfreq(F,1/SR); f0=440*2**((near-69)/12); best=None
    for h in (1,2,3):
        m=(fr>f0*h*.944)&(fr<f0*h*1.059)
        if m.any() and (best is None or S_[m].max()>best[0]): i=np.flatnonzero(m)[S_[m].argmax()]; best=(S_[i],69+12*np.log2(fr[i]/h/440))
    return float(best[1])
# 1 pitch.
# a) By the numbers sent: in every play, key sent plus tuning sent (as the MIDI wheel value the plugin receives, top 8191) must be the written note.
# b) By ear of the machine, for every note sent on a tuned key (the only notes where our doing can put a pitch wrong): is the written pitch there,
#    or is a pitch 1, 2 or 4 semitones either side clearly stronger in what is new at the key-press? Each note in its own line's sound.
#    (Run over all notes this test gives false alarms on short notes in a ringing hall, so it is kept to the tuned ones.)
# c) Fine tuning of every held note over half a second that no other note of its line overlaps.
bars_=[P['bars'][str(i)] for i in range(1,len(P['bars'])+1)]; wrong=[]; tuned={}; allnotes={}; nsent=0
for s in P['stems']:
    bend=[e[2] for e in s['events'] if e[1]=='bend']; w=max(0,min(16383,(bend[0] if bend else 0)+8192))-8192; semis=w/4096; ons=[e for e in s['events'] if e[1]=='on']; ln=s['name'].rsplit('_',1)[0]
    assert len(ons)==len(s['notes']),s['name']
    for e,(on,off,k,*_) in zip(ons,s['notes']):
        nsent+=1; target=k+(12 if s['part']=='timp' else 0)
        if abs(e[2]+semis-target)>.01: wrong.append((s['name'],round(on,2),k,round(e[2]+semis-target,2)))
        allnotes.setdefault(ln,[]).append((on+s.get('lead',0),off-on,k,bool(w)))
print(f'pitch by the numbers sent: {nsent} notes; key plus tuning not the written note: {wrong or "none"}')
def strength(S_,fr,k):
    f0=440*2**((k-69)/12); return sum(S_[(fr>f0*h*.972)&(fr<f0*h*1.029)].max(initial=0)**2 for h in (1,2,3))
gross=[]; fine=[]; tested=0
for ln,ns in allnotes.items():
    if ln.startswith('timp'): continue
    ns.sort(); a=np.load(f'{W}/line-{ln}.npy',mmap_mode='r'); sus=ln.endswith('sus')
    for i,(T,d,k,tun) in enumerate(ns):
        if d<.12 or any(j!=i and T2<T+d-.02 and T2+d2>T+.02 for j,(T2,d2,_,_) in enumerate(ns)): continue
        if tun:
            w=int(min(max(d,.15),.3)*SR); i0=int((T+.02)*SR); seg=np.array(a[i0:i0+w]).mean(1); F=1<<15; fr=np.fft.rfftfreq(F,1/SR); win_=np.hanning(w)
            S_=np.abs(np.fft.rfft((seg-seg.mean())*win_[:len(seg)],F)); pre=np.array(a[max(0,i0-int(.04*SR)-w):max(0,i0-int(.04*SR))]).mean(1)
            if len(pre)==w: S_=np.sqrt(np.maximum(0,S_**2-np.abs(np.fft.rfft((pre-pre.mean())*win_,F))**2))      # only what is new since before the note
            own=strength(S_,fr,k); other=max((strength(S_,fr,k+q),q) for q in (-4,-2,-1,1,2,4)); tested+=1
            if other[0]>4*own: gross.append((ln,'bar %d'%int(np.searchsorted(bars_,T+.05,'right')),round(T,2),k,other[1]))
        if sus and d>.5: sg=np.array(a[int((T+.1)*SR):int((T+d)*SR)]).mean(1); fine.append((round(100*(pitch(sg,k)-k)),ln,round(T,2)))
out_=[x for x in fine if abs(x[0])>25]
print(f'pitch of the notes sent on a tuned key, in the sound: {tested} tested; another note than written clearly stronger (line, bar, time, written key, semitones off): {gross or "none"}')
print(f'fine tuning of the {len(fine)} held notes over half a second: median {np.median([x[0] for x in fine]):+.0f} cents, more than 25 cents out (cents, line, time): {out_ or "none"}')
def read(path): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-f','f32le','-ac','1','-ar','44100','-'],capture_output=True).stdout,np.float32)
a=read(wav); b=read(ref)
# 3 notes: pitch-class content bar by bar against the chosen recording
bars=[P['bars'][str(i)] for i in range(1,len(P['bars'])+1)]+[P['end']]
def chroma(x,t0,t1):
    seg=x[int(t0*SR):int(t1*SR)].astype(float); F=1<<16; S_=np.abs(np.fft.rfft(seg[:F]*np.hanning(min(len(seg),F)),F))**2; fr=np.fft.rfftfreq(F,1/SR); m=(fr>60)&(fr<2000); pc=np.round(69+12*np.log2(fr[m]/440)).astype(int)%12
    c=np.bincount(pc,weights=S_[m],minlength=12); return c/(np.linalg.norm(c)+1e-12)
sim=[float(chroma(a,bars[i],bars[i+1])@chroma(b,bars[i],bars[i+1])) for i in range(len(bars)-1)]
low=sorted((round(v,2),i+1) for i,v in enumerate(sim))[:10]
print(f'notes: pitch-class likeness to the chosen recording, bar by bar: median {np.median(sim):.2f}; bars under 0.6: {sum(v<.6 for v in sim)} of {len(sim)}; the ten least alike (likeness, bar): {low}')
