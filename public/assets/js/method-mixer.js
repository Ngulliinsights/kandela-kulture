/* Method in practice: "Compose a session". Reads the options from the markup (data-* attributes), so content is editable without touching this file. */
(function(){'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=$('[data-mx]');if(!root)return;
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const waScript=document.querySelector('script[src*="whatsapp.js"]');const WA=(waScript&&waScript.dataset.number)||'254708245875';
const PASS={min:15,f:.5,s:.5};const DEFAULTS={m:'',t:'120',s:'knot',p:'f2s',l:['make'],k:'listening',tk:['sheet','date','host']};
const touched={p:false};let programmatic=false;
const val=n=>{const e=$(`input[name="${n}"]:checked`,root);return e?e.value:''};
const checked=n=>$$(`input[name="${n}"]:checked`,root);
const fmtDur=m=>{const h=Math.floor(m/60),r=m%60;return h?`${h}h ${String(r).padStart(2,'0')}m`:`${r}m`};
const fmtClock=m=>`${Math.floor(m/60)}:${String(m%60).padStart(2,'0')}`;
const metaOf=i=>{const o=i.closest('.mx-opt');return o?$$('.mx-meta span',o).slice(1).map(s=>s.textContent).join(' · '):''};
function read(){
  const segs=[];const add=(k,label,i,extra)=>segs.push({k,label,title:i.dataset.t,min:+i.dataset.m,f:+i.dataset.f,s:+i.dataset.s,note:metaOf(i),extra:extra||''});
  const sp=$('input[name="s"]:checked',root),pv=$('input[name="p"]:checked',root);
  if(sp)add('spark','Spark',sp);if(pv)add('pivot','Pivot',pv);
  let acc=false;
  checked('l').forEach(i=>{let extra='',title=i.dataset.t;if(i.value==='skill'){const k=$('input[name="k"]:checked',root);if(k){title='Learn a skill: '+k.dataset.t;if(k.dataset.acc){acc=true;extra='Taught only by an accredited provider. We help you find one; we do not certify.'}}}
    const seg={k:'layer',label:'Layer',title,min:+i.dataset.m,f:+i.dataset.f,s:+i.dataset.s,note:metaOf(i),extra};segs.push(seg)});
  const tk=checked('k2').map(i=>i.parentElement.textContent.trim().toLowerCase());
  segs.push({k:'pass',label:'Pass',title:'Pass the flame and close',min:PASS.min,f:PASS.f,s:PASS.s,note:tk.length?'Hand over: '+tk.join(', '):'Hand over the toolkit',extra:''});
  const total=segs.reduce((a,x)=>a+x.min,0);let f=0,s=0;segs.forEach(x=>{f+=x.min*x.f;s+=x.min*x.s});
  return{segs,total,f:total?f/total:0,s:total?s/total:0,acc,meet:val('m'),budget:+val('t')||120};
}
function render(){
  const st=read();let clock=0;
  $('#mx-time').textContent=fmtDur(st.total);$('#mx-time').dataset.s=st.total>st.budget+5?'over':'ok';
  const tl=$('#mx-tl');tl.textContent='';$('#mx-tlk').textContent='';
  const keyCount={};
  st.segs.forEach(x=>{const e=document.createElement('span');e.dataset.k=x.k;e.style.setProperty('--w',x.min);tl.appendChild(e);keyCount[x.k]=(keyCount[x.k]||0)+x.min});
  const names={spark:'Spark',pivot:'Pivot',layer:'Layers',pass:'Pass'};
  Object.keys(names).forEach(k=>{if(keyCount[k]){const s=document.createElement('span'),i=document.createElement('i');i.dataset.k=k;s.append(i,`${names[k]} ${keyCount[k]}m`);$('#mx-tlk').appendChild(s)}});
  tl.setAttribute('aria-label','Timeline: '+st.segs.map(x=>`${x.label} ${x.min} minutes`).join(', '));
  const pf=Math.round(st.f*100),ps=100-pf;$('#mx-bf').textContent=pf+'%';$('#mx-bs').textContent=ps+'%';$('#mx-barf').style.setProperty('--w',pf||.01);$('#mx-bars').style.setProperty('--w',ps||.01);
  const lens=Math.max(0,Math.min(1,Math.min(st.f,st.s)/.4));$('#mx-third').style.setProperty('--lens',lens.toFixed(2));
  let msg;if(st.f>=.25&&st.s>=.25)msg='Both contexts are here. The third can form.';else if(st.s>st.f)msg='Mostly side by side. Add some face-to-face time to let a third form.';else msg='Mostly face to face. Add something to do together to let a third form.';$('#mx-third-t').textContent=msg;
  const rs=$('#mx-rs');rs.textContent='';
  st.segs.forEach((x,i)=>{const li=document.createElement('li');li.style.animationDelay=(rm?0:i*60)+'ms';const t=document.createElement('time');t.textContent=fmtClock(clock);const d=document.createElement('div');
    const ph=document.createElement('span');ph.className='ph';ph.textContent=x.label;const b=document.createElement('strong');b.textContent=x.title;const sm=document.createElement('small');sm.textContent=`${x.min} min${x.note?' · '+x.note:''}`;d.append(ph,b,sm);
    if(x.extra){const e=document.createElement('small');e.textContent=x.extra;e.style.color='var(--gd)';d.appendChild(e)}li.append(t,d);rs.appendChild(li);clock+=x.min});
  const diff=st.total-st.budget,w=$('#mx-warn');
  if(diff>5){w.dataset.s='over';w.textContent=`Over your ${fmtDur(st.budget)} by ${diff} minutes. Drop a layer or choose a shorter Spark.`}else if(diff<-35){w.dataset.s='room';w.textContent=`About ${-diff} minutes spare. There is room for another layer.`}else{w.dataset.s='ok';w.textContent='Fits your time.'}
  $('#mx-bm-t').textContent=fmtDur(st.total);$('#mx-bm-b').textContent=(st.f>=.25&&st.s>=.25)?'Both contexts':(st.s>st.f?'Leans side by side':'Leans face to face');
  const text=summary(st);$('#mx-wa').href=`https://wa.me/${WA}?text=${encodeURIComponent(text+'\n\n'+link())}`;
  $$('.mx-sub',root).forEach(f=>{const on=$('input[value="skill"]',f.closest('.mx-opt')).checked;f.hidden=!on});
  persist();
}
function summary(st){let clock=0;const lines=[`Kandela session, ${fmtDur(st.total)}`];st.segs.forEach(x=>{lines.push(`${fmtClock(clock)}  ${x.label}: ${x.title} (${x.min} min)`);clock+=x.min});
  lines.push(`Balance: ${Math.round(st.f*100)}% face to face, ${Math.round(st.s*100)}% side by side`);if(st.acc)lines.push('Note: first aid is taught only by an accredited provider.');return lines.join('\n')}
function serialise(){const p=new URLSearchParams();const m=val('m');if(m)p.set('m',m);p.set('t',val('t')||'120');p.set('s',val('s'));p.set('p',val('p'));p.set('l',checked('l').map(i=>i.value).join(','));const k=val('k');if(k)p.set('k',k);p.set('tk',checked('k2').map(i=>i.value).join(','));return p.toString()}
const link=()=>location.href.split('#')[0]+'#'+serialise();
let tmr;function persist(){clearTimeout(tmr);tmr=setTimeout(()=>{try{history.replaceState(null,'','#'+serialise())}catch(_){}},250)}
function setRadio(n,v){const e=$(`input[name="${n}"][value="${v}"]`,root);if(e){programmatic=true;e.checked=true;programmatic=false}}
function applyHash(){const h=location.hash.slice(1);if(!/(^|&)(s|p|l|m|t)=/.test(h))return false;const q=new URLSearchParams(h);
  if(q.has('m'))setRadio('m',q.get('m'));if(q.has('t'))setRadio('t',q.get('t'));if(q.has('s'))setRadio('s',q.get('s'));if(q.has('p')){setRadio('p',q.get('p'));touched.p=true}
  if(q.has('l')){const set=new Set(q.get('l').split(','));$$('input[name="l"]',root).forEach(i=>i.checked=set.has(i.value))}
  if(q.has('k'))setRadio('k',q.get('k'));if(q.has('tk')){const set=new Set(q.get('tk').split(','));$$('input[name="k2"]',root).forEach(i=>i.checked=set.has(i.value))}return true}
function suggest(){const m=val('m');$$('.mx-opt',root).forEach(o=>{const r=$('input',o).dataset.rec;o.classList.toggle('is-rec',!!m&&r===m)});
  const say=$('#mx-say');if(!m){say.textContent='';return}
  if(m==='f2f'){say.textContent='Your people mostly talk. We suggest doing something together: a side-by-side pivot, and layers that make or give.';if(!touched.p)setRadio('p','f2s')}
  else if(m==='sbs'){say.textContent='Your people mostly do things together. We suggest making time to talk: a face-to-face pivot and a long table.';if(!touched.p)setRadio('p','s2f')}
  else{say.textContent='A bit of both is a good start. Alternate, and notice which side you reach for least.';if(!touched.p)setRadio('p','alt')}}
async function copy(t,msg){try{await navigator.clipboard.writeText(t)}catch(_){const a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();try{document.execCommand('copy')}catch(__){}a.remove()}
  const f=$('#mx-fine');f.textContent=msg;setTimeout(()=>{if(f.textContent===msg)f.textContent=''},2600)}
root.addEventListener('change',e=>{const n=e.target.name;if(n==='p'&&!programmatic)touched.p=true;if(n==='m'){suggest()}render()});
$('#mx-cp').addEventListener('click',()=>copy(summary(read())+'\n\n'+link(),'Run-sheet copied.'));
$('#mx-ln').addEventListener('click',()=>copy(link(),'Link copied. It remembers your choices.'));
$('#mx-pr').addEventListener('click',()=>window.print());
$('#mx-rst').addEventListener('click',()=>{touched.p=false;$$('input[name="m"]',root).forEach(i=>i.checked=false);setRadio('t',DEFAULTS.t);setRadio('s',DEFAULTS.s);setRadio('p',DEFAULTS.p);setRadio('k',DEFAULTS.k);$$('input[name="l"]',root).forEach(i=>i.checked=DEFAULTS.l.includes(i.value));$$('input[name="k2"]',root).forEach(i=>i.checked=true);suggest();render();$('#mx-fine').textContent='Started again.'});
applyHash();suggest();render();
})();
