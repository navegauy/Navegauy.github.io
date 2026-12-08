"""Agrega los bloques "fr" e "it" (titulo, detalle y, si cambia, lugar) a los eventos de agenda/eventos.json.
Uso: python3 agenda/traduccion_fr_it.py <raiz del repo>. Solo completa los eventos que están en T."""
import json, sys, pathlib

T = {
 "nyc-jornadas-ilca-sunfish-windsurf-2026": {
  "fr": {"titulo": "Journées ILCA, Sunfish, planche à voile et voile à handicap · Nautilus",
         "detalle": "Deux journées ouvertes aux membres et aux non-membres pour découvrir et essayer l'ILCA, le Sunfish, la planche à voile et la voile à handicap. Samedi et dimanche, de 10 h à 16 h. Renseignements : service nautique du Nautilus, nautica@nyc.com.uy ou WhatsApp +598 95 661 207."},
  "it": {"titulo": "Giornate di ILCA, Sunfish, windsurf e vela a compenso · Nautilus",
         "detalle": "Due giornate aperte a soci e non soci per conoscere e provare ILCA, Sunfish, windsurf e vela a compenso. Sabato e domenica dalle 10 alle 16. Informazioni: segreteria nautica del Nautilus, nautica@nyc.com.uy o WhatsApp +598 95 661 207."}},
 "estacada-festival-2026": {
  "fr": {"titulo": "Régate festive du 86ᵉ anniversaire · Club Náutico y Pesca La Estacada",
         "detalle": "Régate festive pour les 86 ans du club. Horaire, parcours et inscription à confirmer auprès du club (tél. +598 2711 9075)."},
  "it": {"titulo": "Regata festa per l'86° anniversario · Club Náutico y Pesca La Estacada",
         "detalle": "Regata festa per gli 86 anni del club. Orario, percorso e iscrizione da confermare con il club (tel. +598 2711 9075)."}},
 "sudestada-colonia-2026-2027": {
  "fr": {"titulo": "Stage de vacances · Club Náutico Sudestada",
         "detalle": "Pour les enfants et adolescents de 5 à 17 ans, le matin ou l'après-midi : voile, kayak, SUP, jeux de plage et initiation à l'eau. Dates : 21, 22, 23, 28, 29 et 30 décembre, puis du 4 janvier au 26 février. Réduction pour les frères et sœurs ; ouvert aux membres et non-membres. Inscription par le formulaire du site du club ; renseignements au +598 99 155 868, +598 92 374 320 ou cnsudestada@gmail.com."},
  "it": {"titulo": "Campo estivo · Club Náutico Sudestada",
         "detalle": "Per bambini e ragazzi dai 5 ai 17 anni, turni di mattina e di pomeriggio: vela, kayak, SUP, giochi in spiaggia e primo approccio all'acqua. Date: 21, 22, 23, 28, 29 e 30 dicembre e dal 4 gennaio al 26 febbraio. Sconto per fratelli; aperto a soci e non soci. Iscrizione con il modulo sul sito del club; informazioni al +598 99 155 868, +598 92 374 320 o cnsudestada@gmail.com."}},
 "match-race-series-pde-2027": {
  "fr": {"titulo": "Match Race Series 2027 · Punta del Este",
         "detalle": "Régates en match race (deux bateaux l'un contre l'autre), sur Laser. Phase qualificative aux points, puis phase à élimination directe dès les quarts de finale. Inscription des équipes par WhatsApp au +598 92 139 019.",
         "lugar": "Parada 10, plage Mansa, Punta del Este"},
  "it": {"titulo": "Match Race Series 2027 · Punta del Este",
         "detalle": "Regate di match race (due barche, una contro l'altra), su Laser. Fase di qualificazione a punti e poi eliminazione diretta dai quarti di finale. Iscrizione delle squadre via WhatsApp al +598 92 139 019.",
         "lugar": "Parada 10, spiaggia Mansa, Punta del Este"}},
 "nyc-colonia-q1": {
  "fr": {"titulo": "Stage de voile d'été · 1ʳᵉ quinzaine",
         "detalle": "De 4 à 11 ans. Créneaux de 9 h à 13 h, de 14 h à 18 h ou journée complète. Renseignements : administracion@nyc.com.uy ou WhatsApp +598 98 665 202."},
  "it": {"titulo": "Campo estivo di vela · 1ª quindicina",
         "detalle": "Dai 4 agli 11 anni. Turni dalle 9 alle 13, dalle 14 alle 18 o giornata intera. Informazioni: administracion@nyc.com.uy o WhatsApp +598 98 665 202."}},
 "nyc-colonia-q2": {
  "fr": {"titulo": "Stage de voile d'été · 2ᵉ quinzaine", "detalle": "De 4 à 11 ans. Créneaux de 9 h à 13 h, de 14 h à 18 h ou journée complète."},
  "it": {"titulo": "Campo estivo di vela · 2ª quindicina", "detalle": "Dai 4 agli 11 anni. Turni dalle 9 alle 13, dalle 14 alle 18 o giornata intera."}},
 "rcas-2027-bapde": {
  "fr": {"titulo": "Rolex Circuito Atlántico Sur 2027 · Course Buenos Aires – Punta del Este",
         "detalle": "Course au large qui ouvre le Rolex Circuito Atlántico Sur 2027. Horaires et inscription sur le site du circuit.",
         "lugar": "Buenos Aires – Punta del Este (arrivée à Punta del Este, Maldonado)"},
  "it": {"titulo": "Rolex Circuito Atlántico Sur 2027 · Regata Buenos Aires – Punta del Este",
         "detalle": "Regata d'altura che apre il Rolex Circuito Atlántico Sur 2027. Orari e iscrizione sul sito del circuito.",
         "lugar": "Buenos Aires – Punta del Este (arrivo a Punta del Este, Maldonado)"}},
 "rcas-2027-pde": {
  "fr": {"titulo": "Rolex Circuito Atlántico Sur 2027 · Régates à Punta del Este",
         "detalle": "25/01 circuit de La Barra · 26 et 27/01 parcours au vent-sous le vent · 28/01 tour de l'île Gorriti et remise des prix."},
  "it": {"titulo": "Rolex Circuito Atlántico Sur 2027 · Regate a Punta del Este",
         "detalle": "25/01 circuito La Barra · 26 e 27/01 percorsi a bastone · 28/01 giro dell'isola Gorriti e premiazione."}},
 "nyc-colonia-q3": {
  "fr": {"titulo": "Stage de voile d'été · 3ᵉ quinzaine", "detalle": "De 4 à 11 ans. Créneaux de 9 h à 13 h, de 14 h à 18 h ou journée complète."},
  "it": {"titulo": "Campo estivo di vela · 3ª quindicina", "detalle": "Dai 4 agli 11 anni. Turni dalle 9 alle 13, dalle 14 alle 18 o giornata intera."}},
 "nyc-colonia-q4": {
  "fr": {"titulo": "Stage de voile d'été · 4ᵉ quinzaine", "detalle": "De 4 à 11 ans. Créneaux de 9 h à 13 h, de 14 h à 18 h ou journée complète."},
  "it": {"titulo": "Campo estivo di vela · 4ª quindicina", "detalle": "Dai 4 agli 11 anni. Turni dalle 9 alle 13, dalle 14 alle 18 o giornata intera."}},
 "acal-regata-akrata-2027": {
  "fr": {"titulo": "Régate Ákrata · ACAL",
         "detalle": "Régate du calendrier 2026/27 de l'ACAL. Horaires et inscription à confirmer auprès du club : admclub@clubacal.org.uy ou +598 2619 4839.",
         "lugar": "ACAL Náutico Club, Rambla República de Chile 4520, plage de Malvín, Montevideo"},
  "it": {"titulo": "Regata Ákrata · ACAL",
         "detalle": "Regata del calendario 2026/27 dell'ACAL. Orari e iscrizione da confermare con il club: admclub@clubacal.org.uy o +598 2619 4839.",
         "lugar": "ACAL Náutico Club, Rambla República de Chile 4520, spiaggia di Malvín, Montevideo"}},
 "snipe-sudam-2027": {
  "fr": {"titulo": "Championnat d'Amérique du Sud de Snipe 2027", "detalle": "Championnat sud-américain de la classe Snipe à Montevideo.",
         "lugar": "Yacht Club Uruguayo, port du Buceo, Montevideo"},
  "it": {"titulo": "Campionato Sudamericano Snipe 2027", "detalle": "Campionato sudamericano della classe Snipe a Montevideo.",
         "lugar": "Yacht Club Uruguayo, porto del Buceo, Montevideo"}},
 "meseta-2027": {
  "fr": {"titulo": "78ᵉ Régate Meseta de Artigas", "detalle": "Régate traditionnelle du fleuve Uruguay. Parcours, classes et inscription sur le site de la régate.",
         "lugar": "Paysandú, fleuve Uruguay"},
  "it": {"titulo": "78ª Regata Meseta de Artigas", "detalle": "Regata tradizionale del fiume Uruguay. Percorso, classi e iscrizione sul sito della regata.",
         "lugar": "Paysandú, fiume Uruguay"}},
 "acal-regata-cocles-2027": {
  "fr": {"titulo": "Régate Cocles · ACAL",
         "detalle": "Régate du calendrier 2026/27 de l'ACAL. Horaires et inscription à confirmer auprès du club : admclub@clubacal.org.uy ou +598 2619 4839.",
         "lugar": "ACAL Náutico Club, Rambla República de Chile 4520, plage de Malvín, Montevideo"},
  "it": {"titulo": "Regata Cocles · ACAL",
         "detalle": "Regata del calendario 2026/27 dell'ACAL. Orari e iscrizione da confermare con il club: admclub@clubacal.org.uy o +598 2619 4839.",
         "lugar": "ACAL Náutico Club, Rambla República de Chile 4520, spiaggia di Malvín, Montevideo"}},
 "acal-regata-aniversario-2027": {
  "fr": {"titulo": "Régate anniversaire de l'ACAL",
         "detalle": "Régate anniversaire du club, au calendrier 2026/27 de l'ACAL. Horaires et inscription à confirmer auprès du club : admclub@clubacal.org.uy ou +598 2619 4839.",
         "lugar": "ACAL Náutico Club, Rambla República de Chile 4520, plage de Malvín, Montevideo"},
  "it": {"titulo": "Regata dell'anniversario ACAL",
         "detalle": "Regata per l'anniversario del club, nel calendario 2026/27 dell'ACAL. Orari e iscrizione da confermare con il club: admclub@clubacal.org.uy o +598 2619 4839.",
         "lugar": "ACAL Náutico Club, Rambla República de Chile 4520, spiaggia di Malvín, Montevideo"}},
 "sail-mvd-2027": {
  "fr": {"titulo": "Sail Montevideo 2027 · Velas Latinoamérica", "detalle": "Rassemblement des grands voiliers-écoles des marines des Amériques. Déclaré d'intérêt national.",
         "lugar": "Port de Montevideo"},
  "it": {"titulo": "Sail Montevideo 2027 · Velas Latinoamérica", "detalle": "Raduno dei grandi velieri scuola delle marine delle Americhe. Dichiarato di interesse nazionale.",
         "lugar": "Porto di Montevideo"}},
}

if __name__ == "__main__":
    raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    p = raiz / "agenda" / "eventos.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    n = 0
    for e in data["eventos"]:
        if e["id"] in T:
            e.update(T[e["id"]]); n += 1
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(n, "eventos con francés e italiano")
