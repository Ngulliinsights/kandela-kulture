/* Pass the flame: all interactions are progressive enhancements on top of readable markup. */
(function(){'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;const waS=document.querySelector('script[src*="whatsapp.js"]');const WA=(waS&&waS.dataset.number)||'254708245875';
const wa=t=>`https://wa.me/${WA}?text=${encodeURIComponent(t)}`;const sleep=ms=>new Promise(r=>setTimeout(r,ms));
/* 1. hero: pass the flame along the lineage thread */
const lin=$('#fp-lin');if(lin){const path=$('#fp-thread'),spark=$('#fp-spark'),btn=$('#fp-pass'),st=$('#fp-lin-s'),t2=$('#fp-t2');let busy=false;
  const L=path.getTotalLength?path.getTotalLength():0;const at=p=>{const q=path.getPointAtLength(L*p);spark.setAttribute('cx',q.x);spark.setAttribute('cy',q.y)};
  btn.addEventListener('click',async()=>{if(busy)return;busy=true;lin.classList.remove('is-lit');t2.textContent='Next city';st.textContent='';
    if(rm||!L){lin.classList.add('is-lit');t2.textContent='Hearth 02 · lit';st.textContent='The flame has reached the next city.';busy=false;btn.textContent='Pass it again';return}
    lin.classList.add('is-run');const t0=performance.now(),D=2200;await new Promise(res=>{const f=n=>{const k=Math.min(1,(n-t0)/D),e=k*k*(3-2*k);at(e);if(k<1)requestAnimationFrame(f);else res()};requestAnimationFrame(f)});
    lin.classList.add('is-lit');lin.classList.remove('is-run');t2.textContent='Hearth 02 · lit';st.textContent='The flame has reached the next city.';btn.textContent='Pass it again';busy=false})}
/* 2. journey nav: progress and current section */
const jn=$('#fp-jn');if(jn){const links=$$('a',jn),secs=links.map(a=>$(a.getAttribute('href'))).filter(Boolean),bar=$('.fp-jn-bar i',jn);let tk=false;
  const upd=()=>{tk=false;const y=innerHeight*.38;let idx=-1;secs.forEach((s,i)=>{if(s.getBoundingClientRect().top<y)idx=i});links.forEach((a,i)=>i===idx?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));
    const first=secs[0].getBoundingClientRect().top+scrollY-y,last=secs[secs.length-1],end=last.getBoundingClientRect().bottom+scrollY-innerHeight*.62;bar.parentElement.style.setProperty('--p',Math.max(0,Math.min(1,(scrollY-first)/Math.max(1,end-first))).toFixed(3))};
  addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(upd)}},{passive:true});upd()}
/* 3. readiness checker */
const reqs=$$('input[name="req"]'),city=$('#fp-c');
if(reqs.length){const ring=$('#fp-ring'),N=$('#fp-n'),mt=$('#fp-mt'),go=$('#fp-go'),nx=$('#fp-next');
  const NEXT={keeper:['Find your Keeper first: come to five gatherings as a participant, or start as a Lamplighter.','gatherings.html','See gatherings'],community:['Gather your group: a Kindling evening with friends is a good start.','join.html','How a first gathering works'],pact:['Talk through what six months really looks like with us.','contact.html','Talk to us']};
  const upd=()=>{const on=reqs.filter(r=>r.checked),n=on.length;N.textContent=n;ring.parentElement.style.setProperty('--v',(n/3).toFixed(3));
    mt.textContent=n===3?'You are ready. Start the conversation.':n===0?'Tick what is true to see your next step.':`${3-n} to go. Here is what to do next.`;
    nx.textContent='';if(n<3)reqs.filter(r=>!r.checked).forEach(r=>{const d=NEXT[r.value],li=document.createElement('li'),a=document.createElement('a');a.href=d[1];a.textContent=d[2]+' →';li.append(d[0]+' ',a);nx.appendChild(li)});
    const c=city.value.trim(),text=`Hi Kandela, I'd like to start a Hearth${c?' in '+c:''}. ${n} of 3 prerequisites are in place: ${on.map(r=>r.dataset.label).join(', ')||'none yet'}.`;go.href=wa(text);go.setAttribute('aria-disabled',String(n<3));go.textContent=c?`Start a Hearth in ${c}`:'Start a Hearth'};
  reqs.forEach(r=>r.addEventListener('change',upd));city.addEventListener('input',upd);upd()}
/* 4. passing circle */
const svg=$('#fp-circle');if(svg){const NS='http://www.w3.org/2000/svg',mk=(n,a)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);return e};const dots=[];
  for(let i=0;i<12;i++){const a=i/12*Math.PI*2-Math.PI/2,d=mk('circle',{cx:140+92*Math.cos(a),cy:140+92*Math.sin(a),r:11,class:'dot'});svg.appendChild(d);dots.push(d)}
  const core=mk('circle',{cx:140,cy:140,r:28,class:'core'}),fl=mk('path',{d:'M140 158c-9-5-9-14 0-26 9 12 9 21 0 26z',class:'cflame'});svg.append(core,fl);
  const btn=$('#fp-circle-btn'),msg=$('#fp-circle-s');let busy=false;
  btn.addEventListener('click',async()=>{if(busy)return;busy=true;dots.forEach(d=>d.classList.remove('on'));core.classList.remove('on');fl.classList.remove('on');msg.textContent='The candle leaves the first hand…';
    if(rm){dots.forEach(d=>d.classList.add('on'))}else{for(let i=0;i<12;i++){dots[i].classList.add('on');if(i===5)msg.textContent='Halfway round. Every hand holds it for a moment.';await sleep(230)}}
    await sleep(rm?0:250);core.classList.add('on');fl.classList.add('on');msg.textContent='The new Keeper lights their own candle. The flame is passed.';btn.textContent='Pass it round again';busy=false})}
/* 5. run of show tabs */
const run=$('#fp-run');if(run){const tabs=$$('[role=tab]',run),pans=$$('[role=tabpanel]',run),total=[10,15,25,30,15,10].reduce((a,b)=>a+b,0);$('#fp-total').textContent=`About ${total} minutes in all.`;
  const sel=(i,f)=>{tabs.forEach((t,k)=>{t.setAttribute('aria-selected',String(k===i));t.tabIndex=k===i?0:-1});pans.forEach((p,k)=>p.hidden=k!==i);if(f)tabs[i].focus()};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(i));t.addEventListener('keydown',e=>{let j=-1;if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%tabs.length;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i-1+tabs.length)%tabs.length;else if(e.key==='Home')j=0;else if(e.key==='End')j=tabs.length-1;if(j>=0){e.preventDefault();sel(j,true)}})});sel(0)}
/* 6. 90-day scrubber */
const day=$('#fp-day');if(day){const weeks=$$('.fp-weeks li'),ph=$$('.fp-ph'),out=$('#fp-dayn'),root=$('#fp-rooted'),play=$('#fp-play');
  const upd=()=>{const d=+day.value;out.textContent=d;weeks.forEach((w,i)=>{const wk=+w.dataset.w;w.classList.toggle('on',w.classList.contains('fp-root')?d>=90:d>=(wk-1)*7+1&&true)});
    let name='before the ceremony';ph.forEach(p=>{const on=d>=+p.dataset.from&&d<=+p.dataset.to&&d>0;p.classList.toggle('on',on);if(on)name=$('.fp-phase-tag',p).textContent+', '+$('h3',p).textContent});if(d>=90)name='Day 90, the Hearth is rooted';
    day.setAttribute('aria-valuetext',`Day ${d}: ${name}`);root.classList.toggle('is-on',d>=90)};
  day.addEventListener('input',upd);let anim=false;play.addEventListener('click',()=>{if(anim)return;if(rm){day.value=90;upd();return}anim=true;day.value=0;const t0=performance.now(),D=7000;const f=n=>{const k=Math.min(1,(n-t0)/D);day.value=Math.round(k*90);upd();if(k<1)requestAnimationFrame(f);else anim=false};requestAnimationFrame(f)});upd()}
/* 7. network: which city next */
const cs=$$('.fp-node-c'),oc=$('#fp-oc');if(cs.length){const raise=$('#fp-raise'),st2=$('#fp-st2'),stamp=$('#fp-stamp2');let cur='';
  const set=(c,from)=>{cur=c;cs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.c===c)));if(from!=='input')oc.value=cs.some(b=>b.dataset.c===c)?'':c;
    st2.innerHTML='';const a=document.createTextNode('HEARTH 02'),br=document.createElement('br'),b=document.createTextNode((c||'NEXT CITY').toUpperCase());st2.append(a,br,b);stamp.classList.remove('is-on');if(c){void stamp.offsetWidth;stamp.classList.add('is-on')}
    raise.setAttribute('aria-disabled',String(!c));raise.textContent=c?`Raise your hand for ${c}`:'Raise your hand';raise.href=wa(`Hi Kandela, I'd like to help light a Hearth in ${c||'my city'}.`)};
  cs.forEach(b=>b.addEventListener('click',()=>set(b.getAttribute('aria-pressed')==='true'?'':b.dataset.c)));oc.addEventListener('input',()=>set(oc.value.trim(),'input'));set('')}
})();
