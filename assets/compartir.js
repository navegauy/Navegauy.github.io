/* Compartir en Navegauy: un botón «Compartir» en cada sección (se agrega solo junto a su <h2>)
   y en las fichas que lo traen en su plantilla (<button class="compartir" data-c="#id" data-t="título">).
   Abre un menú con WhatsApp, copiar enlace y, si el teléfono lo permite, más opciones. Ver DISENO.md. */
(function(){
  var L=(document.documentElement.lang||'es').slice(0,2);
  var TT={en:{b:'Share',wa:'WhatsApp',co:'Copy link',mas:'More options…',ok:'Link copied',cp:'Copy this link:',de:'Share'},
          fr:{b:'Partager',wa:'WhatsApp',co:'Copier le lien',mas:'Plus d’options…',ok:'Lien copié',cp:'Copiez ce lien :',de:'Partager'},
          it:{b:'Condividi',wa:'WhatsApp',co:'Copia il link',mas:'Altre opzioni…',ok:'Link copiato',cp:'Copi questo link:',de:'Condividi'},
          es:{b:'Compartir',wa:'WhatsApp',co:'Copiar enlace',mas:'Más opciones…',ok:'Enlace copiado',cp:'Copie este enlace:',de:'Compartir'}};
  var T=TT[L]||TT.es;
  var base=function(){return location.origin+location.pathname};

  /* Botón en cada sección con id */
  document.querySelectorAll('.wrap section[id]>h2').forEach(function(h){
    var s=h.parentNode,txt=h.textContent.trim();
    h.dataset.titulo=txt;
    var fila=document.createElement('div');fila.className='h-compartir';
    s.insertBefore(fila,h);fila.appendChild(h);
    var b=document.createElement('button');b.type='button';b.className='compartir';
    b.dataset.c='#'+s.id;b.dataset.t=txt;fila.appendChild(b);
  });
  var pintarBotones=function(){
    document.querySelectorAll('button.compartir:not([data-listo])').forEach(function(b){
      b.dataset.listo='1';b.innerHTML='<span aria-hidden="true">↗</span> '+T.b;
      b.setAttribute('aria-label',T.de+': '+b.dataset.t);b.setAttribute('aria-haspopup','menu');b.setAttribute('aria-expanded','false');
    });
  };
  pintarBotones();
  new MutationObserver(pintarBotones).observe(document.body,{childList:true,subtree:true});

  var menu=null,origen=null;
  var cerrar=function(volver){
    if(!menu)return;menu.remove();menu=null;
    if(origen){origen.setAttribute('aria-expanded','false');if(volver)origen.focus()}
    origen=null;
  };
  var aviso=function(t){
    var a=document.createElement('div');a.className='aviso-compartir';a.setAttribute('role','status');a.textContent=t;
    document.body.appendChild(a);setTimeout(function(){a.remove()},2200);
  };
  var abrir=function(b){
    cerrar(false);origen=b;
    var url=base()+b.dataset.c,titulo=b.dataset.t+' · Navegauy';
    menu=document.createElement('div');menu.className='menu-compartir';menu.setAttribute('role','menu');
    var wa=document.createElement('a');wa.setAttribute('role','menuitem');wa.target='_blank';wa.rel='noopener';
    wa.href='https://wa.me/?text='+encodeURIComponent(titulo+'\n'+url);wa.textContent='💬 '+T.wa;
    var co=document.createElement('button');co.type='button';co.setAttribute('role','menuitem');co.textContent='🔗 '+T.co;
    co.addEventListener('click',function(){
      var listo=function(){aviso(T.ok);cerrar(true)};
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(url).then(listo,function(){prompt(T.cp,url);cerrar(true)});
      else{prompt(T.cp,url);cerrar(true)}
    });
    wa.addEventListener('click',function(){cerrar(false)});
    menu.appendChild(wa);menu.appendChild(co);
    if(navigator.share){
      var mas=document.createElement('button');mas.type='button';mas.setAttribute('role','menuitem');mas.textContent='⋯ '+T.mas;
      mas.addEventListener('click',function(){navigator.share({title:titulo,url:url}).catch(function(){});cerrar(true)});
      menu.appendChild(mas);
    }
    document.body.appendChild(menu);
    var r=b.getBoundingClientRect(),w=menu.offsetWidth;
    var left=Math.min(Math.max(8,r.right-w),document.documentElement.clientWidth-w-8);
    var top=r.bottom+6;
    if(top+menu.offsetHeight>window.innerHeight-8&&r.top>menu.offsetHeight+14)top=r.top-menu.offsetHeight-6;
    menu.style.left=(left+window.scrollX)+'px';menu.style.top=(top+window.scrollY)+'px';
    b.setAttribute('aria-expanded','true');
    menu.querySelector('[role=menuitem]').focus();
  };
  document.addEventListener('click',function(e){
    var b=e.target.closest('button.compartir');
    if(b){e.preventDefault();if(origen===b)cerrar(true);else abrir(b);return}
    if(menu&&!menu.contains(e.target))cerrar(false);
  });
  document.addEventListener('keydown',function(e){
    if(!menu)return;
    if(e.key==='Escape'){cerrar(true);return}
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){
      var it=[].slice.call(menu.querySelectorAll('[role=menuitem]')),i=it.indexOf(document.activeElement);
      it[(i+(e.key==='ArrowDown'?1:it.length-1))%it.length].focus();e.preventDefault();
    }
  });
  window.addEventListener('resize',function(){cerrar(false)});

  /* Enlace a una ficha armada después de cargar (escuelas, agenda): ir y resaltarla */
  var irA=function(){
    var h=decodeURIComponent(location.hash.slice(1));if(!h)return;
    var el=document.getElementById(h);if(!el||!el.classList.contains('card'))return;
    el.scrollIntoView({block:'start',behavior:'instant'});el.classList.add('resaltado');
    setTimeout(function(){el.classList.remove('resaltado')},3000);
  };
  window.navegauyIrA=irA;
  irA();
})();
