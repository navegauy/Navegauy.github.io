#!/usr/bin/env python3
"""Genera las páginas por tema de Navegauy en español: portada, Aprender, Agenda, Competir, Salir al agua, Clubes,
Tiendas y Para profes, más la página de paso docencia-de-vela.html y el sitemap.
El contenido de cada página está en scripts/paginas/es/<página>.html; aquí van la cabecera, el menú y el pie.
Uso: python3 scripts/paginas.py   (editar los contenidos, nunca el HTML generado)"""
import json, pathlib, html
raiz = pathlib.Path(__file__).resolve().parent.parent
CONT = raiz / "scripts" / "paginas" / "es"
B = "https://navegauy.github.io/"
WA = "https://wa.me/59899348110?text=Hola%2C%20le%20escribo%20por%20Navegauy%3A%20"
OTROS = [("en", "English"), ("fr", "Français"), ("it", "Italiano")]
# archivo, nombre en el menú, título, bajada, título para buscadores, descripción, sección de la página única en los otros idiomas
P = [
 ("aprender", "Aprender", "Aprender a navegar", "Escuelas de vela, windsurf, kitesurf, wing foil y SUP en Uruguay, colonias de verano y Brevet.",
  "Escuelas de vela, windsurf, kitesurf y SUP en Uruguay", "Dónde aprender a navegar en Uruguay: escuelas por disciplina y departamento, colonias de verano, clínicas y Brevet, con contacto y fuente.", "escuelas"),
 ("agenda", "Agenda", "Agenda náutica", "Regatas, colonias de verano, travesías y aniversarios en un solo calendario.",
  "Agenda náutica de Uruguay: regatas y actividades", "Calendario de regatas, campeonatos, colonias de verano y travesías en Uruguay. Se puede suscribir desde el celular.", "agenda"),
 ("competir", "Competir", "Competir en Uruguay", "Próximas regatas, dónde inscribirse, dónde ver resultados y a qué asociación consultar.",
  "Regatas y campeonatos de vela en Uruguay", "Próximas regatas en Uruguay, plataformas de inscripción y resultados, clases activas y asociaciones.", "campeonatos"),
 ("salir-al-agua", "Salir al agua", "Salir al agua", "Formas de salir en Uruguay sin tener barco propio.",
  "Salir a navegar en Uruguay: SUP, velero y kayak", "Cómo salir al agua en Uruguay sin barco propio: guía de SUP con el viento de ahora, lugar en veleros y travesías en kayak.", ""),
 ("clubes", "Clubes", "Clubes náuticos de Uruguay", "Dónde están, cómo contactarlos y cuándo cumplen años.",
  "Clubes náuticos de Uruguay: contactos y aniversarios", "Clubes náuticos de Montevideo, Canelones, Maldonado, Rocha, Colonia, Paysandú y Salto, con contacto, aniversarios y kit gratis.", "aniversarios"),
 ("tiendas", "Tiendas", "Tiendas y servicios náuticos", "Barcos, equipamiento, salvavidas, velerías y reparaciones.",
  "Tiendas y servicios náuticos en Uruguay", "Tiendas náuticas, velerías, fábricas y talleres de Uruguay, con contacto y fuente.", "tiendas"),
 ("para-profes", "Para profes", "Para profes de vela", "Herramientas libres para dar clase, formación docente y llamados.",
  "Para profes de vela: herramientas, formación y llamados", "Herramientas libres para profes de vela de Uruguay, formación docente, llamados y dónde enseñar.", "formacion"),
]
LOGO = '<svg viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="27" fill="var(--sea)"/><path d="M29 10 L29 38 L42 38 Z" fill="#fff"/><path d="M27 15 L27 38 L16 38 Z" fill="#fff" opacity=".75"/><path d="M12 41 Q20 46 28 41 T44 41" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>'
FUENTES = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Source+Sans+3:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap"


def menu(actual):
    a = "".join(f'<a href="{f}.html"{" aria-current=\"page\"" if f == actual else ""}>{n}</a>' for f, n, *_ in P)
    return f'<nav class="menu" aria-label="Secciones de Navegauy">{a}</nav>'


def langs(archivo, seccion):
    """Hasta que las páginas por tema estén en los otros idiomas, el selector lleva a la sección equivalente."""
    es = "./" if archivo == "index" else archivo + ".html"
    destino = lambda c: f"{c}/" if archivo == "index" or not seccion else f"{c}/docencia-de-vela.html#{seccion}"
    return ('<nav class="langs" aria-label="Idioma">' + f'<a href="{es}" hreflang="es" lang="es" title="Español" aria-current="page">ES</a>'
            + "".join(f'<a href="{destino(c)}" hreflang="{c}" lang="{c}" title="{n}">{c.upper()}</a>' for c, n in OTROS) + "</nav>")


def pagina(archivo, titulo, desc, cabecera, og, extra=""):
    cuerpo = (CONT / f"{archivo}.html").read_text(encoding="utf-8")
    url = B if archivo == "index" else f"{B}{archivo}.html"
    alt = "".join(f'<link rel="alternate" hreflang="{c}" href="{B}{"" if c in ("es", "x-default") else c + "/"}">\n' for c in ("es", "en", "fr", "it", "x-default")) if archivo == "index" else ""
    js = ""
    if 'id="lista' in cuerpo or 'id="refs"' in cuerpo:
        js += '<script src="assets/datos-es.js" defer></script>\n<script src="assets/escuelas.js" defer></script>\n'
    if "data-proximas" in cuerpo or 'id="eventos"' in cuerpo:
        js += '<script src="assets/agenda.js" defer></script>\n'
    indice = archivo not in ("index",)
    e = lambda s: html.escape(s, quote=True)
    return f'''<!doctype html>
<html lang="es">
<!-- Página generada por scripts/paginas.py: editar scripts/paginas/es/{archivo}.html -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Ignacio Porrini">
<link rel="canonical" href="{url}">
{alt}<meta property="og:title" content="{e(og)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="{B}og-navegauy.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="Navegauy">
<meta name="twitter:card" content="summary_large_image">
{extra}<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="{FUENTES.replace("&", "&amp;")}">
<link rel="stylesheet" href="assets/base.css">
<link rel="stylesheet" href="assets/paginas.css">
{'<link rel="stylesheet" href="assets/indice.css">' if indice else ''}
</head>
<body>
<div class="wrap">
{cabecera}
{cuerpo}
  <footer><a href="./">Navegauy</a> · Cada dato con su fuente: ante la duda, manda la fuente.<br>Un proyecto de Ignacio Porrini, instructor de vela · <a href="{WA}" target="_blank" rel="noopener">Escribir por WhatsApp</a></footer>
</div>
{js}{'<script src="assets/indice.js" defer></script>' + chr(10) if indice else ''}{'<script src="assets/compartir.js" defer></script>' + chr(10) if indice else ''}<script>(function(){{var m=document.querySelector('.menu'),a=m&&m.querySelector('[aria-current]');if(a)m.scrollLeft=a.offsetLeft-m.offsetLeft-16}})()</script>
</body>
</html>
'''.replace('\n\n</head>', '\n</head>')


LEMA = "Toda la vela de Uruguay en un solo lugar: dónde aprender, cuándo competir y cómo salir al agua."


def portada():
    cab = f'''  <header>
    <div class="brand">{LOGO}<h1>Navega<span>uy</span></h1>{langs("index", "")}</div>
    <p class="lede">{LEMA}</p>
  </header>'''
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": B + "#web", "name": "Navegauy", "alternateName": ["Navega Uy", "NavegaUy", "Navega UY"], "url": B, "inLanguage": ["es", "en", "fr", "it"],
         "description": "Toda la vela de Uruguay en un solo lugar: escuelas, agenda de regatas, campeonatos, clubes y servicios náuticos.", "publisher": {"@id": B + "#org"}},
        {"@type": "Organization", "@id": B + "#org", "name": "Navegauy", "url": B, "logo": B + "og-navegauy.png", "founder": {"@type": "Person", "name": "Ignacio Porrini", "url": "https://ignacioporrini.github.io/"}, "areaServed": "UY"}]}
    return pagina("index", "Navegauy · Aprender a navegar en Uruguay: escuelas, agenda y clubes",
                  "Toda la vela de Uruguay en un solo lugar: escuelas de vela, windsurf, kitesurf y SUP, agenda de regatas, clubes y servicios náuticos, siempre con su fuente.",
                  cab, "Navegauy", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')


def interior(f, nombre, h1, bajada, titulo, desc, sec):
    cab = f'''  <header>
    <div class="topbar"><a class="marca" href="./">{LOGO}<span>Navega<b>uy</b></span></a>{langs(f, sec)}</div>
    {menu(f)}
    <h1>{h1}</h1>
    <p class="lede">{bajada}</p>
  </header>
'''
    return pagina(f, titulo + " · Navegauy", desc, cab, h1 + " · Navegauy")


PASO = '''<!doctype html>
<html lang="es">
<!-- Página de paso: Docencia de Vela se dividió en páginas por tema (diciembre 2026). Mantiene vivos los enlaces ya compartidos. Generada por scripts/paginas.py -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Navegauy se reorganizó</title>
<link rel="canonical" href="https://navegauy.github.io/">
<link rel="stylesheet" href="assets/base.css">
<link rel="stylesheet" href="assets/paginas.css">
<script>
(function(){
 var h=decodeURIComponent(location.hash.slice(1)),d='./';
 var S={aniversarios:'clubes.html#aniversarios',escuelas:'aprender.html#escuelas',formacion:'para-profes.html#formacion',campeonatos:'competir.html#campeonatos',referentes:'competir.html#asociaciones',tiendas:'tiendas.html',agenda:'agenda.html'};
 var C={'esc-club-nautico-de-carrasco-y-punta-gorda':1,'esc-club-de-los-balleneros':1,'esc-club-yachting-y-pesca':1,'esc-club-nautico-puerto-sauce':1,'esc-yacht-club-salto':1};
 if(S[h])d=S[h];
 else if(C[h])d='clubes.html#club-'+h.slice(4);
 else if(h.indexOf('esc-')===0)d='aprender.html#'+h;
 else if(h.indexOf('ev-')===0)d='agenda.html#'+h;
 location.replace(d);
})();
</script>
</head>
<body>
<div class="wrap"><h1>Navegauy se reorganizó</h1><p>Ahora cada tema tiene su página:</p>MENU</div>
</body>
</html>
'''


def sitemap():
    v = (raiz / "sitemap.xml").read_text(encoding="utf-8")
    import re
    v = re.sub(r"  <url><loc>[^<]*</loc><!--tema--></url>\n", "", v)
    # la página única en español ya no se indexa
    v = re.sub(r"  <url><loc>https://navegauy\.github\.io/docencia-de-vela\.html</loc>.*?</url>\n", "", v, flags=re.S)
    v = v.replace(f'    <xhtml:link rel="alternate" hreflang="es" href="{B}docencia-de-vela.html"/>\n', "").replace(f'<xhtml:link rel="alternate" hreflang="x-default" href="{B}docencia-de-vela.html"/>', f'<xhtml:link rel="alternate" hreflang="x-default" href="{B}en/docencia-de-vela.html"/>')
    nuevas = "".join(f"  <url><loc>{B}{f}.html</loc><!--tema--></url>\n" for f, *_ in P)
    (raiz / "sitemap.xml").write_text(v.replace("</urlset>", nuevas + "</urlset>"), encoding="utf-8")


if __name__ == "__main__":
    (raiz / "index.html").write_text(portada(), encoding="utf-8")
    for x in P:
        (raiz / f"{x[0]}.html").write_text(interior(*x), encoding="utf-8")
    (raiz / "docencia-de-vela.html").write_text(PASO.replace("MENU", menu("")), encoding="utf-8")
    sitemap()
    print("ok")
