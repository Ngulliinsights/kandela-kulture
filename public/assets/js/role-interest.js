/* Role interest: orbit selector, three-question finder, role-specific fields, validation, and fallbacks. */
(function(){'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const form=$('#ri-form');if(!form)return;
const waScript=document.querySelector('script[src*="whatsapp.js"]');const WA=(waScript&&waScript.dataset.number)||'254708245875';
const ROLES={keeper:{name:'Keeper',kind:'other'},lamplighter:{name:'Lamplighter',kind:'other'},flame:{name:'Creative collaborator',kind:'creative'},partner:{name:'Partner',kind:'organisation'}};
const orbit=$('#ri-orbit'),nodes=$$('.ri-node'),details=$$('.ri-d'),banner=$('#ri-banner'),submit=$('#f-submit'),out=$('#role-out');let role='';
$$('.th line',orbit).forEach(l=>l.setAttribute('pathLength','1'));
function setRole(r,o){o=o||{};role=ROLES[r]?r:'';orbit.dataset.sel=role;if(!role)delete orbit.dataset.sel;
  nodes.forEach((n,i)=>{const on=n.dataset.role===role;n.setAttribute('aria-checked',String(on));n.tabIndex=role?(on?0:-1):(i===0?0:-1)});
  details.forEach(d=>{const show=role?d.dataset.for===role:d.dataset.for==='none';if(d.hidden===show){d.hidden=!show}});
  $('#f-role').value=role;banner.classList.toggle('is-set',!!role);$('#ri-banner-title').textContent=role?ROLES[role].name:'Pick a path above to begin';$('#ri-banner-badge').textContent=role?'Step 2 of 2':'Step 1 of 2';
  $$('[data-fs]',form).forEach(f=>{const on=f.dataset.fs===role;f.hidden=!on;f.disabled=!on});
  submit.disabled=!role;submit.textContent=role?'Send my note':'Pick a path to continue';
  if(o.focus){const n=nodes.find(x=>x.dataset.role===role);n&&n.focus()}
  if(!o.silent){try{history.replaceState(null,'',role?'#'+role:location.pathname+location.search)}catch(_){}}}
nodes.forEach(n=>n.addEventListener('click',()=>setRole(n.dataset.role)));
$('#ri-orbit').addEventListener('keydown',e=>{const i=nodes.indexOf(document.activeElement);if(i<0)return;let j=-1;
  if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%nodes.length;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i-1+nodes.length)%nodes.length;else if(e.key==='Home')j=0;else if(e.key==='End')j=nodes.length-1;
  if(j>=0){e.preventDefault();setRole(nodes[j].dataset.role,{focus:true})}});
/* finder */
const fq=$('#ri-find'),prog=$('#ri-prog');
if(fq)fq.addEventListener('change',()=>{const tally={};let n=0;['q1','q2','q3'].forEach(q=>{const c=$(`input[name="${q}"]:checked`,fq);if(c){n++;tally[c.value]=(tally[c.value]||0)+(q==='q1'?1.1:1)}});
  if(prog){prog.hidden=n===0;prog.textContent=n?`Answered ${n} of 3`:''}
  const res=$('#ri-result');if(n<3){res.hidden=true;return}
  const best=Object.keys(tally).sort((a,b)=>tally[b]-tally[a])[0];res.hidden=false;$('#ri-result-n').textContent=ROLES[best].name;$('#ri-result-b').onclick=()=>setRole(best,{focus:true})});
/* form */
const msg=$('#f-message'),cnt=$('#f-count .current');msg.addEventListener('input',()=>{cnt.textContent=msg.value.length});
function normContact(v){v=v.trim();if(/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))return{type:'email',value:v.toLowerCase()};
  const d=v.replace(/[\s().-]/g,'');let m=d.match(/^(?:\+?254|0)([17]\d{8})$/);return m?{type:'phone',value:'+254'+m[1]}:null}
const setErr=(id,t,input)=>{const e=$('#'+id);if(e)e.textContent=t||'';if(input){if(t)input.setAttribute('aria-invalid','true');else input.removeAttribute('aria-invalid')}};
function validate(){let first=null;const bad=(id,t,el)=>{setErr(id,t,el);if(t&&!first)first=el};
  const name=$('#f-name'),contact=$('#f-contact'),consent=$('#f-consent');
  bad('e-name',name.value.trim().length<2?'Please tell us your name.':'',name);
  const c=normContact(contact.value);bad('e-contact',c?'':'Use an email like you@example.com or a Kenyan number like 0712 345 678.',contact);
  if(role==='partner'){const o=$('#p-org');bad('e-org',o.value.trim()?'':'Please tell us the organisation.',o)}
  bad('e-consent',consent.checked?'':'Please tick this so we can reply to you.',consent);
  if(first){first.focus();return null}return{contact:c}}
function collect(){const fs=$(`[data-fs="${role}"]`,form),d={};if(!fs)return d;$$('input,select',fs).forEach(el=>{if(!el.name||el.disabled)return;const k=el.name.replace(/^[a-z]_/,'');
    if(el.type==='checkbox'){if(el.checked)(d[k]=d[k]||[]).push(el.value)}else if(el.type==='radio'){if(el.checked)d[k]=el.value}else if(el.value.trim())d[k]=el.value.trim()});return d}
const flat=d=>Object.entries(d).map(([k,v])=>`${k}: ${[].concat(v).join(', ')}`).join('; ');
function say(t,err,html){out.className=err?'err':'';if(html){out.innerHTML=html}else out.textContent=t||''}
async function post(url,body){const ac=new AbortController(),t=setTimeout(()=>ac.abort(),10000);try{return await fetch(url,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(body),signal:ac.signal})}finally{clearTimeout(t)}}
function success(name){form.hidden=true;const ok=$('#role-ok');ok.hidden=false;const first=(name||'').trim().split(/\s+/)[0];$('#ri-ok-lead').textContent=`We've received your note${first?', '+first:''}. A Keeper will reach out once a Hearth nearby is ready to light.`;ok.focus();ok.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'center'})}
function waFallback(text){const a=document.createElement('a');a.href=`https://wa.me/${WA}?text=${encodeURIComponent(text)}`;a.target='_blank';a.rel='noopener';a.textContent='Send it on WhatsApp instead';return a.outerHTML}
form.addEventListener('submit',async e=>{e.preventDefault();if(!role){say('Pick a path first.',true);return}
  const v=validate();if(!v)return;if($('[name="website"]',form).value){success($('#f-name').value);return}
  const details=collect(),p={role,name:$('#f-name').value.trim(),contact:v.contact.value,contactType:v.contact.type,area:$('#f-area').value.trim(),message:msg.value.trim(),details,consent:true,source:'role-interest'};
  const summary=`${ROLES[role].name}. ${p.name}, ${p.contact}${p.area?', '+p.area:''}${Object.keys(details).length?'. '+flat(details):''}${p.message?'. '+p.message:''}`;
  submit.disabled=true;submit.textContent='Sending…';say('');
  try{let r=await post(form.dataset.endpoint||'/api/role-interest',p);
    if([404,405,501].includes(r.status)){r=await post('/api/enquiry',{kind:ROLES[role].kind,name:p.name,contact:p.contact,message:`Role interest: ${summary}`,org:details.org||''})}
    if(r.ok){success(p.name);return}
    let j={};try{j=await r.json()}catch(_){}say(j.error||'Something went wrong. Please check the form and try again.',true)}
  // TODO(prelaunch:promise): Hand-written reply commitment ("we'll note your interest by hand") in role-interest.js
  catch(_){say('',true,`We couldn't reach the server. ${waFallback(`Hi Kandela, I'd like to be a ${ROLES[role].name}. ${summary}`)}, and we'll note your interest by hand.`)}
  submit.disabled=false;submit.textContent='Send my note'});
['input','change'].forEach(ev=>form.addEventListener(ev,e=>{const t=e.target;if(t.getAttribute&&t.getAttribute('aria-invalid')){if(t.id==='f-name'&&t.value.trim().length>=2)setErr('e-name','',t);if(t.id==='f-contact'&&normContact(t.value))setErr('e-contact','',t);if(t.id==='f-consent'&&t.checked)setErr('e-consent','',t);if(t.id==='p-org'&&t.value.trim())setErr('e-org','',t)}}));
/* start state, and deep links such as role-interest.html#keeper */
function roleFromUrl(){const hash=location.hash.slice(1);if(ROLES[hash])return hash;const query=new URLSearchParams(location.search).get('role');return ROLES[query]?query:''}
const initialRole=roleFromUrl();setRole(initialRole,{silent:true});if(initialRole)setTimeout(()=>$('#ri-stage').scrollIntoView({behavior:'auto',block:'start'}),50);
window.addEventListener('hashchange',()=>{const x=roleFromUrl();if(x&&x!==role)setRole(x,{silent:true})});
})();
