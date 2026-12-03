# Navegauy · Documento de diseño

Criterios de diseño y de contenido del sitio. Recoge lo que ya estaba aplicado en las páginas (diciembre 2026) para que cada página nueva siga las mismas reglas. Si algo de aquí cambia, se cambia primero en este documento.

## 1. Idea y tono

- **Lema:** «Toda la vela de Uruguay en un solo lugar».
- **Metáfora de diseño:** una guía de consulta, como un derrotero. Secciones según lo que la persona necesita, fichas con su fuente al pie y el acento verde de la boya de babor.
- **Cada dato con su fuente.** Toda ficha lleva el enlace a la fuente original. Ante la duda, manda la fuente.
- **Trato de usted**, con léxico rioplatense, preferentemente uruguayo (por ejemplo «leash», no «invento»).
- **Sin sponsors ni patrocinios.** Las tiendas aparecen por orden de relevamiento, no por recomendación.
- **Personas:** solo instituciones. Una persona aparece únicamente cuando su asociación la publica como referente en su propia fuente.

## 2. Idiomas

- El español es la versión principal; el inglés es la segunda (pensado para el turismo). Las dos versiones se mantienen con el mismo contenido.
- Español en la raíz (`/`), inglés en `/en/`, con `hreflang` es, en y x-default en cada página.
- Cada página tiene un enlace visible al otro idioma.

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
- Las variables se copian igual en cada página: el sitio no tiene una hoja de estilos común, salvo `assets/indice.css`.

## 4. Tipografía

- **Títulos:** Barlow Condensed 700 (h1 2.8 a 3.2 rem, h2 1.6 rem, h3 1.2 rem).
- **Texto:** Source Sans 3, 16 px, interlineado 1.5.
- **Datos, etiquetas y metadatos:** IBM Plex Mono 500, 11 a 12 px, en mayúsculas y con espaciado.
- Fuentes de Google Fonts, con respaldo del sistema.

## 5. Estructura

- Una columna de lectura de 720 px como máximo, centrada (`.wrap`).
- Cuerpo con margen de 16 px a los lados y respeto de las zonas seguras del celular (`env(safe-area-inset-*)`).
- Cada sección es un `<section id>` con su `<h2>`; los `id` son en español y no se traducen, para que los enlaces sirvan en los dos idiomas.
- Las páginas largas abren con accesos rápidos (`nav.quick`): etiqueta corta más una línea de descripción.

## 6. Componentes

- **Ficha (`.card`):** fondo `--surface`, borde de 1 px y radio de 10 a 12 px. Ficha destacada: borde de 2 px `--buoy`. Ficha de invitación («¿Falta su escuela?»): borde punteado.
- **Metadatos (`.meta`):** lugar, fecha y tipo en letra mono.
- **Contactos (`.contacts`):** pastillas con teléfono, WhatsApp, mail o web.
- **Fuente (`.src`):** al pie de cada ficha, en `--muted`.
- **Etiqueta (`.tag`):** mono en mayúsculas, fondo `--buoy-bg`; `.tag.warn` con borde `--flag` para avisos.
- **Filtros (`.chip`):** botones redondeados con `aria-pressed`; el activo lleva fondo `--buoy-bg`.
- **Botones:** mínimo 44 px de alto; principal relleno `--sea`, secundario con borde `--sea`.
- **Foco visible:** contorno de 3 px `--flag` en enlaces, botones y campos.

## 7. Índice de página (`assets/indice.css` y `assets/indice.js`)

Componente común para las páginas largas (Docencia de Vela y SUP, en los dos idiomas).

- **Se arma solo** con las `section[id]` dentro de `.wrap`; necesita al menos 3. Si la página tiene `nav.quick`, usa sus etiquetas cortas; si no, el `<h2>` de cada sección.
- **Pantalla ancha (≥ 1000 px) o celular apaisado (≥ 740 px):** índice lateral fijo a la izquierda de la columna, de 160 a 190 px. La columna de texto se achica hasta unos 600 px si hace falta.
- **Celular vertical:** botón flotante «☰ Índice» abajo a la derecha. Aparece cuando los accesos rápidos de arriba ya no se ven y abre el mismo índice como panel. Se cierra al elegir una sección, con Escape o tocando fuera.
- **Sección actual:** se marca con `aria-current="location"` y el acento `--buoy`.
- **Incluye «↑ Volver arriba».** El desplazamiento es suave, salvo que el usuario pida reducir el movimiento.
- **Página nueva:** agregar `<link rel="stylesheet" href="assets/indice.css">` en el `<head>` y `<script src="assets/indice.js" defer></script>` antes de `</body>`, con `../` en las páginas de `/en/`.

## 8. Contenido dinámico

- **Agenda:** los datos están en `agenda/eventos.json`; `agenda/generar_ics.py` arma `agenda-nautica.ics` y `agenda-nautica-en.ics`. La agenda solo muestra lo que viene; lo que ya pasó no se ve a primera vista.
- **SUP:** `scripts/sup_gen.py` genera `sup.html` y `en/sup.html`. Hay que editar el generador, nunca el HTML generado, y volver a correrlo con `python3 scripts/sup_gen.py .`.

## 9. Revisión de experiencia de usuario (3/12/2026)

Revisión hecha en escritorio (1366 × 768), tableta (1024 × 768), celular apaisado (844 × 390) y vertical (390 × 844), en modo claro y oscuro.

**Resuelto:**
- Docencia de Vela mide unos 16.000 px en escritorio y 22.000 px en el celular, y el único índice estaba arriba. Se agregó el índice de página (sección 7) en Docencia de Vela y SUP, en los dos idiomas.
- La última sección de SUP («¿Dónde aprender?») no tenía `id`; ahora es `#donde-aprender`.

**Pendiente, para decidir:**
1. En pantallas anchas, las escuelas (unas 25 fichas) podrían ir en dos columnas para acortar la página.
2. «Para clubes» de los accesos rápidos lleva a otro sitio (ignacioporrini.github.io) sin avisarlo; conviene marcarlo como enlace externo.
3. El encabezado no es igual en todas las páginas: la portada tiene logo y botón de idioma; Docencia, una línea de texto; SUP, «← Navegauy» y botón de idioma. Conviene un encabezado común con el logo.
4. Los estilos están copiados en cada página. Si el sitio crece, pasar las variables y los componentes a una hoja común (`assets/base.css`).
