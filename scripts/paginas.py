#!/usr/bin/env python3
"""Genera las páginas por tema de Navegauy en español, inglés, francés e italiano: portada, Aprender, Agenda, Competir,
Salir al agua, Clubes, Tiendas y Para profes, más las páginas de paso docencia-de-vela.html y el sitemap.
El contenido de cada página está en scripts/paginas/<idioma>/<página>.html; aquí van la cabecera, el menú y el pie.
Uso: python3 scripts/paginas.py   (editar los contenidos, nunca el HTML generado)"""
import json, pathlib, html, re, urllib.parse
raiz = pathlib.Path(__file__).resolve().parent.parent
B = "https://navegauy.github.io/"
IDIOMAS = [("es", "Español"), ("en", "English"), ("fr", "Français"), ("it", "Italiano")]
# por idioma: (archivo, nombre en el menú, título, bajada, título para buscadores, descripción)
PAG = {
 "es": [
  ("aprender", "Aprender", "Aprender a navegar", "Escuelas de vela, windsurf, kitesurf, wing foil y SUP en Uruguay, colonias de verano y Brevet.", "Escuelas de vela, windsurf, kitesurf y SUP en Uruguay", "Dónde aprender a navegar en Uruguay: escuelas por disciplina y departamento, colonias de verano, clínicas y Brevet, con contacto y fuente."),
  ("agenda", "Agenda", "Agenda náutica", "Regatas, colonias de verano, travesías y aniversarios en un solo calendario.", "Agenda náutica de Uruguay: regatas y actividades", "Calendario de regatas, campeonatos, colonias de verano y travesías en Uruguay. Se puede suscribir desde el celular."),
  ("competir", "Competir", "Competir en Uruguay", "Próximas regatas, dónde inscribirse, dónde ver resultados y a qué asociación consultar.", "Regatas y campeonatos de vela en Uruguay", "Próximas regatas en Uruguay, plataformas de inscripción y resultados, clases activas y asociaciones."),
  ("salir-al-agua", "Salir al agua", "Salir al agua", "Formas de salir en Uruguay sin tener barco propio.", "Salir a navegar en Uruguay: velero, kayak y SUP", "Cómo salir al agua en Uruguay sin barco propio: lugar en veleros, travesías en kayak y guía de SUP."),
  ("clubes", "Clubes", "Clubes náuticos de Uruguay", "Dónde están, cómo contactarlos y cuándo cumplen años.", "Clubes náuticos de Uruguay: contactos y aniversarios", "Clubes náuticos de Montevideo, Canelones, Maldonado, Rocha, Colonia, Paysandú y Salto, con contacto, aniversarios y kit gratis."),
  ("tiendas", "Tiendas", "Tiendas y servicios náuticos", "Barcos, equipamiento, salvavidas, velerías y reparaciones.", "Tiendas y servicios náuticos en Uruguay", "Tiendas náuticas, velerías, fábricas y talleres de Uruguay, con contacto y fuente."),
  ("para-profes", "Para profes", "Para profes de vela", "Herramientas libres para dar clase, formación docente y llamados.", "Para profes de vela: herramientas, formación y llamados", "Herramientas libres para profes de vela de Uruguay, formación docente, llamados y dónde enseñar."),
 ],
 "en": [
  ("aprender", "Learn", "Learn to sail in Uruguay", "Sailing, windsurf, kitesurf, wing foil and SUP schools, summer camps and the Uruguayan boating licence (Brevet).", "Sailing, windsurf, kitesurf and SUP schools in Uruguay", "Where to learn to sail in Uruguay: schools by discipline and region, summer camps, clinics and the Brevet licence, with contacts and sources."),
  ("agenda", "Calendar", "Sailing calendar", "Regattas, summer camps, crossings and anniversaries in a single calendar.", "Sailing calendar of Uruguay: regattas and activities", "Calendar of regattas, championships, summer camps and kayak crossings in Uruguay. Subscribe from your phone."),
  ("competir", "Race", "Racing in Uruguay", "Next regattas, where to enter, where to find results and which association to ask.", "Regattas and sailing championships in Uruguay", "Next regattas in Uruguay, entry and results platforms, active classes and associations."),
  ("salir-al-agua", "Get on the water", "Get on the water", "Ways to go out in Uruguay without owning a boat.", "Going sailing in Uruguay: sailboat, kayak and SUP", "How to get on the water in Uruguay without your own boat: a spot on a sailboat, kayak crossings and a SUP guide."),
  ("clubes", "Clubs", "Sailing clubs of Uruguay", "Where they are, how to reach them and when they celebrate.", "Sailing clubs of Uruguay: contacts and anniversaries", "Sailing clubs in Montevideo, Canelones, Maldonado, Rocha, Colonia, Paysandú and Salto, with contacts, anniversaries and a free kit."),
  ("tiendas", "Shops", "Marine shops and services", "Boats, gear, life jackets, sail lofts and repairs.", "Marine shops and services in Uruguay", "Marine shops, sail lofts, manufacturers and workshops in Uruguay, with contacts and sources."),
  ("para-profes", "For instructors", "For sailing instructors", "Free teaching tools, training and job calls.", "For sailing instructors: tools, training and job calls", "Free tools for sailing instructors in Uruguay, training, job calls and where to teach."),
 ],
 "fr": [
  ("aprender", "Apprendre", "Apprendre la voile en Uruguay", "Écoles de voile, planche à voile, kitesurf, wing foil et SUP, stages d’été et permis bateau uruguayen (Brevet).", "Écoles de voile, planche à voile, kitesurf et SUP en Uruguay", "Où apprendre la voile en Uruguay : écoles par discipline et par département, stages d’été et Brevet, avec contacts et sources."),
  ("agenda", "Calendrier", "Calendrier nautique", "Régates, stages d’été, traversées et anniversaires dans un seul calendrier.", "Calendrier nautique de l’Uruguay : régates et activités", "Calendrier des régates, championnats, stages d’été et traversées en Uruguay. Abonnement depuis votre téléphone."),
  ("competir", "Régater", "Régater en Uruguay", "Prochaines régates, où s’inscrire, où trouver les résultats et quelle association contacter.", "Régates et championnats de voile en Uruguay", "Prochaines régates en Uruguay, plateformes d’inscription et de résultats, classes actives et associations."),
  ("salir-al-agua", "Aller sur l’eau", "Aller sur l’eau", "Comment naviguer en Uruguay sans avoir de bateau.", "Naviguer en Uruguay : voilier, kayak et SUP", "Aller sur l’eau en Uruguay sans bateau : une place sur un voilier, des traversées en kayak et un guide SUP."),
  ("clubes", "Clubs", "Clubs nautiques d’Uruguay", "Où ils sont, comment les joindre et quand ils fêtent leur anniversaire.", "Clubs nautiques d’Uruguay : contacts et anniversaires", "Clubs nautiques de Montevideo, Canelones, Maldonado, Rocha, Colonia, Paysandú et Salto, avec contacts, anniversaires et kit gratuit."),
  ("tiendas", "Boutiques", "Boutiques et services nautiques", "Bateaux, équipement, gilets, voileries et réparations.", "Boutiques et services nautiques en Uruguay", "Boutiques nautiques, voileries, fabricants et ateliers d’Uruguay, avec contacts et sources."),
  ("para-profes", "Pour les moniteurs", "Pour les moniteurs de voile", "Outils gratuits pour enseigner, formation et recrutements.", "Pour les moniteurs de voile : outils, formation et recrutements", "Outils gratuits pour les moniteurs de voile en Uruguay, formation, recrutements et où enseigner."),
 ],
 "it": [
  ("aprender", "Imparare", "Imparare ad andare a vela in Uruguay", "Scuole di vela, windsurf, kitesurf, wing foil e SUP, campi estivi e patente nautica uruguaiana (Brevet).", "Scuole di vela, windsurf, kitesurf e SUP in Uruguay", "Dove imparare ad andare a vela in Uruguay: scuole per disciplina e dipartimento, campi estivi, clinic e Brevet, con contatti e fonti."),
  ("agenda", "Calendario", "Calendario nautico", "Regate, campi estivi, traversate e anniversari in un unico calendario.", "Calendario nautico dell’Uruguay: regate e attività", "Calendario di regate, campionati, campi estivi e traversate in Uruguay. Ci si iscrive dal telefono."),
  ("competir", "Regatare", "Regatare in Uruguay", "Prossime regate, dove iscriversi, dove trovare i risultati e a quale associazione rivolgersi.", "Regate e campionati di vela in Uruguay", "Prossime regate in Uruguay, piattaforme di iscrizione e risultati, classi attive e associazioni."),
  ("salir-al-agua", "Andare in acqua", "Andare in acqua", "Come uscire in mare in Uruguay senza avere una barca.", "Navigare in Uruguay: barca a vela, kayak e SUP", "Andare in acqua in Uruguay senza barca propria: un posto in barca a vela, traversate in kayak e guida SUP."),
  ("clubes", "Club", "Club nautici dell’Uruguay", "Dove sono, come contattarli e quando festeggiano l’anniversario.", "Club nautici dell’Uruguay: contatti e anniversari", "Club nautici di Montevideo, Canelones, Maldonado, Rocha, Colonia, Paysandú e Salto, con contatti, anniversari e kit gratuito."),
  ("tiendas", "Negozi", "Negozi e servizi nautici", "Barche, attrezzatura, giubbotti salvagente, velerie e riparazioni.", "Negozi e servizi nautici in Uruguay", "Negozi nautici, velerie, fabbriche e officine dell’Uruguay, con contatti e fonti."),
  ("para-profes", "Per gli istruttori", "Per gli istruttori di vela", "Strumenti gratuiti per insegnare, formazione e selezioni.", "Per gli istruttori di vela: strumenti, formazione e selezioni", "Strumenti gratuiti per gli istruttori di vela in Uruguay, formazione, selezioni e dove insegnare."),
 ],
}
# textos comunes por idioma
TX = {
 "es": {"menu": "Secciones de Navegauy", "idioma": "Idioma", "wa": "Hola, le escribo por Navegauy: ",
  "pie": "Cada dato con su fuente: ante la duda, manda la fuente.<br>Un proyecto de Ignacio Porrini, instructor de vela", "escribir": "Escribir por WhatsApp",
  "lema": "Toda la vela de Uruguay en un solo lugar: dónde aprender, cuándo competir y cómo salir al agua.",
  "titulo": "Navegauy · Aprender a navegar en Uruguay: escuelas, agenda y clubes",
  "desc": "Toda la vela de Uruguay en un solo lugar: escuelas de vela, windsurf, kitesurf y SUP, agenda de regatas, clubes y servicios náuticos, siempre con su fuente.",
  "paso": "Navegauy se reorganizó", "paso2": "Ahora cada tema tiene su página:"},
 "en": {"menu": "Navegauy sections", "idioma": "Language", "wa": "Hi, I am writing about Navegauy: ",
  "pie": "Every fact with its source: when in doubt, the source has the final word.<br>A project by Ignacio Porrini, sailing instructor", "escribir": "Write on WhatsApp",
  "lema": "All of Uruguay's sailing in one place: where to learn, when to race and how to get out on the water.",
  "titulo": "Navegauy · Learn to sail in Uruguay: schools, calendar and clubs",
  "desc": "All of Uruguay's sailing in one place: sailing, windsurf, kitesurf and SUP schools, regatta calendar, clubs and marine services, always with their source.",
  "paso": "Navegauy has been reorganized", "paso2": "Each topic now has its own page:"},
 "fr": {"menu": "Sections de Navegauy", "idioma": "Langue", "wa": "Bonjour, je vous écris à propos de Navegauy : ",
  "pie": "Chaque information avec sa source : en cas de doute, la source fait foi.<br>Un projet d’Ignacio Porrini, moniteur de voile", "escribir": "Écrire par WhatsApp",
  "lema": "Toute la voile de l’Uruguay en un seul endroit : où apprendre, quand régater et comment aller sur l’eau.",
  "titulo": "Navegauy · Apprendre la voile en Uruguay : écoles, calendrier et clubs",
  "desc": "Toute la voile de l’Uruguay en un seul endroit : écoles de voile, planche à voile, kitesurf et SUP, calendrier des régates, clubs et services nautiques, toujours avec leur source.",
  "paso": "Navegauy a été réorganisé", "paso2": "Chaque sujet a maintenant sa page :"},
 "it": {"menu": "Sezioni di Navegauy", "idioma": "Lingua", "wa": "Buongiorno, le scrivo per Navegauy: ",
  "pie": "Ogni dato con la sua fonte: nel dubbio, vale la fonte.<br>Un progetto di Ignacio Porrini, istruttore di vela", "escribir": "Scrivere su WhatsApp",
  "lema": "Tutta la vela dell’Uruguay in un solo posto: dove imparare, quando regatare e come andare in acqua.",
  "titulo": "Navegauy · Imparare ad andare a vela in Uruguay: scuole, calendario e club",
  "desc": "Tutta la vela dell’Uruguay in un solo posto: scuole di vela, windsurf, kitesurf e SUP, calendario delle regate, club e servizi nautici, sempre con la loro fonte.",
  "paso": "Navegauy è stato riorganizzato", "paso2": "Ora ogni tema ha la sua pagina:"},
}
LOGO = '<svg viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="27" fill="var(--sea)"/><path d="M29 10 L29 38 L42 38 Z" fill="#fff"/><path d="M27 15 L27 38 L16 38 Z" fill="#fff" opacity=".75"/><path d="M12 41 Q20 46 28 41 T44 41" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>'
FUENTES = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Source+Sans+3:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap"


def ruta(l, archivo):
    """Camino desde la raíz: es '' o 'aprender.html'; en 'en/' o 'en/aprender.html'."""
    return ("" if l == "es" else l + "/") + ("" if archivo == "index" else archivo + ".html")


def menu(actual, l="es"):
    a = "".join(f'<a href="{f}.html"{" aria-current=\"page\"" if f == actual else ""}>{n}</a>' for f, n, *_ in PAG[l])
    return f'<nav class="menu" aria-label="{TX[l]["menu"]}">{a}</nav>'


def langs(archivo, l):
    pre = "" if l == "es" else "../"
    a = "".join(f'<a href="{(pre + ruta(c, archivo)) or "./"}" hreflang="{c}" lang="{c}" title="{n}"{" aria-current=\"page\"" if c == l else ""}>{c.upper()}</a>' for c, n in IDIOMAS)
    return f'<nav class="langs" aria-label="{TX[l]["idioma"]}">{a}</nav>'


def alternas(archivo):
    return "".join(f'<link rel="alternate" hreflang="{c}" href="{B}{ruta("es" if c == "x-default" else c, archivo)}">\n' for c in ("es", "en", "fr", "it", "x-default"))


def espacios_fr(h):
    """Francés: espacio duro antes de : ; ? ! » y después de «, para que el signo no quede solo en otro renglón."""
    fijo = lambda s: re.sub(r" ([:;?!»])", "\u00a0\\1", s).replace("« ", "«\u00a0")
    return re.sub(r">([^<]+)<", lambda m: ">" + fijo(m.group(1)) + "<", h)


def pagina(l, archivo, titulo, desc, cabecera, og, extra=""):
    cuerpo = (raiz / "scripts" / "paginas" / l / f"{archivo}.html").read_text(encoding="utf-8")
    if l == "fr":
        cuerpo, cabecera = espacios_fr(cuerpo), espacios_fr(cabecera)
    url = B + ruta(l, archivo)
    pre = "" if l == "es" else "../"
    wa = "https://wa.me/59899348110?text=" + urllib.parse.quote(TX[l]["wa"])
    alt = alternas(archivo)
    js = ""
    if 'id="lista' in cuerpo or 'id="refs"' in cuerpo:
        js += f'<script src="{pre}assets/datos-{l}.js" defer></script>\n<script src="{pre}assets/escuelas.js" defer></script>\n'
    if "data-proximas" in cuerpo or 'id="eventos"' in cuerpo:
        js += f'<script src="{pre}assets/agenda.js" defer></script>\n'
    indice = archivo not in ("index",)
    e = lambda s: html.escape(s, quote=True)
    return f'''<!doctype html>
<html lang="{l}">
<!-- Página generada por scripts/paginas.py: editar scripts/paginas/{l}/{archivo}.html -->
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
<meta property="og:image" content="{B}og-navegauy{"-" + l if l in ("fr", "it") else ""}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="Navegauy">
<meta name="twitter:card" content="summary_large_image">
{extra}<link rel="icon" href="{pre}favicon.ico" sizes="any">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<link rel="stylesheet" href="{FUENTES.replace("&", "&amp;")}">
<link rel="stylesheet" href="{pre}assets/base.css">
<link rel="stylesheet" href="{pre}assets/paginas.css">
{f'<link rel="stylesheet" href="{pre}assets/indice.css">' if indice else ''}
</head>
<body>
<div class="wrap">
{cabecera}
{cuerpo}
  <footer><a href="./">Navegauy</a> · {TX[l]["pie"]} · <a href="{wa}" target="_blank" rel="noopener">{TX[l]["escribir"]}</a></footer>
</div>
<script src="{pre}assets/medir.js" defer></script>
{js}{f'<script src="{pre}assets/indice.js" defer></script>' + chr(10) if indice else ''}{f'<script src="{pre}assets/compartir.js" defer></script>' + chr(10) if indice else ''}<script>(function(){{var m=document.querySelector('.menu'),a=m&&m.querySelector('[aria-current]');if(a)m.scrollLeft=a.offsetLeft-m.offsetLeft-16}})()</script>
</body>
</html>
'''.replace('\n\n</head>', '\n</head>')




def portada(l):
    cab = f'''  <header>
    <div class="brand">{LOGO}<h1>Navega<span>uy</span></h1>{langs("index", l)}</div>
    <p class="lede">{TX[l]["lema"]}</p>
  </header>'''
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": B + "#web", "name": "Navegauy", "alternateName": ["Navega Uy", "NavegaUy", "Navega UY"], "url": B, "inLanguage": ["es", "en", "fr", "it"],
         "description": TX[l]["desc"], "publisher": {"@id": B + "#org"}},
        {"@type": "Organization", "@id": B + "#org", "name": "Navegauy", "url": B, "logo": B + "og-navegauy.png", "founder": {"@type": "Person", "name": "Ignacio Porrini", "url": "https://ignacioporrini.github.io/"}, "areaServed": "UY"}]}
    return pagina(l, "index", TX[l]["titulo"], TX[l]["desc"], cab, "Navegauy", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')


def interior(l, f, nombre, h1, bajada, titulo, desc):
    cab = f'''  <header>
    <div class="topbar"><a class="marca" href="./">{LOGO}<span>Navega<b>uy</b></span></a>{langs(f, l)}</div>
    {menu(f, l)}
    <h1>{h1}</h1>
    <p class="lede">{bajada}</p>
  </header>
'''
    return pagina(l, f, titulo + " · Navegauy", desc, cab, h1 + " · Navegauy")


PASO = '''<!doctype html>
<html lang="LANG">
<!-- Página de paso: Docencia de Vela se dividió en páginas por tema (diciembre 2026). Mantiene vivos los enlaces ya compartidos. Generada por scripts/paginas.py -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TITULO</title>
<link rel="canonical" href="URL">
<link rel="stylesheet" href="PREassets/base.css">
<link rel="stylesheet" href="PREassets/paginas.css">
<script>
(function(){
 var h=decodeURIComponent(location.hash.slice(1)),d='./';
 var S={aniversarios:'clubes.html#aniversarios',escuelas:'aprender.html#escuelas',formacion:'para-profes.html#formacion',campeonatos:'competir.html#campeonatos',referentes:'competir.html#asociaciones',tiendas:'tiendas.html',agenda:'agenda.html'};
 var C={'esc-club-de-los-balleneros':1,'esc-club-yachting-y-pesca':1,'esc-club-nautico-puerto-sauce':1,'esc-yacht-club-salto':1};
 if(S[h])d=S[h];
 else if(C[h])d='clubes.html#club-'+h.slice(4);
 else if(h.indexOf('esc-')===0)d='aprender.html#'+h;
 else if(h.indexOf('ev-')===0)d='agenda.html#'+h;
 location.replace(d);
})();
</script>
</head>
<body>
<div class="wrap"><h1>TITULO</h1><p>BAJADA</p>MENU</div>
</body>
</html>
'''


def sitemap():
    u = ""
    for f in ["index"] + [x[0] for x in PAG["es"]] + ["sup"]:
        alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{B}{ruta("es" if c == "x-default" else c, f)}"/>' for c in ("es", "en", "fr", "it", "x-default"))
        u += "".join(f"  <url><loc>{B}{ruta(l, f)}</loc>{alt}</url>\n" for l, _ in IDIOMAS)
    (raiz / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + u + "</urlset>\n", encoding="utf-8")


if __name__ == "__main__":
    for l, _ in IDIOMAS:
        d = raiz if l == "es" else raiz / l
        (d / "index.html").write_text(portada(l), encoding="utf-8")
        for x in PAG[l]:
            (d / f"{x[0]}.html").write_text(interior(l, *x), encoding="utf-8")
        paso = PASO.replace("LANG", l).replace("TITULO", TX[l]["paso"]).replace("BAJADA", TX[l]["paso2"]).replace("URL", B + ruta(l, "index")).replace("PRE", "" if l == "es" else "../").replace("MENU", menu("", l))
        (d / "docencia-de-vela.html").write_text(paso, encoding="utf-8")
    sitemap()
    print("ok")
