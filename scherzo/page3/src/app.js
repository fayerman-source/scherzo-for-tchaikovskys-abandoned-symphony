const {BT,FX,TL,bars,TPB,FAM,CS,EV}=DATA, $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const au=$('#au'), sc=$('#sc'), roll=$('#roll'), cur=$('#cur'); let stopAt=null, hold=0; const tiles=$$('.tile'), mk=$('#mk'), span=BT[bars]-BT[0];
const calm=matchMedia('(prefers-reduced-motion: reduce)'); let view='watch';
// a tile is fetched and decoded only when the window comes near it
function need(){ const w=roll.offsetWidth, a=sc.scrollLeft-sc.clientWidth, b=sc.scrollLeft+2*sc.clientWidth; if(!w) return; tiles.forEach((im,k)=>{ if(im.loading==='lazy' && TL[k]*w<b && TL[k+1]*w>a) im.loading='eager'; }); }
function barAt(t){ if(t<=BT[0]) return [0,0]; for(let i=0;i<bars;i++) if(t<BT[i+1]) return [i,(t-BT[i])/(BT[i+1]-BT[i])]; return [bars-1,1]; }
function xAt(t){ const [i,u]=barAt(t); return FX[i]+u*(FX[i+1]-FX[i]); }
// the time of a place counted in bars from the beginning (36.5 = half way through bar 37)
function timeOf(q){ const i=Math.max(0,Math.min(bars-1,Math.floor(q))); return BT[i]+(q-i)*(BT[i+1]-BT[i]); }
/* ---------- Watch and Listen: who has a note now. Counted from the note file only: a part sounds from the start of a note to the end of its written length ---------- */
const PART={}, ORDER=Object.keys(EV), FAMS=['S','W','B','P'], WORD={S:'strings',W:'woodwind',B:'brass',P:'percussion'};
for(const p of ORDER){ const iv=[], on=[]; for(const [a,d] of EV[p]){ on.push(a); const l=iv[iv.length-1]; if(l&&a<=l[1]) l[1]=Math.max(l[1],a+d); else iv.push([a,a+d]); } PART[p]={iv,on}; }
function last(A,k,f){ let lo=0,hi=A.length-1,r=-1; while(lo<=hi){ const m=(lo+hi)>>1; if(f(A[m])<=k){ r=m; lo=m+1; } else hi=m-1; } return r; }
function sounds(p,k){ const iv=PART[p].iv, j=last(iv,k,x=>x[0]); return j>=0&&k<iv[j][1]; }
function struck(p,k){ const on=PART[p].on, j=last(on,k,x=>x); return j<0?-1:on[j]; }
let famKey='';
function families(live){ const f=FAMS.filter(x=>live.some(p=>FAM[p]===x)), key=f.join(''); if(key===famKey) return; famKey=key;
  $$('.fam li').forEach(li=>li.classList.toggle('on',f.includes(li.dataset.fam)));
  const say='Playing now: '+(f.length?f.map(x=>WORD[x]).join(', '):'nobody'); $$('.fam').forEach(u=>u.setAttribute('aria-label',say)); $('#hall').setAttribute('aria-label','Plan of the orchestra. '+say+'.'); }
/* ---------- the bar ruler of Watch and Listen: bar numbers, the argued bars in orange, a numbered flag that opens the case ---------- */
function ruler(el){
  const ph=el.querySelector('.ph'), cells=[], marks=CS.map(([id,n,a,b])=>{ const t=document.createElement('i'); t.className='rt'; const f=document.createElement('button'); f.className='rf'; f.dataset.case=id; f.setAttribute('aria-label','Case '+n+', bars '+a+' to '+b); f.innerHTML='<span>'+n+'</span>'; f.onclick=e=>{ e.stopPropagation(); open(id,true); }; el.append(t,f); return {t,f,a:a-1,b}; });
  let W=0,BW=96,HX=0,Z=0,drag=null;
  const R={ get BW(){return BW}, get HX(){return HX}, get W(){return W},
    size(){ W=el.clientWidth; BW=W<700?96:132; HX=Math.round(W*.35); const n=Math.ceil(W/BW)+2; while(cells.length<n){ const c=document.createElement('span'); c.className='rc'; el.prepend(c); cells.push(c); } cells.forEach((c,k)=>{ c.hidden=k>=n; c.style.width=BW+'px'; }); },
    // z: the place the picture stands at, q: the place of the sound; they differ only when motion is reduced and the picture moves bar by bar
    frame(q){ if(!W) return q; const z=Z=calm.matches&&!drag?Math.floor(q+1e-6):q, x0=HX-z*BW, b0=Math.floor(-x0/BW); ph.style.transform=`translateX(${(HX+(q-z)*BW).toFixed(1)}px)`;
      cells.forEach((c,k)=>{ const b=b0+k, show=!c.hidden&&b>=0&&b<bars; c.style.visibility=show?'':'hidden'; if(show){ c.style.transform=`translateX(${(x0+b*BW).toFixed(1)}px)`; if(c.n!==b){ c.n=b; c.textContent=b+1; } } });
      let taken=-99; for(const m of marks){ const x=x0+m.a*BW, w=(m.b-m.a)*BW, show=x+w>0&&x<W; m.t.style.visibility=m.f.style.visibility=show?'':'hidden'; if(!show) continue;
        m.t.style.transform=`translateX(${x.toFixed(1)}px)`; m.t.style.width=w.toFixed(1)+'px'; let fx=Math.max(x,0); if(fx<taken+38) fx=taken+38; taken=fx; m.f.style.transform=`translateX(${fx.toFixed(1)}px)`; }      // a flag stays in view as long as its bars do
      return z; } };
  // a click goes to that bar; a drag moves the music under the line
  el.addEventListener('pointerdown',e=>{ if(e.target.closest('.rf')||e.button) return; drag={x:e.clientX,q:place(),m:0}; });
  addEventListener('pointermove',e=>{ if(!drag) return; const dx=e.clientX-drag.x; if(!drag.m){ if(Math.abs(dx)<6) return; drag.m=1; try{ el.setPointerCapture(e.pointerId); }catch(_){} } stopAt=null; au.currentTime=timeOf(Math.max(0,Math.min(bars-.02,drag.q-dx/BW))); draw(); });
  const up=e=>{ if(drag&&!drag.m&&e.type==='pointerup'){ const b=Math.floor(Z+(e.clientX-el.getBoundingClientRect().left-HX)/BW); if(b>=0&&b<bars) go(b+1,!au.paused); } drag=null; };
  addEventListener('pointerup',up); addEventListener('pointercancel',up);
  return R; }
const place=()=>{ const [i,u]=barAt(au.currentTime); return i+u; };
const tick=(q,t)=>t<BT[0]?-1:q*TPB;              // the recording begins with a second of silence: nobody has a note yet
const VIEW={};
/* ================= WATCH: the plan of the orchestra ================= */
{ const heads=$$('#hall .hd').map(el=>({el,z:el.querySelector('.z'),parts:el.dataset.p.split(' '),sec:el.closest('.sec')})), secs=$$('#hall .sec'), R=ruler($('#strip'));
  VIEW.watch={ R, size(){ R.size(); },
    frame(q,t){ R.frame(q); const k=tick(q,t), live=ORDER.filter(p=>sounds(p,k)), still=calm.matches, lit=new Map();
      for(const h of heads){ const now=h.parts.filter(p=>live.includes(p)), on=now.length>0; if(h.on!==on){ h.on=on; h.el.classList.toggle('on',on); }
        let s='.80'; if(on){ const a=Math.max(...now.map(p=>struck(p,k))); s=(1.14+(still?0:.42*Math.exp(-Math.max(0,t-timeOf(a/TPB))*4.5))).toFixed(2); lit.set(h.sec,(lit.get(h.sec)||'')+now.join(' ')+' '); }
        if(h.s!==s){ h.s=s; h.z.style.scale=s; } }
      for(const s of secs){ const now=lit.get(s)||'', on=now!=='', pz=on&&now.trim().split(' ').every(p=>p.endsWith('pz')); if(s.on!==on){ s.on=on; s.classList.toggle('live',on); } if(s.pz!==pz){ s.pz=pz; s.classList.toggle('pizz',pz); } }
      families(live); } }; }
/* ================= LISTEN: every note as a line, pitch upward, time left to right ================= */
{ const st=$('#lst'), rw=$('#rw'), rn=$('#rn'), dots=$('#dots'), R=ruler(st), NOPITCH=['bd','cym','tri'].filter(p=>EV[p]);
  // notes of several parts on the same pitch for the same time make one thicker line, striped by family
  const G=new Map(); let lo=999,hi=0;
  for(const p of ORDER) for(const [a,d,m] of EV[p]){ const y=m||-(1+NOPITCH.indexOf(p)), key=a+','+d+','+y; let g=G.get(key); if(!g){ g={a,d,y,S:0,W:0,B:0,P:0,n:0}; G.set(key,g); } g[FAM[p]]++; g.n++; if(m){ lo=Math.min(lo,m); hi=Math.max(hi,m); } }
  const BARG=Array.from({length:bars},()=>[]); for(const g of G.values()) for(let b=Math.floor(g.a/TPB); b*TPB<g.a+g.d&&b<bars; b++) BARG[b].push(g);
  // the pale band behind the lines: from the lowest note sounding to the highest, eighth by eighth
  const LOW=new Int16Array(bars*TPB), HIGH=new Int16Array(bars*TPB); for(const p of ORDER) for(const [a,d,m] of EV[p]) if(m) for(let k=a;k<a+d;k++){ if(!LOW[k]||m<LOW[k]) LOW[k]=m; if(m>HIGH[k]) HIGH[k]=m; }
  let H=0,th=3,yOf,from=-1,to=-1,base=0,NOW=[];
  function build(b0,b1){ from=b0; to=b1; base=b0; const seen=new Set(); let s='';
    for(let b=b0;b<=b1;b++) for(const g of BARG[b]){ if(seen.has(g)) continue; seen.add(g);
      const x=(g.a/TPB-base)*R.BW, w=Math.max(2.5,g.d/TPB*R.BW-2), h=Math.min(th*3.2,th*(1+.5*(g.n-1))), y=yOf(g.y)-h/2; let o=0, r='';
      for(const f of FAMS) if(g[f]){ const hh=h*g[f]/g.n; r+=`<rect class="f${f}" x="${x.toFixed(1)}" y="${(y+o).toFixed(2)}" width="${w.toFixed(1)}" height="${hh.toFixed(2)}"${g.n===g[f]?` rx="${Math.min(hh,w)/2}"`:''}/>`; o+=hh; }
      s+=`<g class="n" data-a="${g.a}" data-b="${g.a+g.d}" data-m="${g.y}" data-y="${yOf(g.y).toFixed(1)}" data-c="${FAMS.map(f=>g[f]).join(' ')}">${r}</g>`; }
    let e=''; for(let k=b0*TPB;k<(b1+1)*TPB;k++){ if(!HIGH[k]) continue; let j=k; const up=[],dn=[]; for(;j<(b1+1)*TPB&&HIGH[j];j++){ const x0=((j/TPB-base)*R.BW).toFixed(1), x1=(((j+1)/TPB-base)*R.BW).toFixed(1), u=yOf(HIGH[j]).toFixed(1), l=yOf(LOW[j]).toFixed(1); up.push(x0+' '+u,x1+' '+u); dn.push(x0+' '+l,x1+' '+l); }
      e+='M'+up.join('L')+'L'+dn.reverse().join('L')+'Z'; k=j; }
    $('#env').setAttribute('d',e); rn.innerHTML=s; NOW=[...rn.children].map(el=>({el,a:+el.dataset.a,b:+el.dataset.b,y:el.dataset.y,on:false})); dots.innerHTML=''; }
  VIEW.listen={ R, size(){ R.size(); H=st.clientHeight; const top=46,bottom=34+NOPITCH.length*7+6; th=Math.max(2.6,Math.min(5,(H-top-bottom)/(hi-lo+2)*.9));
      yOf=m=>m>0?top+(H-top-bottom)*(hi+1-m)/(hi-lo+2):H-34-5-(-m-1)*7; from=1e9; to=-1; },
    frame(q,t){ if(!R.W) return; const z=R.frame(q), a=Math.max(0,Math.floor(z-R.HX/R.BW)-1), b=Math.min(bars-1,Math.floor(z+(R.W-R.HX)/R.BW)+1); if(a<from||b>to) build(Math.max(0,a-1),Math.min(bars-1,b+2));
      rw.setAttribute('transform',`translate(${(R.HX-(z-base)*R.BW).toFixed(1)} 0)`); const k=tick(q,t); let turn=!dots.firstChild; for(const n of NOW){ const on=k>=n.a&&k<n.b; if(on!==n.on){ n.on=on; n.el.classList.toggle('on',on); turn=true; } }
      dots.setAttribute('transform',`translate(${(R.HX+(q-z)*R.BW).toFixed(1)} 0)`); if(turn) dots.innerHTML=NOW.filter(n=>n.on).map(n=>`<ellipse cy="${n.y}" rx="5" ry="3.6" transform="rotate(-24 0 ${n.y})"/>`).join('')||'<g/>';      // a dot on the line for every note sounding now
      families(ORDER.filter(p=>sounds(p,k))); } }; }
/* ================= READ: the full score, as on page 2 ================= */
VIEW.read={ size(){}, frame(){} };
let drawn=0;                                       // the time the pictures were last drawn for
function draw(){
  const t=drawn=au.currentTime, [i,u]=barAt(t), x=xAt(t)*roll.offsetWidth;
  cur.style.transform=`translateX(${x}px)`; $('#nb').textContent='Bar '+(i+1);
  const s=Math.max(0,Math.floor(t-BT[0])); $('#clock').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
  if(view==='read' && performance.now()>hold){ const want=x-sc.clientWidth*.35; if(Math.abs(sc.scrollLeft-want)>2) sc.scrollLeft=want; }
  mk.style.left=Math.min(100,Math.max(0,(t-BT[0])/span*100))+'%'; need();
  let on=-1; secs.forEach((b,k)=>{ if(+b.dataset.bar<=i+1) on=k; }); secs.forEach((b,k)=>b.classList.toggle('on',k===on)); segs.forEach((s,k)=>s.classList.toggle('on',k===on));
  if(view==='read'){ const n=$('#num'); if(n.textContent!==String(i+1)) n.textContent=i+1; $$('#beats i').forEach((e,k)=>e.classList.toggle('on',k<=(u<.5?0:1))); }
  const name=secs[on].firstChild.textContent; if($('#ln').textContent!==name){ $('#ln').textContent=name; $('#rs').textContent=name; }
  VIEW[view].frame(i+u,t);
  if(stopAt!==null && t>=stopAt){ au.pause(); stopAt=null; }
  document.body.classList.toggle('playing',!au.paused);
  if(!au.paused) requestAnimationFrame(draw);
}
const secs=$$('#line button'), segs=$$('#map i');
function go(bar,play,until){ au.currentTime=Math.max(0,BT[bar-1]-(play?.15:0)); stopAt=until?BT[until]+.35:null; hold=0; if(play) au.play(); draw(); }
$('#play').onclick=()=>{ stopAt=null; if(au.paused){ if(au.currentTime>=BT[bars]) au.currentTime=0; au.play(); } else au.pause(); };
au.onplay=()=>requestAnimationFrame(draw); au.onpause=au.onseeked=au.onended=draw;
['pointerdown','wheel','touchstart'].forEach(e=>sc.addEventListener(e,()=>{hold=performance.now()+4000},{passive:true}));
roll.addEventListener('click',e=>{ if(e.target.closest('.flag')) return; const f=(e.clientX-roll.getBoundingClientRect().left)/roll.offsetWidth; let i=0; while(i<bars-1&&FX[i+1]<=f) i++; go(i+1,!au.paused); });
secs.forEach(b=>b.onclick=()=>go(+b.dataset.bar,true));
$('#map').onclick=e=>{ const r=$('#map').getBoundingClientRect(), [i]=barAt(BT[0]+(e.clientX-r.left)/r.width*span); go(i+1,!au.paused); };
sc.addEventListener('scroll',need,{passive:true});
function open(id,scroll){ $$('.case').forEach(c=>c.hidden=c.id!=='case-'+id); $$('#tabs button').forEach(b=>b.setAttribute('aria-selected',b.dataset.case===id)); if(scroll) $('#cases').scrollIntoView(); }
$$('#tabs button').forEach(b=>b.onclick=()=>open(b.dataset.case));
$$('.flag').forEach(b=>b.onclick=()=>open(b.dataset.case,true));
$$('.pb').forEach(b=>b.onclick=()=>{ window.scrollTo({top:0}); go(Math.max(1,+b.dataset.a-1),true,+b.dataset.b); });
$('#fit').onclick=()=>{ roll.style.setProperty('--h',''); draw(); }; $('#big').onclick=()=>{ roll.style.setProperty('--h','1500px'); sc.style.overflowY='auto'; sc.style.maxHeight='78vh'; draw(); };
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
$$('button.src').forEach(b=>b.onclick=()=>{ const t=DATA.REC[b.dataset.f], p=b.dataset.p, i=t.indexOf(p); $('#rf').textContent=b.dataset.f;
  $('#rt').innerHTML=esc(t.slice(0,i))+'<mark>'+esc(p)+'</mark>'+esc(t.slice(i+p.length)); $('#rec').showModal(); $('#rt mark').scrollIntoView({block:'center'}); });
$('#rx').onclick=()=>$('#rec').close(); $('#rec').addEventListener('click',e=>{ if(e.target.id==='rec') $('#rec').close(); });
addEventListener('keydown',e=>{ if(e.code==='Space'&&!/BUTTON|INPUT/.test(e.target.tagName)){ e.preventDefault(); $('#play').click(); } });
/* ---------- changing the view: the sound goes on, and the new picture stands at the same place ---------- */
function show(v,quiet){ view=v; document.body.dataset.view=v; $$('#views button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.go===v)); $$('.view').forEach(s=>s.hidden=s.id!=='v-'+v);
  $('meta[name=theme-color]').content={watch:'#0f6288',listen:'#f6b4c1',read:'#0f6288'}[v]; hold=0; famKey='?'; VIEW[v].size(); draw(); if(!quiet) try{ history.replaceState(null,'','#'+v); }catch(e){} }
$$('#views button').forEach(b=>b.onclick=()=>show(b.dataset.go));
const fromHash=()=>{ const m=/^#(watch|listen|read)$/.exec(location.hash); if(m&&m[1]!==view) show(m[1],true); }; addEventListener('hashchange',fromHash);
addEventListener('resize',()=>{ VIEW[view].size(); draw(); }); open('taneyev'); show((/^#(watch|listen|read)$/.exec(location.hash)||[0,'watch'])[1],true); document.fonts.ready.then(()=>{ VIEW[view].size(); draw(); });

/* ---------- recordings of the same notes with the same bar times: two choices, the samples and the seat; the sound changes, the place is kept ---------- */
const SND={'vsco/hall':au.src,'vsco/podium':$('#snd2').textContent.trim(),'bbc/hall':$('#snd3').textContent.trim(),'berlin/hall':$('#snd4').textContent.trim(),'bbc/podium':$('#snd5').textContent.trim(),'berlin/podium':$('#snd6').textContent.trim()};
let LIB='vsco',SEAT='hall',KEEP=null; au.dataset.k='vsco/hall';      // KEEP: the place and the playing of a change still loading, so that a second change at once does not read a reset player
function sound(lib,seat){ if(!SND[lib+'/'+seat]) seat='hall'; const k=lib+'/'+seat; if(!SND[k]) return; LIB=lib; SEAT=seat;
  $$('#snd button[data-lib]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lib===lib)); $$('#snd button[data-seat]').forEach(b=>{ b.setAttribute('aria-pressed',b.dataset.seat===seat); b.disabled=!SND[lib+'/'+b.dataset.seat]; });
  const nt=lib!=='vsco'&&seat==='podium'?'With the '+(lib==='bbc'?'BBC SO':'Berlin')+' samples this seat gives directions only: the hall stays in the sound.':''; $('#sndn').textContent=nt; $('#sndn').hidden=!nt; if(au.dataset.k===k) return; const keep=KEEP||{t:au.currentTime,on:!au.paused}; KEEP=keep; au.dataset.k=k;
  au.addEventListener('loadedmetadata',()=>{ if(au.dataset.k!==k) return; au.currentTime=keep.t; if(keep.on) au.play(); KEEP=null; },{once:true}); au.src=SND[k]; au.load(); }
$$('#snd button[data-lib]').forEach(b=>b.onclick=()=>sound(b.dataset.lib,SEAT)); $$('#snd button[data-seat]').forEach(b=>b.onclick=()=>sound(LIB,b.dataset.seat));
