/* Índice de página de Navegauy. Se arma solo con las <section id> de la página.
   Si la página tiene un <nav class="quick">, usa sus etiquetas cortas; si no, el <h2> de cada sección.
   Ver DISENO.md («Índice de página»). */
(function(){
  var wrap=document.querySelector('body>.wrap');
  var secs=wrap?Array.prototype.slice.call(wrap.querySelectorAll('section[id]')):[];
  if(!wrap||secs.length<3)return;
  var L=(document.documentElement.lang||'es').slice(0,2);
  var TT={en:{t:'On this page',b:'Contents',c:'Close contents',a:'↑ Back to top'},
          fr:{t:'Sur cette page',b:'Sommaire',c:'Fermer le sommaire',a:'↑ Haut de page'},
          it:{t:'In questa pagina',b:'Indice',c:'Chiudi l’indice',a:'↑ Torna su'},
          es:{t:'En esta página',b:'Índice',c:'Cerrar índice',a:'↑ Volver arriba'}};
  var T=TT[L]||TT.es;

  var cortas={};
  document.querySelectorAll('nav.quick a[href^="#"]').forEach(function(a){
    var n=a.firstChild;cortas[a.getAttribute('href').slice(1)]=(n&&n.nodeType===3?n.textContent:a.textContent).trim();
  });
  var item=function(s){
    var h=s.querySelector('h2');
    return {id:s.id,txt:cortas[s.id]||(h?(h.dataset.titulo||h.textContent).trim():s.id)};
  };
  var items=secs.map(item);

  var nav=document.createElement('nav');
  nav.className='indice';nav.id='indice';nav.setAttribute('aria-label',T.t);
  nav.innerHTML='<h2>'+T.t+'</h2><ol>'+items.map(function(i){
    return '<li><a href="#'+i.id+'"></a></li>';
  }).join('')+'</ol><a class="arriba" href="#">'+T.a+'</a>';
  var links=nav.querySelectorAll('ol a');
  items.forEach(function(i,k){links[k].textContent=i.txt});
  document.body.insertBefore(nav,wrap);
  document.body.classList.add('con-indice');

  var btn=document.createElement('button');
  btn.type='button';btn.className='indice-btn';btn.textContent='☰ '+T.b;
  btn.setAttribute('aria-controls','indice');btn.setAttribute('aria-expanded','false');
  document.body.appendChild(btn);

  var abrir=function(si){
    document.body.classList.toggle('indice-abierto',si);
    btn.setAttribute('aria-expanded',si?'true':'false');
    btn.textContent=si?'✕ '+T.b:'☰ '+T.b;
    btn.setAttribute('aria-label',si?T.c:T.b);
    if(si){var act=nav.querySelector('[aria-current]')||links[0];act.focus()}
  };
  btn.addEventListener('click',function(){abrir(!document.body.classList.contains('indice-abierto'))});
  nav.addEventListener('click',function(e){
    var a=e.target.closest('a');if(!a)return;
    if(a.classList.contains('arriba')){e.preventDefault();window.scrollTo({top:0});history.replaceState(null,'',location.pathname+location.search)}
    if(document.body.classList.contains('indice-abierto'))abrir(false);
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'&&document.body.classList.contains('indice-abierto')){abrir(false);btn.focus()}
  });
  document.addEventListener('click',function(e){
    if(document.body.classList.contains('indice-abierto')&&!nav.contains(e.target)&&e.target!==btn)abrir(false);
  });

  /* Marca la sección en la que está el lector */
  var marcar=function(id){
    links.forEach(function(a){
      if(a.getAttribute('href')==='#'+id)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');
    });
  };
  var actual=function(){
    var y=window.innerHeight*0.3,id=null;
    for(var k=0;k<secs.length;k++){if(secs[k].getBoundingClientRect().top<=y)id=secs[k].id}
    /* Al final de la página, la última sección corta no llega a la línea de lectura */
    var fin=window.innerHeight+window.scrollY>=document.documentElement.scrollHeight-4;
    if(fin){
      var ult=secs[secs.length-1],h=location.hash.slice(1);
      id=(h&&ult.getBoundingClientRect().top<window.innerHeight&&secs.some(function(s){return s.id===h&&s.getBoundingClientRect().top<window.innerHeight}))?h:ult.id;
    }
    marcar(id);
    /* El botón aparece cuando el índice de arriba ya no se ve */
    var tope=(document.querySelector('nav.quick')||secs[0]).getBoundingClientRect().bottom;
    btn.classList.toggle('visible',tope<0);
  };
  var pend=false;
  window.addEventListener('scroll',function(){if(!pend){pend=true;requestAnimationFrame(function(){pend=false;actual()})}},{passive:true});
  window.addEventListener('resize',actual);
  actual();
})();
