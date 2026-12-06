# Ankerlicht: Muster-Website einer Segel- und Motorbootschule

Erfundene, voll klickbare Beispiel-Website einer Sportbootschule. Name, Adressen, Termine, Preise, Personen und Bewertungen sind frei erfunden. Die Buchung ist eine Attrappe und sendet nichts.

- Quelle: `src/` (Python-Generator ohne Abhängigkeiten): `cd src && python3 build.py` erzeugt `dist/`.
- Veröffentlicht: `docs/` (Kopie von `dist/`, für GitHub Pages).
- Prüfskripte: `werkzeuge/` (Playwright, axe-core, vnu-jar).
- Fotos: Unsplash-Lizenz, Fotografen im Impressum.
- Schrift: Figtree (SIL Open Font License).

## Gestaltungsvarianten

Drei weitere erfundene Schulen auf demselben Kern (Seiten, Inhalte, Buchung, Barrierefreiheit, SEO, Technik). Aufbau, Navigation, Sektionen und Gestaltung sind je Variante eigene Vorlagen (`src/layouts.py`):

| Variante | Name | Idee | Navigation | Startseite | Kursübersicht | Kursseite |
| --- | --- | --- | --- | --- | --- | --- |
| A | Seezeichen | hanseatisch-klassisch (Marineblau, Weiß, Signalrot; Jost und DM Sans) | Marke mittig, Rubriken auf marineblauer Leiste | Hafenbild über die volle Breite mit weißer Karte, Kursauswahl als Preisliste, Gründerporträt mit Team, Stimme auf Marineblau, Törn-Bild mit Karte | Verzeichnis je Bereich | Lesespalte mit Inhaltsverzeichnis |
| B | Möwenhus | Familienbetrieb | schwebende runde Kopfleiste | Inhaber Henrik und Jule im Hero, freie Plätze, Brief mit Unterschrift, Team mit runden Porträts | Vergleichstabelle | Buchungskarte mit persönlicher Ansprechpartnerin |
| C | Luvkante | bildstark | Vollbild-Menü auf allen Breiten | Vollbild-Hero, drei Bildwege, Karussell, große Zahlen | Bildband je Bereich | Bild neben dem Titel, Termine als Kacheln |

Text auf Fotos nur bei fest gewählten Bildern (Hero, Bildwege, Bildbänder), Kontrast gemessen gegen das hellste Prozent der Bildpunkte hinter dem Text. Kursbilder wechseln, darum steht der Kurstitel daneben.

- Konfiguration: `src/varianten.py` (Name, Zeichen, Farben, Schriften, erfundene Adressen); Vorlagen: `src/layouts.py`.
- Gestaltung: `src/assets/css/variante-a.css` usw. (Tokens und die Gestaltung der eigenen Vorlagen).
- Bauen und zusammenlegen wie auf GitHub Pages: `werkzeuge/zusammenbauen.sh docs` (braucht Node mit playwright-core in `werkzeuge/node_modules` für Icons, Vorschaubild und PDFs).
- Prüfen: `BASE=http://localhost:8080/variante-a/ node werkzeuge/pruefen.mjs` und `node werkzeuge/varianten_pruefen.mjs http://localhost:8080/variante-a/ dist-variante-a`.
- Fotos liegen nur einmal im Wurzelordner; die Varianten verweisen darauf.
- Schriften: SIL Open Font License, Lizenztexte in `src/assets/fonts/`.
