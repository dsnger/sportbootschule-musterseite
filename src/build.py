# -*- coding: utf-8 -*-
"""Baut die statische Muster-Website nach ../dist."""
import json
import os
import re
import shutil
import datetime as dt

from daten import (SCHULE, KURSE, SEMINARE, LERNMATERIAL, BEWERTUNGEN, TEAM, FAQ_ALLGEMEIN, FORMATE, STATUS,
                   PRUEF_STAND, euro, datum_kurz, datum_lang, zeitraum, kurs, BILDER, d)
from varianten import V
from rahmen import (BASE, ROOT_BASE, e, icon, bild, breadcrumb, ld_breadcrumb, org_ld, seite, rel, kurs_url, kurs_karte,
                    faq_html, faq_ld, cta_band, checklist, stars, status_html, naechster_termin, preis_ab, KAT_NAMEN,
                    LOGO_MARK)
import seiten_inhalt as S

HIER = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HIER, "..", "dist" + (f"-variante-{V['id']}" if V["id"] else ""))
FOTO = re.compile(r"/assets/img/[a-z-]+-\d+\.(?:avif|webp)$")
SEITEN = {}  # pfad -> html
HEUTE = dt.date(2026, 12, 5)


def ablegen(pfad, html):
    SEITEN[pfad] = html


# ---------------------------------------------------------------------------
# Angebotsseite (gleicher Aufbau für jedes Angebot)
# ---------------------------------------------------------------------------

def kursseite(k):
    url = kurs_url(k)
    elter = ("/toerns/", "Törns") if k["kat"] == "toern" else ("/kurse/", "Kurse")
    teile = [elter, (url, k["kurz"])]
    zukunft = sorted((t for t in k["termine"] if t["start"] >= HEUTE), key=lambda t: t["start"])
    nt = naechster_termin(k)
    buch_url = f"/buchen/?kurs={k['slug']}"

    fakten = [
        ("Dauer", k["dauer"]),
        ("Nächster Termin", f"{datum_kurz(nt['start'])}{nt['start'].year}" if nt else "auf Anfrage"),
        ("Mindestalter", f"{k['alter']} Jahre"),
    ]
    preis_label = "Kurspreis" if k["kat"] != "toern" else "Preis je Koje"
    kf = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in fakten)
    kf += f'<div class="kf-price"><dt>{preis_label}</dt><dd>{preis_ab(k)}</dd></div>'

    hero = f'''<section class="course-hero"><div class="wrap">
  {breadcrumb(teile)}
  <div class="course-hero-grid">
    <div>
      <h1>{e(k["h1"])}</h1>
      <p class="lead">{e(k["lead"])}</p>
      <dl class="keyfacts">{kf}</dl>
      <div class="actions" id="hero-actions">
        <a class="btn btn-primary" href="#termine">Termin wählen</a>
        <a class="link-arrow" href="#kosten">Alle Kosten ansehen {icon("arrow-right")}</a>
      </div>
    </div>
    <div class="hero-media">{bild(k["bild"], "(min-width: 960px) 540px, 100vw", eager=True)}</div>
  </div>
</div></section>'''

    anker = [("ueberblick", "Überblick"), ("ablauf", "Ablauf"), ("termine", "Termine"), ("kosten", "Kosten"),
             ("voraussetzungen", "Voraussetzungen"), ("fragen", "Fragen")]
    ankernav = '<nav class="anchor-nav" aria-label="Abschnitte dieser Seite"><div class="wrap"><ul>' + "".join(
        f'<li><a href="#{a}">{n}</a></li>' for a, n in anker) + "</ul></div></nav>"

    darf_titel = "Was Sie danach dürfen" if k["kat"] in ("fuehrerschein", "funk") else "Was Sie danach können"
    ueberblick = f'''<section class="section" id="ueberblick" aria-labelledby="h-ueberblick"><div class="wrap split">
  <div>
    <h2 id="h-ueberblick">{darf_titel}</h2>
    {checklist(k["darf"])}
    <h3 class="mt-6">Im Preis enthalten</h3>
    {checklist(k["enthalten"])}
  </div>
  <aside class="aside-card" aria-labelledby="h-beratung">
    <h2 id="h-beratung">Unsicher, ob der Kurs passt?</h2>
    <p>Der Kursfinder zeigt Ihnen in drei Fragen den passenden Schein. Oder Sie rufen uns kurz an.</p>
    <p class="mb-0"><a class="link-arrow" href="/kurse/kursfinder/">Kursfinder öffnen {icon("arrow-right")}</a></p>
    <p class="mb-0"><a class="link-arrow" href="tel:{SCHULE['telefon_href']}">{icon("phone")} {SCHULE['telefon']}</a></p>
  </aside>
</div></section>'''

    ablauf = '<ol class="steps steps--3">' + "".join(
        f"<li><h3>{e(t)}</h3><p>{e(x)}</p></li>" for t, x in k["ablauf"]) + "</ol>"
    ablauf_sec = f'''<section class="section section--surface" id="ablauf" aria-labelledby="h-ablauf"><div class="wrap">
  <div class="section-head"><h2 id="h-ablauf">So läuft {"der Törn" if k["kat"] == "toern" else "der Kurs"} ab</h2></div>
  {ablauf}
</div></section>'''

    # Termine
    rows = []
    preise = k.get("termin_preis", {})
    for t in zukunft:
        f = FORMATE[t["format"]]
        preis = preise.get(t["format"], k["preis"])
        if t["status"] == "voll":
            knopf = '<span class="small muted">Warteliste per E-Mail</span>'
        else:
            knopf = f'<a class="btn btn-secondary btn-small" href="/buchen/?kurs={k["slug"]}&amp;termin={t["id"]}" aria-label="{e(f["name"])} am {e(zeitraum(t["start"], t["ende"]))} buchen">Buchen</a>'
        rows.append(f'''<li class="date-row">
  <div class="date-main"><span class="date-when">{e(zeitraum(t["start"], t["ende"]))}</span>
  <span class="date-meta">{e(f["name"])}, {e(f["ort"])}. {e(f["zeit"])}</span></div>
  <div class="date-side"><span class="price small">{euro(preis)}</span>{status_html(t["status"])}{knopf}</div>
</li>''')
    if k["kat"] == "toern":
        termin_text = "Wählen Sie Ihren Törn. An- und Abreise sehen Sie bei jedem Termin."
    elif k["kat"] == "fuehrerschein" and k["slug"] != "sss":
        termin_text = "Hier wählen Sie Ihren Theorietermin. Die Fahrstunden legen Sie danach selbst im Online-Kalender fest."
    else:
        termin_text = "Wählen Sie Ihren Termin. Freie Plätze sehen Sie direkt in der Liste."
    termine_sec = f'''<section class="section" id="termine" aria-labelledby="h-termine"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-termine">Termine 2027</h2>
  <p>{termin_text}</p></div>
  <a class="link-arrow" href="/termine/">Alle Termine aller Kurse {icon("arrow-right")}</a></div>
  <ul class="dates">{"".join(rows)}</ul>
</div></section>'''

    # Kosten
    kz = [(f"{'Kursgebühr' if k['kat'] != 'toern' else 'Koje und Ausbildung'} ({k['kurz']})", euro(k["preis"]), "zahlen Sie an uns")]
    if k.get("pruefung"):
        kz.append(("Amtliche Prüfungsgebühr", euro(k["pruefung"]), "zahlen Sie am Prüfungstag an den Prüfungsausschuss"))
    gesamt = k["preis"] + (k.get("pruefung") or 0)
    zeilen = "".join(f'<tr><th scope="row">{e(a)}<br><span class="small muted">{e(c)}</span></th><td class="num">{b}</td></tr>' for a, b, c in kz)
    extras = "".join(f'<tr><th scope="row">{e(n)}<br><span class="small muted">freiwillig, bei der Buchung wählbar</span></th><td class="num">{euro(p)}</td></tr>' for n, p in k["extras"])
    arzt = ""
    if k.get("unterlagen"):
        arzt = '<p class="small muted mt-4">Das ärztliche Zeugnis rechnet Ihre Ärztin oder Ihr Arzt als Privatleistung ab. Passbild und Auszug aus dem Fahreignungsregister kommen je nach Fall dazu.</p>'
    hinweis = f'<p class="small muted">{e(k["pruefung_hinweis"])}. Gebühren der Prüfungsausschüsse, {PRUEF_STAND}.</p>' if k.get("pruefung") else f'<p class="small muted">{e(k["pruefung_hinweis"])}.</p>'
    kosten_sec = f'''<section class="section section--surface" id="kosten" aria-labelledby="h-kosten"><div class="wrap split">
  <div>
    <h2 id="h-kosten">Alle Kosten auf einen Blick</h2>
    <div class="table-wrap"><table>
      <caption class="visually-hidden">Kosten für {e(k["name"])}</caption>
      <thead><tr><th scope="col">Posten</th><th scope="col" class="num">Betrag</th></tr></thead>
      <tbody>{zeilen}</tbody>
      <tfoot><tr><th scope="row">Gesamt bis {"zum Schein" if k.get("pruefung") and k["kat"] in ("fuehrerschein", "funk") else "zum Abschluss"}</th><td class="num">{euro(gesamt)}</td></tr></tfoot>
    </table></div>
    {hinweis}{arzt}
  </div>
  <div>
    <h3>{"Extras" if k["extras"] else "Keine versteckten Kosten"}</h3>
    {('<div class="table-wrap"><table><caption class="visually-hidden">Freiwillige Extras</caption><thead><tr><th scope="col">Extra</th><th scope="col" class="num">Preis</th></tr></thead><tbody>' + extras + '</tbody></table></div>') if k["extras"] else '<p>Weitere Kosten fallen für diesen Kurs nicht an.</p>'}
    <p class="small muted mt-4">Alle Preise inklusive Mehrwertsteuer. {e(k.get("preis_hinweis", ""))}</p>
  </div>
</div></section>'''

    # Voraussetzungen
    vor = [f"Mindestalter {k['alter']} Jahre{' am Prüfungstag' if k['kat'] == 'fuehrerschein' else ''}"]
    if k.get("voraussetzung"):
        vor.append(f"Voraussetzung: {k['voraussetzung']}")
    if k.get("unterlagen"):
        vor += ["Ärztliches Zeugnis über Seh- und Hörvermögen, nicht älter als ein Jahr",
                "Ein aktuelles Passbild und ein gültiger Ausweis",
                "Ihr Autoführerschein oder ein Auszug aus dem Fahreignungsregister",
                "Unter 18 Jahren: Zustimmung der Eltern"]
    if k["kat"] in ("segeln",):
        vor.append("Schwimmen können" if k["slug"] != "jugend" else "Schwimmabzeichen Bronze (Freischwimmer)")
    if k["kat"] == "toern":
        vor += ([] if k["slug"] == "skippertraining" else ["Keine Vorkenntnisse nötig"]) + ["Schwimmen können", "Wetterfeste Kleidung, unsere Packliste hilft beim Packen"]
    vor_sec = f'''<section class="section" id="voraussetzungen" aria-labelledby="h-vor"><div class="wrap split">
  <div><h2 id="h-vor">Voraussetzungen und Unterlagen</h2>{checklist(vor)}
  {'<p><a class="link-arrow" href="/wissen/pruefung/">So läuft die Prüfung ab ' + icon("arrow-right") + '</a></p>' if k.get("unterlagen") else ""}</div>
  <div class="note">{icon("info")}<div><p><strong>Absagen und Umbuchen</strong></p><p>Bis 14 Tage vor Kursbeginn buchen Sie kostenlos um.{" Verpasste Theorie holen Sie in einem späteren Kurs ohne Aufpreis nach." if k["kat"] in ("fuehrerschein", "funk") else ""} Die Einzelheiten stehen in unseren <a href="/agb/">AGB</a>.</p></div></div>
</div></section>'''

    fragen_sec = f'''<section class="section section--surface" id="fragen" aria-labelledby="h-fragen"><div class="wrap">
  <div class="section-head"><h2 id="h-fragen">Häufige Fragen zu {e(k["kurz"])}</h2></div>
  {faq_html(k["faq"])}
</div></section>'''

    verw = [kurs(s) for s in k["verwandt"]]
    verw_sec = f'''<section class="section" aria-labelledby="h-verw"><div class="wrap">
  <div class="section-head"><h2 id="h-verw">Passt gut dazu</h2></div>
  <div class="grid grid-3">{"".join(kurs_karte(v) for v in verw)}</div>
</div></section>'''

    bar = f'''<div class="book-bar" id="book-bar" aria-hidden="true"><div><span class="bb-label">{e(k["kurz"])}</span><span class="price">{preis_ab(k)}</span></div>
<a class="btn btn-primary btn-small" href="#termine" tabindex="-1">Termin wählen</a></div>'''

    inhalt = hero + ankernav + ueberblick + ablauf_sec + termine_sec + kosten_sec + vor_sec + fragen_sec + verw_sec + cta_band() + bar
    if V["id"]:
        import layouts
        if V["id"] in ("b", "c"):
            termine_sec = re.sub(r'<ul class="dates">.*?</ul>', lambda m: layouts.termine_varianten(k, zukunft), termine_sec, count=1, flags=re.S)
        inhalt = layouts.kursseite(k, teile, {"anker": ankernav, "ueberblick": ueberblick, "ablauf": ablauf_sec, "termine": termine_sec,
                                              "kosten": kosten_sec, "voraussetzungen": vor_sec, "fragen": fragen_sec,
                                              "verwandt": verw_sec, "leiste": bar})

    instanzen = []
    for t in zukunft:
        f = FORMATE[t["format"]]
        online = "online" in t["format"]
        inst = {"@type": "CourseInstance", "courseMode": "online" if online else "onsite", "startDate": t["start"].isoformat(),
                "endDate": t["ende"].isoformat(),
                "location": {"@type": "VirtualLocation", "url": BASE + "kurse/"} if online else {"@type": "Place", "name": f["ort"], "address": {"@type": "PostalAddress", "addressLocality": "Heiligenhafen" if "Heiligenhafen" in f["ort"] else ("Palma" if "Palma" in f["ort"] else "Hamburg"), "addressCountry": "ES" if "Palma" in f["ort"] else "DE"}},
                "offers": {"@type": "Offer", "price": f'{preise.get(t["format"], k["preis"]):.2f}', "priceCurrency": "EUR",
                           "availability": "https://schema.org/SoldOut" if t["status"] == "voll" else "https://schema.org/InStock",
                           "url": BASE + f"buchen/?kurs={k['slug']}&termin={t['id']}", "category": "Paid"}}
        instanzen.append(inst)
    ld = org_ld()[:0] + [
        {"@type": "Course", "name": k["name"], "description": k["meta"], "url": BASE + url.lstrip("/"),
         "provider": {"@type": "Organization", "name": SCHULE["langname"], "sameAs": BASE},
         "image": BASE + f"assets/img/{k['bild']}-1200.webp",
         "offers": {"@type": "Offer", "price": f'{k["preis"]:.2f}', "priceCurrency": "EUR", "category": "Paid"},
         "hasCourseInstance": instanzen},
        ld_breadcrumb(teile), faq_ld(k["faq"])]
    ablegen(url, seite(url, k["titel"], k["meta"], inhalt, ld))


# ---------------------------------------------------------------------------

def alle_seiten():
    for k in KURSE:
        kursseite(k)
    for pfad, titel, meta, inhalt, ld in S.alle(HEUTE):
        ablegen(pfad, seite(pfad, titel, meta, inhalt, ld))


# ---------------------------------------------------------------------------
# Relative Links, Ausgabe, Sitemap
# ---------------------------------------------------------------------------

ATTR = re.compile(r'(href|src|action)="(/[^"]*)"')
SRCSET = re.compile(r'srcset="([^"]*)"')


SEC = re.compile(r'<section([^>]*)>(.*?)</section>', re.S)


def sektionen(html):
    """Abschnitte ohne eigene Überschrift werden zu div (HTML-Gliederung)."""
    def f(m):
        if re.search(r'<h[1-6]', re.sub(r'<(article|aside)\b.*?</\1>', '', m.group(2), flags=re.S)) or 'aria-label' in m.group(1):
            return m.group(0)
        return f'<div{m.group(1)}>{m.group(2)}</div>'
    return SEC.sub(f, html)


def relativ(html, pfad):
    if pfad == "/404.html":  # wird unter beliebigen Pfaden ausgeliefert: absolute Adressen
        rel_ = lambda u, _p: BASE + u.lstrip("/") if u.startswith("/") else u
    else:
        rel_ = rel

    if V["id"] and pfad != "/404.html":
        _rel = rel_
        rel_ = lambda u, p: ("../" + _rel(u, p)) if FOTO.search(u) else _rel(u, p)

    def a(m):
        return f'{m.group(1)}="{rel_(m.group(2), pfad)}"'

    def s(m):
        teile = []
        for part in m.group(1).split(","):
            part = part.strip()
            url, _, w = part.partition(" ")
            teile.append(f"{rel_(url, pfad)} {w}".strip())
        return 'srcset="' + ", ".join(teile) + '"'
    html = ATTR.sub(a, html)
    html = SRCSET.sub(s, html)
    return html


def marke(html):
    """Name und Domain der Variante; Fotos liegen für alle Varianten im Wurzelordner."""
    if not V["id"]:
        return html
    html = html.replace("Ankerlicht", V["name"]).replace("ankerlicht.example", V["domain"])
    for alt, neu in V.get("ersetzen", []):
        html = html.replace(alt, neu)
    html = re.sub(re.escape(BASE) + r"(assets/img/[a-z-]+-\d+\.(?:avif|webp))", ROOT_BASE + r"\1", html)
    return html


def markenbilder():
    """Fotos kommen aus dem Wurzelordner; das Favicon aus dem Zeichen der Variante."""
    if not V["id"]:
        return
    img = os.path.join(DIST, "assets", "img")
    for f in os.listdir(img):
        if FOTO.search("/assets/img/" + f):
            os.remove(os.path.join(img, f))
    css = os.path.join(DIST, "assets", "css")
    for f in os.listdir(css):
        if f.startswith("variante-") and f != V["css"]:
            os.remove(os.path.join(css, f))
    svg = V["logo"].replace(' aria-hidden="true" focusable="false"', "")
    with open(os.path.join(img, "favicon.svg"), "w") as fh:
        fh.write(svg)
    # PNG-Icons, og.jpg und die PDFs zum Herunterladen erzeugt danach werkzeuge/marke_varianten.mjs im Browser


def schreiben():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for pfad, html in SEITEN.items():
        html = marke(relativ(sektionen(html).replace('href="/buchen/?', 'rel="nofollow" href="/buchen/?'), pfad))
        ziel = os.path.join(DIST, pfad.lstrip("/"))
        if pfad.endswith("/"):
            ziel = os.path.join(ziel, "index.html")
        os.makedirs(os.path.dirname(ziel), exist_ok=True)
        with open(ziel, "w", encoding="utf-8") as fh:
            fh.write(html)
    shutil.copytree(os.path.join(HIER, "assets"), os.path.join(DIST, "assets"))
    markenbilder()
    for f in ([] if V["id"] else os.listdir(os.path.join(HIER, "statisch"))):
        src = os.path.join(HIER, "statisch", f)
        if os.path.isfile(src):
            shutil.copy(src, os.path.join(DIST, f))
    # Sitemap
    urls = sorted(p for p in SEITEN if p.endswith("/"))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in urls:
        if p.startswith("/buchen/"):
            continue
        sm.append(f"  <url><loc>{BASE}{p.lstrip('/')}</loc><lastmod>{HEUTE.isoformat()}</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(DIST, "sitemap.xml"), "w") as fh:
        fh.write("\n".join(sm) + "\n")
    if not V["id"]:
        with open(os.path.join(DIST, "robots.txt"), "w") as fh:
            fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\nSitemap: {BASE}variante-a/sitemap.xml\nSitemap: {BASE}variante-b/sitemap.xml\nSitemap: {BASE}variante-c/sitemap.xml\n")
    print(len(SEITEN), "Seiten geschrieben")


if __name__ == "__main__":
    alle_seiten()
    schreiben()
