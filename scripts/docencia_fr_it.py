#!/usr/bin/env python3
"""Genera fr/docencia-de-vela.html e it/docencia-de-vela.html a partir de en/docencia-de-vela.html,
con las traducciones de docencia_i18n_a/b/c.py, y pone el selector de 4 idiomas en la versión en.
Uso: python3 scripts/docencia_fr_it.py <raiz del repo>. Si cambia la página en inglés, se vuelve a correr."""
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from docencia_i18n_a import A
from docencia_i18n_b import B
from docencia_i18n_c import C

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
BASE = "https://navegauy.github.io/"
PAG = "docencia-de-vela.html"
NOMBRES = [("es", "Español"), ("en", "English"), ("fr", "Français"), ("it", "Italiano")]
ARIA = {"es": "Idioma", "en": "Language", "fr": "Langue", "it": "Lingua"}
LOCALE = {"fr": "fr_FR", "it": "it_IT"}


def langs(cur):
    pre = "" if cur == "es" else "../"
    a = "".join(f'<a href="{pre}{"" if c == "es" else c + "/"}{PAG}" hreflang="{c}" lang="{c}" title="{n}"{" aria-current=\"page\"" if c == cur else ""}>{c.upper()}</a>' for c, n in NOMBRES)
    return f'<nav class="langs" aria-label="{ARIA[cur]}">{a}</nav>'


HREFLANG = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{"" if c == "es" else c + "/"}{PAG}">\n' for c, _ in NOMBRES) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{PAG}">\n'


def comunes(h, cur):
    h = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+', HREFLANG, h, count=1)
    h = re.sub(r'<a class="lang"[^>]*>[^<]*</a>', langs(cur), h, count=1)
    h = re.sub(r'<nav class="langs".*?</nav>', langs(cur), h, count=1)
    return h


def pie(h, cur):
    pre = "" if cur == "es" else "../"
    otros = " · ".join(f'<a href="{pre}{"" if c == "es" else c + "/"}{PAG}" lang="{c}">{n}</a>' for c, n in NOMBRES if c != cur)
    return re.sub(r'(<footer>.*?)( · <a href="[^"]*docencia-de-vela\.html"[^>]*>[^<]+</a>)+(</footer>)', lambda m: m.group(1) + " · " + otros + m.group(3), h, count=1, flags=re.S)


en = (raiz / "en" / PAG).read_text(encoding="utf-8")
faltan = []
for k, col in (("fr", 1), ("it", 2)):
    h = en
    for t in A + B + C:
        if t[0] not in h:
            faltan.append((k, t[0][:70]))
        h = h.replace(t[0], t[col])
    h = h.replace('<html lang="en">', f'<html lang="{k}">')
    h = h.replace(f'{BASE}en/{PAG}"', f'{BASE}{k}/{PAG}"')  # canonical y og:url
    h = h.replace('content="en_US"', f'content="{LOCALE[k]}"')
    h = h.replace("agenda-nautica-en.ics", f"agenda-nautica-{k}.ics")
    h = h.replace(f'{BASE}og-navegauy.png"', f'{BASE}og-navegauy-{k}.png"')
    h = comunes(h, k)
    h = pie(h, k)
    (raiz / k).mkdir(exist_ok=True)
    (raiz / k / PAG).write_text(h, encoding="utf-8")

# La versión en español ya no existe como página única: se dividió en páginas por tema (scripts/paginas.py)
for k, ruta in (("en", raiz / "en" / PAG),):
    h = ruta.read_text(encoding="utf-8")
    ruta.write_text(pie(comunes(h, k), k), encoding="utf-8")

for f in sorted(set(faltan)):
    print("NO ENCONTRADO", f)
print("ok")
