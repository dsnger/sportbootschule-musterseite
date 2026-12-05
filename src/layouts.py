# -*- coding: utf-8 -*-
"""Eigene Vorlagen je Gestaltungsvariante: Kopf, Fuß, Startseite, Kursübersicht, Kursseite.

Fest bleibt der geprüfte Kern (Inhalte, Seiten, Buchung, Barrierefreiheit, SEO, Skripte).
Hier wechseln Aufbau, Raster, Navigation, Sektionen und Gewichtung der Inhalte.

A  Magazin: Kopfzeile wie eine Zeitung, große Serifen, Kursverzeichnis, Lesespalte mit Inhaltsverzeichnis.
B  Werkzeug: feste Seitenleiste, Terminliste statt Bild im Hero, Vergleichstabellen, Buchungskarte.
C  Bildstark: Vollbild-Menü, drei Bildwege, Kurse als Karussell, Kursseite mit Vollbild-Kopf.
"""
import datetime as dt

from daten import SCHULE, KURSE, BEWERTUNGEN, TEAM, FAQ_ALLGEMEIN, FORMATE, STATUS, euro, datum_kurz, zeitraum, kurs
from rahmen import (VERSION, e, icon, bild, breadcrumb, kurs_url, preis_ab, naechster_termin, status_html, faq_html, stars,
                    checklist, LOGO_MARK, NAV, UNTERMENUE, KAT_NAMEN, kurs_karte)
from varianten import V

HEUTE = dt.date(2026, 12, 5)
T = SCHULE["theorie"]
P = SCHULE["praxis"]
B = SCHULE["bewertung"]

KATEGORIEN = [
    ("fuehrerschein", "Führerscheine", "Amtliche Sportbootführerscheine von Binnen bis Küste."),
    ("funk", "Funk und Seenotsignale", "Funkzeugnisse und Pyroschein, oft Pflicht für Charter."),
    ("segeln", "Segeln lernen", "Für Einsteiger, Kinder und Jugendliche, ganz ohne Prüfung."),
    ("praxis", "Praxistraining", "Für alle mit Schein, die sicherer werden möchten."),
    ("toern", "Törns und Skippertraining", "Mitsegeln auf Ostsee und Mittelmeer."),
]


def titel(k):
    return k["kurz"] if k["kat"] == "fuehrerschein" else k["name"]


def termin_kurz(k):
    nt = naechster_termin(k)
    return f"{datum_kurz(nt['start'])}{nt['start'].year}" if nt else "auf Anfrage"


def naechste_termine(n=6):
    """Die nächsten freien Termine über alle Kurse."""
    alle = []
    for k in KURSE:
        for t in k["termine"]:
            if t["start"] >= HEUTE and t["status"] != "voll":
                alle.append((t["start"], k, t))
    alle.sort(key=lambda x: (x[0], x[1]["slug"]))
    return alle[:n]


def menue_spalten(pfad, cur):
    """Alle Ziele des Hauptmenüs als Gruppen (für Seitenleiste und Vollbild-Menü)."""
    out = []
    for i, (h, n) in enumerate(NAV):
        unter = []
        for gt, links in UNTERMENUE.get(h, {}).get("gruppen", []):
            unter += links
        out.append((i, h, n, unter))
    return out


# ---------------------------------------------------------------------------
# Kopf und Fuß
# ---------------------------------------------------------------------------

def _marke(extra=""):
    return (f'<a class="brand"{extra} href="/">{LOGO_MARK}<span class="brand-text"><span class="brand-name">{e(V["name"])}</span>'
            f'<span class="brand-sub">Segel- und Motorbootschule Hamburg</span></span></a>')


def _mobilmenue(pfad, cur, sub_panel, label="Hauptmenü mobil", gross=False):
    mob = []
    for i, (h, n) in enumerate(NAV):
        if h in UNTERMENUE:
            mob.append(f'<li class="has-sub"><button class="mobile-toggle" type="button" aria-expanded="false" aria-controls="msub-{i}">{e(n)}{icon("chevron-down")}</button>{sub_panel(h, f"msub-{i}")}</li>')
        else:
            mob.append(f'<li><a href="{h}"{cur(h)}>{e(n)}</a></li>')
    kl = " mobile-nav--gross" if gross else ""
    return f'''<div class="mobile-nav{kl}" id="mobilmenue" hidden role="dialog" aria-modal="true" aria-label="Menü">
  <div class="wrap mobile-nav-head">
    {_marke(' tabindex="-1" aria-hidden="true"')}
    <button class="menu-btn menu-close" type="button">{icon("x")}<span>Schließen</span></button>
  </div>
  <nav class="wrap" aria-label="{label}"><ul class="mobile-nav-list">{"".join(mob)}</ul>
    <a class="btn btn-primary btn-block" href="/buchen/">Kurs buchen</a>
  </nav>
  <div class="mobile-nav-foot"><div class="wrap">
    <p><a href="tel:{SCHULE['telefon_href']}">{icon("phone")} {SCHULE['telefon']}</a></p>
    <p class="small muted mb-0">{e(T['zeiten'])}</p>
  </div></div>
</div>'''


def header(pfad, cur, in_bereich, panel):
    """Gibt den Kopf der aktiven Variante zurück (ab <body> bis <main>)."""
    body = f'<body class="v-{V["id"]}">\n<a class="skip" href="#inhalt">Zum Inhalt springen</a>\n'
    cta_fest = pfad == "/buchen/"
    cta = ('<a class="btn btn-secondary btn-small header-cta" href="/buchen/" aria-current="page" data-fest>Kurs buchen</a>' if cta_fest
           else '<a class="btn btn-primary btn-small header-cta" href="/buchen/">Kurs buchen</a>')
    menu_btn = f'<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobilmenue">{icon("menu")}<span>Menü</span></button>'

    def nav_items(seitenleiste=False):
        out = []
        for i, (h, n) in enumerate(NAV):
            aktiv = in_bereich(h)
            if h in UNTERMENUE:
                kl = ' is-active' if aktiv else ''
                out.append(f'<li class="has-sub"><button class="nav-toggle{kl}" type="button" aria-expanded="false" aria-controls="sub-{i}">{e(n)}{icon("chevron-down")}</button>{panel(h, n, f"sub-{i}")}</li>')
            else:
                kl = ' class="is-active"' if aktiv and h != pfad else ''
                out.append(f'<li><a href="{h}"{cur(h)}{kl}>{e(n)}</a></li>')
        return "".join(out)

    def sub_panel(h, sid):
        return panel(h, "", sid, True)

    if V["id"] == "a":
        kopf = f'''<header class="site-header mast" id="kopf">
  <div class="wrap mast-top">
    <p class="mast-tel"><a href="tel:{SCHULE['telefon_href']}">{icon("phone")}<span>{SCHULE['telefon']}</span></a></p>
    {_marke()}
    <div class="mast-rechts">{cta}{menu_btn}</div>
  </div>
  <div class="mast-nav"><div class="wrap"><nav class="nav" aria-label="Hauptmenü"><ul class="nav-list">{nav_items()}</ul></nav></div></div>
</header>
{_mobilmenue(pfad, cur, sub_panel)}'''
    elif V["id"] == "b":
        kopf = f'''<header class="site-header leiste" id="kopf">
  <div class="leiste-kopf">{_marke()}{menu_btn}</div>
  <nav class="nav" aria-label="Hauptmenü" data-seitenleiste><ul class="nav-list">{nav_items(True)}</ul></nav>
  <div class="leiste-fuss">
    {cta}
    <p class="leiste-tel"><a href="tel:{SCHULE['telefon_href']}">{icon("phone")}<span>{SCHULE['telefon']}</span></a></p>
    <p class="small muted mb-0">{e(T['zeiten'])}</p>
  </div>
</header>
{_mobilmenue(pfad, cur, sub_panel)}'''
    else:
        kopf = f'''<header class="site-header voll" id="kopf">
  <div class="wrap header-inner">
    {_marke()}
    {cta}
    {menu_btn.replace('<span>Menü</span>', '<span>Menü</span>')}
  </div>
</header>
{_mobilmenue(pfad, cur, sub_panel, "Hauptmenü", gross=True)}'''
    return body + kopf + '\n<main id="inhalt" tabindex="-1">\n'


def footer():
    links_kurse = [("/kurse/sbf-binnen-motor/", "SBF Binnen Motor"), ("/kurse/sbf-binnen-segel/", "SBF Binnen Segeln"), ("/kurse/sbf-see/", "SBF See"),
                   ("/kurse/sks/", "SKS"), ("/kurse/funk/", "Funk SRC und UBI"), ("/kurse/segelgrundkurs/", "Segeln lernen"), ("/kurse/jugend/", "Kinder und Jugend")]
    links_service = [("/termine/", "Termine und Preise"), ("/gutscheine/", "Gutscheine"), ("/bootsverleih/", "Bootsverleih"), ("/lernmaterial/", "Lernmaterial"),
                     ("/firmen-und-gruppen/", "Firmen und Gruppen"), ("/wissen/faq/", "Häufige Fragen"), ("/wissen/downloads/", "Downloads")]
    recht = [("/impressum/", "Impressum"), ("/datenschutz/", "Datenschutz"), ("/agb/", "AGB"), ("/widerruf/", "Widerruf"), ("/barrierefreiheit/", "Erklärung zur Barrierefreiheit" if V["id"] == "b" else "Barrierefreiheit")]
    ul = lambda l: "<ul>" + "".join(f'<li><a href="{h}">{e(n)}</a></li>' for h, n in l) + "</ul>"
    kontakt = f'''<ul class="contact-list">
          <li>{icon("phone")}<a href="tel:{SCHULE['telefon_href']}">{SCHULE['telefon']}</a></li>
          <li>{icon("mail")}<a href="mailto:{SCHULE['email']}">{SCHULE['email']}</a></li>
          <li>{icon("map-pin")}<address>{e(T['name'])}<br>{e(T['strasse'])}, {T['plz']} {e(T['ort'])}</address></li>
          <li>{icon("map-pin")}<address>{e(P['name'])}<br>{e(P['strasse'])}, {P['plz']} {e(P['ort'])}</address></li>
        </ul>'''
    fiktion = f'<p class="fiction">{e(V["name"])} ist eine erfundene Musterschule. Namen, Adressen, Termine, Preise und Bewertungen sind frei erfunden, die Telefonnummer ist für Filmzwecke reserviert.</p>'
    if V["id"] == "a":
        inhalt = f'''<footer class="site-footer fuss-a">
  <div class="wrap">
    <div class="fuss-a-marke">{_marke()}<p>Bootsführerscheine, Segelkurse und Törns seit {SCHULE['seit']}. Mitglied im Verband Deutscher Sportbootschulen (VDS) und vom DSV anerkannte Ausbildungsstätte.</p></div>
    <div class="footer-grid">
      <div><h2>Kurse</h2>{ul(links_kurse)}</div>
      <div><h2>Service</h2>{ul(links_service)}</div>
      <div><h2>Besuch und Kontakt</h2>{kontakt}</div>
    </div>
    <div class="footer-bottom"><p class="mb-0">© 2026 {e(SCHULE['langname'])}</p>{ul(recht)}</div>
    {fiktion}
  </div>
</footer>'''
    elif V["id"] == "b":
        inhalt = f'''<footer class="site-footer fuss-b">
  <div class="wrap">
    <div class="footer-grid">
      <div><h2>Kurse</h2>{ul(links_kurse)}</div>
      <div><h2>Service</h2>{ul(links_service)}</div>
      <div><h2>Kontakt</h2>{kontakt}</div>
      <div><h2>Rechtliches</h2>{ul(recht)}</div>
    </div>
    <div class="footer-bottom"><p class="mb-0">© 2026 {e(SCHULE['langname'])}. VDS-Mitglied, vom DSV anerkannte Ausbildungsstätte.</p></div>
    {fiktion}
  </div>
</footer>'''
    else:
        inhalt = f'''<footer class="site-footer fuss-c">
  <div class="wrap">
    <div class="fuss-c-oben">{_marke()}<p class="fuss-c-claim">Seit {SCHULE['seit']} auf dem Wasser. VDS-Mitglied und vom DSV anerkannt.</p></div>
    <div class="footer-grid">
      <div><h2>Kurse</h2>{ul(links_kurse)}</div>
      <div><h2>Service</h2>{ul(links_service)}</div>
      <div><h2>Kontakt</h2>{kontakt}</div>
    </div>
    <div class="footer-bottom"><p class="mb-0">© 2026 {e(SCHULE['langname'])}</p>{ul(recht)}</div>
    {fiktion}
  </div>
</footer>'''
    return "</main>\n" + inhalt + '\n<script src="/assets/js/seite.js?v={VERSION}" defer></script>\n'


# ---------------------------------------------------------------------------
# Gemeinsame kleine Bausteine je Variante
# ---------------------------------------------------------------------------

def kontakt_band():
    """Abschluss jeder Seite: Kontakt. Aufbau je Variante verschieden."""
    tel = f'<a href="tel:{SCHULE["telefon_href"]}">{icon("phone")}{SCHULE["telefon"]}</a>'
    mail = f'<a href="mailto:{SCHULE["email"]}">{icon("mail")}{SCHULE["email"]}</a>'
    wa = f'<a href="{SCHULE["whatsapp_href"]}" rel="noopener">{icon("message-circle")}WhatsApp</a>'
    if V["id"] == "a":
        return f'''<section class="section kontakt-a" aria-labelledby="kontakt-band"><div class="wrap">
  <h2 id="kontakt-band">Fragen zu Kurs oder Termin?</h2>
  <p class="lead">Wir beraten Sie gern, auch zur Frage, welcher Schein zu Ihren Plänen passt. {e(T['zeiten'])}.</p>
  <p class="contact-line">{tel}{mail}{wa}</p>
  <p class="mb-0"><a class="link-arrow" href="/kontakt/">Nachricht schreiben {icon("arrow-right")}</a></p>
</div></section>'''
    if V["id"] == "b":
        return f'''<section class="kontakt-b" aria-labelledby="kontakt-band"><div class="wrap">
  <div class="kontakt-b-grid">
    <div><h2 id="kontakt-band">Beratung</h2><p class="muted mb-0">{e(T['zeiten'])}.</p></div>
    <p class="contact-line">{tel}{mail}{wa}</p>
    <a class="btn btn-secondary" href="/kontakt/">Nachricht schreiben</a>
  </div>
</div></section>'''
    return f'''<section class="kontakt-c" aria-labelledby="kontakt-band"><div class="wrap">
  <h2 id="kontakt-band">Noch Fragen vor dem Ablegen?</h2>
  <p>Wir helfen Ihnen bei der Wahl des Scheins und finden den passenden Termin. {e(T['zeiten'])}.</p>
  <p class="contact-line">{tel}{mail}{wa}</p>
  <a class="btn btn-secondary" href="/kontakt/">Nachricht schreiben</a>
</div></section>'''


def page_head(teile, h1, lead, extra=""):
    if V["id"] == "a":
        return f'''<section class="page-head page-head--a"><div class="wrap">{breadcrumb(teile)}<h1>{e(h1)}</h1><p class="lead">{lead}</p>{extra}</div></section>'''
    if V["id"] == "b":
        return f'''<section class="page-head page-head--b"><div class="wrap">{breadcrumb(teile)}<div class="ph-b-grid"><h1>{e(h1)}</h1><p class="lead">{lead}</p></div>{extra}</div></section>'''
    return f'''<section class="page-head page-head--c"><div class="wrap">{breadcrumb(teile)}<h1>{e(h1)}</h1><p class="lead">{lead}</p>{extra}</div></section>'''


# --- Kurslisten in drei Formen ---

def index_zeilen(ks, hl="h3"):
    """A: Kursverzeichnis wie ein Inhaltsverzeichnis."""
    z = []
    for k in ks:
        z.append(f'''<li class="idx-row card-link">
  <{hl} class="idx-titel"><a href="{kurs_url(k)}">{e(titel(k))}</a></{hl}>
  <p class="idx-text">{e(k["lead"])}</p>
  <p class="idx-dauer">{e(k["dauer"])}</p>
  <p class="idx-preis">{preis_ab(k)}</p>
</li>''')
    return '<ul class="idx">' + "".join(z) + "</ul>"


def kurs_tabelle(ks, caption, kat_zeilen=False):
    """B: echte Vergleichstabelle, ganze Zeile klickbar."""
    rows = []
    letzte = None
    for k in ks:
        if kat_zeilen and k["kat"] != letzte:
            letzte = k["kat"]
            name = dict((a, b) for a, b, _ in KATEGORIEN)[k["kat"]]
            rows.append(f'<tr class="tab-gruppe" id="{k["kat"]}"><th scope="rowgroup" colspan="5">{e(name)}</th></tr>')
        vor = k.get("voraussetzung") or "keine"
        rows.append(f'''<tr class="tab-link">
  <th scope="row"><a href="{kurs_url(k)}">{e(titel(k))}</a><span class="tab-sub">{e(k["lead"])}</span></th>
  <td data-label="Dauer">{e(k["dauer"])}</td><td data-label="Voraussetzung">{e(vor)}, ab {k["alter"]} J.</td><td data-label="Nächster Termin" class="tabular">{e(termin_kurz(k))}</td><td data-label="Preis" class="num">{preis_ab(k)}</td>
</tr>''')
    return f'''<div class="table-wrap tab-kurse"><table>
  <caption class="visually-hidden">{e(caption)}</caption>
  <thead><tr><th scope="col">Kurs</th><th scope="col">Dauer</th><th scope="col">Voraussetzung</th><th scope="col">Nächster Termin</th><th scope="col" class="num">Preis</th></tr></thead>
  <tbody>{"".join(rows)}</tbody>
</table></div>'''


def karussell(ks, label):
    """C: Bildkarten in einer waagrechten Reihe, mit Tastatur und Wischen bedienbar."""
    karten = "".join(f'<li>{kurs_karte(k, mit_bild=True, sizes="(min-width: 1024px) 360px, 80vw")}</li>' for k in ks)
    return f'<div class="reihe" role="region" aria-label="{e(label)}" tabindex="0"><ul class="reihe-liste">{karten}</ul></div>'


# ---------------------------------------------------------------------------
# Startseiten
# ---------------------------------------------------------------------------

def _team_li(n, b, r, t, q, mit_text=True):
    return f'''<li><div class="team-photo">{bild(b, "(min-width: 1024px) 300px, (min-width: 640px) 40vw, 100vw")}</div>
<div><h3>{e(n)}</h3><p class="role">{e(r)}</p>{f"<p>{e(t)}</p>" if mit_text else ""}</div></li>'''


def startseite():
    if V["id"] == "a":
        return start_a()
    if V["id"] == "b":
        return start_b()
    return start_c()


def start_a():
    auswahl = [kurs(s) for s in ("sbf-binnen-motor", "sbf-binnen-segel", "sbf-see", "sks", "segelgrundkurs", "toern-kurz")]
    hero = f'''<section class="hero-a"><div class="wrap">
  <div class="hero-a-grid">
    <h1>Bootsführerschein und Segeln lernen in Hamburg</h1>
    <div class="hero-a-side">
      <p class="lead">Sie lernen bei festen Lehrkräften in kleinen Gruppen. Die Prüfung legen Sie bei uns im Haus ab.</p>
      <div class="actions"><a class="btn btn-primary" href="/kurse/kursfinder/">Passenden Kurs finden</a>
      <a class="link-arrow" href="/termine/">Termine und Preise {icon("arrow-right")}</a></div>
    </div>
  </div>
  <figure class="hero-a-fig">{bild("hafen-pano", "(min-width: 1264px) 1200px, 100vw", eager=True)}
  <figcaption>Traditionssegler im Hafen. Hier beginnen viele unserer Törns.</figcaption></figure>
</div></section>'''

    haltung = f'''<section class="section haltung-a" aria-labelledby="h-haltung"><div class="wrap a-zwei">
  <h2 id="h-haltung">Wie wir ausbilden</h2>
  <div>
    <p class="a-standfirst">Wir möchten, dass Sie nach dem Kurs sicher fahren. Deshalb steuern Sie in jeder Fahrstunde selbst.</p>
    <dl class="a-fakten">
      <div><dt>An Bord</dt><dd>höchstens drei Personen</dd></div>
      <div><dt>Prüfung</dt><dd>monatlich bei uns, März bis Oktober</dd></div>
      <div><dt>Erfahrung</dt><dd>seit {SCHULE["seit"]}, über 6.000 Scheine</dd></div>
    </dl>
  </div>
</div></section>'''

    verzeichnis = f'''<section class="section section--surface" aria-labelledby="h-verz"><div class="wrap a-zwei">
  <div class="a-kopf-spalte"><h2 id="h-verz">Kursverzeichnis</h2><p class="muted">Eine Auswahl unserer meistgebuchten Kurse.</p>
  <p><a class="link-arrow" href="/kurse/">Alle 15 Kurse {icon("arrow-right")}</a></p></div>
  {index_zeilen(auswahl)}
</div></section>'''

    t0 = BEWERTUNGEN[0]
    zitat = f'''<section class="section zitat-a" aria-labelledby="h-stimmen"><div class="wrap">
  <h2 id="h-stimmen" class="visually-hidden">Stimmen von Teilnehmenden</h2>
  <figure class="gross-zitat"><blockquote><p>„{e(t0[0])}“</p></blockquote>
  <figcaption>{e(t0[1])}, {e(t0[2])}</figcaption></figure>
  <p class="zitat-a-schnitt">{stars()}<span>{B["schnitt"]} von 5 aus {B["anzahl"]} Bewertungen bei Google, Stand Dezember 2026</span></p>
</div></section>'''

    team = "".join(_team_li(*m) for m in TEAM)
    team_sec = f'''<section class="section section--surface" aria-labelledby="h-team"><div class="wrap">
  <div class="a-zwei"><h2 id="h-team">Wer Sie ausbildet</h2><p class="a-standfirst a-standfirst--klein">Ein festes Team aus acht Lehrkräften, alle mit eigener Erfahrung auf Binnengewässern und auf See.</p></div>
  <ul class="team-a">{team}</ul>
  <p class="mt-6"><a class="link-arrow" href="/ueber-uns/#team">Das ganze Team {icon("arrow-right")}</a></p>
</div></section>'''

    tk = kurs("toern-kurz")
    toern = f'''<section class="section" aria-labelledby="h-toerns"><div class="wrap">
  <figure class="a-bild-breit">{bild("yacht-breit", "(min-width: 1264px) 1200px, 100vw")}<figcaption>Am Wind auf der Ostsee, unterwegs auf einem Ausbildungstörn.</figcaption></figure>
  <div class="a-zwei mt-6"><h2 id="h-toerns">Mitsegeln auf Ostsee und Mittelmeer</h2>
  <div class="prose"><p>Auf unseren Törns segeln Sie mit Skipper. Sie sammeln Seemeilen für den SKS oder genießen Urlaub an Bord.</p>
  <p>Den Kurztörn ab Heiligenhafen segeln Sie ohne Vorkenntnisse, ab {euro(tk["preis"])}.</p>
  <p class="mb-0"><a class="link-arrow" href="/toerns/">Törns ansehen {icon("arrow-right")}</a></p></div></div>
</div></section>'''

    fragen = f'''<section class="section section--surface" aria-labelledby="h-faq"><div class="wrap a-zwei">
  <div class="a-kopf-spalte"><h2 id="h-faq">Häufige Fragen</h2><p><a class="link-arrow" href="/wissen/faq/">Alle Antworten {icon("arrow-right")}</a></p></div>
  {faq_html(FAQ_ALLGEMEIN[:5])}
</div></section>'''

    orte = f'''<section class="section" aria-labelledby="h-orte"><div class="wrap a-zwei">
  <h2 id="h-orte">Besuchen Sie uns</h2>
  <div class="a-orte">
    <div><h3>{e(T["name"])}</h3><p class="muted">Theorie, Büro und Prüfungen</p><address>{e(T["strasse"])}<br>{T["plz"]} {e(T["ort"])}</address><p class="small">{e(T["zeiten"])}.</p></div>
    <div><h3>{e(P["name"])}</h3><p class="muted">Praxis und Bootsverleih</p><address>{e(P["strasse"])}<br>{P["plz"]} {e(P["ort"])}</address><p class="small">{e(P["zeiten"])}.</p></div>
  </div>
</div></section>'''
    return hero + haltung + verzeichnis + zitat + team_sec + toern + fragen + orte + kontakt_band()


def start_b():
    zeilen = []
    for start, k, t in naechste_termine(6):
        f = FORMATE[t["format"]]
        zeilen.append(f'''<li class="nt-row card-link">
  <span class="nt-datum">{e(datum_kurz(start))}</span>
  <span class="nt-kurs"><a href="/buchen/?kurs={k["slug"]}&amp;termin={t["id"]}">{e(titel(k))}</a><span class="nt-format">{e(f["name"])}</span></span>
  {status_html(t["status"])}
</li>''')
    hero = f'''<section class="hero-b"><div class="wrap hero-b-grid">
  <div>
    <h1>Bootsführerschein in Hamburg, klar geplant</h1>
    <p class="lead">Sie wählen Format und Termin, wir melden Sie zur Prüfung an. Alle Kosten sehen Sie vor der Buchung.</p>
    <div class="actions"><a class="btn btn-primary" href="/kurse/kursfinder/">Passenden Kurs finden</a>
    <a class="link-arrow" href="/kurse/">Alle Kurse vergleichen {icon("arrow-right")}</a></div>
  </div>
  <section class="nt-panel" aria-labelledby="h-nt">
    <h2 id="h-nt" class="nt-titel">Nächste freie Termine</h2>
    <ul class="nt-liste">{"".join(zeilen)}</ul>
    <p class="mb-0"><a class="link-arrow" href="/termine/">Alle Termine {icon("arrow-right")}</a></p>
  </section>
</div></section>'''

    zahlen = f'''<section class="section section--tight kennzahlen-sec" aria-labelledby="h-zahlen"><div class="wrap">
  <h2 id="h-zahlen" class="visually-hidden">Die Schule in Zahlen</h2>
  <dl class="kennzahlen">
    <div><dt>Ausbildung seit</dt><dd>{SCHULE["seit"]}</dd></div>
    <div><dt>Scheine bestanden</dt><dd>über 6.000</dd></div>
    <div><dt>Google-Bewertung</dt><dd>{B["schnitt"]} von 5 ({B["anzahl"]})</dd></div>
    <div><dt>Prüfung im Haus</dt><dd>März bis Oktober</dd></div>
  </dl>
</div></section>'''

    scheine = [kurs(s) for s in ("sbf-binnen-motor", "sbf-binnen-segel", "sbf-see", "sbf-kombi", "sks", "funk")]
    vergleich = f'''<section class="section section--surface" aria-labelledby="h-vgl"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-vgl">Führerscheine im Vergleich</h2>
  <p>Dauer, Voraussetzung, nächster Termin und Preis auf einen Blick.</p></div>
  <a class="link-arrow" href="/kurse/">Alle 15 Kurse {icon("arrow-right")}</a></div>
  {kurs_tabelle(scheine, "Führerscheine im Vergleich")}
</div></section>'''

    see = kurs("sbf-see")
    gesamt = see["preis"] + (see.get("pruefung") or 0)
    rechnung = f'''<section class="section" aria-labelledby="h-kosten"><div class="wrap b-zwei">
  <div><h2 id="h-kosten">Ihre Gesamtkosten bis zum Schein</h2>
  <p>Beispiel SBF See: Sie zahlen den Kurs an uns und die amtliche Gebühr am Prüfungstag. Ärztliches Zeugnis und Passbild besorgen Sie selbst.</p>
  <p><a class="link-arrow" href="/kurse/sbf-see/#kosten">Alle Kosten zum SBF See {icon("arrow-right")}</a></p></div>
  <div class="table-wrap"><table><caption class="visually-hidden">Gesamtkosten SBF See</caption>
    <thead><tr><th scope="col">Posten</th><th scope="col" class="num">Betrag</th></tr></thead>
    <tbody><tr><th scope="row">Kurs mit Theorie und Fahrstunden</th><td class="num">{euro(see["preis"])}</td></tr>
    <tr><th scope="row">Amtliche Prüfungsgebühr</th><td class="num">{euro(see.get("pruefung") or 0)}</td></tr></tbody>
    <tfoot><tr><th scope="row">Gesamt bis zum Schein</th><td class="num">{euro(gesamt)}</td></tr></tfoot>
  </table></div>
</div></section>'''

    ablauf = f'''<section class="section section--surface" aria-labelledby="h-weg"><div class="wrap">
  <div class="section-head"><h2 id="h-weg">So läuft die Ausbildung ab</h2><p>Nach sechs bis acht Wochen halten die meisten ihren Schein in der Hand.</p></div>
  <ol class="ablauf-b">
    <li><span class="ab-wann">Woche 1</span><h3>Kurs wählen</h3><p>Sie buchen online einen Theorietermin. Der Kursfinder hilft bei der Wahl.</p></li>
    <li><span class="ab-wann">Woche 1 bis 3</span><h3>Theorie lernen</h3><p>Im Schulungsraum oder live online, dazu mit der Lern-App unterwegs.</p></li>
    <li><span class="ab-wann">Woche 3 bis 6</span><h3>Praxis fahren</h3><p>Ihre Fahrstunden legen Sie selbst im Online-Kalender fest.</p></li>
    <li><span class="ab-wann">Woche 6 bis 8</span><h3>Prüfung ablegen</h3><p>Wir melden Sie an und prüfen vorher Ihre Unterlagen.</p></li>
  </ol>
</div></section>'''

    fragen = "".join(f'<div><dt>{e(q[0])}</dt><dd>{e(q[1])}</dd></div>' for q in FAQ_ALLGEMEIN[:6])
    faq = f'''<section class="section" aria-labelledby="h-faq"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-faq">Häufige Fragen</h2></div>
  <a class="link-arrow" href="/wissen/faq/">Alle Fragen {icon("arrow-right")}</a></div>
  <dl class="faq-b">{fragen}</dl>
</div></section>'''

    stimmen = "".join(f'<figure class="stimme-b"><blockquote><p>„{e(t)}“</p></blockquote><figcaption>{e(n)}, {e(k)}</figcaption></figure>' for t, n, k in BEWERTUNGEN)
    stimmen_sec = f'''<section class="section section--surface" aria-labelledby="h-stimmen"><div class="wrap">
  <div class="section-head"><h2 id="h-stimmen">{B["schnitt"]} von 5 Sternen aus {B["anzahl"]} Bewertungen</h2><p>Bei Google, Stand Dezember 2026.</p></div>
  <div class="stimmen-b">{stimmen}</div>
</div></section>'''

    orte = f'''<section class="section" aria-labelledby="h-orte"><div class="wrap b-zwei">
  <h2 id="h-orte">Standorte</h2>
  <dl class="orte-b">
    <div><dt>{e(T["name"])}</dt><dd>{e(T["strasse"])}, {T["plz"]} {e(T["ort"])}<br>Theorie, Büro und Prüfungen</dd></div>
    <div><dt>{e(P["name"])}</dt><dd>{e(P["strasse"])}, {P["plz"]} {e(P["ort"])}<br>Praxis und Bootsverleih</dd></div>
  </dl>
</div></section>'''
    return hero + zahlen + vergleich + rechnung + ablauf + faq + stimmen_sec + orte + kontakt_band()


def start_c():
    hero = f'''<section class="hero-c">
  <div class="hero-bg">{bild("yacht-breit", "100vw", eager=True)}</div>
  <div class="wrap hero-c-text">
    <h1>Raus aufs Wasser</h1>
    <p class="lead">Segeln und Motorboot in Hamburg. Den Schein machen Sie am Wochenende, die Seemeilen sammeln Sie auf der Ostsee.</p>
    <div class="actions"><a class="btn btn-primary" href="/kurse/kursfinder/">Passenden Kurs finden</a>
    <a class="link-arrow" href="/termine/">Termine und Preise {icon("arrow-right")}</a></div>
  </div>
</section>'''

    wege = [("/kurse/#fuehrerschein", "motorboot", "Führerschein machen", "SBF Binnen, SBF See, SKS"),
            ("/kurse/segelgrundkurs/", "jolle", "Segeln lernen", "Grundkurs, Kinder und Jugend"),
            ("/toerns/", "mallorca", "Mitsegeln", "Ostsee und Mittelmeer")]
    kacheln = "".join(f'''<li class="weg card-link">{bild(b, "(min-width: 900px) 400px, 100vw", alt="")}
  <div class="weg-text"><h3><a href="{h}">{e(t)}</a></h3><p>{e(s)}</p></div></li>''' for h, b, t, s in wege)
    wege_sec = f'''<section class="section wege-sec" aria-labelledby="h-wege"><div class="wrap">
  <h2 id="h-wege">Wohin soll es gehen?</h2>
  <ul class="wege">{kacheln}</ul>
</div></section>'''

    beliebt = [kurs(s) for s in ("sbf-binnen-motor", "sbf-see", "sks", "segelgrundkurs", "toern-kurz", "funk", "jugend", "skippertraining")]
    kurse_sec = f'''<section class="section section--surface" aria-labelledby="h-kurse"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-kurse">Hier starten die meisten</h2></div>
  <a class="link-arrow" href="/kurse/">Alle 15 Kurse {icon("arrow-right")}</a></div>
  {karussell(beliebt, "Beliebte Kurse, waagrecht blätterbar")}
</div></section>'''

    zahlen = f'''<section class="zahlen-c" aria-labelledby="h-zahlen"><div class="wrap">
  <h2 id="h-zahlen" class="visually-hidden">Die Schule in Zahlen</h2>
  <dl class="zahlen-c-liste">
    <div><dt>Scheine bestanden</dt><dd>6.000+</dd></div>
    <div><dt>Personen an Bord, höchstens</dt><dd>3</dd></div>
    <div><dt>Google-Bewertung aus {B["anzahl"]} Stimmen</dt><dd>{B["schnitt"]}</dd></div>
  </dl>
</div></section>'''

    t1 = BEWERTUNGEN[2]
    stimme = f'''<section class="stimme-c" aria-labelledby="h-stimme"><div class="stimme-c-grid">
  <div class="stimme-c-bild">{bild("crew", "(min-width: 900px) 50vw, 100vw")}</div>
  <div class="stimme-c-text"><h2 id="h-stimme" class="visually-hidden">Eine Stimme</h2>
  <figure><blockquote><p>„{e(t1[0])}“</p></blockquote><figcaption>{e(t1[1])}, {e(t1[2])}</figcaption></figure>
  <p><a class="link-arrow" href="/ueber-uns/">Mehr Stimmen und unser Team {icon("arrow-right")}</a></p></div>
</div></section>'''

    schritte = f'''<section class="section" aria-labelledby="h-weg"><div class="wrap">
  <h2 id="h-weg">In vier Etappen zum Schein</h2>
  <ol class="etappen">
    <li><h3>Kurs wählen</h3><p>Sie buchen online einen Theorietermin.</p></li>
    <li><h3>Theorie lernen</h3><p>Am Wochenende, abends oder live online.</p></li>
    <li><h3>Praxis fahren</h3><p>Fahrstunden legen Sie selbst im Kalender fest.</p></li>
    <li><h3>Prüfung ablegen</h3><p>Bei uns im Haus, auf Ihrer Übungsstrecke.</p></li>
  </ol>
</div></section>'''

    team = "".join(f'''<li class="crew-c"><div class="team-photo">{bild(b, "(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw")}</div><h3>{e(n)}</h3><p class="role">{e(r)}</p></li>''' for n, b, r, t, q in TEAM)
    team_sec = f'''<section class="section section--surface" aria-labelledby="h-team"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-team">Ihre Crew an Land und an Bord</h2></div>
  <a class="link-arrow" href="/ueber-uns/#team">Das ganze Team {icon("arrow-right")}</a></div>
  <ul class="team team--auto">{team}</ul>
</div></section>'''

    fragen = f'''<section class="section" aria-labelledby="h-faq"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-faq">Häufige Fragen</h2></div>
  <a class="link-arrow" href="/wissen/faq/">Alle Antworten {icon("arrow-right")}</a></div>
  {faq_html(FAQ_ALLGEMEIN[:5])}
</div></section>'''
    return hero + wege_sec + kurse_sec + zahlen + stimme + schritte + team_sec + fragen + kontakt_band()


# ---------------------------------------------------------------------------
# Kursübersicht
# ---------------------------------------------------------------------------

def kurse_uebersicht(seminar_sec):
    teile = [("/kurse/", "Kurse")]
    lead = "Vom ersten Segeltag bis zum Sportseeschifferschein. Welcher Schein passt, zeigt Ihnen der <a href=\"/kurse/kursfinder/\">Kursfinder</a> in drei Fragen."
    chips = '<ul class="chips" aria-label="Springe zu">' + "".join(f'<li><a href="#{k}">{e(KAT_NAMEN[k])}</a></li>' for k, _, _ in KATEGORIEN) + '<li><a href="/kurse/seminare/">Seminare</a></li></ul>'
    if V["id"] == "a":
        secs = []
        for i, (kat, t, txt) in enumerate(KATEGORIEN):
            ks = [k for k in KURSE if k["kat"] == kat]
            surf = " section--surface" if i % 2 else ""
            secs.append(f'''<section class="section{surf}" id="{kat}" aria-labelledby="h-{kat}"><div class="wrap a-zwei">
  <div class="a-kopf-spalte"><h2 id="h-{kat}">{e(t)}</h2><p class="muted">{e(txt)}</p></div>
  {index_zeilen(ks)}
</div></section>''')
        return page_head(teile, "Kurse und Führerscheine in Hamburg", lead, chips) + "".join(secs) + seminar_sec + kontakt_band()
    if V["id"] == "b":
        tab = kurs_tabelle(sorted(KURSE, key=lambda k: [a for a, _, _ in KATEGORIEN].index(k["kat"])), "Alle Kurse im Vergleich", kat_zeilen=True)
        return (page_head(teile, "Alle Kurse im Vergleich", lead, chips) +
                f'<section class="section section--tight" aria-label="Kurstabelle"><div class="wrap">{tab}</div></section>' + seminar_sec + kontakt_band())
    secs = []
    bilder = {"fuehrerschein": "see", "funk": "crew", "segeln": "jolle", "praxis": "motorboot", "toern": "mallorca"}
    for i, (kat, t, txt) in enumerate(KATEGORIEN):
        ks = [k for k in KURSE if k["kat"] == kat]
        secs.append(f'''<section class="kat-c" id="{kat}" aria-labelledby="h-{kat}">
  <div class="kat-c-band">{bild(bilder[kat], "100vw", alt="")}<div class="wrap"><h2 id="h-{kat}">{e(t)}</h2><p>{e(txt)}</p></div></div>
  <div class="wrap"><div class="grid grid-3">{"".join(kurs_karte(k, mit_bild=False) for k in ks)}</div></div>
</section>''')
    return page_head(teile, "Kurse und Führerscheine", lead, chips) + "".join(secs) + seminar_sec + kontakt_band()


# ---------------------------------------------------------------------------
# Kursseite
# ---------------------------------------------------------------------------

def termine_varianten(k, zukunft):
    preise = k.get("termin_preis", {})
    if V["id"] == "b":
        rows = []
        for t in zukunft:
            f = FORMATE[t["format"]]
            preis = preise.get(t["format"], k["preis"])
            knopf = ('<span class="small muted">Warteliste per E-Mail</span>' if t["status"] == "voll" else
                     f'<a class="btn btn-secondary btn-small" href="/buchen/?kurs={k["slug"]}&amp;termin={t["id"]}" aria-label="{e(f["name"])} am {e(zeitraum(t["start"], t["ende"]))} buchen">Buchen</a>')
            rows.append(f'<tr><th scope="row" class="tabular">{e(zeitraum(t["start"], t["ende"]))}</th><td data-label="Format">{e(f["name"])}<span class="tab-sub">{e(f["zeit"])}</span></td><td data-label="Ort">{e(f["ort"])}</td><td data-label="Preis" class="num">{euro(preis)}</td><td data-label="Plätze">{status_html(t["status"])}</td><td>{knopf}</td></tr>')
        return f'''<div class="table-wrap tab-termine"><table><caption class="visually-hidden">Termine für {e(k["name"])}</caption>
<thead><tr><th scope="col">Zeitraum</th><th scope="col">Format</th><th scope="col">Ort</th><th scope="col" class="num">Preis</th><th scope="col">Plätze</th><th scope="col"><span class="visually-hidden">Buchen</span></th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>'''
    # C: Termine als Kacheln
    tiles = []
    for t in zukunft:
        f = FORMATE[t["format"]]
        preis = preise.get(t["format"], k["preis"])
        if t["status"] == "voll":
            fuss = '<span class="small muted">Warteliste per E-Mail</span>'
        else:
            fuss = f'<a class="btn btn-secondary btn-small" href="/buchen/?kurs={k["slug"]}&amp;termin={t["id"]}" aria-label="{e(f["name"])} am {e(zeitraum(t["start"], t["ende"]))} buchen">Buchen</a>'
        tiles.append(f'''<li class="termin-c"><p class="termin-c-datum">{e(zeitraum(t["start"], t["ende"]))}</p>
<p class="termin-c-meta">{e(f["name"])}<br>{e(f["ort"])}<br>{e(f["zeit"])}</p>
<div class="termin-c-fuss"><span class="price">{euro(preis)}</span>{status_html(t["status"])}</div>{fuss}</li>''')
    return '<ul class="termine-c">' + "".join(tiles) + "</ul>"


def kursseite(k, teile, teil):
    """teil: dict mit den fertigen Abschnitten aus build.kursseite."""
    nt = naechster_termin(k)
    preis_label = "Kurspreis" if k["kat"] != "toern" else "Preis je Koje"
    if V["id"] == "a":
        fakten = [("Dauer", k["dauer"]), ("Nächster Termin", termin_kurz(k)), ("Mindestalter", f'{k["alter"]} Jahre'), (preis_label, preis_ab(k))]
        dl = "".join(f"<div><dt>{e(a)}</dt><dd>{b if a == preis_label else e(b)}</dd></div>" for a, b in fakten)
        kopf = f'''<section class="kurs-a-kopf"><div class="wrap">
  {breadcrumb(teile)}
  <h1>{e(k["h1"])}</h1>
  <p class="lead">{e(k["lead"])}</p>
  <dl class="a-blick">{dl}</dl>
  <div class="actions" id="hero-actions"><a class="btn btn-primary" href="#termine">Termin wählen</a>
  <a class="link-arrow" href="#kosten">Alle Kosten ansehen {icon("arrow-right")}</a></div>
  <figure class="a-bild-breit kurs-a-bild">{bild(k["bild"], "(min-width: 1264px) 1200px, 100vw", eager=True)}</figure>
</div></section>'''
        anker = [("ueberblick", "Überblick"), ("ablauf", "Ablauf"), ("termine", "Termine"), ("kosten", "Kosten"), ("voraussetzungen", "Voraussetzungen"), ("fragen", "Fragen")]
        toc = '<nav class="anchor-nav toc-a" aria-label="Abschnitte dieser Seite"><p class="toc-a-titel">Auf dieser Seite</p><ul>' + "".join(f'<li><a href="#{a}">{n}</a></li>' for a, n in anker) + "</ul></nav>"
        koerper = teil["ueberblick"] + teil["ablauf"] + teil["termine"] + teil["kosten"] + teil["voraussetzungen"] + teil["fragen"]
        return kopf + f'<div class="wrap kurs-a"><div class="kurs-a-toc">{toc}</div><div class="kurs-a-text">{koerper}</div></div>' + teil["verwandt"] + kontakt_band() + teil["leiste"]

    if V["id"] == "b":
        fakten = [("Dauer", k["dauer"]), ("Nächster Termin", termin_kurz(k)), ("Mindestalter", f'{k["alter"]} Jahre')]
        if k.get("voraussetzung"):
            fakten.append(("Voraussetzung", k["voraussetzung"]))
        dl = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in fakten)
        karte = f'''<aside class="buchkarte" aria-labelledby="h-buchkarte">
  <h2 id="h-buchkarte" class="visually-hidden">Buchung</h2>
  <p class="buchkarte-preis"><span class="small muted">{preis_label}</span><span class="price">{preis_ab(k)}</span></p>
  <dl class="buchkarte-fakten">{dl}</dl>
  <div id="hero-actions"><a class="btn btn-primary btn-block" href="#termine">Termin wählen</a></div>
  <p class="small mb-0"><a class="link-arrow" href="#kosten">Alle Kosten {icon("arrow-right")}</a></p>
</aside>'''
        kopf = f'''<section class="kurs-b-kopf"><div class="wrap">{breadcrumb(teile)}<h1>{e(k["h1"])}</h1><p class="lead">{e(k["lead"])}</p></div></section>'''
        koerper = teil["ueberblick"] + teil["termine"] + teil["kosten"] + teil["ablauf"] + teil["voraussetzungen"] + teil["fragen"]
        return kopf + f'<div class="wrap kurs-b"><div class="kurs-b-text">{koerper}</div><div class="kurs-b-seite">{karte}</div></div>' + teil["verwandt"] + kontakt_band() + teil["leiste"]

    # C
    fakten = [("Dauer", k["dauer"]), ("Nächster Termin", termin_kurz(k)), (preis_label, preis_ab(k))]
    dl = "".join(f"<div><dt>{e(a)}</dt><dd>{b if a == preis_label else e(b)}</dd></div>" for a, b in fakten)
    kopf = f'''<section class="kurs-c-kopf">
  <div class="hero-bg">{bild(k["bild"], "100vw", eager=True)}</div>
  <div class="wrap kurs-c-text">{breadcrumb(teile)}<h1>{e(k["h1"])}</h1><p class="lead">{e(k["lead"])}</p></div>
</section>
<section class="kurs-c-band" aria-label="Eckdaten"><div class="wrap kurs-c-band-grid">
  <dl class="kurs-c-fakten">{dl}</dl>
  <div class="actions" id="hero-actions"><a class="btn btn-primary" href="#termine">Termin wählen</a>
  <a class="link-arrow" href="#kosten">Alle Kosten {icon("arrow-right")}</a></div>
</div></section>'''
    koerper = teil["anker"] + teil["ueberblick"] + teil["termine"] + teil["ablauf"] + teil["kosten"] + teil["voraussetzungen"] + teil["fragen"]
    return kopf + koerper + teil["verwandt"] + kontakt_band() + teil["leiste"]
