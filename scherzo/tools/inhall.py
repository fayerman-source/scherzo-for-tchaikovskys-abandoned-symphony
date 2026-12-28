#!/usr/bin/env python3
"""The piece through a library that was recorded in its own hall, each player in their own seat (Berlin Free Orchestra; BBC Symphony
Orchestra Discover). Both run only inside their makers' plugins, on Windows, so the work is in steps:

  1  LIB=vsco EVENTS=events.json python3 tools/render.py section7/N8.py none.wav      the notes exactly as our own player sends them
     LIB=vsco STEMS=dir python3 tools/render.py section7/N8.py chosen.wav             the chosen recording line by line, to compare with
  2  python3 tools/inhall.py plan berlin events.json cal.json plan.json               this file: what to send to the plugin, play by play
  3  (Windows) python hall_render.py plan.json outdir                                 tools/win/: plays each line through the plugin
  4  python3 tools/inhall.py finish outdir stemsdir chosen.mp3 out.wav report.txt     balance, the three unpitched instruments, loudness

What is ours and what is the library's. The notes, their lengths, the bar times and the dynamic of every note are the score's, the same
as in our other recordings. The seat of every player and the hall are the library's: nothing is panned and no room is added.

Loudness. A library answers to "mf" in its own way and several of these instruments do not answer at all (one recorded dynamic).
So each line is played at the library's own level and then turned up or down so that the loudness follows the same law as in our
VSCO recording: held notes in proportion to the dynamic, short notes with the square of the key velocity. The turning is done on
the finished sound, never by the plugin's volume control, and a line is split over several plays so that the ring of a note in the
hall is left alone: a note joins a play only if every note of that play that ended in the last 2.5 seconds has a gain within
1.5 dB of its own; a ring is held at its note's gain for 2 seconds and only then led to the next note's.

Two players on one note. Flute 1 and 2, the four horns, and in the Berlin set the two violin sections (it has one) play from the same
recordings, so a unison would be one recording twice, a few milliseconds apart: a hollow colour and too loud. Each library stretches
one recording over several keys (measured: tools/win/hall_cal.py zones and pairs; Berlin 1 to 3 keys as a rule, BBC Discover 6). Where two lines
of one instrument start the same note together, the later line is sent a nearby key that is a different recording, tuned back to
pitch, if there is one within a whole tone; if not (always so in the BBC set) its note is not sent and the first line's note is
raised by what one more player adds (3 dB for two): the section plays the unison once."""
import sys,os,json,re
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
HOLD=2.0; NEAR=2.5; STEP=1.5; CAPSTART=.12; UNISON=.04
def fam(p): return re.sub(r'\d+$','',re.sub(r'pz$','',p))
def _art(p,kind): return 'hit' if p=='timp' else 'pizz' if p.endswith('pz') else 'sus' if kind=='sus' else 'spic' if fam(p) in('vn','va','vc','cb') else 'sho'
BERLIN=dict(shift=[1,-1,2,-2],art=_art,key=lambda p,k: k+12 if p=='timp' else k,ours=('tri','cym','bd'),fam={})         # its pitch bend reaches a whole tone
BBC=dict(shift=[],art=_art,key=BERLIN['key'],ours=('tri','cym','bd'),fam={'vn1':'vn1','vn2':'vn2','vn2pz':'vn2','tb3':'btb'})   # two violin sections of its own, and a bass trombone
LIBS=dict(berlin=BERLIN,bbc=BBC)
def plan(lib,evf,calf,out):
    import render
    L=LIBS[lib]; E=json.load(open(evf)); CAL=json.load(open(calf)); VS=json.load(open(HERE+'/calibration-vsco.json')); ABS=VS['vn1/sus']['measured']
    def resp(c,v):
        """how much softer the library itself plays at this dynamic step than at its loudest, dB. The measuring is of single notes, and where the
        library takes turns between several recordings of a note they differ a little: so middle of three, never falling as the step rises,
        and an instrument whose whole span is under 2 dB is taken as having one recorded dynamic (flat)."""
        if 'smooth' not in c:
            r=np.array(c['response'],float); r=np.array([np.median(r[max(0,i-1):i+2]) for i in range(len(r))]); r=np.maximum.accumulate(r); r-=r[-1]
            c['smooth']=[0.]*len(r) if r.max()-r.min()<2 else list(r)
        return float(np.interp(v,c['steps'],c['smooth']))
    def law(kind,v): return (20 if kind=='sus' else 40)*np.log10(max(v,1)/127)
    def partgain(p,kind,c):
        v=int(127*.72) if kind=='sus' else render.vel_of(.72); has_sus=render.INS[p][0] is not None
        return ABS+render.INS[p][5]+(2 if kind!='sus' and has_sus else 0)-(c['mf']+law(kind,v)-resp(c,v))
    # 1 every line's notes, in the library's keys and at the times they are sent
    LN=[]
    for j in E['jobs']:
        p,_,kind=j['name'].split('_')
        if p in L['ours']: continue
        f=L['fam'].get(p) or fam(p); a=L['art'](p,kind); c=CAL[f'{f}/{a}']; lead=min(CAPSTART,c['onset']); shift=j['early']-lead
        open_={}; notes=[]; cc=[]
        for t,k,x,y in j['events']:
            t+=shift
            if k=='cc': cc.append((t,y))
            elif k=='on': open_.setdefault(x,[]).append((t,y))
            else: t0,v=open_[x].pop(0); notes.append(dict(on=t0,off=t,key=L['key'](p,x),sounds=x,vel=v,bump=0,send=None,bend=0))
        notes.sort(key=lambda n:(n['on'],n['key']))
        LN.append(dict(name=j['name'],p=p,kind=kind,state=f'{f}-{a}',c=c,ok={int(k) for k in c['keys']},zone={int(k):z for k,z in c['zone'].items()},sus=kind=='sus',lead=lead,G=partgain(p,kind,c),
                       ct=np.array([t for t,_ in cc]) if cc else np.array([0.]),cv=np.array([v for _,v in cc]) if cc else np.array([91]),notes=notes))
    # 2 unisons inside one instrument and articulation
    stat=dict(unison=0,other=0,merged=0,outside=0,bent=0); by={}
    for li,ln in enumerate(LN):
        for n in ln['notes']: by.setdefault((ln['state'],n['key']),[]).append((n['on'],li,n))
    for (st,key),v in by.items():
        v.sort(key=lambda q:(q[0],q[1])); i=0
        while i<len(v):
            g=[v[i]]
            while i+len(g)<len(v) and v[i+len(g)][0]-g[0][0]<UNISON: g.append(v[i+len(g)])
            i+=len(g)
            if len(g)==1: continue
            g.sort(key=lambda q:q[1]); first=g[0][2]; ln0=LN[g[0][1]]; used=[key]; pairs=ln0['c'].get('pairs',{}); stat['unison']+=len(g)-1
            def differ(k1,k2):          # asked of the library directly, key by key (hall_cal.py pairs); more than a whole tone apart is taken as different
                d=k2-k1; return d!=0 and (abs(d)>2 or pairs.get(str(d),{}).get(str(k1),1.)<.6)
            for _,li,n in g[1:]:
                for d in L['shift']:
                    if key+d in ln0['ok'] and all(differ(u,key+d) for u in used): n['send']=key+d; n['bend']=-d; used.append(key+d); stat['other']+=1; break
                else: n['send']='merged'; first['bump']+=1; stat['merged']+=1
    # 3 plays
    stems=[]; rep=[]
    for ln in LN:
        c,sus,kind,ct,cv,ok=ln['c'],ln['sus'],ln['kind'],ln['ct'],ln['cv'],ln['ok']
        def ccat(t): return int(cv[max(0,np.searchsorted(ct,t,'right')-1)])
        def g_at(t,v): return law(kind,ccat(t))-resp(c,ccat(t)) if sus else law(kind,v)-resp(c,v)
        plays=[]; sent=0
        for n in ln['notes']:
            if n['send']=='merged': continue
            if n['send'] is None:
                n['send']=n['key']
                if n['key'] not in ok:                                  # outside what was recorded: the nearest recorded key, tuned, at most a whole tone
                    near=min(ok,key=lambda q:abs(q-n['key'])); d=n['key']-near
                    if abs(d)>2: stat['outside']+=1; continue
                    n['send']=near; n['bend']=d; stat['bent']+=1
            up=10*np.log10(1+n['bump']); n['g0']=g_at(n['on']+.03,n['vel'])+up; n['g1']=g_at(n['off']-.001,n['vel'])+up; sent+=1
            for pl in plays:
                if pl['bend']==n['bend'] and all(abs(m['g1']-n['g0'])<=STEP for m in pl['notes'] if m['off']>n['on']-NEAR): break
            else: pl=dict(bend=n['bend'],notes=[]); plays.append(pl)
            pl['notes'].append(n)
        for i,pl in enumerate(plays):
            ev=[[0,'cc',11,127],[0,'cc',1,91],[0,'bend',int(round(pl['bend']*4096)),0]]; gain=[]
            if sus: ev+=[[max(0,float(t)),'cc',1,int(v)] for t,v in zip(ct,cv)]
            for q,n in enumerate(pl['notes']):
                ev+=[[n['on'],'on',n['send'],87 if sus else n['vel']],[n['off'],'off',n['send'],0]]; up=10*np.log10(1+n['bump'])
                if sus:
                    m=(ct>=n['on']+.03)&(ct<n['off']); pts=[(n['on']-.02,n['g0'])]+[(float(t),law(kind,int(v))-resp(c,int(v))+up) for t,v in zip(ct[m],cv[m])]+[(n['off'],n['g1'])]
                else: pts=[(n['on']-.02,n['g0']),(n['off'],n['g0'])]
                nxt=pl['notes'][q+1]['on']-.03 if q+1<len(pl['notes']) else 1e9
                pts.append((min(pts[-1][0]+HOLD,nxt),pts[-1][1]))
                for t,g in pts:
                    if gain and t<=gain[-1][0]: t=gain[-1][0]+1e-4
                    gain.append([round(float(t),4),round(float(g+ln['G']),2)])
            stems.append(dict(name=f"{ln['name']}_{i}",part=ln['p'],state=ln['state'],lead=ln['lead'],events=ev,gain=gain,
                              notes=[[round(n['on'],4),round(n['off'],4),n['sounds'],n['bump']] for n in pl['notes']]))
        rep.append((ln['name'],ln['state'],len(ln['notes']),sent,len(plays),round(ln['G'],1)))
    json.dump(dict(lib=lib,end=E['end'],seconds=E['end']+4,bars=E['bars'],stems=stems,stat=stat,written=sum(r[2] for r in rep)),open(out,'w'))
    print(f"{'line':14} {'instrument':10} notes  sent plays  first gain")
    for r in rep: print(f"{r[0]:14} {r[1]:10} {r[2]:5} {r[3]:5} {r[4]:5} {r[5]:6}")
    print('one recorded dynamic (loudness wholly ours):',', '.join(k for k,c in CAL.items() if 'smooth' in c and not any(c['smooth'])))
    print(f"{len(stems)} plays; written notes {sum(r[2] for r in rep)}, sent {sum(r[3] for r in rep)}; unison notes of a later line {stat['unison']}: given another recording {stat['other']}, left to the first line (raised) {stat['merged']}; outside every recorded key and left out {stat['outside']}, nearest key tuned {stat['bent']}")
def lufs(path):
    import subprocess
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',path,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r' I: *(-?[0-9.]+) LUFS',o)[-1]),float(re.findall(r'Peak: *(-?[0-9.]+) dBFS',o)[-1])
def readwav(path):
    import subprocess
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout; return np.frombuffer(raw,np.float32).reshape(-1,2)
def finish(outdir,stemsdir,ref,dst,report):
    """outdir: what the Windows side wrote. stemsdir: the chosen recording line by line from our own player (STEMS=...), which also holds its
    lines for triangle, cymbals and bass drum. ref: the chosen recording, to match in loudness.
    Balance: the first measuring sets "mf" from three notes of each instrument, which is rough. So each line (a part's held notes, its short
    notes) is then set once more by one fixed gain for the whole piece: the middle (median) over its notes of how much louder or softer the
    same note is in the chosen recording. A held note is measured over its own length, a short note at its loudest 50 ms, so the ring in the
    hall does not count. Notes raised for a unison are left out of the measuring. The balance between the lines is then the chosen
    recording's for the typical note; how a note starts, swells and rings, and how one note differs from the next, stays the library's."""
    import render,wave; SR=render.SR
    R=json.load(open(outdir+'/report.json')); P=json.load(open(outdir+'/plan.json')); notes={}
    for s in P['stems']:
        for on,off,k,bump in s['notes']: notes.setdefault(s['name'].rsplit('_',1)[0],[]).append((on+s['lead'],off-on,bump))      # the time the note is meant to be heard
    def level(x,T,d,held):
        if held: seg=x[max(0,int(T*SR)):int((T+max(d,.15))*SR)]; return 10*np.log10((seg**2).mean()+1e-14)
        seg=(x[max(0,int((T-.05)*SR)):int((T+.25)*SR)]**2).mean(1); w=int(.05*SR); c=np.cumsum(np.concatenate([[0],seg])); return 10*np.log10(((c[w:]-c[:-w])/w).max()+1e-14)
    adj={}; spread={}; mix=None
    for ln,ns in notes.items():
        a=np.load(f'{outdir}/line-{ln}.npy').astype(float); v=np.load(f'{stemsdir}/{ln}.npy').astype(float); mid=v.mean(1,keepdims=True); v=v*.5+mid*.5; held=ln.endswith('sus')
        d=[level(v,T,dur,held)-level(a,T,dur,held)+(10*np.log10(1+bump) if bump else 0) for T,dur,bump in ns]; clean=[x for x,(T,dur,bump) in zip(d,ns) if not bump] or d
        adj[ln]=float(np.clip(np.median(clean),-12,12)); spread[ln]=(float(np.percentile(clean,25)-np.median(clean)),float(np.percentile(clean,75)-np.median(clean)),len(clean),float(np.median(clean)))
        a*=10**(adj[ln]/20)
        if os.environ.get('KEEP'): np.save(f"{os.environ['KEEP']}/{ln}.npy",a.astype(np.float32))       # KEEP=<folder>: each line as it goes into the mix, for tools/podium_hall.py
        mix=a if mix is None else mix+a
    stat=P['stat']
    n=len(mix); dry=np.zeros((n,2)); send=np.zeros((n,2)); ours=[]
    for p in ('tri','cym','bd'):                                  # as render.py seats and rooms them
        f=f'{stemsdir}/{p}_0_sho.npy'
        if not os.path.exists(f): continue
        a=np.load(f).astype(float)[:n]; pan,wet=render.INS[p][2],render.INS[p][4]; l,r=np.cos((pan+1)*np.pi/4)*1.41,np.sin((pan+1)*np.pi/4)*1.41; mid=a.mean(1)
        st=np.stack([(a[:,0]*.5+mid*.5)*l,(a[:,-1]*.5+mid*.5)*r],1); dry[:len(st)]+=st; send[:len(st)]+=st*wet; ours.append(p)
    r2=np.random.default_rng(7); L=int(2.6*SR); t=np.arange(L)/SR
    ir=np.stack([np.convolve(r2.standard_normal(L),np.ones(9)/9,'same')*np.exp(-6.9*t/1.9)*np.minimum(1,t/.02) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0))
    F=1<<int(np.ceil(np.log2(n+L))); wetm=np.stack([np.fft.irfft(np.fft.rfft(send[:,c],F)*np.fft.rfft(ir[:,c],F),F)[:n] for c in(0,1)],1)
    mix=mix+dry+.55*np.roll(wetm,int(.018*SR),0); fade=int(1.5*SR); mix[-fade:]*=np.linspace(1,0,fade)[:,None]
    tmp=dst+'.tmp.wav'
    def write(path,m):
        w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m,-1,1)*32767).astype(np.int16).tobytes()); w.close()
    write(tmp,mix*(.5/np.abs(mix).max())); I,pk=lufs(tmp); Iref,pkref=lufs(ref); os.remove(tmp); mix*=.5/np.abs(mix).max()*10**((Iref-I)/20)
    # the same loudness as the chosen recording. Where a single peak would then pass -1.5 dBFS it alone is held there (5 ms either side); everything else is one fixed gain.
    TOP=10**(-1.5/20); pkenv=np.abs(mix).max(1); k=int(.005*SR); held=np.zeros(n); touched=0; most=0.
    if pkenv.max()>TOP:
        from numpy.lib.stride_tricks import sliding_window_view
        mx=sliding_window_view(np.pad(pkenv,(k,k)),2*k+1).max(1); g=np.minimum(1,TOP/np.maximum(mx,1e-9)); h=np.hanning(2*k+1); h/=h.sum()
        g=np.minimum(g,np.convolve(np.pad(g,(k,k),mode='edge'),h,'valid')); g=sliding_window_view(np.pad(g,(k,k),mode='edge'),2*k+1).min(1); g=np.convolve(np.pad(g,(k,k),mode='edge'),h,'valid')
        touched=int((g<.999).sum()); most=float(-20*np.log10(g.min())); mix*=g[:,None]
    write(dst,mix); I2,pk2=lufs(dst); a=readwav(ref); W=10*SR; rows=[]
    for i in range(0,min(len(a),len(mix)),W):
        x=mix[i:i+W]; y=a[i:i+W].astype(float); rows.append((i//SR,10*np.log10((x**2).mean()+1e-12),10*np.log10((y**2).mean()+1e-12)))
    silent=[(v['name'],s) for part in R['parts'].values() for v in part['plays'] for s in v['silent']]; plays=sum(len(part['plays']) for part in R['parts'].values()); sent=sum(v['notes'] for part in R['parts'].values() for v in part['plays'])
    capped=[ln for ln,sp in spread.items() if abs(sp[3])>12]
    out=[f"library: {P['lib']}   written: {dst}",
         f"notes: {P['written']} written for the library's instruments; {sent} sent in {plays} plays; {stat['merged']} more are the second or third player of a unison that the library could only have played as the same recording twice, so the section plays them once and the first line is raised (3 dB for two players); {stat['other']} unison notes of a later line were given a neighbouring recording tuned to pitch; left out as outside every recorded key: {stat['outside']}",
         f"sent notes that gave no sound at all in their place (a coarse test: sound of any kind there counts): {len(silent)}"+(' '+str(silent[:20]) if silent else ''),
         f"from our own player, seated and roomed as before: {', '.join(ours) or 'nothing'}",
         f"loudness: this {I2:.1f} LUFS, peak {pk2:.1f} dBFS; the recording it is matched to {Iref:.1f} LUFS, peak {pkref:.1f} dBFS",
         f"peaks held at -1.5 dBFS: {touched/SR*1000:.0f} ms in all, by at most {most:.1f} dB; the rest of the {n/SR:.0f} s is one fixed gain",
         f"length: this {len(mix)/SR:.1f} s, the other {len(a)/SR:.1f} s; bar 1 at {P['bars']['1']} s, end of the last bar {P['end']} s (the bar times of the VSCO recordings)",
         'second gain per line, dB, with how far the middle half of its notes lie from it and the number of notes measured (sus = held, sho = short; _1, _2 = lower notes of a divided desk):',
         *['  '+'   '.join(f"{ln:12} {adj[ln]:+5.1f} ({spread[ln][0]:+.1f}..{spread[ln][1]:+.1f}, {spread[ln][2]:3})" for ln in list(adj)[i:i+3]) for i in range(0,len(adj),3)],
         'lines that needed more than the 12 dB allowed: '+(', '.join(f'{ln} {spread[ln][3]:+.1f}' for ln in capped) or 'none'),
         'loudness in 10-second windows, dB: this, the other, difference']
    out+=[f"  {t:4d} s  {x:6.1f} {y:6.1f} {x-y:+5.1f}" for t,x,y in rows]; d=[x-y for t,x,y in rows[:-1]]; out.append(f"largest difference before the last window: {max(d,key=abs):+.1f} dB; windows more than 3 dB apart: {sum(abs(v)>3 for v in d)} of {len(d)}")
    open(report,'w').write('\n'.join(out)+'\n'); print('\n'.join(out[:7]+out[-1:])); print(out[-len(rows)-3])
if __name__=='__main__':
    if sys.argv[1]=='plan': plan(*sys.argv[2:6])
    if sys.argv[1]=='finish': finish(*sys.argv[2:7])
