/* Agenda de Navegauy: datos en agenda/eventos.json (el mismo archivo genera los .ics).
   - agenda.html: lista completa por mes (#eventos), con filtros por tipo y por lugar. Acepta ?tipo=Campeonato.
   - Cualquier página: <div data-proximas data-tipos="Campeonato,Regata de club" data-busca="kayak" data-max="4"></div> muestra un resumen.
   Ver DISENO.md. */
(function(){
 const $=s=>document.querySelector(s);
 /* Rótulos por idioma. Los tipos y los lugares se guardan siempre en español (sirven para los filtros y los enlaces). */
 const TT={
  es:{m:'ene feb mar abr may jun jul ago set oct nov dic',M:'Enero Febrero Marzo Abril Mayo Junio Julio Agosto Setiembre Octubre Noviembre Diciembre',al:' al ',hasta:'hasta',curso:'en curso',Curso:'En curso',org:'Organiza: ',f:'Fuente: ',ag:'+ Agregar a mi calendario',ta:'Todas',to:'Todos',ot:'Otros',no:'No hay actividades con ese filtro por ahora.',v:'No hay fechas cargadas por ahora.',u:'1 actividad',n:'actividades',conf:'fecha a confirmar',act:'Agenda actualizada el ',err:'No se pudo cargar la agenda. Pruebe recargar la página.',cop:'¡Copiado!',cp:'Copie este enlace:',t:{}},
  en:{m:'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec',M:'January February March April May June July August September October November December',al:'–',hasta:'until',curso:'ongoing',Curso:'Ongoing',org:'Organizer: ',f:'Source: ',ag:'+ Add to my calendar',ta:'All',to:'All',ot:'Other',no:'No activities match that filter for now.',v:'No dates listed for now.',u:'1 activity',n:'activities',conf:'date to be confirmed',act:'Calendar updated on ',err:'The calendar could not be loaded. Try reloading the page.',cop:'Copied!',cp:'Copy this link:',t:{'Campeonato':'Championship','Regata de club':'Club regatta','Aniversario':'Anniversary','Escuela de verano':'Summer camp','Evento':'Event','Curso':'Course','Formación':'Training','Clínica':'Clinic'}},
  fr:{m:'janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.',M:'Janvier Février Mars Avril Mai Juin Juillet Août Septembre Octobre Novembre Décembre',al:'–',hasta:'jusqu’au',curso:'en cours',Curso:'En cours',org:'Organisateur : ',f:'Source : ',ag:'+ Ajouter à mon agenda',ta:'Toutes',to:'Tous',ot:'Autres',no:'Aucune activité ne correspond à ce filtre pour le moment.',v:'Aucune date publiée pour le moment.',u:'1 activité',n:'activités',conf:'date à confirmer',act:'Calendrier mis à jour le ',err:'Le calendrier n’a pas pu être chargé. Essayez de recharger la page.',cop:'Copié !',cp:'Copiez ce lien :',t:{'Campeonato':'Championnat','Regata de club':'Régate de club','Aniversario':'Anniversaire','Escuela de verano':'Stage d’été','Evento':'Événement','Curso':'Cours','Formación':'Formation','Clínica':'Perfectionnement'}},
  it:{m:'gen feb mar apr mag giu lug ago set ott nov dic',M:'Gennaio Febbraio Marzo Aprile Maggio Giugno Luglio Agosto Settembre Ottobre Novembre Dicembre',al:'–',hasta:'fino al',curso:'in corso',Curso:'In corso',org:'Organizzatore: ',f:'Fonte: ',ag:'+ Aggiungere al mio calendario',ta:'Tutte',to:'Tutti',ot:'Altri',no:'Nessuna attività con questo filtro per ora.',v:'Nessuna data pubblicata per ora.',u:'1 attività',n:'attività',conf:'data da confermare',act:'Calendario aggiornato il ',err:'Non è stato possibile caricare il calendario. Provi a ricaricare la pagina.',cop:'Copiato!',cp:'Copi questo link:',t:{'Campeonato':'Campionato','Regata de club':'Regata di club','Aniversario':'Anniversario','Escuela de verano':'Campo estivo','Evento':'Evento','Curso':'Corso','Formación':'Formazione','Clínica':'Clinic'}}};
 const L0=(document.documentElement.lang||'es').slice(0,2),LG=TT[L0]?L0:'es',T=TT[LG];
 const MES=T.m.split(' '),MESES=T.M.split(' ');
 const X=(e,c)=>(LG!=='es'&&e[LG]&&e[LG][c])||e[c];
 const tp=t=>t==='Todas'?T.ta:t==='Todos'?T.to:t==='Otros'?T.ot:T.t[t]||t;
 const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const slug=t=>String(t).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
 const f=iso=>{const [y,m,d]=iso.split('-').map(Number);return {y,m,d,t:Date.UTC(y,m-1,d)}};
 const hoy=(()=>{const n=new Date();return Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())})();
 const id=e=>`ev-${e.inicio}-${slug(e.titulo)}`;
 const enCurso=e=>f(e.inicio).t<hoy||(f(e.inicio).t===hoy);
 const fecha=e=>{const a=f(e.inicio),b=f(e.fin||e.inicio);if(a.t===b.t)return `${a.d} ${MES[a.m-1]} ${a.y}${e.hora?' · '+e.hora:''}`;return a.m===b.m&&a.y===b.y?`${a.d}${T.al}${b.d} ${MES[a.m-1]} ${a.y}`:`${a.d} ${MES[a.m-1]}${T.al==='–'?' – ':T.al}${b.d} ${MES[b.m-1]} ${b.y}`};
 const dep=e=>{for(const [n,r] of [['Montevideo',/Montevideo/],['Maldonado',/Maldonado|Punta del Este|Solís Grande|Piriápolis/],['Rocha',/Rocha|La Paloma/],['Paysandú',/Paysandú/],['Canelones',/Canelones|Solís Chico/],['Colonia',/Colonia/]])if(r.test(e.lugar))return n;return 'Otros'};
 const gcal=e=>{const z=n=>String(n).padStart(2,'0');let dates;
  if(e.hora){const [h,mi]=e.hora.split(':').map(Number),a=f(e.inicio),ini=new Date(Date.UTC(a.y,a.m-1,a.d,h+3,mi)),fin=new Date(ini.getTime()+(e.duracionHoras||2)*36e5);const g=x=>`${x.getUTCFullYear()}${z(x.getUTCMonth()+1)}${z(x.getUTCDate())}T${z(x.getUTCHours())}${z(x.getUTCMinutes())}00Z`;dates=g(ini)+'/'+g(fin)}
  else{const nx=new Date(f(e.fin||e.inicio).t+864e5);dates=e.inicio.replace(/-/g,'')+'/'+`${nx.getUTCFullYear()}${z(nx.getUTCMonth()+1)}${z(nx.getUTCDate())}`}
  return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent(X(e,'titulo'))+'&dates='+dates+'&location='+encodeURIComponent(X(e,'lugar'))+'&details='+encodeURIComponent(X(e,'detalle')+'\n'+T.f+e.fuente.url)};
 const ficha=e=>`<div class="card" id="${id(e)}"><div class="meta"><span>${esc(fecha(e))}</span><span>${esc(tp(e.tipo))}</span>${enCurso(e)?`<span class="tag">${T.curso}</span>`:''}</div><div class="h-compartir"><h3>${esc(X(e,'titulo'))}</h3><button type="button" class="compartir" data-c="#${id(e)}" data-t="${esc(X(e,'titulo'))}"></button></div><p>${esc(X(e,'detalle'))}</p><p class="note">📍 ${esc(X(e,'lugar'))} · ${T.org}${esc(e.organiza)}</p><div class="contacts"><a href="${esc(gcal(e))}" target="_blank" rel="noopener">${T.ag}</a></div><p class="src">${T.f}<a href="${esc(e.fuente.url)}" target="_blank" rel="noopener">${esc(e.fuente.nombre)}</a></p></div>`;
 const chico=e=>{const a=f(e.inicio),b=f(e.fin||e.inicio);
  const dt=enCurso(e)&&a.t!==b.t?`<small>${T.hasta}</small>${b.d}<small>${MES[b.m-1]}</small>`:a.m===b.m?`${a.d}${b.d!==a.d?'–'+b.d:''}<small>${MES[a.m-1]}</small>`:`${a.d}<small>${MES[a.m-1]}</small>`;
  return `<a class="ev" href="agenda.html#${id(e)}"><span class="date">${dt}</span><span><b>${esc(X(e,'titulo'))}</b><span class="note">${esc(X(e,'lugar'))}</span></span></a>`};
 let EV=[];
 const todos=(t,l)=>[t,...new Set(l)];
 const completa=d=>{
  let tipo='Todas',lugar='Todos';
  const tipos=todos('Todas',EV.map(e=>e.tipo)),lugares=todos('Todos',EV.map(dep)),p=new URLSearchParams(location.search).get('tipo');
  if(tipos.includes(p))tipo=p;
  const chips=(L,a)=>L.map(t=>`<button type="button" class="chip" data-${a}="${esc(t)}">${esc(tp(t))}</button>`).join('');
  $('#tipos').innerHTML=chips(tipos,'t');$('#lugares').innerHTML=chips(lugares,'l');
  const pintar=()=>{
   const L=EV.filter(e=>(tipo==='Todas'||e.tipo===tipo)&&(lugar==='Todos'||dep(e)===lugar));let mes='',h='';
   L.forEach(e=>{const a=f(e.inicio),m=a.t<=hoy?T.Curso:`${MESES[a.m-1]} ${a.y}`;if(m!==mes){h+=`<h3 class="mes">${m}</h3>`;mes=m}h+=ficha(e)});
   $('#eventos').innerHTML=h||`<p class="note">${T.no}</p>`;
   $('#cuenta').textContent=L.length===1?T.u:`${L.length} ${T.n}`;
   document.querySelectorAll('#tipos .chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===tipo));
   document.querySelectorAll('#lugares .chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===lugar));
  };
  $('#tipos').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(b){tipo=b.dataset.t;pintar()}});
  $('#lugares').addEventListener('click',e=>{const b=e.target.closest('[data-l]');if(b){lugar=b.dataset.l;pintar()}});
  $('#aconfirmar').innerHTML=(d.aConfirmar||[]).map(a=>`<div class="card"><div class="meta"><span>${T.conf}</span></div><h3>${esc(X(a,'titulo'))}</h3><p>${esc(X(a,'nota'))}</p><p class="src">${T.f}<a href="${esc(a.fuente.url)}" target="_blank" rel="noopener">${esc(a.fuente.nombre)}</a></p></div>`).join('');
  if(d.actualizado)$('#actualizado').textContent=T.act+(LG==='es'?d.actualizado.split('-').reverse().map(Number).join('/'):fecha({inicio:d.actualizado})).replace(/\.$/,'')+'.';
  pintar();if(window.navegauyIrA)navegauyIrA();
 };
 fetch((LG==='es'?'':'../')+'agenda/eventos.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{
  EV=d.eventos.filter(e=>f(e.fin||e.inicio).t>=hoy).sort((a,b)=>a.inicio.localeCompare(b.inicio));
  document.querySelectorAll('[data-proximas]').forEach(c=>{
   const t=(c.dataset.tipos||'').split(',').filter(Boolean),q=c.dataset.busca?new RegExp(c.dataset.busca,'i'):null;
   const L=EV.filter(e=>(!t.length||t.includes(e.tipo))&&(!q||q.test(e.titulo+' '+e.detalle))&&!(c.hasAttribute('data-futuras')&&f(e.inicio).t<hoy)).slice(0,+c.dataset.max||4);
   c.innerHTML=L.length?L.map(chico).join(''):`<p class="note">${esc(c.dataset.vacio||T.v)}</p>`;
  });
  if($('#eventos'))completa(d);
 }).catch(()=>{const m='<p class="note">'+T.err+'</p>';document.querySelectorAll('[data-proximas],#eventos').forEach(c=>c.innerHTML=m)});
 const c=$('#copiar-ics');
 if(c)c.addEventListener('click',async()=>{const u='https://navegauy.github.io/agenda-nautica'+(LG==='es'?'':'-'+LG)+'.ics';try{await navigator.clipboard.writeText(u);c.textContent=T.cop}catch(_){prompt(T.cp,u)}});
})();
