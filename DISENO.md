# Navegauy · Documento de diseño

Criterios de diseño y de contenido del sitio. Recoge lo que ya estaba aplicado en las páginas (diciembre 2026) para que cada página nueva siga las mismas reglas. Si algo de aquí cambia, se cambia primero en este documento.

## 1. Idea y tono

- **Lema:** «Toda la vela de Uruguay en un solo lugar».
- **Metáfora de diseño:** una guía de consulta, como un derrotero. Secciones según lo que la persona necesita, fichas con su fuente al pie y el acento verde de la boya de babor.
- **Cada dato con su fuente.** Toda ficha lleva el enlace a la fuente original. Ante la duda, manda la fuente.
- **Público principal: quien quiere aprender** (decisión del 25/12/2026). La portada abre con «¿Quiere aprender a navegar?»; las demás personas (quien compite, clubes, profes, empresas) tienen su propia página.
- **Trato de usted**, con léxico rioplatense, preferentemente uruguayo (por ejemplo «leash», no «invento»).
- **Sin sponsors ni patrocinios.** Las tiendas aparecen por orden de relevamiento, no por recomendación.
- **Personas:** solo instituciones. Una persona aparece únicamente cuando su asociación la publica como referente en su propia fuente.

## 2. Idiomas

- El español es la versión principal; el inglés es la segunda (pensado para el turismo). Desde diciembre de 2026 se suman el francés y el italiano, que se van completando página por página.
- Español en la raíz (`/`), inglés en `/en/`, francés en `/fr/` e italiano en `/it/`, con `hreflang` de cada idioma disponible más x-default en cada página.
- Cada página tiene un selector visible de idiomas (`nav.langs`: ES · EN · FR · IT, con el actual marcado con `aria-current`). Mientras una página no exista en francés o italiano, su versión en esos idiomas enlaza a la página en español y lo avisa con una nota.
- Trato formal en todos los idiomas: «usted» en español, «vous» en francés y «Lei» en italiano.
- Agenda: cada evento de `agenda/eventos.json` puede tener bloques `en`, `fr` e `it` (titulo, detalle y, si cambia, lugar); si falta, se usa el español. Los textos en francés e italiano se cargan con `agenda/traduccion_fr_it.py`.

## 3. Colores (variables CSS)

| Variable | Claro | Oscuro | Uso |
|---|---|---|---|
| `--bg` | #EEF3F2 | #0A1619 | Fondo, con cuadrícula de carta náutica de 24 px |
| `--grid` | #DDE6E4 | #122326 | Líneas de la cuadrícula |
| `--surface` | #FFFFFF | #112428 | Fichas y botones secundarios |
| `--ink` | #10262B | #E2EEEF | Texto |
| `--muted` | #4D6469 | #95ADB1 | Texto secundario, notas, fuentes |
| `--line` | #C7D5D3 | #24414A | Bordes |
| `--sea` | #0E4F73 | #62B6E0 | Títulos, enlaces, botón principal |
| `--buoy` / `--buoy-bg` | #1F7A4D / #E2F2E8 | #5CC98E / #123020 | Acento: destacados, etiquetas, elemento activo |
| `--flag` | #B45309 | #F5B14A | Avisos y foco del teclado |

- El modo oscuro sigue al sistema (`prefers-color-scheme`) y respeta `data-theme` si está puesto.
- Las variables, el foco del teclado, la barra superior y el componente para compartir están en `assets/base.css`, que cargan todas las páginas antes de su propio `<style>`. La página SUP conserva sus variables extra (avisos en rojo y naranja) en su generador.

## 4. Tipografía

- **Títulos:** Barlow Condensed 700 (h1 2.8 a 3.2 rem, h2 1.6 rem, h3 1.2 rem).
- **Texto:** Source Sans 3, 16 px, interlineado 1.5.
- **Datos, etiquetas y metadatos:** IBM Plex Mono 500, 11 a 12 px, en mayúsculas y con espaciado.
- Fuentes de Google Fonts, con respaldo del sistema.

## 5. Estructura

- Una columna de lectura de 720 px como máximo, centrada (`.wrap`).
- Cuerpo con margen de 16 px a los lados y respeto de las zonas seguras del celular (`env(safe-area-inset-*)`).
- Cada sección es un `<section id>` con su `<h2>`; los `id` son en español y no se traducen, para que los enlaces sirvan en los dos idiomas.
- Las páginas largas abren con accesos rápidos (`nav.quick`): etiqueta corta más una línea de descripción. Un acceso que lleva a otro sitio se marca con «↗» y la descripción dice adónde va.
- **Barra superior común (`.topbar`):** logo de 32 px, «Navega**uy**» (con «uy» en `--buoy`) que lleva a la portada, y el botón del otro idioma a la derecha. La usan todas las páginas menos la portada, que tiene su propio encabezado grande.
- En pantallas de 1000 px o más, las fichas de escuelas, referentes y tiendas van en dos columnas.

### Páginas por tema (diciembre 2026, por ahora solo en español)

| Página | Para quién | Contiene |
|---|---|---|
| `index.html` | quien quiere aprender | acceso por disciplina, secciones y próximas fechas |
| `aprender.html` | principiantes y familias | escuelas con filtros, colonias y clínicas, Brevet |
| `agenda.html` | todos | suscripción y fechas por mes, con filtros por tipo y departamento |
| `competir.html` | quien ya navega | próximas regatas, inscripciones y resultados, asociaciones, temporadas |
| `salir-al-agua.html` | quien no tiene barco | Embarcate (solo contacto: está en prueba), travesías en kayak y SUP, en ese orden |
| `clubes.html` | clubes | listado, aniversarios y kit |
| `tiendas.html` | quien compra o repara | tiendas y servicios |
| `para-profes.html` | profes | herramientas, formación y llamados |

- **Un tema, un nombre:** el mismo en la portada, el menú y el título de la página.
- **Se generan** con `python3 scripts/paginas.py` desde `scripts/paginas/es/*.html`. No editar el HTML generado.
- **Escuelas y clubes** salen de un solo listado, `assets/datos-es.js`. Un club sin escuela confirmada va solo en Clubes (`r:'c'`).
- **`docencia-de-vela.html`** es una página de paso: manda cada enlace viejo (`#escuelas`, `#esc-…`, `#ev-…`) a su lugar nuevo. No borrarla.
- **Aniversarios:** La Estacada y Sudestada van primero y destacados.
- **Secciones nuevas:** no se abren vacías.
- **Textos con fecha:** lo que vence va en la agenda, que lo oculta sola; en las fichas fijas no se anuncian fechas futuras.
- **Otros idiomas:** mientras no se traduzcan, el selector lleva a la sección equivalente de `docencia-de-vela.html` en ese idioma.

## 6. Componentes

- **Ficha (`.card`):** fondo `--surface`, borde de 1 px y radio de 10 a 12 px. Ficha destacada: borde de 2 px `--buoy`. Ficha de invitación («¿Falta su escuela?»): borde punteado.
- **Metadatos (`.meta`):** lugar, fecha y tipo en letra mono.
- **Menú (`.menu`):** las siete secciones, en todas las páginas menos la portada; en el celular se desliza hacia el costado.
- **Contactos (`.contacts`):** todos se pueden tocar, también los mails; mínimo 44 px. Pastillas con teléfono, WhatsApp, mail o web.
- **Fuente (`.src`):** al pie de cada ficha, en `--muted`.
- **Etiqueta (`.tag`):** mono en mayúsculas, fondo `--buoy-bg`; `.tag.warn` con borde `--flag` para avisos.
- **Filtros (`.chip`):** botones redondeados con `aria-pressed`; el activo lleva fondo `--buoy-bg`.
- **Botones:** mínimo 44 px de alto; principal relleno `--sea`, secundario con borde `--sea`.
- **Foco visible:** contorno de 3 px `--flag` en enlaces, botones y campos.
- **Compartir (`assets/compartir.js`):** botón «↗ Compartir» junto al título de cada sección (se agrega solo) y en cada ficha de escuela y de la agenda (va en la plantilla: `<button class="compartir" data-c="#id" data-t="título">`). Abre un menú con «WhatsApp», «Copiar enlace» y, si el teléfono lo permite, «Más opciones…» (menú nativo de compartir). El mensaje lleva el título, «· Navegauy» y el enlace directo.
- **Enlaces directos a fichas:** escuelas `#esc-<nombre>`, fechas de la agenda `#ev-<fecha>-<título en español>`; el `id` es el mismo en los dos idiomas. Al abrir uno de esos enlaces, la página va a la ficha y la resalta 3 segundos con el borde `--buoy`.

## 7. Índice de página (`assets/indice.css` y `assets/indice.js`)

Componente común para las páginas largas (Docencia de Vela y SUP, en los dos idiomas).

- **Se arma solo** con las `section[id]` dentro de `.wrap`; necesita al menos 3. Si la página tiene `nav.quick`, usa sus etiquetas cortas; si no, el `<h2>` de cada sección.
- **Pantalla ancha (≥ 1000 px) o celular apaisado (≥ 740 px):** índice lateral fijo a la izquierda de la columna, de 160 a 190 px. La columna de texto se achica hasta unos 600 px si hace falta.
- **Celular vertical:** botón flotante «☰ Índice» abajo a la derecha. Aparece cuando los accesos rápidos de arriba ya no se ven y abre el mismo índice como panel. Se cierra al elegir una sección, con Escape o tocando fuera.
- **Sección actual:** se marca con `aria-current="location"` y el acento `--buoy`.
- **Incluye «↑ Volver arriba».** El desplazamiento es suave, salvo que el usuario pida reducir el movimiento.
- **Página nueva:** agregar `<link rel="stylesheet" href="assets/indice.css">` en el `<head>` y `<script src="assets/indice.js" defer></script>` antes de `</body>`, con `../` en las páginas de `/en/`.

## 8. Contenido dinámico

- **Agenda:** los datos están en `agenda/eventos.json`; `agenda/generar_ics.py` arma `agenda-nautica.ics`, `agenda-nautica-en.ics`, `agenda-nautica-fr.ics` y `agenda-nautica-it.ics`. La agenda solo muestra lo que viene; lo que ya pasó no se ve a primera vista.
- **SUP:** `scripts/sup_gen.py` genera `sup.html`, `en/sup.html`, `fr/sup.html` e `it/sup.html` (textos en francés e italiano en `scripts/sup_i18n.py`). Hay que editar el generador, nunca el HTML generado, y volver a correrlo con `python3 scripts/sup_gen.py .`.

## 9. Revisión de experiencia de usuario (3/12/2026)

Revisión hecha en escritorio (1366 × 768), tableta (1024 × 768), celular apaisado (844 × 390) y vertical (390 × 844), en modo claro y oscuro.

**Resuelto:**
- Docencia de Vela mide unos 16.000 px en escritorio y 22.000 px en el celular, y el único índice estaba arriba. Se agregó el índice de página (sección 7) en Docencia de Vela y SUP, en los dos idiomas.
- La última sección de SUP («¿Dónde aprender?») no tenía `id`; ahora es `#donde-aprender`.

- Escuelas, referentes y tiendas en dos columnas en pantallas anchas.
- «Para clubes» marcado como enlace a otro sitio.
- Barra superior común con el logo en Docencia de Vela y SUP.
- Hoja común `assets/base.css` con las variables y los componentes compartidos.
- Botón para compartir por WhatsApp o enlace en cada sección, escuela y fecha de la agenda, con enlaces directos a cada ficha.

**Ideas para más adelante:**
- Dar `id` y botón de compartir a las fichas fijas (aniversarios, formación y tiendas).
- Pasar a `assets/base.css` el resto de los estilos repetidos (títulos, fichas, etiquetas) cuando se sume otra página.
- **Docencia de Vela en francés e italiano:** `scripts/docencia_fr_it.py` genera `fr/` e `it/docencia-de-vela.html` desde la versión en inglés, con las traducciones de `scripts/docencia_i18n_a.py`, `_b.py` y `_c.py`, y pone el selector de idiomas en las cuatro versiones. Cuando cambia la página en inglés, se agrega la traducción del texto nuevo y se vuelve a correr; el script avisa si algún texto no se encontró.

## 10. Medición (`assets/medir.js`)

- **Herramienta:** GoatCounter. Se carga en todas las páginas y en los cuatro idiomas; con `CODIGO` vacío no mide nada.
- **La pregunta principal:** de quienes entran a Aprender, cuántos tocan un contacto de una escuela (eventos «contacto escuela: …»).
- **Otras acciones:** filtros por disciplina y departamento, suscripción a la agenda, qué se elige en la portada, Embarcate, herramientas, cambio de idioma, compartir y búsquedas sin resultados.
- **Nunca** se envía lo que alguien escribe en el buscador ni datos de contacto de las personas.
- **Página nueva:** agregar `<script src="assets/medir.js" defer></script>`.
