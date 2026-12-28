const {BT,FX,TL,bars}=DATA, $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const au=$('#au'), sc=$('#sc'), roll=$('#roll'), cur=$('#cur'); let stopAt=null, hold=0; const tiles=$$('.tile'), mk=$('#mk'), span=BT[bars]-BT[0];
// a tile is fetched and decoded only when the window comes near it
function need(){ const w=roll.offsetWidth, a=sc.scrollLeft-sc.clientWidth, b=sc.scrollLeft+2*sc.clientWidth; tiles.forEach((im,k)=>{ if(im.loading==='lazy' && TL[k]*w<b && TL[k+1]*w>a) im.loading='eager'; }); }
function barAt(t){ if(t<=BT[0]) return [0,0]; for(let i=0;i<bars;i++) if(t<BT[i+1]) return [i,(t-BT[i])/(BT[i+1]-BT[i])]; return [bars-1,1]; }
function xAt(t){ const [i,u]=barAt(t); return FX[i]+u*(FX[i+1]-FX[i]); }
function draw(){
  const t=au.currentTime, [i]=barAt(t), x=xAt(t)*roll.offsetWidth;
  cur.style.transform=`translateX(${x}px)`; $('#nb').textContent='Bar '+(i+1);
  const s=Math.max(0,Math.floor(t-BT[0])); $('#clock').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
  if(performance.now()>hold){ const want=x-sc.clientWidth*.35; if(Math.abs(sc.scrollLeft-want)>2) sc.scrollLeft=want; }
  mk.style.left=Math.min(100,Math.max(0,(t-BT[0])/span*100))+'%'; need();
  let on=-1; secs.forEach((b,k)=>{ if(+b.dataset.bar<=i+1) on=k; }); secs.forEach((b,k)=>b.classList.toggle('on',k===on)); segs.forEach((s,k)=>s.classList.toggle('on',k===on));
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
addEventListener('resize',draw); open('taneyev'); draw();
