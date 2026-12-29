/* Medición de Navegauy con Google Analytics (la misma cuenta que ignacioporrini.github.io): visitas y acciones.
   Sin publicidad ni señales de Google. No se carga en Europa ni si la persona eligió no ser contada.
   Nunca enviar lo que la persona escribe en el buscador. Ver DISENO.md («Medición»). */
(function(){
  var ID='G-YZMZTJDH70';
  if(location.hostname!=='navegauy.github.io')return;
  var L=(document.documentElement.lang||'es').slice(0,2),zona='',no=false;
  try{zona=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
  if(/^Europe\/|^Atlantic\/(Canary|Madeira|Azores|Reykjavik|Faroe)/.test(zona))return;
  try{no=localStorage.getItem('no-contar')==='1'}catch(e){}

  /* Aviso en el pie, con la opción de no ser contado */
  var N={es:['Contamos las visitas con Google Analytics, que usa cookies.','No contar las mías','Listo: sus visitas no se cuentan.','Volver a contarlas'],
    en:['We count visits with Google Analytics, which uses cookies.','Don’t count mine','Done: your visits are not counted.','Count them again'],
    fr:['Nous comptons les visites avec Google Analytics, qui utilise des cookies.','Ne pas compter les miennes','C’est fait : vos visites ne sont pas comptées.','Les compter à nouveau'],
    it:['Contiamo le visite con Google Analytics, che usa i cookie.','Non contare le mie','Fatto: le sue visite non vengono contate.','Contarle di nuovo']}[L];
  var pie=document.querySelector('footer');
  if(pie&&N){
    var av=document.createElement('p'),b=document.createElement('button');
    b.type='button';b.style.cssText='background:none;border:0;padding:10px 4px;min-height:44px;color:inherit;font:inherit;text-decoration:underline;cursor:pointer';
    var pintar=function(){av.textContent=N[no?2:0]+' ';b.textContent=N[no?3:1];av.appendChild(b)};
    b.addEventListener('click',function(){no=!no;window['ga-disable-'+ID]=no;try{no?localStorage.setItem('no-contar','1'):localStorage.removeItem('no-contar')}catch(e){}pintar();if(!no&&!window.gtag)location.reload()});
    pintar();pie.appendChild(av);
  }
  if(no)return;

  var pag=location.pathname.replace(/^\/(en|fr|it)\//,'/').replace(/^\//,'').replace(/\.html$/,'')||'portada';
  if(pag==='index')pag='portada';
  window.dataLayer=window.dataLayer||[];
  window.gtag=function(){dataLayer.push(arguments)};
  gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});
  gtag('js',new Date());
  gtag('config',ID,{allow_google_signals:false,allow_ad_personalization_signals:false});
  var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.appendChild(s);

  /* «contacto escuela: Nombre · WhatsApp» → evento contacto_escuela, con el detalle en content_id */
  var evento=function(nombre){
    var c=nombre.indexOf(': '),tipo=c<0?nombre:nombre.slice(0,c),det=c<0?pag:nombre.slice(c+2);
    gtag('event',tipo.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'_').slice(0,40),{content_type:pag,content_id:det.slice(0,100)});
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
})();
