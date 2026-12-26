#!/usr/bin/env python3
"""Genera agenda-nautica.ics (español), agenda-nautica-en.ics (inglés), agenda-nautica-fr.ics (francés)
y agenda-nautica-it.ics (italiano) desde agenda/eventos.json.
Cada evento puede tener bloques "en", "fr" e "it" con titulo, detalle y lugar; si falta, se usa el español.
Uso: python3 agenda/generar_ics.py"""
import json, datetime as dt, pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((raiz / "agenda" / "eventos.json").read_text(encoding="utf-8"))
def esc(s): return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")
def fold(line):
    b = line.encode("utf-8"); out = []
    while len(b) > 75:
        cut = 75 if not out else 74
        while (b[cut] & 0xC0) == 0x80: cut -= 1
        out.append(b[:cut]); b = b[cut:]
    out.append(b)
    return "\r\n ".join(x.decode("utf-8") for x in out)
d = lambda s: dt.date.fromisoformat(s)
stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
TIPO = {
 "en": {"Campeonato": "Championship", "Regata de club": "Club regatta", "Aniversario": "Anniversary",
        "Escuela de verano": "Summer school", "Evento": "Event", "Curso": "Course", "Formación": "Training", "Clínica": "Clinic"},
 "fr": {"Campeonato": "Championnat", "Regata de club": "Régate de club", "Aniversario": "Anniversaire",
        "Escuela de verano": "Stage d'été", "Evento": "Événement", "Curso": "Cours", "Formación": "Formation", "Clínica": "Stage"},
 "it": {"Campeonato": "Campionato", "Regata de club": "Regata di club", "Aniversario": "Anniversario",
        "Escuela de verano": "Campo estivo", "Evento": "Evento", "Curso": "Corso", "Formación": "Formazione", "Clínica": "Clinic"},
}
NOMBRE = {"es": "Agenda Náutica Uruguay", "en": "Uruguay Sailing Calendar", "fr": "Calendrier nautique de l'Uruguay", "it": "Calendario nautico dell'Uruguay"}
DESC = {"es": "Regatas de club\\, escuelas de verano\\, aniversarios y campeonatos de la náutica uruguaya. Cada evento con su fuente.",
        "en": "Club regattas\\, summer schools\\, anniversaries and championships of Uruguayan sailing. Every event with its source.",
        "fr": "Régates de club\\, stages d'été\\, anniversaires et championnats de la voile uruguayenne. Chaque événement avec sa source.",
        "it": "Regate di club\\, campi estivi\\, anniversari e campionati della vela uruguaiana. Ogni evento con la sua fonte."}
ETIQ = {"es": ("Organiza", "Fuente", "Agenda", "https://navegauy.github.io/agenda.html"),
        "en": ("Organizer", "Source", "Calendar", "https://navegauy.github.io/en/agenda.html"),
        "fr": ("Organisateur", "Source", "Calendrier", "https://navegauy.github.io/fr/agenda.html"),
        "it": ("Organizzatore", "Fonte", "Calendario", "https://navegauy.github.io/it/agenda.html")}

def calendario(lang):
    L = ["BEGIN:VCALENDAR", "VERSION:2.0",
         f"PRODID:-//Ignacio Porrini//Agenda Nautica Uruguay//{lang.upper()}",
         "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
         "X-WR-CALNAME:" + NOMBRE[lang],
         "X-WR-TIMEZONE:America/Montevideo",
         "X-WR-CALDESC:" + DESC[lang],
         "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    # Solo lo que viene: lo que ya terminó (hora de Montevideo) no se publica en el calendario
    hoy = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=3)).date()
    for e in [x for x in data["eventos"] if d(x.get("fin", x["inicio"])) >= hoy]:
        t = e.get(lang, {}) if lang != "es" else {}
        titulo, detalle, lugar = t.get("titulo", e["titulo"]), t.get("detalle", e["detalle"]), t.get("lugar", e["lugar"])
        tipo = TIPO.get(lang, {}).get(e["tipo"], e["tipo"])
        # Español: UID con el dominio viejo a propósito, evita duplicados al migrar suscriptores
        uid = f"{e['id']}-{lang}@navegauy.github.io" if lang != "es" else f"{e['id']}@ignacioporrini.github.io"
        L += ["BEGIN:VEVENT", f"UID:{uid}", f"DTSTAMP:{stamp}"]
        if e.get("hora"):
            h, m = map(int, e["hora"].split(":"))
            ini = dt.datetime.combine(d(e["inicio"]), dt.time(h, m)) + dt.timedelta(hours=3)  # UY = UTC-3
            fin = ini + dt.timedelta(hours=e.get("duracionHoras", 2))
            L += [f"DTSTART:{ini:%Y%m%dT%H%M%SZ}", f"DTEND:{fin:%Y%m%dT%H%M%SZ}"]
        else:
            fin = d(e.get("fin", e["inicio"])) + dt.timedelta(days=1)
            L += [f"DTSTART;VALUE=DATE:{d(e['inicio']):%Y%m%d}", f"DTEND;VALUE=DATE:{fin:%Y%m%d}"]
        o, fu, ag, url = ETIQ[lang]
        desc = f"{detalle}\n{o}: {e['organiza']}\n{fu}: {e['fuente']['nombre']} – {e['fuente']['url']}\n{ag}: {url}"
        L += [f"SUMMARY:{esc(titulo)}", f"LOCATION:{esc(lugar)}", f"DESCRIPTION:{esc(desc)}",
              f"URL:{e['fuente']['url']}", f"CATEGORIES:{esc(tipo)}", "END:VEVENT"]
    L.append("END:VCALENDAR")
    return "\r\n".join(fold(x) for x in L) + "\r\n"

(raiz / "agenda-nautica.ics").write_text(calendario("es"), encoding="utf-8", newline="")
for k in ("en", "fr", "it"):
    (raiz / f"agenda-nautica-{k}.ics").write_text(calendario(k), encoding="utf-8", newline="")
print(len(data["eventos"]), "eventos (es, en, fr e it)")
