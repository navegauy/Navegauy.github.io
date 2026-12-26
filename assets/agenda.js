/* Agenda de Navegauy: datos en agenda/eventos.json (el mismo archivo genera los .ics).
   - agenda.html: lista completa por mes (#eventos), con filtros por tipo y por lugar. Acepta ?tipo=Campeonato.
   - Cualquier página: <div data-proximas data-tipos="Campeonato,Regata de club" data-busca="kayak" data-max="4"></div> muestra un resumen.
   Ver DISENO.md. */
(function(){
 const $=s=>document.querySelector(s);
 const MES=['ene','feb','mar','abr','may','jun','jul','ago','set','oct','nov','dic'];
 const MESES=['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Setiembre','Octubre','Noviembre','Diciembre'];
 const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const slug=t=>String(t).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
 const f=iso=>{const [y,m,d]=iso.split('-').map(Number);return {y,m,d,t:Date.UTC(y,m-1,d)}};
 const hoy=(()=>{const n=new Date();return Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())})();
 const id=e=>`ev-${e.inicio}-${slug(e.titulo)}`;
 const enCurso=e=>f(e.inicio).t<hoy||(f(e.inicio).t===hoy);
 const fecha=e=>{const a=f(e.inicio),b=f(e.fin||e.inicio);if(a.t===b.t)return `${a.d} ${MES[a.m-1]} ${a.y}${e.hora?' · '+e.hora:''}`;return a.m===b.m&&a.y===b.y?`${a.d} al ${b.d} ${MES[a.m-1]} ${a.y}`:`${a.d} ${MES[a.m-1]} al ${b.d} ${MES[b.m-1]} ${b.y}`};
 const dep=e=>{const l=e.lugar+' '+e.organiza;for(const [n,r] of [['Montevideo',/Montevideo/],['Maldonado',/Maldonado|Punta del Este|Solís Grande|Piriápolis/],['Rocha',/Rocha|La Paloma/],['Paysandú',/Paysandú/],['Canelones',/Canelones|Solís Chico/],['Colonia',/Colonia/]])if(r.test(e.lugar))return n;return 'Otros'};
 const gcal=e=>{const z=n=>String(n).padStart(2,'0');let dates;
  if(e.hora){const [h,mi]=e.hora.split(':').map(Number),a=f(e.inicio),ini=new Date(Date.UTC(a.y,a.m-1,a.d,h+3,mi)),fin=new Date(ini.getTime()+(e.duracionHoras||2)*36e5);const g=x=>`${x.getUTCFullYear()}${z(x.getUTCMonth()+1)}${z(x.getUTCDate())}T${z(x.getUTCHours())}${z(x.getUTCMinutes())}00Z`;dates=g(ini)+'/'+g(fin)}
  else{const nx=new Date(f(e.fin||e.inicio).t+864e5);dates=e.inicio.replace(/-/g,'')+'/'+`${nx.getUTCFullYear()}${z(nx.getUTCMonth()+1)}${z(nx.getUTCDate())}`}
  return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent(e.titulo)+'&dates='+dates+'&location='+encodeURIComponent(e.lugar)+'&details='+encodeURIComponent(e.detalle+'\nFuente: '+e.fuente.url)};
 const ficha=e=>`<div class="card" id="${id(e)}"><div class="meta"><span>${esc(fecha(e))}</span><span>${esc(e.tipo)}</span>${enCurso(e)?'<span class="tag">en curso</span>':''}</div><div class="h-compartir"><h3>${esc(e.titulo)}</h3><button type="button" class="compartir" data-c="#${id(e)}" data-t="${esc(e.titulo)}"></button></div><p>${esc(e.detalle)}</p><p class="note">📍 ${esc(e.lugar)} · Organiza: ${esc(e.organiza)}</p><div class="contacts"><a href="${esc(gcal(e))}" target="_blank" rel="noopener">+ Agregar a mi calendario</a></div><p class="src">Fuente: <a href="${esc(e.fuente.url)}" target="_blank" rel="noopener">${esc(e.fuente.nombre)}</a></p></div>`;
 const chico=e=>{const a=f(e.inicio),b=f(e.fin||e.inicio);
  const dt=enCurso(e)&&a.t!==b.t?`<small>hasta</small>${b.d}<small>${MES[b.m-1]}</small>`:a.m===b.m?`${a.d}${b.d!==a.d?'–'+b.d:''}<small>${MES[a.m-1]}</small>`:`${a.d}<small>${MES[a.m-1]}</small>`;
  return `<a class="ev" href="agenda.html#${id(e)}"><span class="date">${dt}</span><span><b>${esc(e.titulo)}</b><span class="note">${esc(e.lugar)}</span></span></a>`};
 let EV=[];
 const todos=(t,l)=>[t,...new Set(l)];
 const completa=d=>{
  let tipo='Todas',lugar='Todos';
  const tipos=todos('Todas',EV.map(e=>e.tipo)),lugares=todos('Todos',EV.map(dep)),p=new URLSearchParams(location.search).get('tipo');
  if(tipos.includes(p))tipo=p;
  const chips=(L,a)=>L.map(t=>`<button type="button" class="chip" data-${a}="${esc(t)}">${esc(t)}</button>`).join('');
  $('#tipos').innerHTML=chips(tipos,'t');$('#lugares').innerHTML=chips(lugares,'l');
  const pintar=()=>{
   const L=EV.filter(e=>(tipo==='Todas'||e.tipo===tipo)&&(lugar==='Todos'||dep(e)===lugar));let mes='',h='';
   L.forEach(e=>{const a=f(e.inicio),m=a.t<=hoy?'En curso':`${MESES[a.m-1]} ${a.y}`;if(m!==mes){h+=`<h3 class="mes">${m}</h3>`;mes=m}h+=ficha(e)});
   $('#eventos').innerHTML=h||'<p class="note">No hay actividades con ese filtro por ahora.</p>';
   $('#cuenta').textContent=L.length===1?'1 actividad':`${L.length} actividades`;
   document.querySelectorAll('#tipos .chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===tipo));
   document.querySelectorAll('#lugares .chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===lugar));
  };
  $('#tipos').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(b){tipo=b.dataset.t;pintar()}});
  $('#lugares').addEventListener('click',e=>{const b=e.target.closest('[data-l]');if(b){lugar=b.dataset.l;pintar()}});
  $('#aconfirmar').innerHTML=(d.aConfirmar||[]).map(a=>`<div class="card"><div class="meta"><span>fecha a confirmar</span></div><h3>${esc(a.titulo)}</h3><p>${esc(a.nota)}</p><p class="src">Fuente: <a href="${esc(a.fuente.url)}" target="_blank" rel="noopener">${esc(a.fuente.nombre)}</a></p></div>`).join('');
  if(d.actualizado)$('#actualizado').textContent='Agenda actualizada el '+d.actualizado.split('-').reverse().map(Number).join('/')+'.';
  pintar();if(window.navegauyIrA)navegauyIrA();
 };
 fetch('agenda/eventos.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{
  EV=d.eventos.filter(e=>f(e.fin||e.inicio).t>=hoy).sort((a,b)=>a.inicio.localeCompare(b.inicio));
  document.querySelectorAll('[data-proximas]').forEach(c=>{
   const t=(c.dataset.tipos||'').split(',').filter(Boolean),q=c.dataset.busca?new RegExp(c.dataset.busca,'i'):null;
   const L=EV.filter(e=>(!t.length||t.includes(e.tipo))&&(!q||q.test(e.titulo+' '+e.detalle))&&!(c.hasAttribute('data-futuras')&&f(e.inicio).t<hoy)).slice(0,+c.dataset.max||4);
   c.innerHTML=L.length?L.map(chico).join(''):`<p class="note">${esc(c.dataset.vacio||'No hay fechas cargadas por ahora.')}</p>`;
  });
  if($('#eventos'))completa(d);
 }).catch(()=>{const m='<p class="note">No se pudo cargar la agenda. Pruebe recargar la página.</p>';document.querySelectorAll('[data-proximas],#eventos').forEach(c=>c.innerHTML=m)});
 const c=$('#copiar-ics');
 if(c)c.addEventListener('click',async()=>{const u='https://navegauy.github.io/agenda-nautica.ics';try{await navigator.clipboard.writeText(u);c.textContent='¡Copiado!'}catch(_){prompt('Copie este enlace:',u)}});
})();
