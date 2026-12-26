/* Medición de Navegauy con GoatCounter: visitas y acciones, sin cookies y sin identificar a nadie.
   CODIGO es el nombre de la cuenta (https://CODIGO.goatcounter.com). Vacío = no se mide ni se carga nada.
   Nunca enviar lo que la persona escribe en el buscador. Ver DISENO.md («Medición»). */
(function(){
  var CODIGO='';
  if(!CODIGO||location.hostname!=='navegauy.github.io')return;
  var L=(document.documentElement.lang||'es').slice(0,2);
  var pag=location.pathname.replace(/^\/(en|fr|it)\//,'/').replace(/^\//,'').replace(/\.html$/,'')||'portada';
  if(pag==='index')pag='portada';
  window.goatcounter={endpoint:'https://'+CODIGO+'.goatcounter.com/count'};
  var s=document.createElement('script');s.async=true;s.src='https://gc.zgo.at/count.js';document.head.appendChild(s);

  var evento=function(nombre){
    if(window.goatcounter&&goatcounter.count)goatcounter.count({path:nombre,title:'Idioma: '+L+' · Página: '+pag,event:true});
  };
  var medio=function(h){
    return /^tel:/.test(h)?'teléfono':/^mailto:/.test(h)?'mail':/wa\.me/.test(h)?'WhatsApp':/instagram\.com/.test(h)?'Instagram':/facebook\.com/.test(h)?'Facebook':'web';
  };
  var GRUPO={lista:'escuela','lista-clubes':'club',escuelas:'escuela',tiendas:'tienda',aniversarios:'club',refs:'asociación'};
  document.addEventListener('click',function(e){
    var a=e.target.closest('a,button');if(!a)return;
    var h=a.getAttribute('href')||'',card=a.closest('.card'),n;
    /* Contacto con una escuela, un club o una tienda: lo que más importa */
    var her=/ignacioporrini\.github\.io\/[a-z]/.test(h);
    if(card&&!her&&a.closest('.contacts')&&/^(tel:|mailto:|https?:)/.test(h)){
      if(!a.closest('#lista')&&/wa\.me\/59899348110/.test(h)){evento(/Embarcate/.test(h)?'Embarcate: quiero sumarme':'escribir a Navegauy: '+pag);return}
      if(/action=TEMPLATE/.test(h)){evento('agenda: agregar una fecha');return}
      var cont=a.closest('#lista,#lista-clubes,#refs,section[id]');
      n=card.querySelector('h3');n=n?n.firstChild.textContent.trim():'';
      evento('contacto '+((cont&&GRUPO[cont.id])||pag)+': '+n+' · '+medio(h));return;
    }
    if(/wa\.me\/59899348110/.test(h)){evento('escribir a Navegauy: '+pag);return}
    if(/calendar\/render\?cid=/.test(h)||/^webcal:/.test(h)||/\.ics$/.test(h)||a.id==='copiar-ics'){evento('agenda: suscribirse');return}
    if(a.matches('.chip')){
      if(a.dataset.k)evento('filtro disciplina: '+({V:'Vela',W:'Windsurf',K:'Kitesurf',F:'Wing foil',S:'SUP'}[a.dataset.k]||'Todas'));
      else if(a.dataset.d)evento('filtro departamento: '+a.dataset.d);
      else if(a.dataset.t||a.dataset.l)evento('filtro agenda: '+(a.dataset.t||a.dataset.l));
      else if(pag==='portada')evento('portada: disciplina '+((h.match(/disc=(\w)/)||[])[1]||''));
      return;
    }
    if(a.closest('.langs')){if(!a.hasAttribute('aria-current'))evento('cambiar idioma: '+(a.getAttribute('lang')||''));return}
    if(pag==='portada'&&a.closest('.tile,.principal,.cta')){n=a.querySelector('h3');evento('portada: '+(h.replace(/\.html.*#/,' ').replace(/\.html.*$/,'')||'inicio'));return}
    if(a.matches('.compartir')){evento('compartir: '+pag);return}
    if(her)evento('herramienta: '+h.split('github.io/')[1].replace(/\.html.*$/,''));
  },true);

  /* Buscador: solo si no encontró nada, sin guardar qué escribió */
  var q=document.getElementById('q'),t;
  if(q)q.addEventListener('input',function(){clearTimeout(t);t=setTimeout(function(){
    if(q.value.trim().length>2&&!document.querySelector('#lista .card'))evento('buscador: sin resultados');
  },1500)});
  var p=document.getElementById('playa');
  if(p)p.addEventListener('change',function(){evento('SUP: '+p.selectedOptions[0].textContent)});

  /* Aviso en el pie */
  var N={es:'Contamos las visitas sin cookies y sin identificar a nadie.',en:'We count visits without cookies and without identifying anyone.',fr:'Nous comptons les visites sans cookies et sans identifier personne.',it:'Contiamo le visite senza cookie e senza identificare nessuno.'};
  var f=document.querySelector('footer');
  if(f){f.appendChild(document.createElement('br'));f.appendChild(document.createTextNode(N[L]||N.es))}
})();
