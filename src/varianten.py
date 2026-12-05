# -*- coding: utf-8 -*-
"""Gestaltungsvarianten auf demselben Kern.

Fest für alle: Seiten, Inhalte, Navigation, Buchung, Barrierefreiheit, SEO, Technik.
Variabel je Variante: Name und Zeichen, Design-Tokens (CSS-Datei), Startseiten-Bausteine
(Hero, Kursauswahl), Reihenfolge der Abschnitte, Bildwahl und Tonalität der Startseite.

Bauen: VARIANTE=a python3 build.py  (ohne VARIANTE: Grundfassung Ankerlicht)
"""
import os

GRUND = {
    "id": "",
    "pfad": "",
    "name": "Ankerlicht",
    "domain": "ankerlicht.example",
    "theme": "#163a52",
    "css": None,
    "fonts": ["figtree.woff2"],
    "logo": ('<svg viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">'
             '<rect width="40" height="40" rx="10" fill="#163a52"/>'
             '<path d="M20 15v14" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
             '<path d="M9 30.5c3.7 2.6 7.3 2.6 11 0s7.3-2.6 11 0" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
             '<circle cx="20" cy="9.5" r="3.5" fill="#f6a161"/></svg>'),
    "hero": "split",
    "hero_bild": "hero",
    "trust": True,
    "kurse": "karten",
    "reihenfolge": ["hero", "kurse", "weg", "warum", "toerns", "stimmen", "team", "fragen", "orte"],
    "texte": {},
}

VARIANTEN = {
    # A: klassisch. Serifen-Überschriften, warme Flächen, kleine Radien, Hero mittig mit Panoramabild.
    "a": {
        "id": "a",
        "pfad": "variante-a/",
        "ersetzen": [('Schulungsraum Altona', 'Lehrsaal Ottensen'), ('Hamburg-Altona', 'Hamburg-Ottensen'), ('S-Bahnhof Altona', 'Bahnhof Altona'), ('Lotsenstieg 7', 'Kapitänsweg 12'), ('22767', '22765'), ('Bootshaus Dove-Elbe', 'Bootssteg Dove-Elbe'), ('Achterdeich 40', 'Fährweg 21'), ('Achterdeich', 'Fährweg'), ('66969 412', '66969 437'), ('66969412', '66969437')],
        "name": "Seezeichen",
        "domain": "seezeichen.example",
        "theme": "#1c3354",
        "css": "variante-a.css",
        "fonts": ["newsreader.woff2", "source-sans-3.woff2"],
        "logo": ('<svg viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">'
                 '<circle cx="20" cy="20" r="20" fill="#1c3354"/>'
                 '<path d="M20 7.5 26 17.5H14Z" fill="#fff"/><path d="M20 19 26 29H14Z" fill="#fff"/>'
                 '<path d="M20 29v4" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></svg>'),
        "hero": "mittig",
        "hero_bild": "hafen",
        "kurse": "karten",
        "reihenfolge": ["hero", "warum", "kurse", "team", "weg", "stimmen", "toerns", "fragen", "orte"],
        "texte": {
            "h1": "Bootsführerschein und Segeln lernen in Hamburg",
            "lead": "Sie lernen bei festen Lehrkräften in kleinen Gruppen. Die Prüfung legen Sie bei uns im Haus ab.",
            "warum": "Was unsere Ausbildung ausmacht",
            "kurse": "Die meistgebuchten Kurse",
            "team": "Wer Sie ausbildet",
        },
    },
    # B: sachlich-technisch. Grotesk mit Mono für Zahlen, kühle Bildwirkung, Kennzahlen, Vergleichszeilen.
    "b": {
        "id": "b",
        "pfad": "variante-b/",
        "ersetzen": [('Schulungsraum Altona', 'Schulungszentrum Hammerbrook'), ('Hamburg-Altona', 'Hamburg-Hammerbrook'), ('S-Bahnhof Altona', 'S-Bahnhof Hammerbrook'), ('S-Bahn bis Altona', 'S-Bahn bis Hammerbrook'), ('Lotsenstieg 7', 'Peilstraße 9'), ('22767', '20097'), ('Bootshaus Dove-Elbe', 'Steganlage Dove-Elbe'), ('Achterdeich 40', 'Schleusendeich 12'), ('Achterdeich', 'Schleusendeich'), ('66969 412', '66969 458'), ('66969412', '66969458'), ('Jule Petersen', 'Jule Brandt')],
        "name": "Möwenhus",
        "domain": "moewenhus.example",
        "theme": "#0f4f57",
        "css": "variante-b.css",
        "fonts": ["fraunces.woff2", "nunito.woff2"],
        "logo": ('<svg viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">'
                 '<rect width="40" height="40" rx="12" fill="#0f4f57"/>'
                 '<circle cx="27" cy="13" r="4" fill="#f2b880"/>'
                 '<path d="M8 21c3.2-3.6 6.8-3.6 10 0 3.2-3.6 6.8-3.6 10 0" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
                 '<path d="M8 29c2.7 1.8 5.3 1.8 8 0s5.3-1.8 8 0 5.3 1.8 8 0" fill="none" stroke="#9fd3d0" stroke-width="2.2" stroke-linecap="round"/></svg>'),
        "hero": "split",
        "hero_bild": "motorboot",
        "trust": False,  # die Kennzahlen darunter sagen dasselbe
        "kurse": "zeilen",
        "reihenfolge": ["hero", "kennzahlen", "kurse", "weg", "warum", "fragen", "stimmen", "toerns", "team", "orte"],
        "texte": {
            "h1": "Bootsführerschein in Hamburg, klar geplant",
            "lead": "Sie wählen Format und Termin, wir melden Sie zur Prüfung an. Alle Kosten sehen Sie vor der Buchung.",
            "kurse": "Die drei gefragtesten Kurse im Vergleich",
            "weg": "So läuft die Ausbildung ab",
        },
    },
    # C: sportlich. Schmale, kräftige Überschriften, dunkler Kopf, Vollbild-Hero, Bildkarten, Wellenmotiv.
    "c": {
        "id": "c",
        "pfad": "variante-c/",
        "ersetzen": [('Schulungsraum Altona', 'Crewhaus Wilhelmsburg'), ('Hamburg-Altona', 'Hamburg-Wilhelmsburg'), ('S-Bahnhof Altona', 'S-Bahnhof Wilhelmsburg'), ('S-Bahn bis Altona', 'S-Bahn bis Wilhelmsburg'), ('Lotsenstieg 7', 'Gezeitenweg 5'), ('22767', '21107'), ('Bootshaus Dove-Elbe', 'Basis Dove-Elbe'), ('Achterdeich 40', 'Tidekai 2'), ('Achterdeich', 'Tidekai'), ('66969 412', '66969 471'), ('66969412', '66969471')],
        "name": "Luvkante",
        "domain": "luvkante.example",
        "theme": "#07294a",
        "css": "variante-c.css",
        "fonts": ["barlow-condensed-700.woff2", "barlow-400.woff2", "barlow-600.woff2"],
        "logo": ('<svg viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">'
                 '<rect width="40" height="40" rx="12" fill="#ffc62e"/>'
                 '<path d="M21 7v20H9.5Z" fill="#07294a"/><path d="M23.5 11 31 27h-7.5Z" fill="#07294a"/>'
                 '<path d="M8 32c4-2.5 8-2.5 12 0s8 2.5 12 0" stroke="#07294a" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>'),
        "hero": "vollbild",
        "hero_bild": "yacht",
        "kurse": "bildkarten",
        "reihenfolge": ["hero", "toerns", "kurse", "stimmen", "warum", "weg", "team", "fragen", "orte"],
        "texte": {
            "h1": "Raus aufs Wasser: Segeln und Motorboot in Hamburg",
            "lead": "Den Schein machen Sie am Wochenende, die Seemeilen sammeln Sie auf der Ostsee.",
            "toerns": "Mitsegeln auf Ostsee und Mittelmeer",
            "kurse": "Hier starten die meisten",
            "stimmen": "Was Teilnehmende erzählen",
        },
    },
}


def aktiv():
    v = os.environ.get("VARIANTE", "").strip().lower()
    if not v:
        return GRUND
    d = dict(GRUND)
    d.update(VARIANTEN[v])
    return d


V = aktiv()


def text(schluessel, standard):
    return V["texte"].get(schluessel, standard)
