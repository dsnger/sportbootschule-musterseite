# -*- coding: utf-8 -*-
"""Seitenrahmen und Bausteine: Kopf, Navigation, Fußzeile, Bilder, Karten."""
import html
import json
import posixpath

from daten import SCHULE, BILDER, BILD_GROESSEN, BILD_FORMAT, euro, KURSE, STATUS, FORMATE, datum_kurz, zeitraum
from icons import ICONS
from varianten import V

ROOT_BASE = "https://dsnger.github.io/sportbootschule-musterseite/"
BASE = ROOT_BASE + V["pfad"]
VERSION = "20261205-3"

NAV = [
    ("/kurse/", "Kurse"),
    ("/termine/", "Termine und Preise"),
    ("/toerns/", "Törns"),
    ("/wissen/", "Wissen"),
    ("/ueber-uns/", "Über uns"),
    ("/kontakt/", "Kontakt"),
]

KAT_NAMEN = {
    "fuehrerschein": "Führerscheine",
    "funk": "Funk und Pyro",
    "praxis": "Praxistraining",
    "segeln": "Segeln lernen",
    "toern": "Törns und Skippertraining",
}


def e(s):
    return html.escape(str(s), quote=True)


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


LOGO_MARK = V["logo"]


def kurs_url(k):
    return f"/toerns/{k['slug']}/" if k["kat"] == "toern" else f"/kurse/{k['slug']}/"


def rel(href, seite):
    """Wandelt einen Pfad ab Wurzel ("/kurse/") in einen relativen Link für die Seite um."""
    if not href.startswith("/") or href.startswith("//"):
        return href
    anker = ""
    if "#" in href:
        href, anker = href.split("#", 1)
        anker = "#" + anker
    query = ""
    if "?" in href:
        href, query = href.split("?", 1)
        query = "?" + query
    von = posixpath.dirname(seite.rstrip("/") + "/index.html") if seite.endswith("/") else posixpath.dirname(seite)
    ziel = href
    r = posixpath.relpath(ziel if ziel != "/" else "/", von or "/")
    if r == ".":
        r = "./"
    elif ziel.endswith("/") and not r.endswith("/"):
        r += "/"
    return r + query + anker


def bild(key, sizes, cls="", eager=False, alt=None):
    if alt is None:
        alt = BILDER[key][0]
    ws = BILD_GROESSEN[key]
    gross = ws[-1]
    hoehe = round(gross * BILD_FORMAT.get(key, 5 / 4 if key.startswith("team") else 3 / 4))
    avif = ", ".join(f"/assets/img/{key}-{w}.avif {w}w" for w in ws)
    webp = ", ".join(f"/assets/img/{key}-{w}.webp {w}w" for w in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
            f'<img{c} src="/assets/img/{key}-{ws[1] if len(ws) > 1 else ws[0]}.webp" srcset="{webp}" sizes="{sizes}" '
            f'width="{gross}" height="{hoehe}" alt="{e(alt)}" {load} decoding="async"></picture>')


def breadcrumb(teile):
    """teile: [(href, name), ...], letzter ohne Link."""
    lis = ['<li><a href="/">Startseite</a></li>']
    for i, (href, name) in enumerate(teile):
        if i == len(teile) - 1:
            lis.append(f'<li><span aria-current="page">{e(name)}</span></li>')
        else:
            lis.append(f'<li><a href="{href}">{e(name)}</a></li>')
    return f'<nav class="breadcrumb" aria-label="Brotkrumen"><ol>{"".join(lis)}</ol></nav>'


def ld_breadcrumb(teile):
    items = [{"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE}]
    for i, (href, name) in enumerate(teile, start=2):
        items.append({"@type": "ListItem", "position": i, "name": name, "item": BASE + href.lstrip("/")})
    return {"@type": "BreadcrumbList", "itemListElement": items}


def org_ld():
    t, pr = SCHULE["theorie"], SCHULE["praxis"]

    def ort(o, idx):
        return {
            "@type": ["EducationalOrganization", "LocalBusiness"],
            "@id": BASE + f"#standort-{idx}",
            "name": f"{SCHULE['langname']}, {o['name']}",
            "telephone": "+49 40 66969412",
            "email": SCHULE["email"],
            "url": BASE,
            "address": {"@type": "PostalAddress", "streetAddress": o["strasse"], "postalCode": o["plz"],
                        "addressLocality": o["ort"], "addressCountry": "DE"},
            "geo": {"@type": "GeoCoordinates", "latitude": o["geo"][0], "longitude": o["geo"][1]},
            "parentOrganization": {"@id": BASE + "#schule"},
        }
    return [
        {
            "@type": ["EducationalOrganization", "LocalBusiness"],
            "@id": BASE + "#schule",
            "name": SCHULE["langname"],
            "alternateName": "Ankerlicht Segelschule Hamburg",
            "url": BASE,
            "logo": BASE + "assets/img/logo-512.png",
            "image": BASE + "assets/img/hero-1200.webp",
            "description": "Segel- und Motorbootschule in Hamburg: Sportbootführerschein Binnen und See, SKS, Funk, Segelkurse, Kinderkurse und Törns auf der Ostsee.",
            "telephone": "+49 40 66969412",
            "email": SCHULE["email"],
            "foundingDate": str(SCHULE["seit"]),
            "priceRange": "79 € bis 1.090 €",
            "address": {"@type": "PostalAddress", "streetAddress": t["strasse"], "postalCode": t["plz"],
                        "addressLocality": t["ort"], "addressCountry": "DE"},
            "openingHoursSpecification": [
                {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday"], "opens": "15:00", "closes": "19:00"},
                {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "13:00"},
            ],
            "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.9", "reviewCount": SCHULE["bewertung"]["anzahl"], "bestRating": "5"},
            "memberOf": [{"@type": "Organization", "name": m} for m in SCHULE["mitglied"]],
            "department": [ort(t, 1), ort(pr, 2)],
        }
    ]


def json_ld(objs):
    data = {"@context": "https://schema.org", "@graph": objs}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"


def kopf(pfad, titel, meta, ld=None, extra_head=""):
    canonical = BASE + pfad.lstrip("/")
    if pfad.endswith(".html"):
        canonical = BASE + pfad.lstrip("/")
    ld_html = json_ld(ld) if ld else ""
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(meta)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="{e(SCHULE['langname'])}">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(meta)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}assets/img/og.jpg">
<meta name="theme-color" content="{V['theme']}">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
{"".join(f'<link rel="preload" href="/assets/fonts/{f}" as="font" type="font/woff2" crossorigin>' for f in V["fonts"][:2])}
<link rel="stylesheet" href="/assets/css/stil.css?v={VERSION}">{f'<link rel="stylesheet" href="/assets/css/{V["css"]}?v={VERSION}">' if V["css"] else ""}
<noscript><link rel="stylesheet" href="/assets/css/ohne-js.css?v={VERSION}"></noscript>
{extra_head}{ld_html}
</head>
'''


UNTERMENUE = {
    "/kurse/": {"alle": "Alle Kurse ansehen", "gruppen": [
        ("Führerscheine", [("/kurse/sbf-binnen-motor/", "SBF Binnen Motor"), ("/kurse/sbf-binnen-segel/", "SBF Binnen Segeln"), ("/kurse/sbf-see/", "SBF See"), ("/kurse/sbf-kombi/", "Kombi SBF See und Binnen"), ("/kurse/sks/", "SKS"), ("/kurse/sss/", "SSS")]),
        ("Funk und Praxis", [("/kurse/funk/", "Funk SRC und UBI"), ("/kurse/fkn/", "FKN Pyroschein"), ("/kurse/motorboot-praxis/", "Motorboot-Praxistraining"), ("/kurse/seminare/", "Seminare")]),
        ("Segeln und Gruppen", [("/kurse/segelgrundkurs/", "Grundkurs Segeln"), ("/kurse/jugend/", "Kinder- und Jugendsegeln"), ("/firmen-und-gruppen/", "Firmen und Gruppen"), ("/kurse/kursfinder/", "Kursfinder: Welcher Kurs passt?")]),
    ]},
    "/toerns/": {"alle": "Alle Törns ansehen", "gruppen": [
        (None, [("/toerns/toern-kurz/", "Kurztörn Ostsee"), ("/toerns/toern-ausbildung/", "Ausbildungstörn SKS"), ("/toerns/toern-urlaub/", "Urlaubstörns"), ("/toerns/skippertraining/", "Skippertraining")]),
    ]},
    "/wissen/": {"alle": "Alle Themen ansehen", "gruppen": [
        (None, [("/wissen/einstieg/", "Segeln lernen für Anfänger"), ("/wissen/fuehrerscheine/", "Führerscheine im Vergleich"), ("/wissen/pruefung/", "Die Prüfung"), ("/wissen/seemannsknoten/", "Seemannsknoten"), ("/wissen/faq/", "Häufige Fragen"), ("/wissen/downloads/", "Downloads")]),
    ]},
    "/ueber-uns/": {"alle": None, "gruppen": [
        (None, [("/ueber-uns/", "Die Schule"), ("/ueber-uns/#team", "Unser Team"), ("/bootsverleih/", "Bootsverleih"), ("/gutscheine/", "Gutscheine"), ("/lernmaterial/", "Lernmaterial")]),
    ]},
}


def header(pfad):
    def cur(href):
        return ' aria-current="page"' if href == pfad else ""

    def in_bereich(h):
        if pfad == h or (h != "/" and pfad.startswith(h)):
            return True
        return any(sh.split("#")[0] == pfad for _, l in UNTERMENUE.get(h, {}).get("gruppen", []) for sh, _ in l)

    def panel(h, n, sid, mobil=False):
        m = UNTERMENUE[h]
        spalten = []
        for gi, (gt, links) in enumerate(m["gruppen"]):
            gid = f"{sid}-g{gi}"
            kopf = f'<p class="nav-group" id="{gid}">{e(gt)}</p>' if gt else ""
            lab = f' aria-labelledby="{gid}"' if gt else ""
            spalten.append(f'<div>{kopf}<ul{lab}>' + "".join(f'<li><a href="{sh}"{cur(sh)}>{e(sn)}</a></li>' for sh, sn in links) + "</ul></div>")
        alle = f'<a class="nav-all" href="{h}"{cur(h)}>{e(m["alle"])} {icon("arrow-right")}</a>' if m["alle"] else ""
        breit = " nav-sub--wide" if len(m["gruppen"]) > 1 else ""
        return f'<div class="nav-sub{breit}" id="{sid}" hidden><div class="nav-cols">{"".join(spalten)}</div>{alle}</div>'

    nav, mob = [], []
    for i, (h, n) in enumerate(NAV):
        aktiv = in_bereich(h)
        if h in UNTERMENUE:
            kl = ' is-active' if aktiv else ''
            nav.append(f'<li class="has-sub"><button class="nav-toggle{kl}" type="button" aria-expanded="false" aria-controls="sub-{i}">{e(n)}{icon("chevron-down")}</button>{panel(h, n, f"sub-{i}")}</li>')
            mob.append(f'<li class="has-sub"><button class="mobile-toggle" type="button" aria-expanded="false" aria-controls="msub-{i}">{e(n)}{icon("chevron-down")}</button>{panel(h, n, f"msub-{i}", True)}</li>')
        else:
            kl = ' class="is-active"' if aktiv and h != pfad else ''
            nav.append(f'<li><a href="{h}"{cur(h)}{kl}>{e(n)}</a></li>')
            mob.append(f'<li><a href="{h}"{cur(h)}>{e(n)}</a></li>')
    if V["id"]:
        import layouts
        return layouts.header(pfad, cur, in_bereich, panel)
    nav = "".join(nav)
    marke = (f'<a class="brand" href="/">{LOGO_MARK}<span class="brand-text"><span class="brand-name">Ankerlicht</span>'
             f'<span class="brand-sub">Segel- und Motorbootschule Hamburg</span></span></a>')
    return f'''<body{f' class="v-{V["id"]}"' if V['id'] else ''}>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="site-header" id="kopf">
  <div class="wrap header-inner">
    {marke}
    <nav class="nav" aria-label="Hauptmenü"><ul class="nav-list">{nav}</ul></nav>
    {'<a class="btn btn-secondary btn-small header-cta" href="/buchen/" aria-current="page" data-fest>Kurs buchen</a>' if pfad == "/buchen/" else '<a class="btn btn-primary btn-small header-cta" href="/buchen/">Kurs buchen</a>'}
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobilmenue">{icon("menu")}<span>Menü</span></button>
  </div>
</header>
<div class="mobile-nav" id="mobilmenue" hidden role="dialog" aria-modal="true" aria-label="Menü">
  <div class="wrap mobile-nav-head">
    {marke.replace('class="brand"', 'class="brand" tabindex="-1" aria-hidden="true"')}
    <button class="menu-btn menu-close" type="button">{icon("x")}<span>Schließen</span></button>
  </div>
  <nav class="wrap" aria-label="Hauptmenü mobil"><ul class="mobile-nav-list">{"".join(mob)}</ul>
    <a class="btn btn-primary btn-block" href="/buchen/">Kurs buchen</a>
  </nav>
  <div class="mobile-nav-foot"><div class="wrap">
    <p><a href="tel:{SCHULE['telefon_href']}">{icon("phone", "")} {SCHULE['telefon']}</a></p>
    <p class="small muted mb-0">{e(SCHULE['theorie']['zeiten'])}</p>
  </div></div>
</div>
<main id="inhalt" tabindex="-1">
'''


def footer():
    if V["id"]:
        import layouts
        return layouts.footer().replace("{VERSION}", VERSION)
    t, pr = SCHULE["theorie"], SCHULE["praxis"]
    return f'''</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="/">{LOGO_MARK}<span class="brand-text"><span class="brand-name">Ankerlicht</span><span class="brand-sub">Segel- und Motorbootschule Hamburg</span></span></a>
        <p>Bootsführerscheine, Segelkurse und Törns seit {SCHULE['seit']}. Mitglied im Verband Deutscher Sportbootschulen (VDS) und vom DSV anerkannte Ausbildungsstätte.</p>
      </div>
      <div>
        <h2>Kurse</h2>
        <ul>
          <li><a href="/kurse/sbf-binnen-motor/">SBF Binnen Motor</a></li>
          <li><a href="/kurse/sbf-binnen-segel/">SBF Binnen Segeln</a></li>
          <li><a href="/kurse/sbf-see/">SBF See</a></li>
          <li><a href="/kurse/sks/">SKS</a></li>
          <li><a href="/kurse/funk/">Funk SRC und UBI</a></li>
          <li><a href="/kurse/segelgrundkurs/">Segeln lernen</a></li>
          <li><a href="/kurse/jugend/">Kinder und Jugend</a></li>
        </ul>
      </div>
      <div>
        <h2>Service</h2>
        <ul>
          <li><a href="/termine/">Termine und Preise</a></li>
          <li><a href="/gutscheine/">Gutscheine</a></li>
          <li><a href="/bootsverleih/">Bootsverleih</a></li>
          <li><a href="/lernmaterial/">Lernmaterial</a></li>
          <li><a href="/firmen-und-gruppen/">Firmen und Gruppen</a></li>
          <li><a href="/wissen/faq/">Häufige Fragen</a></li>
          <li><a href="/wissen/downloads/">Downloads</a></li>
        </ul>
      </div>
      <div>
        <h2>Kontakt</h2>
        <ul class="contact-list">
          <li>{icon("phone")}<a href="tel:{SCHULE['telefon_href']}">{SCHULE['telefon']}</a></li>
          <li>{icon("mail")}<a href="mailto:{SCHULE['email']}">{SCHULE['email']}</a></li>
          <li>{icon("map-pin")}<address>{e(t['name'])}<br>{e(t['strasse'])}, {t['plz']} {e(t['ort'])}</address></li>
          <li>{icon("map-pin")}<address>{e(pr['name'])}<br>{e(pr['strasse'])}, {pr['plz']} {e(pr['ort'])}</address></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p class="mb-0">© 2026 {e(SCHULE['langname'])}</p>
      <ul>
        <li><a href="/impressum/">Impressum</a></li>
        <li><a href="/datenschutz/">Datenschutz</a></li>
        <li><a href="/agb/">AGB</a></li>
        <li><a href="/widerruf/">Widerruf</a></li>
        <li><a href="/barrierefreiheit/">Barrierefreiheit</a></li>
      </ul>
    </div>
    <p class="fiction">Ankerlicht ist eine erfundene Musterschule. Namen, Adressen, Termine, Preise und Bewertungen sind frei erfunden, die Telefonnummer ist für Filmzwecke reserviert.</p>
  </div>
</footer>
<script src="/assets/js/seite.js?v={VERSION}" defer></script>
'''


def seite(pfad, titel, meta, inhalt, ld=None, extra_head="", extra_body=""):
    return kopf(pfad, titel, meta, ld, extra_head) + header(pfad) + inhalt + footer() + extra_body + "</body>\n</html>\n"


# --- Bausteine ---

def status_html(st):
    return f'<span class="status status--{st}">{STATUS[st]}</span>'


def naechster_termin(k):
    import datetime as dt
    heute = dt.date(2026, 12, 5)
    zuk = [t for t in k["termine"] if t["start"] >= heute and t["status"] != "voll"]
    return zuk[0] if zuk else None


def preis_ab(k):
    pre = "ab " if (k.get("preis_hinweis") and k["kat"] != "fuehrerschein") or k["slug"] in ("sks", "funk") else ""
    return pre + euro(k["preis"])


def kurs_karte(k, mit_bild=False, sizes="(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw", hl="h3"):
    nt = naechster_termin(k)
    termin = f"Nächster Termin: {datum_kurz(nt['start'])}{nt['start'].year}" if nt else "Termine auf Anfrage"
    media = f'<div class="card-media">{bild(k["bild"], sizes, alt="")}</div>' if mit_bild else ""
    return f'''<article class="card card-link course-card">
  {media}<{hl}><a href="{kurs_url(k)}">{e(k["kurz"] if k["kat"] == "fuehrerschein" else k["name"])}</a></{hl}>
  <p class="card-desc">{e(k["lead"])}</p>
  <ul class="facts">
    <li>{icon("clock")}<span>{e(k["dauer"])}</span></li>
    <li>{icon("calendar-days")}<span>{e(termin)}</span></li>
  </ul>
  <div class="price-row"><span class="price">{preis_ab(k)}</span><span class="link-arrow" aria-hidden="true">Details {icon("arrow-right")}</span></div>
</article>'''


def faq_html(liste):
    out = []
    for item in liste:
        q, a = item[0], item[1]
        link = item[2] if len(item) > 2 and item[2] else None
        mehr = f' <a href="{link}">Mehr dazu</a>' if link else ""
        out.append(f'<details><summary><span>{e(q)}</span>{icon("plus")}</summary><div class="faq-body"><p>{e(a)}{mehr}</p></div></details>')
    return '<div class="faq">' + "".join(out) + "</div>"


def faq_ld(liste):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q[0], "acceptedAnswer": {"@type": "Answer", "text": q[1]}} for q in liste]}


def cta_band(titel="Fragen zu Kurs oder Termin?", text="Wir beraten Sie gerne, auch zur Frage, welcher Schein zu Ihren Plänen passt."):
    if V["id"]:
        import layouts
        return layouts.kontakt_band()
    return f'''<section class="section section--tight" aria-labelledby="kontakt-band"><div class="wrap"><div class="cta-band">
  <div><h2 id="kontakt-band">{e(titel)}</h2><p>{e(text)} {e(SCHULE['theorie']['zeiten'])}.</p>
  <p class="contact-line"><a href="tel:{SCHULE['telefon_href']}">{icon("phone")}{SCHULE['telefon']}</a><a href="mailto:{SCHULE['email']}">{icon("mail")}{SCHULE['email']}</a><a href="{SCHULE['whatsapp_href']}" rel="noopener">{icon("message-circle")}WhatsApp</a></p></div>
  <a class="btn btn-secondary" href="/kontakt/">Nachricht schreiben</a>
</div></div></section>'''


def checklist(items):
    return '<ul class="checklist">' + "".join(f"<li>{icon('check')}<span>{e(i)}</span></li>" for i in items) + "</ul>"


def stars():
    return '<span class="stars" aria-hidden="true">' + icon("star") * 5 + "</span>"
