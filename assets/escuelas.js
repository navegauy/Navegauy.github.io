/* Listas de escuelas (Aprender), clubes (Clubes) y asociaciones (Competir). Los datos están en assets/datos-<idioma>.js.
   Aprender acepta filtros en el enlace: aprender.html?disc=W o ?dep=Maldonado. Ver DISENO.md. */
(function(){
 const $=s=>document.querySelector(s);
 const TT={
  es:{V:'Vela',W:'Windsurf',f:'Fuente: ',sc:'Contacto: consultar en la sede del club.',ing:'clases en inglés',rev:'revisado 16/11/2026',ta:'Todas',to:'Todos',u:'1 escuela',n:'escuelas',no:'No hay escuelas con ese filtro todavía. Pruebe con otro departamento u otra disciplina.',ver:'Tiene escuela: verla en Aprender'},
  en:{V:'Sailing',W:'Windsurf',f:'Source: ',sc:'Contact: ask at the club.',ing:'lessons in English',rev:'checked 16 Nov 2026',ta:'All',to:'All',u:'1 school',n:'schools',no:'No schools match that filter yet. Try another region or discipline.',ver:'It has a school: see it in Learn'},
  fr:{V:'Voile',W:'Planche à voile',f:'Source : ',sc:'Contact : renseignez-vous sur place, au club.',ing:'cours en anglais',rev:'vérifié le 16 nov. 2026',ta:'Toutes',to:'Tous',u:'1 école',n:'écoles',no:'Aucune école ne correspond à ce filtre pour le moment. Essayez un autre département ou une autre discipline.',ver:'Il a une école : la voir dans Apprendre'},
  it:{V:'Vela',W:'Windsurf',f:'Fonte: ',sc:'Contatto: chieda presso la sede del club.',ing:'lezioni in inglese',rev:'verificato il 16 nov 2026',ta:'Tutte',to:'Tutti',u:'1 scuola',n:'scuole',no:'Nessuna scuola con questo filtro per ora. Provi un altro dipartimento o un’altra disciplina.',ver:'Ha una scuola: vederla in Imparare'}};
 const T=TT[(document.documentElement.lang||'es').slice(0,2)]||TT.es;
 const DISC={V:T.V,W:T.W,K:'Kitesurf',F:'Wing foil',S:'SUP'};
 const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const norm=t=>String(t).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 const slug=t=>norm(t).replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
 const club=e=>e.n.split(' · ')[0];
 const link=([k,v,u])=>k==='tel'?`<a href="tel:${v.replace(/\s/g,'')}">☎ ${esc(v)}</a>`
  :k==='wa'?`<a href="https://wa.me/598${v.replace(/\D/g,'').replace(/^0/,'')}" target="_blank" rel="noopener">WhatsApp ${esc(v)}</a>`
  :k==='mail'?`<a href="mailto:${esc(v)}">✉ ${esc(v)}</a>`
  :`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(v)}</a>`;
 const src=s=>s[1]?`${T.f}<a href="${esc(s[1])}" target="_blank" rel="noopener">${esc(s[0])}</a>`:`${T.f}${esc(s[0])}`;
 const contactos=c=>c.length?`<div class="contacts">${c.map(link).join('')}</div>`:`<p class="note">${T.sc}</p>`;
 const ficha=(e,id,nombre,extra)=>`<div class="card" id="${id}"><div class="meta"><span>${esc(e.d)}</span>${e.z?`<span>${esc(e.z)}</span>`:''}<span>${e.k.map(k=>DISC[k]).join(' · ')}</span></div><div class="h-compartir"><h3>${esc(nombre)}${e.en?` <span class="tag">${T.ing}</span>`:''}</h3><button type="button" class="compartir" data-c="#${id}" data-t="${esc(nombre)}"></button></div><p>${esc(e.t)}</p>${contactos(e.c)}${extra||''}<p class="src">${src(e.s)} · ${esc(e.rv||T.rev)}</p></div>`;

 if($('#lista')){
  const E=ESCUELAS.filter(e=>e.r.includes('e')),p=new URLSearchParams(location.search);
  const deps=['Todos',...new Set(E.map(e=>e.d))];
  let dis=DISC[p.get('disc')]?p.get('disc'):'Todas',dep=deps.includes(p.get('dep'))?p.get('dep'):'Todos';
  $('#disc').innerHTML=['Todas',...Object.keys(DISC)].map(k=>`<button type="button" class="chip" data-k="${k}">${esc(DISC[k]||T.ta)}</button>`).join('');
  $('#deptos').innerHTML=deps.map(d=>`<button type="button" class="chip" data-d="${esc(d)}">${esc(d==='Todos'?T.to:d)}</button>`).join('');
  const pintar=()=>{
   const q=norm($('#q').value.trim());
   const L=E.filter(e=>(dep==='Todos'||e.d===dep)&&(dis==='Todas'||e.k.includes(dis))&&(!q||norm([e.n,e.d,e.z,e.t,...e.k.map(k=>DISC[k])].join(' ')).includes(q)));
   $('#cuenta').textContent=L.length===1?T.u:`${L.length} ${T.n}`;
   $('#lista').innerHTML=L.length?L.map(e=>ficha(e,'esc-'+slug(e.n),e.n)).join(''):`<p class="note">${T.no}</p>`;
   document.querySelectorAll('#deptos .chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.d===dep));
   document.querySelectorAll('#disc .chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===dis));
  };
  $('#deptos').addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(b){dep=b.dataset.d;pintar()}});
  $('#disc').addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(b){dis=b.dataset.k;pintar()}});
  $('#q').addEventListener('input',pintar);
  pintar();
 }
 if($('#lista-clubes'))$('#lista-clubes').innerHTML=ESCUELAS.filter(e=>e.r.includes('c')).sort((a,b)=>(a.d!=='Montevideo')-(b.d!=='Montevideo')||a.d.localeCompare(b.d,'es')||club(a).localeCompare(club(b),'es'))
  .map(e=>ficha(e,'club-'+slug(club(e)),club(e),e.r.includes('e')?`<p><a href="aprender.html#esc-${slug(e.n)}">${T.ver}</a></p>`:'')).join('');
 if($('#refs'))$('#refs').innerHTML=REFS.map(r=>`<div class="card"><h3>${esc(r.n)}</h3><p>${esc(r.t)}</p><div class="contacts">${r.l.map(([v,u])=>`<a href="${u?esc(u):'mailto:'+esc(v)}"${u?' target="_blank" rel="noopener"':''}>${u?'':'✉ '}${esc(v)}</a>`).join('')}</div><p class="src">${src(r.s)}</p></div>`).join('');
 if(window.navegauyIrA)navegauyIrA();
})();
