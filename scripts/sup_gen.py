#!/usr/bin/env python3
"""Genera sup.html (español), en/sup.html (inglés), fr/sup.html (francés) e it/sup.html (italiano) de Navegauy.
Uso: python3 sup_gen.py <raiz del repo>. Los textos en francés e italiano están en sup_i18n.py."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sup_i18n import FR, IT
from paginas import menu

raiz = pathlib.Path(sys.argv[1])

# Playas: lat, lon y hacia dónde mira la playa (rumbo hacia el agua, en grados). Orientación aproximada.
PLAYAS = [
    ["ramirez", "Playa Ramírez (Montevideo)", "Ramírez Beach (Montevideo)", -34.9136, -56.1745, 190],
    ["pocitos", "Pocitos (Montevideo)", "Pocitos (Montevideo)", -34.9155, -56.1500, 160],
    ["buceo", "Buceo (Montevideo)", "Buceo (Montevideo)", -34.9085, -56.1335, 150],
    ["malvin", "Malvín (Montevideo)", "Malvín (Montevideo)", -34.8930, -56.1040, 165],
    ["honda", "Playa Honda (Montevideo)", "Playa Honda (Montevideo)", -34.8955, -56.0800, 160],
    ["carrasco", "Carrasco (Montevideo)", "Carrasco (Montevideo)", -34.8860, -56.0500, 170],
    ["mansa", "Playa Mansa (Punta del Este)", "Playa Mansa (Punta del Este)", -34.9300, -54.9550, 255],
]

T = {
 "es": dict(
  lang="es", url="https://navegauy.github.io/sup.html", home="./", other="en/sup.html", othername="English", otherlang="en",
  agenda="docencia-de-vela.html",
  title="SUP en el Río de la Plata · Navegauy",
  desc="Guía de stand up paddle para empezar en Uruguay: equipo, primera salida y un chequeo antes de salir con el viento y el nivel del agua del momento.",
  h1="SUP en el Río de la Plata",
  lede="Stand up paddle, también llamado paddle o tabla de remo. Una guía para empezar con seguridad en las playas de Uruguay.",
  back="← Navegauy",
  eq_h="1. El equipo",
  eq_pills=["Tabla (rígida o inflable)","Remo regulable","Leash","Chaleco","Neoprene en invierno"],
  eq=["<b>Largo del remo:</b> con el brazo estirado hacia arriba, el puño del remo llega a la muñeca.",
      "<b>Leash</b> siempre atado al tobillo: si se cae, la tabla no se la lleva el viento.",
      "<b>Chaleco</b> o neoprene de color llamativo: lo ven desde lejos y flota si se cansa.",
      "Saber nadar es la base. Si recién empieza, salga con chaleco y acompañado."],
  eq_src='Fuentes: recomendaciones de la Prefectura Naval Argentina para SUP (chaleco, cabo o leash y colores llamativos), <a href="https://www.daleconcepcion.com.ar/recomendaciones-para-navegantes-de-la-disciplina-stand-up-paddle/" target="_blank" rel="noopener">programa Verano Seguro</a>; largo del remo, <a href="https://www.iberdrola.com/compromiso-social/deporte-femenino/otros-deportes/paddle-surf" target="_blank" rel="noopener">guía de Iberdrola</a>. En Uruguay, consulte a la Prefectura y a su escuela.',
  ps_h="2. La primera salida",
  ps=["Entre con la tabla hasta que el agua le llegue a la cintura y súbase de rodillas, en el centro, donde está el asa.",
      "Párese de a un pie, con los pies paralelos a la altura del asa, rodillas flojas y la vista en el horizonte, no en la tabla.",
      "Reme con todo el cuerpo: la pala entra adelante y sale a la altura del pie. Cambie de lado cada pocas remadas para ir derecho.",
      "Para girar, haga una remada amplia en arco desde la punta hacia la cola, del lado contrario al que quiere ir.",
      "Si se cae, tírese al costado, lejos de la tabla. Vuelva a subir de panza agarrando el asa del medio."],
  ch_h="3. Chequeo antes de salir",
  ch_p="Elija la playa: la página trae el viento y el nivel del agua del momento y le dice si conviene salir.",
  playa="Playa",
  cargando="Buscando el viento de ahora…",
  falla="No se pudo traer el pronóstico. Elija el viento a mano.",
  manual="Elegir el viento a mano",
  dir_q="¿De dónde sopla?",
  dirs=["Del agua hacia la playa","Paralelo a la costa","De tierra hacia el agua"],
  int_q="Intensidad",
  kn="nudos", rafagas="Ráfagas de", desde="Viento del",
  tipo={"tierra":"de tierra","agua":"del agua hacia la playa","lado":"paralelo a la costa"},
  prox="Próximas horas (máximo)",
  nivel_sube="El nivel del agua está subiendo", nivel_baja="El nivel del agua está bajando",
  nivel_nota="nivel de modelo, no del mareógrafo",
  checks=["Chaleco puesto","Leash atado al tobillo","Avisé a alguien dónde voy y a qué hora vuelvo","Miré el pronóstico: no se anuncia pampero, sudestada ni tormenta"],
  r_ocaso="Con precaución: oscurece a las {h}. Salga solo si vuelve antes.", ocaso_lbl="Oscurece a las {h}",
  compartir="Compartir por WhatsApp", compartir_txt="Chequeo de SUP en {p}: {r}",
  r_noche="No salir: es de noche o está oscureciendo. Con poca luz no lo ven y cuesta volver.",
  agua_fria="Agua a {t} °C: use neoprene.", agua_ok="Agua a {t} °C.",
  ahora="Pronóstico para las {h}", actualizar="Actualizar", usando_manual="Usando el viento que eligió a mano.", volver_auto="Volver al pronóstico",
  dib="Dibujo: la playa vista desde arriba, con la tierra arriba y el agua abajo. La flecha muestra hacia dónde va el viento.",
  tierra_lbl="TIERRA", agua_lbl="AGUA",
  r_tierra="No salir: el viento de tierra lo lleva hacia adentro, y volver remando contra él cansa muchísimo.",
  r_fuerte="No salir: con más de 15 nudos, o ráfagas de más de 20, la tabla es difícil de manejar aunque tenga experiencia.",
  r_empeora="Con precaución: en las próximas horas el viento sube. Salga por poco tiempo y cerca de la orilla.",
  r_falta="Antes de salir le falta: ",
  r_prec="Con precaución: quédese cerca de la orilla y arranque remando contra el viento, así la vuelta es a favor.",
  r_ok="Buenas condiciones para empezar. Reme primero contra el viento y vuelva a favor.",
  faltas=["el chaleco","el leash","avisar a alguien","mirar el pronóstico"],
  fuente='Viento y nivel del agua: pronóstico de modelo vía <a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo</a>, actualizado cada hora. No reemplaza mirar el agua ni el criterio de su profe. Orientación de las playas aproximada. Pronóstico oficial del nivel del Río de la Plata: <a href="https://www.fing.edu.uy/imfia/pronostico-marea/" target="_blank" rel="noopener">PronUy (Facultad de Ingeniería)</a>. Avisos de <a href="https://www.inumet.gub.uy/" target="_blank" rel="noopener">Inumet</a>.',
  vi_h="4. Vientos para tener en cuenta",
  vi=["<b>Viento norte en Montevideo:</b> las playas miran al sur, así que el norte, el noroeste y el noreste soplan de tierra. Cerca de la orilla parece calma; más adentro hay más viento.",
      "<b>Pampero:</b> viento del suroeste, frío y fuerte, que entra de golpe detrás de un frente. Si se anuncia, no salga.",
      "<b>Sudestada:</b> viento del sudeste persistente que sube el nivel del río y levanta ola. No es día para empezar.",
      "<b>Brisa de la tarde:</b> en verano el viento suele aumentar después del mediodía. Las mañanas son más tranquilas."],
  rp_h="5. Tarjetas de repaso",
  ver="Ver respuesta", sig="Otra tarjeta",
  cards=[["Está en playa Ramírez y sopla norte de 12 nudos. ¿Sale a remar?","No, si está empezando. En Ramírez el norte sopla de tierra: cerca de la orilla parece calmo, pero cuanto más se aleja más viento hay, y volver es remar de frente al viento."],
         ["¿Para qué sirve el leash?","Para que la tabla no se aleje si se cae. La tabla flota y es su mejor salvavidas: con el leash la tiene siempre al alcance."],
         ["¿Hacia dónde conviene remar primero?","Contra el viento. Así, cuando esté cansado, la vuelta es a favor."],
         ["Se cayó y la tabla quedó a su lado. ¿Cómo vuelve a subir?","Por el costado, a la altura del asa del medio: se toma del asa, sube de panza, se pone de rodillas y recién ahí se para."],
         ["¿Cuánto debe medir el remo?","Con el brazo estirado hacia arriba, el puño del remo tiene que llegar a la muñeca."]],
  ap_h="¿Dónde aprender?",
  ap_p='Escuelas, alquileres y colonias con SUP en <a href="aprender.html?disc=S">Aprender</a> y en la <a href="agenda.html">agenda</a> de Navegauy.',
  foot="Navegauy · Cada dato con su fuente · Un proyecto de Ignacio Porrini",
 ),
 "en": dict(
  lang="en", url="https://navegauy.github.io/en/sup.html", home="./", other="../sup.html", othername="Español", otherlang="es",
  agenda="docencia-de-vela.html",
  title="SUP on the Río de la Plata · Navegauy",
  desc="A beginner's stand up paddle guide for Uruguay: gear, first session and a pre-launch check with the current wind and water level.",
  h1="SUP on the Río de la Plata",
  lede="Stand up paddle (locally also called paddle). A guide to start safely on Uruguay's beaches.",
  back="← Navegauy",
  eq_h="1. Gear",
  eq_pills=["Board (hard or inflatable)","Adjustable paddle","Leash","Life jacket","Wetsuit in winter"],
  eq=["<b>Paddle length:</b> with your arm stretched overhead, the paddle grip should reach your wrist.",
      "<b>Leash</b> always on your ankle: if you fall, the wind can't take your board away.",
      "<b>Life jacket</b> or a brightly coloured wetsuit: you are visible from far away and you float if you get tired.",
      "Knowing how to swim is the basis. If you are starting out, wear a life jacket and go with someone."],
  eq_src='Sources: Argentine Coast Guard (Prefectura Naval Argentina) SUP recommendations (life jacket, leash and bright colours), <a href="https://www.daleconcepcion.com.ar/recomendaciones-para-navegantes-de-la-disciplina-stand-up-paddle/" target="_blank" rel="noopener">Verano Seguro programme</a>; paddle length, <a href="https://www.iberdrola.com/compromiso-social/deporte-femenino/otros-deportes/paddle-surf" target="_blank" rel="noopener">Iberdrola guide</a>. In Uruguay, check with the Prefectura and your school.',
  ps_h="2. Your first session",
  ps=["Walk the board out until the water is at your waist and climb on kneeling, in the middle, by the handle.",
      "Stand up one foot at a time, feet parallel at the handle, knees soft and eyes on the horizon, not on the board.",
      "Paddle with your whole body: the blade goes in ahead and comes out at your feet. Switch sides every few strokes to go straight.",
      "To turn, make a wide sweep stroke from the nose to the tail, on the side opposite to where you want to go.",
      "If you fall, fall to the side, away from the board. Climb back on belly first, holding the middle handle."],
  ch_h="3. Check before you launch",
  ch_p="Choose the beach: the page fetches the current wind and water level and tells you whether it is a good time to go.",
  playa="Beach",
  cargando="Getting the current wind…",
  falla="Could not load the forecast. Pick the wind manually.",
  manual="Pick the wind manually",
  dir_q="Where is it blowing from?",
  dirs=["From the water to the beach","Along the shore","From land out to the water"],
  int_q="Strength",
  kn="knots", rafagas="Gusts", desde="Wind from",
  tipo={"tierra":"offshore","agua":"onshore","lado":"cross-shore"},
  prox="Next hours (max)",
  nivel_sube="The water level is rising", nivel_baja="The water level is falling",
  nivel_nota="model level, not tide gauge",
  checks=["Life jacket on","Leash on my ankle","I told someone where I'm going and when I'll be back","I checked the forecast: no pampero, sudestada or storm expected"],
  r_ocaso="With caution: it gets dark at {h}. Only go if you will be back before then.", ocaso_lbl="Sunset at {h}",
  compartir="Share on WhatsApp", compartir_txt="SUP check at {p}: {r}",
  r_noche="Don't go: it is night or getting dark. In low light nobody sees you and getting back is harder.",
  agua_fria="Water at {t} °C: wear a wetsuit.", agua_ok="Water at {t} °C.",
  ahora="Forecast for {h}", actualizar="Refresh", usando_manual="Using the wind you picked manually.", volver_auto="Back to the forecast",
  dib="Drawing: the beach seen from above, land at the top and water at the bottom. The arrow shows where the wind is going.",
  tierra_lbl="LAND", agua_lbl="WATER",
  r_tierra="Don't go: offshore wind pushes you away from the beach, and paddling back against it is exhausting.",
  r_fuerte="Don't go: above 15 knots, or gusts above 20, the board is hard to control even with experience.",
  r_empeora="With caution: the wind picks up in the next hours. Keep it short and stay close to shore.",
  r_falta="Before you go, you still need: ",
  r_prec="With caution: stay close to shore and start paddling upwind, so the way back is downwind.",
  r_ok="Good conditions to start. Paddle upwind first and come back downwind.",
  faltas=["your life jacket","your leash","to tell someone","to check the forecast"],
  fuente='Wind and water level: model forecast via <a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo</a>, updated hourly. It does not replace looking at the water or your instructor\'s judgement. Beach orientation is approximate. Official Río de la Plata water level forecast: <a href="https://www.fing.edu.uy/imfia/pronostico-marea/" target="_blank" rel="noopener">PronUy (School of Engineering)</a>. Warnings from <a href="https://www.inumet.gub.uy/" target="_blank" rel="noopener">Inumet</a>.',
  vi_h="4. Local winds to know",
  vi=["<b>North wind in Montevideo:</b> the beaches face south, so north, north-west and north-east winds are offshore. It looks calm near the shore; further out there is more wind.",
      "<b>Pampero:</b> a cold, strong south-westerly that arrives suddenly behind a front. If it is forecast, don't go.",
      "<b>Sudestada:</b> a persistent south-easterly that raises the river level and builds waves. Not a day to start.",
      "<b>Afternoon breeze:</b> in summer the wind usually builds after midday. Mornings are calmer."],
  rp_h="5. Review cards",
  ver="Show answer", sig="Next card",
  cards=[["You're at Ramírez beach with a 12-knot north wind. Do you go?","Not if you are a beginner. At Ramírez the north wind is offshore: it looks calm near the shore, but the further out you go the more wind there is, and coming back means paddling straight into it."],
         ["What is the leash for?","To keep the board from drifting away if you fall. The board floats and is your best life-saver: with the leash it is always within reach."],
         ["Which way should you paddle first?","Upwind. That way, when you are tired, the way back is downwind."],
         ["You fell and the board is next to you. How do you get back on?","From the side, at the middle handle: hold the handle, climb on belly first, get to your knees and only then stand up."],
         ["How long should the paddle be?","With your arm stretched overhead, the paddle grip should reach your wrist."]],
  ap_h="Where to learn?",
  ap_p='Schools, rentals and summer camps with SUP in <a href="docencia-de-vela.html#escuelas">Learn</a> and in the Navegauy <a href="docencia-de-vela.html#agenda">calendar</a>.',
  foot="Navegauy · Every fact with its source · A project by Ignacio Porrini",
 ),
}

T["fr"] = FR
T["it"] = IT

CSS = r"""
:root{--bg:#EEF3F2;--grid:#DDE6E4;--surface:#FFFFFF;--ink:#10262B;--muted:#4D6469;--line:#C7D5D3;--sea:#0E4F73;--sea-ink:#FFFFFF;--buoy:#1F7A4D;--buoy-bg:#E2F2E8;--flag:#B45309;--flag-bg:#FDF0E1;--red:#B42318;--red-bg:#FCE8E6;
--display:"Barlow Condensed","Arial Narrow",system-ui,sans-serif;--body:"Source Sans 3",system-ui,-apple-system,"Segoe UI",sans-serif;--mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#0A1619;--grid:#122326;--surface:#112428;--ink:#E2EEEF;--muted:#95ADB1;--line:#24414A;--sea:#62B6E0;--sea-ink:#03202E;--buoy:#5CC98E;--buoy-bg:#123020;--flag:#F5B14A;--flag-bg:#2E2210;--flag-ink:#F5B14A;--red:#F59B8F;--red-bg:#3A1714;color-scheme:dark}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:24px 24px;color:var(--ink);font:16px/1.5 var(--body);padding:20px 16px 48px}
.wrap{max-width:720px;margin:0 auto;display:flex;flex-direction:column;gap:18px}
h1{font:700 2.6rem/1 var(--display);margin:0;color:var(--sea)}
h2{font:700 1.6rem/1.1 var(--display);margin:0 0 8px}
p{margin:0}a{color:var(--sea)}
.top{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.top a{font-weight:700;text-decoration:none}
.langs{margin-left:auto;display:flex;gap:4px}
.langs a{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;font:500 13px var(--mono);letter-spacing:.05em;border:1px solid var(--line);background:var(--surface);color:var(--sea);border-radius:999px;text-decoration:none}
.langs a[aria-current]{background:var(--buoy-bg);color:var(--buoy);border-color:var(--buoy)}
.lede{font-size:1.1rem;color:var(--muted)}
.card{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px}
.pills{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}
.pill{font:500 12px var(--mono);background:var(--buoy-bg);color:var(--buoy);border-radius:4px;padding:3px 8px}
ul,ol{margin:0;padding-left:1.2em;display:flex;flex-direction:column;gap:8px}
label.f{display:block;font-size:14px;color:var(--muted);margin:10px 0 4px}
select,input[type=range]{width:100%;font:16px var(--body)}
select{min-height:44px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);padding:8px}
.seg{display:flex;flex-wrap:wrap;gap:6px}
.seg button,.btn{min-height:44px;border:1px solid var(--sea);border-radius:999px;background:var(--surface);color:var(--sea);font:600 14px var(--body);padding:8px 14px;cursor:pointer}
.seg button[aria-pressed=true]{background:var(--sea);color:var(--sea-ink)}
.live{border:1px solid var(--line);border-radius:10px;padding:12px;margin:10px 0;display:flex;flex-direction:column;gap:4px}
.big{font:700 1.8rem/1 var(--display);color:var(--sea)}
.small{font-size:13px;color:var(--muted)}
.ck{display:flex;gap:10px;align-items:flex-start;margin:8px 0;font-size:15px}
.ck input{width:20px;height:20px;margin-top:2px;flex:none}
.res{border-radius:10px;padding:12px;font-weight:600;margin-top:10px}
.res.ok{background:var(--buoy-bg);color:var(--buoy)}.res.prec{background:var(--flag-bg);color:var(--flag-ink,#92400e)}.res.no{background:var(--red-bg);color:var(--red)}
.q{font-weight:600;margin:0 0 10px}
.ans{color:var(--muted);margin-top:10px}
.row{display:flex;gap:8px;flex-wrap:wrap}
footer{font-size:13px;color:var(--muted);text-align:center;border-top:1px solid var(--line);padding-top:14px}
[hidden]{display:none!important}
.liveg{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:start}
.liveg svg{width:96px;height:96px}
.cnt{font:500 12px var(--mono);color:var(--muted);margin:0 0 6px}
"""

def pagina(k):
    t = T[k]
    en = k != "es"  # en un subdirectorio (/en/, /fr/, /it/)
    playas = [[p[0], p[2] if k == "en" else p[1], p[3], p[4], p[5]] for p in PLAYAS]
    B = "https://navegauy.github.io/"
    pre = "../" if en else ""
    langs = "".join(f'<a href="{pre}{"" if c == "es" else c + "/"}sup.html" hreflang="{c}" lang="{c}" title="{n}"{' aria-current="page"' if c == k else ""}>{c.upper()}</a>' for c, n in [("es", "Español"), ("en", "English"), ("fr", "Français"), ("it", "Italiano")])
    menu_es = "" if en else menu("salir-al-agua").replace(' aria-current="page"', ' aria-current="true"') + "<script>(function(){var m=document.querySelector('.menu'),a=m.querySelector('[aria-current]');if(a)m.scrollLeft=a.offsetLeft-m.offsetLeft-16})()</script>"
    aria = {"es": "Idioma", "en": "Language", "fr": "Langue", "it": "Lingua"}[k]
    opts = "".join(f'<option value="{p[0]}">{p[1]}</option>' for p in playas)
    pills = "".join(f'<span class="pill">{x}</span>' for x in t["eq_pills"])
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    checks = "".join(f'<label class="ck"><input type="checkbox" class="chk"> <span>{x}</span></label>' for x in t["checks"])
    dirs = "".join(f'<button type="button" data-d="{d}" aria-pressed="{"true" if i==0 else "false"}">{x}</button>' for i,(d,x) in enumerate(zip(["agua","lado","tierra"], t["dirs"])))
    alt_es = "https://navegauy.github.io/sup.html"; alt_en = "https://navegauy.github.io/en/sup.html"
    J = json.dumps({k2: t[k2] for k2 in ["kn","rafagas","desde","tipo","prox","nivel_sube","nivel_baja","nivel_nota","r_noche","r_tierra","r_fuerte","r_empeora","r_falta","r_prec","r_ok","faltas","cards","falla","cargando","agua_fria","agua_ok","r_ocaso","ocaso_lbl","compartir_txt","ahora","manual","usando_manual","volver_auto"]}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{t['url']}">
<link rel="alternate" hreflang="es" href="{alt_es}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="fr" href="{B}fr/sup.html">
<link rel="alternate" hreflang="it" href="{B}it/sup.html">
<link rel="alternate" hreflang="x-default" href="{alt_es}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{t['url']}">
<meta property="og:type" content="article">
<meta property="og:image" content="https://navegauy.github.io/og-navegauy{"-" + k if k in ("fr", "it") else ""}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="Navegauy">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{'../' if en else ''}favicon.ico" sizes="any">
<link rel="icon" href="{'../' if en else ''}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{'../' if en else ''}apple-touch-icon.png">
<link rel="stylesheet" href="{'../' if en else ''}assets/base.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Source+Sans+3:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap">
<style>{CSS}</style>
<link rel="stylesheet" href="{'../' if en else ''}assets/indice.css">
</head>
<body>
<div class="wrap">
  <div class="topbar"><a class="marca" href="{t['home']}"><svg viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="27" fill="var(--sea)"/><path d="M29 10 L29 38 L42 38 Z" fill="#fff"/><path d="M27 15 L27 38 L16 38 Z" fill="#fff" opacity=".75"/><path d="M12 41 Q20 46 28 41 T44 41" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg><span>Navega<b>uy</b></span></a><nav class="langs" aria-label="{aria}">{langs}</nav></div>{menu_es}
  <header><h1>{t['h1']}</h1><p class="lede">{t['lede']}</p></header>

  <section class="card" id="equipo"><h2>{t['eq_h']}</h2><div class="pills">{pills}</div><ul>{li(t['eq'])}</ul><p class="small" style="margin-top:10px">{t['eq_src']}</p></section>

  <section class="card" id="primera-salida"><h2>{t['ps_h']}</h2><ol>{li(t['ps'])}</ol></section>

  <section class="card" id="chequeo"><h2>{t['ch_h']}</h2>
    <p class="small">{t['ch_p']}</p>
    <label class="f" for="playa">{t['playa']}</label>
    <select id="playa">{opts}</select>
    <div class="live" id="live" aria-live="polite"><div class="liveg">
      <svg viewBox="0 0 100 100" role="img" aria-label="{t['dib']}"><rect x="0" y="0" width="100" height="44" rx="8" fill="var(--flag-bg)"/><rect x="0" y="44" width="100" height="56" rx="8" fill="var(--buoy-bg)"/><path d="M0 44 Q25 40 50 44 T100 44" stroke="var(--line)" stroke-width="2" fill="none"/><text x="50" y="14" text-anchor="middle" font-size="9" font-family="var(--mono)" fill="var(--flag)">{t['tierra_lbl']}</text><text x="50" y="94" text-anchor="middle" font-size="9" font-family="var(--mono)" fill="var(--buoy)">{t['agua_lbl']}</text><g id="flecha" transform="rotate(0 50 50)" hidden><line x1="50" y1="74" x2="50" y2="30" stroke="var(--sea)" stroke-width="5" stroke-linecap="round"/><path d="M38 38 L50 22 L62 38 Z" fill="var(--sea)"/></g></svg>
      <div style="display:flex;flex-direction:column;gap:2px"><span class="small" id="estado">{t['cargando']}</span><span class="big" id="vto"></span><span id="vtipo"></span><span class="small" id="vprox"></span><span class="small" id="vnivel"></span><span class="small" id="vagua"></span></div></div></div>
    <div class="row"><button type="button" class="btn" id="abrirManual">{t['manual']}</button><button type="button" class="btn" id="refrescar">{t['actualizar']}</button></div>
    <p class="small" id="modoMsg" style="margin-top:8px" hidden></p>
    <div id="manual" hidden>
      <label class="f">{t['dir_q']}</label>
      <div class="seg" id="dirs">{dirs}</div>
      <label class="f" for="vel">{t['int_q']}: <b id="velOut">8</b> {t['kn']}</label>
      <input type="range" id="vel" min="0" max="30" step="1" value="8">
    </div>
    <div style="margin-top:8px">{checks}</div>
    <div class="res" id="res" aria-live="polite"></div>
    <div class="row" style="margin-top:10px"><a class="btn" id="share" href="#" target="_blank" rel="noopener" style="text-decoration:none;display:inline-flex;align-items:center">{t['compartir']}</a></div>
    <p class="small" style="margin-top:10px">{t['fuente']}</p>
  </section>

  <section class="card" id="vientos"><h2>{t['vi_h']}</h2><ul>{li(t['vi'])}</ul></section>

  <section class="card" id="repaso"><h2>{t['rp_h']}</h2>
    <p class="cnt" id="cn"></p><p class="q" id="cq"></p>
    <div class="row"><button type="button" class="btn" id="cver">{t['ver']}</button><button type="button" class="btn" id="csig">{t['sig']}</button></div>
    <p class="ans" id="ca" hidden></p>
  </section>

  <section class="card" id="donde-aprender"><h2>{t['ap_h']}</h2><p>{t['ap_p']}</p></section>

  <footer>{t['foot']}</footer>
</div>
<script>
const T={J};
const PL={json.dumps(playas, ensure_ascii=False)};
const PTS=['N','NNE','NE','ENE','E','ESE','SE','SSE','S','SSW','SW','WSW','W','WNW','NW','NNW'].map(x=>{json.dumps(k != 'en')}?x.replace(/W/g,'O'):x);
const $=id=>document.getElementById(id);
let modo='auto',auto=null,dirM='agua';const LS={{get(k){{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set(k,v){{try{{localStorage.setItem(k,v)}}catch(e){{}}}}}};
function clasif(desde,mira){{const tierra=(mira+180)%360;let d=Math.abs(desde-tierra)%360;if(d>180)d=360-d;return d<=60?'tierra':d>=120?'agua':'lado'}}
function evaluar(){{
  let tipo,v,raf=null,maxProx=null;
  let noche=false,ocaso=null;if(modo==='auto'&&auto){{tipo=auto.tipo;v=auto.v;raf=auto.raf;maxProx=auto.max;noche=auto.noche;ocaso=auto.ocaso}}else{{tipo=dirM;v=+$('vel').value}}
  $('modoMsg').hidden=modo==='auto';$('modoMsg').textContent=T.usando_manual;$('abrirManual').textContent=modo==='auto'?T.manual:T.volver_auto;$('abrirManual').hidden=!auto;
  if(modo!=='auto'){{const fl=$('flecha');fl.setAttribute('transform',`rotate(${{({{agua:0,lado:90,tierra:180}})[tipo]}} 50 50)`);fl.removeAttribute('hidden')}}
  const ch=[...document.querySelectorAll('.chk')].map(c=>c.checked);
  const falta=T.faltas.filter((_,i)=>!ch[i]);
  let r,c;
  if(noche){{r=T.r_noche;c='no'}}
  else if(tipo==='tierra'&&v>=5){{r=T.r_tierra;c='no'}}
  else if(v>15||(raf!==null&&raf>20)){{r=T.r_fuerte;c='no'}}
  else if(falta.length){{r=T.r_falta+falta.join(', ')+'.';c='prec'}}
  else if(ocaso&&ocaso.min<60){{r=T.r_ocaso.replace('{{h}}',ocaso.h);c='prec'}}
  else if(maxProx!==null&&maxProx>15){{r=T.r_empeora;c='prec'}}
  else if(v>10||tipo==='tierra'||(raf!==null&&raf>15)){{r=T.r_prec;c='prec'}}
  else{{r=T.r_ok;c='ok'}}
  const e=$('res');e.className='res '+c;e.textContent=r;
  const pn=$('playa').selectedOptions[0].textContent+(modo==='auto'&&auto?' ('+$('vto').textContent+', '+$('vtipo').querySelector('b').textContent.split(' ').pop()+')':'');$('share').href='https://wa.me/?text='+encodeURIComponent(T.compartir_txt.replace('{{p}}',pn).replace('{{r}}',r)+' '+location.href.split('#')[0]);
}}
async function cargar(){{
  const p=PL.find(x=>x[0]===$('playa').value);
  $('estado').textContent=T.cargando;['vto','vtipo','vprox','vnivel','vagua'].forEach(i=>$(i).textContent='');$('flecha').setAttribute('hidden','');auto=null;LS.set('sup-playa',p[0]);
  try{{
    const u=`https://api.open-meteo.com/v1/forecast?latitude=${{p[2]}}&longitude=${{p[3]}}&current=wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day&hourly=wind_speed_10m,wind_gusts_10m&daily=sunset&wind_speed_unit=kn&timezone=America%2FMontevideo&forecast_days=2`;
    const w=await (await fetch(u)).json();
    const c=w.current;const v=Math.round(c.wind_speed_10m),raf=Math.round(c.wind_gusts_10m),dd=c.wind_direction_10m;
    const i=w.hourly.time.findIndex(t=>t.slice(0,13)===c.time.slice(0,13));
    const sig=w.hourly.wind_speed_10m.slice(i+1,i+5).filter(x=>x!=null);
    const max=sig.length?Math.round(Math.max(...sig)):null;
    const tipo=clasif(dd,p[4]);
    let ocaso=null;try{{const ss=w.daily.sunset.find(x=>x.slice(0,10)===c.time.slice(0,10));if(ss){{const mn=(Date.parse(ss)-Date.parse(c.time))/60000;ocaso={{h:ss.slice(11,16),min:mn}}}}}}catch(e){{}}
    auto={{v,raf,tipo,max,noche:c.is_day===0||(ocaso&&ocaso.min<0),rot:(dd-p[4]+360)%360,ocaso}};
    const fl=$('flecha');fl.setAttribute('transform',`rotate(${{(dd-p[4]+360)%360}} 50 50)`);fl.removeAttribute('hidden');
    $('estado').textContent=T.ahora.replace('{{h}}',c.time.slice(11,16));
    $('vto').textContent=`${{v}} ${{T.kn}}`;
    $('vtipo').innerHTML=`<b>${{T.desde}} ${{PTS[Math.round(dd/22.5)%16]}}</b> · ${{T.tipo[tipo]}}<br>${{T.rafagas}} ${{raf}} ${{T.kn}}`;
    if(max!==null)$('vprox').textContent=`${{T.prox}}: ${{max}} ${{T.kn}}`+(ocaso&&ocaso.min>0?' · '+T.ocaso_lbl.replace('{{h}}',ocaso.h):'');
    try{{const m=await (await fetch(`https://marine-api.open-meteo.com/v1/marine?latitude=${{p[2]}}&longitude=${{p[3]}}&current=sea_surface_temperature&hourly=sea_level_height_msl&timezone=America%2FMontevideo&past_days=1&forecast_days=1`)).json();
      const sl=m.hourly.sea_level_height_msl,j=m.hourly.time.findIndex(t=>t.slice(0,13)===c.time.slice(0,13));
      const st=m.current&&m.current.sea_surface_temperature;if(st!=null){{const tt=Math.round(st);$('vagua').textContent=(tt<18?T.agua_fria:T.agua_ok).replace('{{t}}',tt)}}
      if(j>2&&sl[j]!=null&&sl[j-3]!=null)$('vnivel').textContent=`${{sl[j]-sl[j-3]>=0?T.nivel_sube:T.nivel_baja}} (${{T.nivel_nota}})`}}catch(e){{}}
    modo=$('manual').hidden?'auto':'manual';
  }}catch(e){{$('estado').textContent=T.falla;modo='manual';$('manual').hidden=false}}
  evaluar();
}}
$('playa').addEventListener('change',cargar);
$('abrirManual').addEventListener('click',()=>{{const m=$('manual');m.hidden=!m.hidden;modo=m.hidden&&auto?'auto':'manual';if(modo==='auto'){{$('flecha').setAttribute('transform',`rotate(${{auto.rot}} 50 50)`)}}evaluar()}});
$('refrescar').addEventListener('click',cargar);
{{const g=LS.get('sup-playa');if(g&&PL.some(x=>x[0]===g))$('playa').value=g}}
document.querySelectorAll('#dirs button').forEach(b=>b.addEventListener('click',()=>{{dirM=b.dataset.d;document.querySelectorAll('#dirs button').forEach(x=>x.setAttribute('aria-pressed',x===b));modo='manual';evaluar()}}));
$('vel').addEventListener('input',()=>{{$('velOut').textContent=$('vel').value;modo='manual';evaluar()}});
document.querySelectorAll('.chk').forEach(c=>c.addEventListener('change',evaluar));
let ci=0;function carta(){{$('cn').textContent=(ci+1)+' / '+T.cards.length;$('cq').textContent=T.cards[ci][0];$('ca').textContent=T.cards[ci][1];$('ca').hidden=true}}
$('cver').addEventListener('click',()=>{{$('ca').hidden=false}});
$('csig').addEventListener('click',()=>{{ci=(ci+1)%T.cards.length;carta()}});
carta();cargar();
</script>
<script src="{'../' if en else ''}assets/indice.js" defer></script>
<script src="{'../' if en else ''}assets/compartir.js" defer></script>
<script src="{'../' if en else ''}assets/medir.js" defer></script>
</body>
</html>
"""

(raiz / "sup.html").write_text(pagina("es"), encoding="utf-8")
(raiz / "en" / "sup.html").write_text(pagina("en"), encoding="utf-8")
for k in ("fr", "it"):
    (raiz / k).mkdir(exist_ok=True)
    (raiz / k / "sup.html").write_text(pagina(k), encoding="utf-8")
print("ok")
