# Ankerlicht: Muster-Website einer Segel- und Motorbootschule

Erfundene, voll klickbare Beispiel-Website einer Sportbootschule. Name, Adressen, Termine, Preise, Personen und Bewertungen sind frei erfunden. Die Buchung ist eine Attrappe und sendet nichts.

- Quelle: `src/` (Python-Generator ohne Abhängigkeiten): `cd src && python3 build.py` erzeugt `dist/`.
- Veröffentlicht: `docs/` (Kopie von `dist/`, für GitHub Pages).
- Prüfskripte: `werkzeuge/` (Playwright, axe-core, vnu-jar).
- Fotos: Unsplash-Lizenz, Fotografen im Impressum.
- Schrift: Figtree (SIL Open Font License).

## Gestaltungsvarianten

Drei weitere erfundene Schulen auf demselben Kern (Seiten, Inhalte, Navigation, Buchung, Barrierefreiheit, SEO, Technik). Nur die Gestaltungsschicht wechselt:

| Variante | Name | Charakter | Schriften | Hero | Kursauswahl | Reihenfolge Startseite |
| --- | --- | --- | --- | --- | --- | --- |
| A | Seezeichen | klassisch | Newsreader + Source Sans 3 | mittig mit Panorama | Karten | Ausbildung, Kurse, Team zuerst |
| B | Kurslinie | sachlich-technisch | IBM Plex Sans + Mono | geteilt, Kennzahlen darunter | Vergleichszeilen | Zahlen, Kurse, Ablauf zuerst |
| C | Luvkante | sportlich | Barlow + Barlow Condensed | Vollbild mit Wellenkante | Bildkarten | Törns, Kurse, Stimmen zuerst |

- Konfiguration: `src/varianten.py` (Name, Zeichen, Bausteine, Reihenfolge, Texte der Startseite).
- Gestaltung: `src/assets/css/variante-a.css` usw. (nur Tokens und Feinschliff; die Baustein-Varianten liegen im Kern `stil.css`).
- Bauen und zusammenlegen wie auf GitHub Pages: `werkzeuge/zusammenbauen.sh docs` (braucht Node mit playwright-core in `werkzeuge/node_modules` für Icons, Vorschaubild und PDFs).
- Prüfen: `BASE=http://localhost:8080/variante-a/ node werkzeuge/pruefen.mjs` und `node werkzeuge/varianten_pruefen.mjs http://localhost:8080/variante-a/ dist-variante-a`.
- Fotos liegen nur einmal im Wurzelordner; die Varianten verweisen darauf.
- Schriften: SIL Open Font License, Lizenztexte in `src/assets/fonts/`.
