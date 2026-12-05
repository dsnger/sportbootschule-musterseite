# -*- coding: utf-8 -*-
"""Inhalte der fiktiven Musterschule „Ankerlicht“.

Alle Namen, Adressen, Telefonnummern, Termine, Preise und Bewertungen sind erfunden.
Die Telefonnummer stammt aus dem Rufnummernblock 040 66969 000 bis 999, den die
Bundesnetzagentur für Film und Fernsehen freihält. Amtliche Prüfungsgebühren:
Prüfungsausschüsse München/Nürnberg (pa-muenchen.de/gebuehren), Stand Dezember 2026.
"""
import datetime as dt

SCHULE = {
    "name": "Ankerlicht",
    "langname": "Ankerlicht Segel- und Motorbootschule",
    "ort": "Hamburg",
    "seit": 2004,
    "telefon": "040 66969 412",
    "telefon_href": "+494066969412",
    "whatsapp_href": "https://wa.me/494066969412",
    "email": "hallo@ankerlicht.example",
    "theorie": {
        "name": "Schulungsraum Altona",
        "strasse": "Lotsenstieg 7",
        "plz": "22767",
        "ort": "Hamburg",
        "geo": (53.5468, 9.9446),
        "zeiten": "Büro: Dienstag bis Donnerstag 15 bis 19 Uhr, Samstag 10 bis 13 Uhr",
    },
    "praxis": {
        "name": "Bootshaus Dove-Elbe",
        "strasse": "Achterdeich 40",
        "plz": "21037",
        "ort": "Hamburg",
        "geo": (53.4719, 10.1561),
        "zeiten": "April bis Oktober täglich 9 bis 19 Uhr",
    },
    "bewertung": {"schnitt": "4,9", "anzahl": 214, "quelle": "Google"},
    "mitglied": ["Verband Deutscher Sportbootschulen (VDS)", "Deutscher Segler-Verband (DSV), anerkannte Ausbildungsstätte"],
}

PRUEF_STAND = "Stand Dezember 2026"


def euro(betrag):
    """1234.5 -> '1.234,50 €', ganze Beträge ohne Nachkommastellen."""
    if abs(betrag - round(betrag)) < 0.001:
        s = f"{int(round(betrag)):,}".replace(",", ".")
    else:
        s = f"{betrag:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s + " €"


WT = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
MON = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]


def d(s):
    return dt.date.fromisoformat(s)


def datum_kurz(x):
    return f"{WT[x.weekday()]} {x.day:02d}.{x.month:02d}."


def datum_lang(x):
    return f"{x.day}. {MON[x.month - 1]} {x.year}"


def zeitraum(start, ende):
    if start == ende:
        return f"{datum_kurz(start)}{start.year}"
    if start.year == ende.year:
        return f"{datum_kurz(start)} bis {datum_kurz(ende)}{ende.year}"
    return f"{datum_kurz(start)}{start.year} bis {datum_kurz(ende)}{ende.year}"


# Formate: wie ein Theoriekurs abläuft
FORMATE = {
    "wochenende": {"name": "Wochenendkurs", "ort": "Schulungsraum Altona", "zeit": "Sa und So, 9:30 bis 17 Uhr"},
    "wochenende3": {"name": "Wochenendkurs", "ort": "Schulungsraum Altona", "zeit": "Fr 18 bis 21 Uhr, Sa und So 9:30 bis 17 Uhr"},
    "abend": {"name": "Abendkurs", "ort": "Schulungsraum Altona", "zeit": "Di und Do, 18:30 bis 21:30 Uhr, 4 Abende"},
    "abend6": {"name": "Abendkurs", "ort": "Schulungsraum Altona", "zeit": "Di und Do, 18:30 bis 21:30 Uhr, 6 Abende"},
    "online": {"name": "Live-Onlinekurs", "ort": "Online im Video-Unterricht", "zeit": "Mo und Mi, 18:30 bis 21:30 Uhr, 4 Abende"},
    "online6": {"name": "Live-Onlinekurs", "ort": "Online im Video-Unterricht", "zeit": "Mo und Mi, 18:30 bis 21:30 Uhr, 6 Abende"},
    "intensiv": {"name": "Intensivkurs", "ort": "Schulungsraum Altona", "zeit": "Fr bis So, 9 bis 17:30 Uhr"},
    "abend1": {"name": "Abendkurs", "ort": "Schulungsraum Altona", "zeit": "18 bis 21:30 Uhr"},
    "tag": {"name": "Tageskurs", "ort": "Schulungsraum Altona", "zeit": "9:30 bis 17 Uhr"},
    "tag_boot": {"name": "Tageskurs", "ort": "Bootshaus Dove-Elbe", "zeit": "9:30 bis 17 Uhr"},
    "halbtag": {"name": "Halbtageskurs", "ort": "Bootshaus Dove-Elbe", "zeit": "9 bis 13 Uhr"},
    "jolle2": {"name": "Wochenende auf der Jolle", "ort": "Bootshaus Dove-Elbe", "zeit": "Sa und So, 10 bis 17 Uhr"},
    "ferien": {"name": "Ferienwoche", "ort": "Bootshaus Dove-Elbe", "zeit": "Mo bis Fr, 9:30 bis 15:30 Uhr"},
    "toern3": {"name": "Kurztörn", "ort": "ab Heiligenhafen", "zeit": "Anreise am Vorabend möglich"},
    "toern7": {"name": "Wochentörn", "ort": "ab Heiligenhafen", "zeit": "Sa 15 Uhr bis Sa 10 Uhr"},
    "toern7m": {"name": "Wochentörn", "ort": "ab Palma de Mallorca", "zeit": "Sa 17 Uhr bis Sa 9 Uhr"},
    "toern3k": {"name": "Manövertraining", "ort": "ab Heiligenhafen", "zeit": "Do 10 Uhr bis Sa 16 Uhr"},
}

STATUS = {"frei": "Plätze frei", "wenig": "Wenige Plätze", "voll": "Ausgebucht"}


def termine(liste):
    out = []
    for fmt, start, ende, status in liste:
        s, e = d(start), d(ende)
        out.append({"id": f"{s.isoformat()}-{fmt}", "format": fmt, "start": s, "ende": e, "status": status})
    return out


# ---------------------------------------------------------------------------
# Kurse und Angebote
# Jeder Eintrag hat dieselben Felder, damit jede Angebotsseite gleich aufgebaut ist.
# ---------------------------------------------------------------------------

KURSE = [
    {
        "slug": "sbf-binnen-motor",
        "kat": "fuehrerschein",
        "kurz": "SBF Binnen Motor",
        "name": "Sportbootführerschein Binnen unter Motor",
        "titel": "Sportbootführerschein Binnen Motor Hamburg | Ankerlicht",
        "meta": "Motorbootschein für Elbe, Alster und alle Binnengewässer: Theorie am Wochenende, abends oder live online, Praxis an der Dove-Elbe. Kurs 349 €.",
        "h1": "Sportbootführerschein Binnen unter Motor in Hamburg",
        "lead": "Mit diesem Schein fahren Sie Motorboote über 15 PS auf allen deutschen Binnengewässern.",
        "bild": "motorboot",
        "dauer": "2 Theorietage oder 4 Abende, dazu 3 Fahrstunden",
        "alter": 16,
        "preis": 349,
        "pruefung": 130.78,
        "pruefung_hinweis": "130,78 € ohne SBF See, 83,43 € zusammen mit dem SBF See",
        "darf": [
            "Motorboote über 15 PS auf allen Binnenschifffahrtsstraßen fahren, etwa auf Elbe und Havel",
            "Mietboote ohne Führerscheinpflicht genauso sicher fahren wie mit Schein",
            "später den SBF See mit einer verkürzten Theorieprüfung ergänzen",
        ],
        "ablauf": [
            ("Theorie", "Sie lernen Vorfahrtsregeln, Schifffahrtszeichen, Lichterführung und Knoten. Wählen Sie ein Wochenende, vier Abende im Schulungsraum oder vier Abende live online."),
            ("Praxis", "Sie fahren drei Fahrstunden zu je 45 Minuten auf unserer Prüfungsstrecke an der Dove-Elbe. Ihre Termine legen Sie selbst im Online-Kalender fest, auch am Wochenende."),
            ("Prüfung", "Wir melden Sie beim Prüfungsausschuss an. Theorie und Praxis legen Sie an einem Tag bei uns im Bootshaus ab."),
        ],
        "enthalten": ["Theorieunterricht im gewählten Format", "3 Fahrstunden zu je 45 Minuten", "Zugang zur Lern-App mit allen amtlichen Prüfungsfragen", "Anmeldung zur Prüfung und Unterlagen-Check"],
        "extras": [("Lehrbuch SBF Binnen", 24.90), ("Zusätzliche Fahrstunde (45 Min.)", 69)],
        "unterlagen": True,
        "faq": [
            ("Wie lange dauert es bis zur Prüfung?", "Die meisten Teilnehmenden legen die Prüfung drei bis sechs Wochen nach dem Theoriekurs ab. Das hängt davon ab, wie schnell Sie Ihre Fahrstunden buchen."),
            ("Reichen drei Fahrstunden?", "Für Menschen ohne Vorerfahrung reichen sie meist. Wenn Sie mehr Sicherheit wünschen, buchen Sie einzelne Stunden für 69 € dazu."),
            ("Brauche ich einen Autoführerschein?", "Nein. Ohne Autoführerschein legen Sie dem Antrag einen Auszug aus dem Fahreignungsregister bei."),
        ],
        "verwandt": ["sbf-kombi", "sbf-binnen-segel", "motorboot-praxis"],
        "termine": termine([
            ("wochenende", "2027-01-16", "2027-01-17", "frei"),
            ("online", "2027-01-25", "2027-02-03", "frei"),
            ("abend", "2027-02-09", "2027-02-18", "wenig"),
            ("wochenende", "2027-03-06", "2027-03-07", "frei"),
            ("online", "2027-03-22", "2027-03-31", "frei"),
            ("wochenende", "2027-04-17", "2027-04-18", "frei"),
            ("abend", "2027-05-04", "2027-05-13", "frei"),
        ]),
    },
    {
        "slug": "sbf-binnen-segel",
        "kat": "fuehrerschein",
        "kurz": "SBF Binnen Segeln",
        "name": "Sportbootführerschein Binnen unter Segeln",
        "titel": "Segelschein SBF Binnen Hamburg ab 14 Jahren | Ankerlicht",
        "meta": "Segelschein für Binnengewässer: Theorie in Hamburg oder live online, Segelpraxis auf dem Jollenkreuzer an der Dove-Elbe. Kurs 549 €.",
        "h1": "Segelschein: Sportbootführerschein Binnen unter Segeln",
        "lead": "Sie lernen Segeln von Grund auf und fahren danach Segelboote auf allen Binnengewässern, auch Mietboote.",
        "bild": "jolle",
        "dauer": "2 Theorietage oder 4 Abende, dazu 6 Segeleinheiten",
        "alter": 14,
        "preis": 549,
        "pruefung": 130.78,
        "pruefung_hinweis": "130,78 € ohne SBF See, 83,43 € zusammen mit dem SBF See",
        "darf": [
            "Segelboote auf allen Binnengewässern fahren, auf denen ein Schein Pflicht ist, etwa auf Berliner Gewässern",
            "bei Bootsverleihern Jollen und Jollenkreuzer mieten",
            "mit dem SBF Binnen Motor beide Antriebe in einer Prüfung abdecken",
        ],
        "ablauf": [
            ("Theorie", "Sie lernen Segeltheorie, Wetterregeln und Ausweichregeln. Den Unterricht teilen Sie sich mit dem Motorbootkurs, deshalb lohnt sich die Kombination."),
            ("Praxis", "Sie segeln sechs Einheiten zu je zwei Stunden. Auf dem Jollenkreuzer sind Sie höchstens zu dritt. Ab der vierten Einheit üben Sie die Prüfungsmanöver."),
            ("Prüfung", "Theorie und Praxis legen Sie bei uns im Bootshaus ab. Die Prüfungstermine finden von Mai bis September monatlich statt."),
        ],
        "enthalten": ["Theorieunterricht im gewählten Format", "6 Segeleinheiten zu je 2 Stunden, höchstens 3 Personen an Bord", "Zugang zur Lern-App mit allen amtlichen Prüfungsfragen", "Rettungswesten und Ölzeug zum Ausleihen"],
        "extras": [("Motor-Praxis für den SBF Binnen Motor (3 Fahrstunden)", 159), ("Lehrbuch SBF Binnen", 24.90), ("Zusätzliche Segeleinheit (2 Std.)", 79)],
        "unterlagen": True,
        "faq": [
            ("Kann ich ohne Vorerfahrung starten?", "Ja. Der Kurs beginnt bei null. Sie möchten Segeln erst ausprobieren? Dann starten Sie mit dem Grundkurs Segeln."),
            ("Was passiert bei Flaute oder Sturm?", "Dann verschieben wir die Einheit kostenlos. Sie buchen einfach einen neuen Termin im Online-Kalender."),
            ("Ab welchem Alter geht das?", "Ab 14 Jahren. Bis 18 Jahre brauchen Sie die Zustimmung Ihrer Eltern."),
        ],
        "verwandt": ["sbf-binnen-motor", "segelgrundkurs", "sbf-kombi"],
        "termine": termine([
            ("wochenende", "2027-01-16", "2027-01-17", "frei"),
            ("online", "2027-02-22", "2027-03-03", "frei"),
            ("wochenende", "2027-03-06", "2027-03-07", "wenig"),
            ("abend", "2027-04-06", "2027-04-15", "frei"),
            ("wochenende", "2027-04-17", "2027-04-18", "frei"),
            ("wochenende", "2027-05-29", "2027-05-30", "frei"),
        ]),
    },
    {
        "slug": "sbf-see",
        "kat": "fuehrerschein",
        "kurz": "SBF See",
        "name": "Sportbootführerschein See",
        "titel": "Sportbootführerschein See Hamburg: Kurs 429 € | Ankerlicht",
        "meta": "SBF See in Hamburg: Theorie am Wochenende, abends oder live online, Praxis auf der Elbe. Pflicht für Charter im Ausland. Kurs 429 €, Prüfung 148,38 €.",
        "h1": "Sportbootführerschein See in Hamburg",
        "lead": "Mit dem SBF See fahren Sie Motorboote auf Nord- und Ostsee und chartern im Ausland.",
        "bild": "see",
        "dauer": "3 Theorietage oder 6 Abende, dazu 3 Fahrstunden",
        "alter": 16,
        "preis": 429,
        "pruefung": 148.38,
        "pruefung_hinweis": "148,38 €, zusammen mit dem SBF Binnen 178,61 €",
        "darf": [
            "Motorboote ab 15 PS auf Seeschifffahrtsstraßen fahren, also auf Nord- und Ostsee und der Unterelbe",
            "Motor- und Segelyachten im Ausland chartern, wo ein Schein verlangt wird",
            "danach den Sportküstenschifferschein (SKS) beginnen",
        ],
        "ablauf": [
            ("Theorie", "Sie lernen Navigation auf der Seekarte, Gezeiten, Seezeichen und Wetter. Kartenaufgaben üben Sie mit unserem Navigationsbesteck, das zum Kurs gehört."),
            ("Praxis", "Sie fahren drei Fahrstunden zu je 45 Minuten auf der Elbe. Dabei üben Sie Anlegen, Mann-über-Bord-Manöver und Kursfahren nach Kompass."),
            ("Prüfung", "Wir melden Sie an und prüfen vorher Ihre Unterlagen. Die Prüfung findet monatlich in unserem Schulungsraum und auf der Elbe statt."),
        ],
        "enthalten": ["Theorieunterricht im gewählten Format", "3 Fahrstunden zu je 45 Minuten", "Navigationsbesteck (Kursdreieck und Zirkel) zum Behalten", "Übungskarte und Lern-App mit allen amtlichen Fragen"],
        "extras": [("Lehrbuch SBF See", 26.90), ("Zusätzliche Fahrstunde (45 Min.)", 69)],
        "unterlagen": True,
        "faq": [
            ("Brauche ich den SBF Binnen vorher?", "Nein. Sie möchten beide Scheine? Mit dem Kombikurs sparen Sie Zeit und Prüfungsgebühr."),
            ("Gilt der Schein im Ausland?", "Der SBF See ist in vielen Ländern anerkannt. Für Charter in Kroatien, Griechenland oder Spanien legen die meisten Vercharterer ihn als Nachweis zugrunde."),
            ("Wie schwer sind die Kartenaufgaben?", "Sie üben sie im Kurs Schritt für Schritt. Am letzten Kurstag rechnen Sie eine Probeprüfung mit Auswertung."),
        ],
        "verwandt": ["sbf-kombi", "sks", "funk"],
        "termine": termine([
            ("wochenende3", "2027-01-22", "2027-01-24", "frei"),
            ("online6", "2027-02-08", "2027-02-24", "frei"),
            ("abend6", "2027-03-02", "2027-03-18", "wenig"),
            ("wochenende3", "2027-04-09", "2027-04-11", "frei"),
            ("online6", "2027-05-03", "2027-05-19", "frei"),
            ("wochenende3", "2027-06-11", "2027-06-13", "frei"),
        ]),
    },
    {
        "slug": "sbf-kombi",
        "kat": "fuehrerschein",
        "kurz": "Kombi SBF See und Binnen",
        "name": "Kombikurs SBF See und SBF Binnen Motor",
        "titel": "Kombikurs SBF See und Binnen Hamburg: 599 € | Ankerlicht",
        "meta": "Beide Motorbootscheine in einem Kurs: Sie sparen einen Theorietag, eine Praxisprüfung und Prüfungsgebühr. Kurs 599 €, Prüfung 178,61 €.",
        "h1": "Kombikurs: SBF See und SBF Binnen Motor",
        "lead": "Sie machen beide Motorbootscheine in einem Kurs und legen nur eine praktische Prüfung ab.",
        "bild": "hafen",
        "dauer": "4 Theorietage oder 8 Abende, dazu 4 Fahrstunden",
        "alter": 16,
        "preis": 599,
        "pruefung": 178.61,
        "pruefung_hinweis": "178,61 € für beide Scheine statt 279,16 € einzeln",
        "darf": [
            "Motorboote auf allen deutschen Binnen- und Seeschifffahrtsstraßen fahren",
            "Boote im In- und Ausland chartern, wo ein Schein verlangt wird",
            "mit nur einer Praxisprüfung beide Scheine erhalten",
        ],
        "ablauf": [
            ("Theorie", "Sie lernen zuerst die Inhalte für den SBF See und danach die Binnen-Regeln. Gleiche Themen behandeln wir nur einmal."),
            ("Praxis", "Sie fahren vier Fahrstunden zu je 45 Minuten auf der Elbe. Die Praxisprüfung legen Sie auf See ab, sie gilt für beide Scheine."),
            ("Prüfung", "Sie legen beide Theorieprüfungen an einem Tag ab. Die Binnen-Prüfung ist dann um die Fragen verkürzt, die Sie schon für See beantwortet haben."),
        ],
        "enthalten": ["Theorieunterricht für beide Scheine", "4 Fahrstunden zu je 45 Minuten", "Navigationsbesteck und Übungskarte zum Behalten", "Lern-App mit allen amtlichen Fragen für See und Binnen"],
        "extras": [("Lehrbuch-Paket See und Binnen", 47.90), ("Zusätzliche Fahrstunde (45 Min.)", 69)],
        "unterlagen": True,
        "faq": [
            ("Wie viel spare ich gegenüber zwei Einzelkursen?", "Der Kombikurs kostet 179 € weniger als beide Kurse einzeln. Bei der Prüfungsgebühr sparen Sie weitere 100,55 €."),
            ("Kann ich den Segelschein mit dazunehmen?", "Ja. Buchen Sie dafür die Segelpraxis aus dem SBF Binnen Segeln dazu. Die Theorie kennen Sie schon."),
            ("Muss ich beide Prüfungen am selben Tag ablegen?", "Das empfehlen wir, weil Sie dann die Gebühr für die verkürzte Binnen-Prüfung zahlen. Getrennte Termine sind auch möglich."),
        ],
        "verwandt": ["sbf-see", "sbf-binnen-motor", "funk"],
        "termine": termine([
            ("intensiv", "2027-01-29", "2027-01-31", "frei"),
            ("online6", "2027-02-08", "2027-02-24", "frei"),
            ("intensiv", "2027-03-12", "2027-03-14", "wenig"),
            ("intensiv", "2027-04-23", "2027-04-25", "frei"),
            ("abend6", "2027-05-11", "2027-05-27", "frei"),
        ]),
    },
    {
        "slug": "sks",
        "kat": "fuehrerschein",
        "kurz": "SKS",
        "name": "Sportküstenschifferschein (SKS)",
        "titel": "SKS in Hamburg: Theorie und Ausbildungstörn | Ankerlicht",
        "meta": "SKS mit Theorie in Hamburg oder live online und Praxistörn auf der Ostsee ab Heiligenhafen. Theorie 449 €, Praxis-Törn 990 €.",
        "h1": "Sportküstenschifferschein (SKS) mit Theorie und Ostsee-Törn",
        "lead": "Mit dem SKS führen Sie Segelyachten an der Küste, etwa in der Dänischen Südsee.",
        "bild": "yacht",
        "dauer": "8 Theorieabende oder 2 Wochenenden, dazu 1 Woche Praxistörn",
        "alter": 16,
        "preis": 449,
        "preis_hinweis": "Theorie 449 €, Praxis-Törn 990 €",
        "pruefung": 244.58,
        "pruefung_hinweis": "244,58 € für Theorie und Praxis",
        "darf": [
            "Segel- und Motoryachten in Küstengewässern bis 12 Seemeilen vor der Küste führen",
            "Yachten im Mittelmeer und an der Ostsee als Skipper chartern",
            "danach den Sportseeschifferschein (SSS) beginnen",
        ],
        "ablauf": [
            ("Theorie", "Sie vertiefen Navigation, Seemannschaft, Wetterkunde und Recht. Sie lernen in acht Abenden live online oder an zwei Wochenenden im Schulungsraum."),
            ("Praxis-Törn", "Sie segeln eine Woche auf unserer Yacht ab Heiligenhafen, mit höchstens fünf Teilnehmenden. Am letzten Tag legen Sie die Praxisprüfung an Bord ab."),
            ("Meilen", "Für die Prüfung brauchen Sie 300 Seemeilen auf Yachten. Bei uns sammeln Sie sie auf Ausbildungstörns, die wir im Meilennachweis bestätigen."),
        ],
        "enthalten": ["Theorieunterricht im gewählten Format", "Navigationsaufgaben mit ausführlichen Lösungswegen", "Probeprüfung mit Auswertung", "Lern-App mit allen amtlichen Fragen"],
        "extras": [("Praxis-Törn SKS (7 Tage, Koje und Ausbildung)", 990), ("SKS-Meilenbuch", 9.90), ("Lehrbuch SKS", 34.90)],
        "unterlagen": True,
        "voraussetzung": "Sportbootführerschein See",
        "faq": [
            ("Brauche ich den SBF See vorher?", "Ja, der SBF See ist Voraussetzung für die Prüfung. Den Theoriekurs können Sie trotzdem schon parallel besuchen."),
            ("Wie komme ich auf 300 Seemeilen?", "Ein Ausbildungstörn bringt rund 250 Seemeilen. Den Rest sammeln Sie auf einem Kurztörn oder auf eigenen Törns mit Meilenbestätigung."),
            ("Wo findet die Praxisprüfung statt?", "An Bord unserer Yacht in Heiligenhafen am Ende des Praxis-Törns. Der Prüfer kommt an Bord."),
        ],
        "verwandt": ["sbf-see", "toern-ausbildung", "sss"],
        "termine": termine([
            ("online", "2027-01-11", "2027-02-03", "frei"),
            ("wochenende", "2027-02-13", "2027-02-21", "wenig"),
            ("online", "2027-03-01", "2027-03-24", "frei"),
            ("wochenende", "2027-10-09", "2027-10-17", "frei"),
        ]),
    },
    {
        "slug": "sss",
        "kat": "fuehrerschein",
        "kurz": "SSS",
        "name": "Sportseeschifferschein (SSS)",
        "titel": "SSS Sportseeschifferschein: Kurs live online | Ankerlicht",
        "meta": "Theoriekurs zum Sportseeschifferschein: Navigation, Wetterkunde und Seerecht für Fahrten über 12 Seemeilen hinaus. Live online, 10 Abende, 690 €.",
        "h1": "Sportseeschifferschein (SSS): Theoriekurs",
        "lead": "Der SSS ist der nächste Schritt nach dem SKS. Er gilt bis 30 Seemeilen vor der Küste.",
        "bild": "seekarte",
        "dauer": "10 Abende live online",
        "alter": 16,
        "preis": 690,
        "pruefung": None,
        "pruefung_hinweis": "Die Gebühr berechnet der Prüfungsausschuss des DSV je nach Prüfungsteilen. Wir nennen Sie Ihnen vor der Anmeldung.",
        "darf": [
            "Yachten bis 30 Seemeilen vor der Küste führen, etwa für Überfahrten in der Nordsee",
            "bei Vercharterern im Mittelmeer als erfahrener Skipper auftreten",
            "später den Sporthochseeschifferschein (SHS) für weltweite Fahrt anstreben",
        ],
        "ablauf": [
            ("Theorie", "Sie lernen an zehn Abenden live online Navigation, Schifffahrtsrecht, Wetterkunde und Seemannschaft auf SSS-Niveau."),
            ("Navigation", "Sie üben die Navigationsaufgaben an zwei zusätzlichen Samstagen im Schulungsraum, mit Lösungswegen zum Nachrechnen."),
            ("Praxis", "Die Praxisprüfung legen Sie auf einem Prüfungstörn ab. Wir vermitteln Ihnen dafür passende Törns."),
        ],
        "enthalten": ["10 Abende live online", "2 Navigationssamstage im Schulungsraum", "Probeprüfung mit Auswertung", "Unterlagen als PDF"],
        "extras": [("Lehrbuch SSS", 39.90)],
        "unterlagen": False,
        "voraussetzung": "Sportküstenschifferschein und danach 700 Seemeilen auf Yachten im Seebereich",
        "faq": [
            ("Brauche ich den SKS vorher?", "Ja. Für die Prüfung brauchen Sie den SKS und danach 700 Seemeilen auf See. Den Theoriekurs können Sie schon vorher besuchen."),
            ("Bieten Sie auch den SHS an?", "Nein, den Sporthochseeschifferschein bilden wir nicht aus. Gerne nennen wir Ihnen Schulen, die ihn anbieten."),
        ],
        "verwandt": ["sks", "toern-ausbildung", "funk"],
        "termine": termine([
            ("online", "2027-01-11", "2027-03-17", "frei"),
            ("online", "2027-10-04", "2027-12-08", "frei"),
        ]),
    },
    {
        "slug": "funk",
        "kat": "funk",
        "kurz": "Funk SRC und UBI",
        "name": "Funkkurs SRC und UBI",
        "titel": "Funkschein SRC und UBI in Hamburg am Wochenende | Ankerlicht",
        "meta": "UKW-Sprechfunk für See (SRC) und Binnen (UBI) an einem Wochenende, mit Übungsgeräten für jede Person. SRC 239 €, beide Zeugnisse 299 €.",
        "h1": "Funkschein: SRC für See und UBI für Binnen",
        "lead": "Wer an Bord ein UKW-Funkgerät bedient, braucht ein Funkzeugnis. Auf Charteryachten ist es meist Pflicht.",
        "bild": "crew",
        "dauer": "1 Wochenende",
        "alter": 15,
        "preis": 239,
        "preis_hinweis": "SRC 239 €, UBI 169 €, beide 299 €",
        "pruefung": 127.88,
        "pruefung_hinweis": "SRC 127,88 €, UBI dazu 84,32 €",
        "darf": [
            "UKW-Funkgeräte auf See bedienen, auch den Notruf über DSC",
            "mit dem UBI auf Binnengewässern funken, etwa mit Schleusen",
            "die Funkanforderung vieler Vercharterer erfüllen",
        ],
        "ablauf": [
            ("Theorie", "Sie lernen Funkverfahren, Notruf und das Buchstabieralphabet. Auch die englischen Standardsätze üben Sie."),
            ("Praxis", "Jede Person übt an einem eigenen Funkgerät. Wir spielen Notruf, Dringlichkeitsmeldung und Routineverkehr durch."),
            ("Prüfung", "Die Prüfung findet etwa drei Wochen nach dem Kurs in unserem Schulungsraum statt."),
        ],
        "enthalten": ["Unterricht an einem Wochenende", "eigenes Übungsfunkgerät für jede Person", "Lern-App mit allen Prüfungsfragen und Hörtexten", "Anmeldung zur Prüfung"],
        "extras": [("UBI zusätzlich zum SRC", 60), ("LRC (Langstreckenfunk) zusätzlich", 249)],
        "unterlagen": False,
        "faq": [
            ("Brauche ich für den UBI den SRC?", "Nein. Mit beiden Kursen legen Sie für den UBI nur eine kürzere Prüfung ab. So sparen Sie Gebühren."),
            ("Was ist das LRC?", "Das Langstreckenfunkzeugnis brauchen Sie für Kurzwelle und Satellitenfunk auf Langfahrt. Wir bieten es als Aufbautag an."),
            ("Muss ich gut Englisch sprechen?", "Nein. Sie lernen feste Standardsätze. Den englischen Prüfungstext üben wir im Kurs mehrfach."),
        ],
        "verwandt": ["sbf-see", "sks", "fkn"],
        "termine": termine([
            ("wochenende", "2027-01-30", "2027-01-31", "frei"),
            ("wochenende", "2027-02-27", "2027-02-28", "frei"),
            ("wochenende", "2027-03-27", "2027-03-28", "wenig"),
            ("wochenende", "2027-05-08", "2027-05-09", "frei"),
        ]),
    },
    {
        "slug": "fkn",
        "kat": "funk",
        "kurz": "FKN Pyroschein",
        "name": "Fachkundenachweis für Seenotsignalmittel (FKN)",
        "titel": "FKN Pyroschein Hamburg: Abendkurs 79 € | Ankerlicht",
        "meta": "Pyroschein FKN an einem Abend: Sie lernen, Signalraketen und Handfackeln sicher zu nutzen. Kurs 79 €, Prüfung 28,89 € direkt im Anschluss.",
        "h1": "Pyroschein: Fachkundenachweis für Seenotsignalmittel (FKN)",
        "lead": "Mit dem FKN dürfen Sie Signalraketen und Handfackeln für den Seenotfall kaufen, lagern und abfeuern.",
        "bild": "tau",
        "dauer": "1 Abend, Prüfung im Anschluss",
        "alter": 16,
        "preis": 79,
        "pruefung": 28.89,
        "pruefung_hinweis": "28,89 €",
        "darf": [
            "Seenotsignalmittel mit Zulassung kaufen und an Bord lagern",
            "im Notfall Raketen und Handfackeln sicher abfeuern",
            "die Ausrüstungsempfehlung für Charteryachten erfüllen",
        ],
        "ablauf": [
            ("Theorie", "Sie lernen Arten von Signalmitteln, Lagerung, Transport und das Verhalten im Notfall."),
            ("Praxis", "Sie sehen die Handhabung an Übungsgeräten und üben die Abläufe selbst."),
            ("Prüfung", "Direkt im Anschluss legen Sie die Prüfung im Schulungsraum ab."),
        ],
        "enthalten": ["Unterricht an einem Abend", "Übung an Übungsgeräten", "Prüfung direkt im Anschluss"],
        "extras": [],
        "unterlagen": False,
        "faq": [
            ("Brauche ich dafür einen Sportbootführerschein?", "Für den Kurs nicht. Viele kombinieren den FKN aber mit dem SBF See oder dem SKS."),
            ("Darf ich danach jede Rakete kaufen?", "Sie dürfen Signalmittel mit Zulassung für die Sportschifffahrt erwerben. Feuerwerk gehört nicht dazu."),
        ],
        "verwandt": ["funk", "sbf-see", "sks"],
        "termine": termine([
            ("abend1", "2027-02-10", "2027-02-10", "frei"),
            ("abend1", "2027-03-17", "2027-03-17", "frei"),
            ("abend1", "2027-04-21", "2027-04-21", "frei"),
        ]),
    },
    {
        "slug": "motorboot-praxis",
        "kat": "praxis",
        "kurz": "Motorboot-Praxistraining",
        "name": "Motorboot-Praxistraining",
        "titel": "Motorboot-Fahrstunden in Hamburg ab 69 € | Ankerlicht",
        "meta": "Fahrstunden für Wiedereinsteiger und Bootseigner: Anlegen, Schleusen und Manöver auf Ihrem Wunschboot oder unserem. 69 € je 45 Minuten.",
        "h1": "Motorboot-Praxistraining für Wiedereinsteiger und Eigner",
        "lead": "Sie haben einen Schein, fühlen sich am Steg aber unsicher? Hier üben Sie genau die Manöver, die Sie brauchen.",
        "bild": "motorboot",
        "dauer": "45 Minuten je Fahrstunde",
        "alter": 16,
        "preis": 69,
        "preis_hinweis": "69 € je Fahrstunde, 5er-Karte 319 €",
        "pruefung": None,
        "pruefung_hinweis": "Keine Prüfung",
        "darf": [
            "Anlegen bei Wind und Strömung sicher beherrschen",
            "Schleusen und enge Häfen ohne Stress befahren",
            "auf Wunsch auf Ihrem eigenen Boot üben",
        ],
        "ablauf": [
            ("Vorgespräch", "Sie nennen uns Ihre Ziele, etwa Anlegen mit Seitenwind oder Schleusen. Daraus planen wir die Stunden."),
            ("Training", "Sie fahren einzeln mit einer Ausbilderin oder einem Ausbilder, auf unserem Boot oder Ihrem eigenen."),
            ("Rückmeldung", "Nach jeder Stunde wissen Sie, was schon sitzt und was Sie als Nächstes üben."),
        ],
        "enthalten": ["Einzeltraining zu je 45 Minuten", "Boot und Sprit, wenn Sie auf unserem Boot üben", "Schleusenfahrt nach Absprache"],
        "extras": [("5er-Karte statt Einzelstunde", 250)],
        "unterlagen": False,
        "faq": [
            ("Kann ich auf meinem eigenen Boot üben?", "Ja, an der Dove-Elbe oder in Ihrem Heimathafen im Raum Hamburg. Für Anfahrten außerhalb berechnen wir 0,50 € je Kilometer."),
            ("Verfällt die 5er-Karte?", "Nein. Sie gilt drei Jahre und Sie können sie auch an andere Personen weitergeben."),
        ],
        "verwandt": ["sbf-binnen-motor", "skippertraining", "funk"],
        "termine": termine([
            ("halbtag", "2027-04-10", "2027-04-10", "frei"),
            ("halbtag", "2027-05-15", "2027-05-15", "frei"),
            ("halbtag", "2027-06-19", "2027-06-19", "frei"),
        ]),
    },
    {
        "slug": "segelgrundkurs",
        "kat": "segeln",
        "kurz": "Grundkurs Segeln",
        "name": "Grundkurs Segeln auf der Jolle",
        "titel": "Segeln lernen Hamburg: Grundkurs an zwei Tagen | Ankerlicht",
        "meta": "Segeln lernen ohne Prüfungsdruck: zwei Tage auf der Jolle an der Dove-Elbe, höchstens drei Personen je Boot. Grundkurs 290 €.",
        "h1": "Segeln lernen: Grundkurs auf der Jolle",
        "lead": "In zwei Tagen segeln Sie selbst eine Jolle, ohne Prüfung und ohne Vorkenntnisse.",
        "bild": "jolle",
        "dauer": "1 Wochenende, 2 mal 6 Stunden",
        "alter": 12,
        "preis": 290,
        "preis_hinweis": "Grundkurs 290 €, Aufbaukurs 290 €",
        "pruefung": None,
        "pruefung_hinweis": "Keine Prüfung",
        "darf": [
            "eine Jolle bei leichtem Wind selbst segeln",
            "Wenden, Halsen und Anlegen sicher ausführen",
            "anschließend Jollen bei uns mieten oder den Segelschein machen",
        ],
        "ablauf": [
            ("Tag 1", "Sie lernen Boot, Wind und Kurse kennen und segeln am Nachmittag schon selbst."),
            ("Tag 2", "Sie üben Wenden, Halsen und Anlegen. Zum Schluss richten Sie die Jolle im flachen Wasser wieder auf."),
            ("Danach", "Der Aufbaukurs vertieft Manöver bei mehr Wind. Wenn Sie den SBF Binnen Segeln buchen, rechnen wir den Grundkurs mit 100 € an."),
        ],
        "enthalten": ["2 Tage Segeln auf der Jolle", "höchstens 3 Personen je Boot", "Rettungsweste und Neoprenanzug zum Ausleihen", "Teilnahmebestätigung"],
        "extras": [("Aufbaukurs am Folgewochenende", 290)],
        "unterlagen": False,
        "faq": [
            ("Muss ich schwimmen können?", "Ja, 15 Minuten ohne Hilfsmittel. Sie tragen die ganze Zeit eine Rettungsweste."),
            ("Was ziehe ich an?", "Sportkleidung, die nass werden darf, und Schuhe mit heller Sohle. Neoprenanzüge leihen wir Ihnen kostenlos."),
        ],
        "verwandt": ["sbf-binnen-segel", "jugend", "toern-kurz"],
        "termine": termine([
            ("jolle2", "2027-05-01", "2027-05-02", "frei"),
            ("jolle2", "2027-05-22", "2027-05-23", "frei"),
            ("jolle2", "2027-06-12", "2027-06-13", "wenig"),
            ("jolle2", "2027-07-03", "2027-07-04", "frei"),
            ("jolle2", "2027-08-21", "2027-08-22", "frei"),
        ]),
    },
    {
        "slug": "jugend",
        "kat": "segeln",
        "kurz": "Kinder- und Jugendsegeln",
        "name": "Ferienkurse für Kinder und Jugendliche",
        "titel": "Segelkurs für Kinder und Jugendliche Hamburg | Ankerlicht",
        "meta": "Ferienwochen in den Hamburger Sommerferien: Optimist für 7 bis 11 Jahre, Jolle für 12 bis 15 Jahre. Mo bis Fr mit Mittagessen, 395 €.",
        "h1": "Segeln für Kinder und Jugendliche in den Sommerferien",
        "lead": "Eine Woche auf dem Wasser, in kleinen Gruppen nach Alter. Mit Lehrkräften, die gern mit Kindern arbeiten.",
        "bild": "kinder",
        "dauer": "5 Tage, Mo bis Fr",
        "alter": 7,
        "preis": 395,
        "preis_hinweis": "395 € je Woche mit Mittagessen",
        "pruefung": None,
        "pruefung_hinweis": "Freiwillig: Jüngstenschein oder Grundschein am Freitag, 25 €",
        "darf": [
            "einen Optimisten oder eine Jolle allein segeln",
            "Wind und Wetter einschätzen und Regeln auf dem Wasser kennen",
            "am Freitag freiwillig einen Segelschein für Kinder ablegen",
        ],
        "ablauf": [
            ("Gruppen", "Optimist für 7 bis 11 Jahre, Jolle für 12 bis 15 Jahre. Jede Gruppe hat höchstens acht Kinder und zwei Betreuende."),
            ("Tagesablauf", "Morgens segeln, mittags gemeinsam essen. Nachmittags spielen die Kinder am Ufer und segeln noch einmal."),
            ("Abholung", "Sie holen Ihr Kind um 15:30 Uhr ab. Eine Betreuung ab 8 Uhr ist ohne Aufpreis möglich."),
        ],
        "enthalten": ["5 Tage Segeln und Betreuung", "Mittagessen und Getränke", "Rettungsweste und Neoprenanzug zum Ausleihen", "Urkunde zum Abschluss"],
        "extras": [("Jüngstenschein oder Grundschein am Freitag", 25)],
        "unterlagen": False,
        "faq": [
            ("Muss mein Kind schwimmen können?", "Ja, mindestens mit dem Seepferdchen. Alle Kinder tragen auf dem Wasser eine Rettungsweste."),
            ("Was passiert bei Gewitter?", "Dann bleiben alle an Land. Wir haben ein Programm mit Knoten, Wetterkunde und Spielen im Bootshaus."),
        ],
        "verwandt": ["segelgrundkurs", "sbf-binnen-segel", "toern-kurz"],
        "termine": termine([
            ("ferien", "2027-07-05", "2027-07-09", "frei"),
            ("ferien", "2027-07-12", "2027-07-16", "wenig"),
            ("ferien", "2027-07-19", "2027-07-23", "frei"),
            ("ferien", "2027-08-02", "2027-08-06", "frei"),
        ]),
    },
    {
        "slug": "toern-kurz",
        "kat": "toern",
        "kurz": "Kurztörn Ostsee",
        "name": "Kurztörn Ostsee ab Heiligenhafen",
        "titel": "Mitsegeln Ostsee: Kurztörn ab Heiligenhafen | Ankerlicht",
        "meta": "Drei Tage Mitsegeln auf der Ostsee ab Heiligenhafen, mit Skipper und höchstens fünf Mitsegelnden. Ohne Vorkenntnisse, 349 € je Koje.",
        "h1": "Mitsegeln auf der Ostsee: Kurztörn ab Heiligenhafen",
        "lead": "Drei Tage auf einer Segelyacht mit Skipper. Ohne Vorkenntnisse, mit Seemeilen für den SKS.",
        "bild": "hafen",
        "dauer": "3 Tage",
        "alter": 16,
        "preis": 349,
        "preis_hinweis": "349 € je Koje, Bordkasse etwa 60 €",
        "pruefung": None,
        "pruefung_hinweis": "Keine Prüfung, rund 90 Seemeilen im Meilennachweis",
        "darf": [
            "an Bord einer Yacht mit anpacken und selbst steuern",
            "rund 90 Seemeilen für den SKS sammeln",
            "Fehmarn, Lolland oder die Kieler Bucht vom Wasser aus erleben",
        ],
        "ablauf": [
            ("Anreise", "Sie reisen am Donnerstagabend an und schlafen schon an Bord. Der Hafen hat eine Bahnanbindung über Lübeck."),
            ("An Bord", "Sie segeln drei Tage mit Skipper und höchstens fünf Mitsegelnden. Die Route richtet sich nach dem Wind."),
            ("Kosten an Bord", "Für Essen, Hafengeld und Diesel legen alle in eine gemeinsame Bordkasse, meist etwa 60 €."),
        ],
        "enthalten": ["Koje auf der Yacht und Bettwäsche", "Skipper und Ausbildung an Bord", "Rettungsweste mit Lifebelt", "Meilenbestätigung für den SKS"],
        "extras": [("Ölzeug leihen", 25)],
        "unterlagen": False,
        "faq": [
            ("Was, wenn ich seekrank werde?", "Auf kurzen Törns legen wir in ruhigen Gewässern an. Ihr Skipper erklärt Ihnen bewährte Mittel vor dem Ablegen."),
            ("Kann ich eine Koje für mich allein buchen?", "Die Yacht hat Doppelkabinen. Eine Kabine für Sie allein kostet 150 € Aufpreis."),
        ],
        "verwandt": ["toern-ausbildung", "toern-urlaub", "sks"],
        "termine": termine([
            ("toern3", "2027-05-13", "2027-05-15", "frei"),
            ("toern3", "2027-06-03", "2027-06-05", "frei"),
            ("toern3", "2027-08-26", "2027-08-28", "frei"),
            ("toern3", "2027-09-16", "2027-09-18", "frei"),
        ]),
    },
    {
        "slug": "toern-ausbildung",
        "kat": "toern",
        "kurz": "Ausbildungstörn SKS",
        "name": "Ausbildungstörn für den SKS",
        "titel": "SKS Ausbildungstörn Ostsee: 7 Tage mit Prüfung | Ankerlicht",
        "meta": "Eine Woche SKS-Praxisausbildung auf der Ostsee ab Heiligenhafen: Manöver, Nachtfahrt und Prüfung an Bord. 990 € je Koje.",
        "h1": "Ausbildungstörn für den SKS auf der Ostsee",
        "lead": "Sie üben eine Woche lang alle Manöver für den SKS. Am Ende folgt die Praxisprüfung an Bord.",
        "bild": "yacht",
        "dauer": "7 Tage",
        "alter": 16,
        "preis": 990,
        "preis_hinweis": "990 € je Koje, Bordkasse etwa 140 €",
        "pruefung": 113.42,
        "pruefung_hinweis": "Praxisprüfung SKS 113,42 € (Teil der SKS-Gebühr)",
        "darf": [
            "alle Manöver der SKS-Praxisprüfung sicher fahren",
            "rund 250 Seemeilen mit Nachtfahrt sammeln",
            "die Praxisprüfung zum SKS an Bord ablegen",
        ],
        "ablauf": [
            ("Tag 1 bis 5", "Sie üben An- und Ablegen, Mann-über-Bord, Segelmanöver und Navigation. Jede Person führt die Yacht mehrere Stunden selbst."),
            ("Nachtfahrt", "In einer Nacht segeln Sie mit Lichterführung und Wachplan, wie es die Prüfung verlangt."),
            ("Prüfung", "Am letzten Tag kommt der Prüfer an Bord. Sie fahren die Manöver, die Sie die ganze Woche geübt haben."),
        ],
        "enthalten": ["Koje auf der Yacht und Bettwäsche", "Ausbildung durch SKS-erfahrene Skipper", "Prüfungsanmeldung", "Meilenbestätigung"],
        "extras": [("Ölzeug leihen", 40)],
        "unterlagen": False,
        "voraussetzung": "SBF See, SKS-Theorie empfohlen",
        "faq": [
            ("Wie viele Personen sind an Bord?", "Höchstens fünf Teilnehmende und der Skipper. So kommt jede Person oft genug ans Ruder."),
            ("Was, wenn ich die Prüfung nicht bestehe?", "Dann wiederholen Sie nur den Teil, der nicht geklappt hat, auf einem späteren Törn."),
        ],
        "verwandt": ["sks", "toern-kurz", "funk"],
        "termine": termine([
            ("toern7", "2027-05-22", "2027-05-29", "frei"),
            ("toern7", "2027-06-19", "2027-06-26", "wenig"),
            ("toern7", "2027-07-17", "2027-07-24", "frei"),
            ("toern7", "2027-09-04", "2027-09-11", "frei"),
        ]),
    },
    {
        "slug": "toern-urlaub",
        "kat": "toern",
        "kurz": "Urlaubstörn",
        "name": "Urlaubstörns Dänische Südsee und Mallorca",
        "titel": "Segelurlaub mit Skipper: Ostsee und Mallorca | Ankerlicht",
        "meta": "Segelurlaub mit Skipper: eine Woche Dänische Südsee ab Heiligenhafen oder Mallorca ab Palma. Ohne Vorkenntnisse, ab 790 € je Koje.",
        "h1": "Segelurlaub mit Skipper: Dänische Südsee und Mallorca",
        "lead": "Eine Woche an Bord, jeden Tag ein anderer Hafen. Sie segeln mit, so viel Sie möchten.",
        "bild": "mallorca",
        "dauer": "7 Tage",
        "alter": 16,
        "preis": 790,
        "preis_hinweis": "Dänische Südsee 790 €, Mallorca 1.090 € je Koje",
        "pruefung": None,
        "pruefung_hinweis": "Keine Prüfung, Meilen zählen für den SKS",
        "darf": [
            "kleine Inseln wie Ærø und Lyø ansteuern",
            "auf Mallorca in Buchten ankern, die man nur vom Wasser erreicht",
            "Seemeilen für den SKS sammeln",
        ],
        "ablauf": [
            ("Route", "Die Route richtet sich nach Wind und Wünschen der Crew. Etwa vier Stunden am Tag sind Sie unter Segeln."),
            ("Crew", "Höchstens sechs Mitsegelnde und ein Skipper. Alleinreisende sind willkommen."),
            ("Kosten an Bord", "Essen, Hafengeld und Diesel teilen sich alle über die Bordkasse, meist 140 bis 180 €."),
        ],
        "enthalten": ["Koje auf der Yacht und Bettwäsche", "Skipper", "Endreinigung", "Meilenbestätigung"],
        "extras": [("Einzelkabine", 250), ("Ölzeug leihen", 40)],
        "unterlagen": False,
        "faq": [
            ("Wie komme ich nach Mallorca?", "Flüge buchen Sie selbst. Wir schicken Ihnen nach der Buchung die passenden Ankunftszeiten."),
            ("Kann ich als Gruppe die ganze Yacht buchen?", "Ja. Schreiben Sie uns die Zahl der Personen und Ihren Wunschtermin."),
        ],
        "verwandt": ["toern-kurz", "toern-ausbildung", "sks"],
        "termine": termine([
            ("toern7", "2027-06-05", "2027-06-12", "frei"),
            ("toern7", "2027-08-07", "2027-08-14", "frei"),
            ("toern7m", "2027-05-01", "2027-05-08", "frei"),
            ("toern7m", "2027-10-02", "2027-10-09", "frei"),
        ]),
        "termin_preis": {"toern7m": 1090},
    },
    {
        "slug": "skippertraining",
        "kat": "toern",
        "kurz": "Skippertraining",
        "name": "Skippertraining und Manövertraining",
        "titel": "Skippertraining Ostsee für Eigner und Charter | Ankerlicht",
        "meta": "Drei Tage Hafenmanöver, Anlegen unter Motor und Segeln bei mehr Wind: Skippertraining für alle mit Schein vor dem ersten eigenen Törn. 495 €.",
        "h1": "Skippertraining: sicher vor dem ersten eigenen Törn",
        "lead": "Sie haben den SKS oder SBF See und möchten bald selbst chartern? Hier üben Sie die Rolle als Skipper.",
        "bild": "crew",
        "dauer": "3 Tage",
        "alter": 18,
        "preis": 495,
        "preis_hinweis": "495 € je Person, Bordkasse etwa 60 €",
        "pruefung": None,
        "pruefung_hinweis": "Keine Prüfung",
        "darf": [
            "rückwärts in enge Boxen anlegen",
            "eine Crew einweisen und Aufgaben verteilen",
            "Wetter und Route für einen Chartertörn selbst planen",
        ],
        "ablauf": [
            ("Hafen", "Sie fahren an jedem Tag Hafenmanöver unter Motor, auch mit Seitenwind."),
            ("Unter Segeln", "Sie reffen, segeln bei mehr Wind und üben Mann-über-Bord mit der ganzen Crew."),
            ("Planung", "Am Abend planen Sie den nächsten Tag selbst, der Skipper gibt Rückmeldung."),
        ],
        "enthalten": ["Koje und Bettwäsche", "Training durch erfahrene Skipper", "Checkliste für Charterübernahmen"],
        "extras": [],
        "unterlagen": False,
        "voraussetzung": "SBF See, besser SKS",
        "faq": [
            ("Ist das Training auch für Motorbootfahrer?", "Es findet auf einer Segelyacht statt. Für Motorboote empfehlen wir das Motorboot-Praxistraining."),
        ],
        "verwandt": ["toern-ausbildung", "sks", "motorboot-praxis"],
        "termine": termine([
            ("toern3k", "2027-04-29", "2027-05-01", "frei"),
            ("toern3k", "2027-09-23", "2027-09-25", "frei"),
        ]),
    },
]

SEMINARE = [
    {"slug": "wetter", "name": "Wetterkunde für Skipper", "dauer": "1 Tag", "preis": 129, "fmt": "tag",
     "text": "Sie lesen Wetterkarten, Seewetterberichte und Wolkenbilder und planen damit Ihren nächsten Törn.",
     "termine": [("2027-02-06", "frei"), ("2027-03-13", "frei")]},
    {"slug": "motor", "name": "Bootsmotor, Elektrik und Gas", "dauer": "1 Tag", "preis": 149, "fmt": "tag_boot",
     "text": "Sie finden typische Fehler an Diesel und Außenborder selbst. Und Sie wissen, welches Werkzeug an Bord gehört.",
     "termine": [("2027-03-20", "frei"), ("2027-04-03", "wenig")]},
    {"slug": "erste-hilfe", "name": "Erste Hilfe an Bord", "dauer": "1 Tag", "preis": 119, "fmt": "tag",
     "text": "Sie üben Unterkühlung, Verletzungen und Notruf auf See mit einem Notfallsanitäter, der selbst segelt.",
     "termine": [("2027-02-20", "frei"), ("2027-04-24", "frei")]},
    {"slug": "schleuse", "name": "Schleusen und Brücken", "dauer": "Halber Tag", "preis": 89, "fmt": "halbtag",
     "text": "Sie fahren durch die Schleuse Tatenberg und üben Festmachen, Leinenführung und Funkverkehr mit dem Schleusenwärter.",
     "termine": [("2027-05-08", "frei"), ("2027-06-26", "frei")]},
    {"slug": "spinnaker", "name": "Spinnaker und Gennaker", "dauer": "1 Tag", "preis": 159, "fmt": "tag_boot",
     "text": "Sie setzen, fahren und bergen Vorwindsegel auf dem Jollenkreuzer, bis jeder Handgriff sitzt.",
     "termine": [("2027-06-05", "frei"), ("2027-08-28", "frei")]},
]

LERNMATERIAL = [
    ("Lehrbuch SBF Binnen (Segeln und Motor)", 24.90, "Prüfungswissen mit allen Fragen, farbig bebildert"),
    ("Lehrbuch SBF See", 26.90, "Navigation, Seezeichen und Kartenaufgaben mit Lösungen"),
    ("Lehrbuch SKS", 34.90, "Navigation, Seemannschaft, Wetter und Recht für die SKS-Prüfung"),
    ("Navigationsbesteck", 24.90, "Kursdreieck, Anlegedreieck und Zirkel, im SBF-See-Kurs enthalten"),
    ("Übungskarte D 49 (Ostsee)", 14.90, "Original-Übungskarte für die Kartenaufgaben"),
    ("SKS-Meilenbuch", 9.90, "Zum Eintragen Ihrer Törns mit Unterschrift des Skippers"),
    ("Lern-App alle Scheine (12 Monate)", 19.90, "Alle amtlichen Fragen, Probeprüfungen und Lernstand, im SBF-Kurs enthalten"),
]

BEWERTUNGEN = [
    ("Theorie online am Abend, Praxis am Wochenende: Das hat mit Job und Kindern gut funktioniert. Beide Prüfungen im ersten Anlauf bestanden.", "Katrin M.", "SBF See und Binnen, März 2026"),
    ("Ich hatte vorher noch nie auf einem Segelboot gesessen. Nach dem Grundkurs habe ich direkt den Segelschein gebucht.", "Jonas R.", "Grundkurs und SBF Binnen Segeln, Juni 2026"),
    ("Der Ausbildungstörn war anstrengend und genau richtig. Unser Skipper hat jede Person so lange üben lassen, bis das Anlegen saß.", "Selin A.", "SKS-Ausbildungstörn, Juli 2026"),
]

TEAM = [
    ("Henrik Brandt", "team-henrik", "Gründer, Ausbilder SKS und SSS", "Hat die Schule 2004 gegründet und über 40.000 Seemeilen geloggt, davon zwei Atlantiküberquerungen. Heute bereitet er vor allem auf SKS und SSS vor.", "SHS, SRC und LRC"),
    ("Jule Petersen", "team-jule", "Schulleiterin, Ausbilderin Segeln und Jugend", "Plant Kurse und Prüfungen und leitet die Ferienwochen. Im Winter trainiert sie eine Optimisten-Gruppe im Verein.", "Segellehrerin VDS, SKS"),
    ("Tarek Haddad", "team-tarek", "Ausbilder Motorboot und Funk", "War zwölf Jahre Binnenschiffer auf der Elbe und kennt jede Tonne zwischen Hamburg und Cuxhaven.", "Binnenschifferpatent, SBF See, SRC"),
]

FAQ_ALLGEMEIN = [
    ("Welcher Führerschein passt zu mir?", "Das hängt vom Revier ab: Binnen gilt für Flüsse und Seen, See für die Küste. Der Kursfinder zeigt Ihnen in drei Fragen den passenden Kurs.", "/kurse/kursfinder/"),
    ("Was kostet der Sportbootführerschein insgesamt?", "Für den SBF See zahlen Sie 429 € Kursgebühr und 148,38 € Prüfungsgebühr. Dazu kommt das ärztliche Zeugnis, das Ihr Arzt als Privatleistung abrechnet.", "/termine/"),
    ("Kann ich die Theorie online machen?", "Ja. Jeder Theoriekurs läuft auch als Live-Onlinekurs am Abend. Sie sehen und hören Ihre Lehrkraft und stellen Fragen direkt im Unterricht.", None),
    ("Wie schnell bekomme ich einen Praxistermin?", "Sie buchen Ihre Fahrstunden selbst im Online-Kalender. Von April bis Oktober finden Sie meist innerhalb einer Woche einen freien Termin.", None),
    ("Was brauche ich für die Prüfung?", "Ein ärztliches Zeugnis, ein Passbild und einen Ausweis. Je nach Schein kommt ein Auszug aus dem Fahreignungsregister dazu. Wir prüfen Ihre Unterlagen vor der Anmeldung.", "/wissen/pruefung/"),
    ("Was passiert, wenn ich einen Termin verpasse?", "Theorie holen Sie in einem späteren Kurs kostenlos nach. Fahrstunden sagen Sie bis 24 Stunden vorher kostenlos ab.", "/agb/"),
    ("Kann ich einen Kurs verschenken?", "Ja, mit einem Kurs- oder Wertgutschein. Sie erhalten ihn sofort als PDF zum Ausdrucken.", "/gutscheine/"),
    ("Bieten Sie Kurse auf Englisch an?", "Die Fahrstunden geben wir auch auf Englisch. Die amtliche Theorieprüfung findet auf Deutsch statt.", None),
]


BILDER = {
    "hero": ("Frau steuert eine Segelyacht am Steuerrad, im Hintergrund eine bewaldete Küste", "Margo Evardson"),
    "motorboot": ("Motorboot zieht eine lange Heckwelle über einen breiten Fluss", "Stanislaw Krawczyk"),
    "jolle": ("Person segelt eine kleine Jolle mit weißem Segel bei frischem Wind", "Michael Henry"),
    "see": ("Motorboot liegt in der Abendsonne auf ruhigem Wasser", "Enio Pereira da Silva"),
    "hafen": ("Holzsteg in einem Hafen mit traditionellen Segelschiffen", "Stock Birken"),
    "yacht": ("Blick vom Deck einer Segelyacht in Schräglage auf die offene See", "Michael Held"),
    "seekarte": ("Sextant, Uhr, Zirkel und Kursdreieck liegen auf einer Seekarte", "Stephan de Maranthi"),
    "crew": ("Person in roter Segeljacke birgt an Deck das Vorsegel einer Yacht", "Owen Sellwood"),
    "tau": ("Dicke Festmacherleine an einem Traditionssegler im Hafen", "Dylan Freedom"),
    "kinder": ("Kinder segeln mit Optimisten auf blauem Wasser, von oben fotografiert", "Rowan Heuvel"),
    "mallorca": ("Zwei Segelyachten ankern in einer Felsbucht mit türkisfarbenem Wasser", "Jivan Garcha"),
    "team-tarek": ("Porträt von Tarek Haddad am Strand", "Dion Martins"),
    "team-jule": ("Porträt von Jule Petersen am Wasser", "Ocho Artex Media"),
    "team-henrik": ("Porträt von Henrik Brandt an einer Hafenmole", "Levi Ari Pronk"),
    "hafen-pano": ("Holzsteg in einem Hafen mit traditionellen Segelschiffen", "Stock Birken"),
    "yacht-breit": ("Blick vom Deck einer Segelyacht in Schräglage auf die offene See", "Michael Held"),
}
BILD_GROESSEN = {k: [480, 800, 1200] for k in BILDER}
BILD_GROESSEN["hero"] = [480, 800, 1200, 1600]
BILD_GROESSEN["hafen-pano"] = [800, 1200, 1600, 2000]
BILD_GROESSEN["yacht-breit"] = [800, 1200, 1600, 2000]
BILD_FORMAT = {"hafen-pano": 9 / 21, "yacht-breit": 9 / 16}  # Höhe/Breite, sonst 3/4 (Team 5/4)
for _k in ("team-tarek", "team-jule", "team-henrik"):
    BILD_GROESSEN[_k] = [360, 720]


def alle_angebote():
    """Alle buchbaren Angebote als flache Liste (Kurse und Seminare)."""
    out = []
    for k in KURSE:
        out.append(k)
    return out


def kurs(slug):
    for k in KURSE:
        if k["slug"] == slug:
            return k
    raise KeyError(slug)
