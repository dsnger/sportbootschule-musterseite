# -*- coding: utf-8 -*-
"""Alle Seiten außer den Angebotsseiten."""
import json
import datetime as dt

from daten import (SCHULE, KURSE, SEMINARE, LERNMATERIAL, BEWERTUNGEN, TEAM, FAQ_ALLGEMEIN, FORMATE, STATUS,
                   PRUEF_STAND, euro, datum_kurz, datum_lang, zeitraum, kurs, BILDER, MON, d)
from rahmen import (BASE, e, icon, bild, breadcrumb, ld_breadcrumb, org_ld, kurs_url, kurs_karte, faq_html, faq_ld,
                    cta_band, checklist, stars, status_html, naechster_termin, preis_ab, KAT_NAMEN)
from varianten import V, text

T = SCHULE["theorie"]
P = SCHULE["praxis"]


def page_head(teile, h1, lead, extra=""):
    if V["id"]:
        import layouts
        return layouts.page_head(teile, h1, lead, extra)
    return f'''<section class="page-head"><div class="wrap">{breadcrumb(teile)}<h1>{e(h1)}</h1><p class="lead">{lead}</p>{extra}</div></section>'''


def quotes():
    b = SCHULE["bewertung"]
    items = "".join(f'<figure class="quote"><blockquote><p>„{e(t)}“</p></blockquote><figcaption><strong>{e(n)}</strong>{e(k)}</figcaption></figure>' for t, n, k in BEWERTUNGEN)
    return f'''<div class="section-head section-head--row"><div><h2 id="h-stimmen">{e(text("stimmen", "Das sagen Teilnehmende"))}</h2>
<p class="rating-summary"><span class="rating-big">{b["schnitt"]}</span>{stars()}<span>von 5 Sternen aus {b["anzahl"]} Bewertungen bei Google, Stand Dezember 2026</span></p></div></div>
<div class="quotes">{items}</div>'''


def flaechen_wechseln(html):
    """Abschnitte nach dem Hero wechseln zwischen weiß und Fläche, egal in welcher Reihenfolge."""
    import re
    teile = re.split(r'(<section class="section[^"]*")', html)
    out, n = [teile[0]], 0
    for i in range(1, len(teile), 2):
        tag = teile[i]
        if "kennzahlen-sec" in tag:
            out.append(tag)
        else:
            klassen = [c for c in tag[len('<section class="'):-1].split() if c != "section--surface"]
            if n % 2 == 0:
                klassen.append("section--surface")
            n += 1
            out.append('<section class="' + " ".join(klassen) + '"')
        out.append(teile[i + 1])
    return "".join(out)


# ---------------------------------------------------------------------------
def startseite(heute):
    if V["id"]:
        import layouts
        ld = org_ld() + [{"@type": "WebSite", "name": SCHULE["langname"], "url": BASE, "inLanguage": "de-DE"}, faq_ld(FAQ_ALLGEMEIN[:5])]
        return ("/", "Bootsführerschein und Segelkurse in Hamburg | Ankerlicht",
                "Sportbootführerschein Binnen und See, Segelschein, SKS und Törns in Hamburg. Theorie live online oder vor Ort, Praxis an der Dove-Elbe. 4,9 Sterne bei Google.",
                layouts.startseite(), ld)
    top = [kurs(s) for s in ("sbf-binnen-motor", "sbf-see", "sks")]
    b = SCHULE["bewertung"]
    trust = f'''<ul class="trust">
      <li>{stars()}<span>{b["schnitt"]} von 5 aus {b["anzahl"]} Google-Bewertungen</span></li>
      <li>{icon("badge-check")}<span>VDS-Mitglied und DSV-anerkannt</span></li>
      <li>{icon("anchor")}<span>Ausbildung seit {SCHULE["seit"]}</span></li>
    </ul>''' if V["trust"] else ""
    h1 = text("h1", "Bootsführerschein und Segelkurse in Hamburg")
    lead = text("lead", "Theorie live online oder im Schulungsraum. Praxis an der Dove-Elbe und auf der Ostsee.")
    eyebrow = f'<p class="eyebrow">{e(V["texte"]["eyebrow"])}</p>' if V["texte"].get("eyebrow") else ""
    aktionen = f'''<div class="actions">
      <a class="btn btn-primary" href="/kurse/kursfinder/">Passenden Kurs finden</a>
      <a class="link-arrow" href="/termine/">Alle Termine und Preise {icon("arrow-right")}</a>
    </div>'''
    if V["hero"] == "mittig":
        hero = f'''<section class="hero hero--mittig"><div class="wrap">
  <div class="hero-text">{eyebrow}<h1>{e(h1)}</h1><p class="lead">{e(lead)}</p>{aktionen}{trust}</div>
  <div class="hero-media hero-media--pano">{bild("hafen-pano", "(min-width: 1264px) 1200px, 100vw", eager=True)}</div>
</div></section>'''
    elif V["hero"] == "vollbild":
        hero = f'''<section class="hero hero--vollbild">
  <div class="hero-bg">{bild("yacht-breit", "100vw", eager=True)}</div>
  <div class="wrap hero-text">{eyebrow}<h1>{e(h1)}</h1><p class="lead">{e(lead)}</p>{aktionen}{trust}</div>
</section>'''
    else:
        hero = f'''<section class="hero"><div class="wrap hero-grid">
  <div>
    {eyebrow}<h1>{e(h1)}</h1>
    <p class="lead">{e(lead)}</p>
    {aktionen}
    {trust}
  </div>
  <div class="hero-media">{bild(V["hero_bild"], "(min-width: 960px) 560px, 100vw", eager=True)}</div>
</div></section>'''

    kennzahlen = f'''<section class="section section--tight kennzahlen-sec" aria-labelledby="h-zahlen"><div class="wrap">
  <h2 id="h-zahlen" class="visually-hidden">Die Schule in Zahlen</h2>
  <dl class="kennzahlen">
    <div><dt>Ausbildung seit</dt><dd>{SCHULE["seit"]}</dd></div>
    <div><dt>Scheine bestanden</dt><dd>über 6.000</dd></div>
    <div><dt>Google-Bewertung</dt><dd>{b["schnitt"]} von 5</dd></div>
    <div><dt>Prüfungen im Haus</dt><dd>März bis Oktober</dd></div>
  </dl>
</div></section>'''

    if V["kurse"] == "zeilen":
        kursauswahl = '<div class="compare-list">' + "".join(vergleich_zeile(k) for k in top) + "</div>"
    elif V["kurse"] == "bildkarten":
        kursauswahl = '<div class="grid grid-3">' + "".join(kurs_karte(k, mit_bild=True) for k in top) + "</div>"
    else:
        kursauswahl = '<div class="grid grid-3">' + "".join(kurs_karte(k) for k in top) + "</div>"
    kurse_sec = f'''<section class="section section--surface" aria-labelledby="h-kurse"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-kurse">{e(text("kurse", "Beliebte Kurse"))}</h2>
  <p>Jeder Theoriekurs läuft am Wochenende, an Abenden oder live online. Die Praxis buchen Sie danach flexibel im Online-Kalender.</p></div>
  <a class="link-arrow" href="/kurse/">Alle 15 Kurse vergleichen {icon("arrow-right")}</a></div>
  {kursauswahl}
</div></section>'''

    weg = f'''<section class="section" aria-labelledby="h-weg"><div class="wrap">
  <div class="section-head"><h2 id="h-weg">{e(text("weg", "In vier Schritten zum Bootsführerschein"))}</h2>
  <p>Nach sechs bis acht Wochen halten die meisten ihren Schein in der Hand.</p></div>
  <ol class="steps steps--4">
    <li><h3>Kurs wählen</h3><p>Sie buchen online einen Theorietermin. Der Kursfinder hilft bei der Wahl des Scheins.</p></li>
    <li><h3>Theorie lernen</h3><p>Sie lernen im Schulungsraum oder live online, dazu mit der Lern-App unterwegs.</p></li>
    <li><h3>Praxis fahren</h3><p>Ihre Fahrstunden legen Sie selbst im Online-Kalender fest, auch abends und am Wochenende.</p></li>
    <li><h3>Prüfung ablegen</h3><p>Wir melden Sie an und prüfen vorher Ihre Unterlagen. Die Prüfung findet bei uns statt.</p></li>
  </ol>
</div></section>'''

    warum = f'''<section class="section section--surface" aria-labelledby="h-warum"><div class="wrap media-text">
  <div class="media">{bild("crew", "(min-width: 900px) 560px, 100vw")}</div>
  <div>
    <h2 id="h-warum">{e(text("warum", "Warum Teilnehmende bei uns lernen"))}</h2>
    <ul class="features features--1">
      <li><div class="feature-icon">{icon("laptop")}</div><h3>Theorie, wie es in Ihren Alltag passt</h3><p>Jeden Kurs bieten wir als Wochenendkurs, als Abendkurs und live online an. Verpasste Abende holen Sie kostenlos nach.</p></li>
      <li><div class="feature-icon">{icon("users")}</div><h3>Höchstens drei Personen an Bord</h3><p>Beim Segeln sitzen Sie mit höchstens zwei anderen im Boot, die Fahrstunden fahren Sie einzeln. So steuern Sie die meiste Zeit selbst.</p></li>
      <li><div class="feature-icon">{icon("calendar-check")}</div><h3>Prüfung im eigenen Haus</h3><p>Von März bis Oktober prüft der Prüfungsausschuss jeden Monat bei uns. Sie fahren die Prüfung auf der Strecke, auf der Sie geübt haben.</p></li>
    </ul>
  </div>
</div></section>'''

    toern_sec = f'''<section class="section" aria-labelledby="h-toerns"><div class="wrap media-text">
  <div class="media">{bild(kurs("toern-kurz")["bild"], "(min-width: 900px) 560px, 100vw")}</div>
  <div><h2 id="h-toerns">{e(text("toerns", "Mitsegeln auf Ostsee und Mittelmeer"))}</h2>
  <p>Auf unseren Törns segeln Sie mit Skipper. Sie sammeln Seemeilen für den SKS oder genießen Urlaub an Bord.</p>
  <p>Den Kurztörn ab Heiligenhafen segeln Sie ohne Vorkenntnisse, ab {euro(kurs("toern-kurz")["preis"])}.</p>
  <p class="mb-0"><a class="link-arrow" href="/toerns/">Törns ansehen {icon("arrow-right")}</a></p></div>
</div></section>'''

    stimmen = f'''<section class="section section--surface" aria-labelledby="h-stimmen"><div class="wrap">{quotes()}</div></section>'''

    team = "".join(f'''<li><div class="team-photo">{bild(bildkey, "(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw")}</div>
<h3>{e(n)}</h3><p class="role">{e(r)}</p></li>''' for n, bildkey, r, t, q in TEAM)
    team_sec = f'''<section class="section" aria-labelledby="h-team"><div class="wrap">
  <div class="section-head section-head--row"><div><h2 id="h-team">{e(text("team", "Ihre Ausbilderinnen und Ausbilder"))}</h2>
  <p>Ein festes Team aus acht Lehrkräften, alle mit eigener Erfahrung auf Binnengewässern und auf See.</p></div>
  <a class="link-arrow" href="/ueber-uns/#team">Das ganze Team {icon("arrow-right")}</a></div>
  <ul class="team team--auto">{team}</ul>
</div></section>'''

    fragen = f'''<section class="section section--surface" aria-labelledby="h-faq"><div class="wrap wrap--narrow">
  <div class="section-head section-head--row"><div><h2 id="h-faq">Häufige Fragen</h2></div>
  <a class="link-arrow" href="/wissen/faq/">Alle Fragen und Antworten {icon("arrow-right")}</a></div>
  {faq_html(FAQ_ALLGEMEIN[:5])}
</div></section>'''

    orte = f'''<section class="section" aria-labelledby="h-orte"><div class="wrap">
  <div class="section-head"><h2 id="h-orte">Zwei Standorte in Hamburg</h2></div>
  <div class="grid grid-2">
    <div class="card"><h3>{e(T["name"])}</h3><p class="muted">Theorie, Büro und Prüfungen</p>
      <address>{e(T["strasse"])}<br>{T["plz"]} {e(T["ort"])}</address><p class="mt-4 mb-0">{e(T["zeiten"])}. 5 Minuten zu Fuß vom S-Bahnhof Altona.</p></div>
    <div class="card"><h3>{e(P["name"])}</h3><p class="muted">Segel- und Motorbootpraxis, Bootsverleih</p>
      <address>{e(P["strasse"])}<br>{P["plz"]} {e(P["ort"])}</address><p class="mt-4 mb-0">{e(P["zeiten"])}. Kostenlose Parkplätze direkt am Bootshaus.</p></div>
  </div>
  <p class="mt-5"><a class="link-arrow" href="/kontakt/">Anfahrt und Kontakt {icon("arrow-right")}</a></p>
</div></section>'''

    bausteine = {"hero": hero, "kennzahlen": kennzahlen, "kurse": kurse_sec, "weg": weg, "warum": warum, "toerns": toern_sec,
                 "stimmen": stimmen, "team": team_sec, "fragen": fragen, "orte": orte}
    inhalt = flaechen_wechseln("".join(bausteine[n] for n in V["reihenfolge"])) + cta_band()
    ld = org_ld() + [{"@type": "WebSite", "name": SCHULE["langname"], "url": BASE, "inLanguage": "de-DE"}, faq_ld(FAQ_ALLGEMEIN[:5])]
    return ("/", "Bootsführerschein und Segelkurse in Hamburg | Ankerlicht",
            "Sportbootführerschein Binnen und See, Segelschein, SKS und Törns in Hamburg. Theorie live online oder vor Ort, Praxis an der Dove-Elbe. 4,9 Sterne bei Google.",
            inhalt, ld)


# ---------------------------------------------------------------------------
def vergleich_zeile(k):
    nt = naechster_termin(k)
    termin = f"{datum_kurz(nt['start'])}{nt['start'].year}" if nt else "auf Anfrage"
    vor = k.get("voraussetzung") or "keine"
    return f'''<article class="compare-row card-link">
  <div class="cmp-main"><h3><a href="{kurs_url(k)}">{e(k["name"])}</a></h3><p class="small muted">{e(k["lead"])}</p></div>
  <dl class="cmp-facts">
    <div><dt>Dauer</dt><dd>{e(k["dauer"])}</dd></div>
    <div><dt>Voraussetzung</dt><dd>{e(vor)}, ab {k["alter"]} Jahren</dd></div>
    <div><dt>Nächster Termin</dt><dd>{e(termin)}</dd></div>
  </dl>
  <div class="cmp-price"><span class="price">{preis_ab(k)}</span><span class="link-arrow" aria-hidden="true">Details {icon("arrow-right")}</span></div>
</article>'''


def kurse_uebersicht(heute):
    gruppen = [("fuehrerschein", "Führerscheine für Motorboot und Segelyacht", "Amtliche Sportbootführerscheine von Binnen bis Küste."),
               ("funk", "Funk und Seenotsignale", "Funkzeugnisse und Pyroschein, oft Pflicht für Charter."),
               ("segeln", "Segeln lernen ohne Prüfung", "Für Einsteiger, Kinder und Jugendliche."),
               ("praxis", "Praxistraining", "Für alle mit Schein, die sicherer werden möchten."),
               ("toern", "Törns und Skippertraining", "Mitsegeln auf Ostsee und Mittelmeer.")]
    chips = '<ul class="chips" aria-label="Springe zu">' + "".join(f'<li><a href="#{k}">{e(KAT_NAMEN[k])}</a></li>' for k, _, _ in gruppen) + '<li><a href="/kurse/seminare/">Seminare</a></li></ul>'
    secs = []
    for i, (kat, titel, text) in enumerate(gruppen):
        ks = [k for k in KURSE if k["kat"] == kat]
        surf = " section--surface" if i % 2 == 0 else ""
        secs.append(f'''<section class="section{surf}" id="{kat}" aria-labelledby="h-{kat}"><div class="wrap">
  <div class="section-head"><h2 id="h-{kat}">{e(titel)}</h2><p>{e(text)}</p></div>
  <div class="compare-list">{"".join(vergleich_zeile(k) for k in ks)}</div>
</div></section>''')
    sem = f'''<section class="section" aria-labelledby="h-sem"><div class="wrap media-text">
  <div class="media">{bild("seekarte", "(min-width: 900px) 560px, 100vw")}</div>
  <div><h2 id="h-sem">Seminare für Skipper</h2><p>Wetterkunde, Bootsmotor, Erste Hilfe, Schleusen und Spinnaker: Hier vertiefen Sie Ihr Wissen an einem Tag.</p>
  <p><a class="link-arrow" href="/kurse/seminare/">Alle Seminare ab 89 € {icon("arrow-right")}</a></p></div>
</div></section>'''
    head = page_head([("/kurse/", "Kurse")], "Kurse und Führerscheine in Hamburg",
                     "Vom ersten Segeltag bis zum Sportseeschifferschein. Sie wissen noch nicht, welcher Schein passt? Der <a href=\"/kurse/kursfinder/\">Kursfinder</a> zeigt es Ihnen in drei Fragen.", chips)
    inhalt = head + "".join(secs) + sem + cta_band()
    if V["id"]:
        import layouts
        inhalt = layouts.kurse_uebersicht(sem)
    ld = [ld_breadcrumb([("/kurse/", "Kurse")]),
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + kurs_url(k).lstrip("/"), "name": k["name"]} for i, k in enumerate(KURSE)]}]
    return ("/kurse/", "Kurse: Bootsführerschein und Segeln Hamburg | Ankerlicht",
            "Alle Kurse in Hamburg: SBF Binnen und See, SKS, SSS, Funk, Pyroschein, Segelkurse für Einsteiger und Kinder, Praxistraining und Törns.",
            inhalt, ld)


# ---------------------------------------------------------------------------
def kursfinder(heute):
    def frage(name, legend, opts):
        o = "".join(f'<label class="choice"><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}><span><span class="choice-title">{e(t)}</span><span class="choice-meta">{e(m)}</span></span><span></span></label>' for i, (v, t, m) in enumerate(opts))
        return f'<fieldset class="field"><legend><h2 class="h3 m-0">{e(legend)}</h2></legend><div class="choice-list">{o}</div></fieldset>'
    f1 = frage("was", "1. Was möchten Sie fahren?", [("motor", "Motorboot", "Zum Beispiel Mietboote auf der Elbe oder Charter im Urlaub"), ("segel", "Segelboot oder Yacht", "Jolle auf dem See oder Yacht auf dem Meer"), ("beides", "Beides", "Motor und Segel"), ("probieren", "Erst mal ausprobieren", "Ohne Prüfung und ohne Vorkenntnisse")])
    f2 = frage("wo", "2. Wo möchten Sie fahren?", [("binnen", "Flüsse, Kanäle und Seen", "Zum Beispiel Elbe, Alster, Havel, Müritz"), ("see", "Küste und Meer", "Nord- und Ostsee, Charter im Mittelmeer"), ("beides", "Überall", "Binnen und auf See")])
    f3 = frage("schein", "3. Welchen Schein haben Sie schon?", [("keiner", "Noch keinen", ""), ("binnen", "SBF Binnen", ""), ("see", "SBF See", ""), ("sks", "SKS oder höher", "")])
    kurse_json = {k["slug"]: {"name": k["name"], "url": kurs_url(k), "preis": preis_ab(k), "lead": k["lead"], "dauer": k["dauer"]} for k in KURSE}
    inhalt = page_head([("/kurse/", "Kurse"), ("/kurse/kursfinder/", "Kursfinder")], "Welcher Kurs passt zu mir?",
                       "Drei Fragen, und Sie sehen den passenden Kurs mit Preis und Terminen.") + f'''
<section class="section section--tight" aria-label="Kursfinder"><div class="wrap finder">
  <form class="form" id="finder" novalidate>{f1}{f2}{f3}
  <noscript><p class="note">{icon("info")}<span>Der Kursfinder braucht JavaScript. Alle Kurse finden Sie auch in der <a href="/kurse/">Kursübersicht</a>.</span></p></noscript></form>
  <div class="finder-result" id="finder-result" aria-live="polite">
    <p class="small muted mb-0">Unsere Empfehlung</p>
    <h2 id="fr-name">Sportbootführerschein Binnen unter Motor</h2>
    <p id="fr-why">Für Motorboote auf Flüssen und Seen in ganz Deutschland.</p>
    <p class="price" id="fr-preis">349 €</p>
    <p class="small muted" id="fr-dauer"></p>
    <p><a class="btn btn-primary btn-block" id="fr-link" href="/kurse/sbf-binnen-motor/#termine">Termine ansehen</a></p>
    <p class="small mb-0" id="fr-alt"></p>
  </div>
</div></section>
<script type="application/json" id="finder-daten">{json.dumps(kurse_json, ensure_ascii=False)}</script>''' + cta_band("Lieber persönlich beraten lassen?", "Wir finden mit Ihnen den passenden Schein.")
    return ("/kurse/kursfinder/", "Kursfinder: Welcher Bootsführerschein passt? | Ankerlicht",
            "Motorboot oder Segeln, Binnen oder See: Drei Fragen, und der Kursfinder zeigt Ihnen den passenden Sportbootführerschein mit Preis und Terminen.",
            inhalt, [ld_breadcrumb([("/kurse/", "Kurse"), ("/kurse/kursfinder/", "Kursfinder")])])


# ---------------------------------------------------------------------------
def seminare(heute):
    karten = []
    for s in SEMINARE:
        f = FORMATE[s["fmt"]]
        termine = "".join(f'<li class="date-row"><div class="date-main"><span class="date-when">{datum_kurz(d(t))}{d(t).year}</span><span class="date-meta">{e(f["ort"])}, {e(f["zeit"])}</span></div><div class="date-side">{status_html(st)}<a class="btn btn-secondary btn-small" href="/buchen/?kurs=seminar-{s["slug"]}&amp;termin={t}" aria-label="{e(s["name"])} am {datum_kurz(d(t))}{d(t).year} buchen">Buchen</a></div></li>' for t, st in s["termine"])
        karten.append(f'''<article class="card" id="{s["slug"]}"><h2 class="h3">{e(s["name"])}</h2>
<p>{e(s["text"])}</p>
<ul class="facts-list"><li>{icon("clock")} {e(s["dauer"])}</li></ul>
<p class="price">{euro(s["preis"])}</p>
<ul class="dates">{termine}</ul></article>''')
    inhalt = page_head([("/kurse/", "Kurse"), ("/kurse/seminare/", "Seminare")], "Seminare für Skipper und Bootsfahrer",
                       "Tagesseminare für alle, die nach dem Schein mehr wissen möchten. Jedes Seminar steht für sich, Vorkenntnisse aus dem SBF reichen.") + f'''
<div class="section section--tight"><div class="wrap"><div class="grid grid-2">{"".join(karten)}</div></div></div>''' + cta_band()
    ld = [ld_breadcrumb([("/kurse/", "Kurse"), ("/kurse/seminare/", "Seminare")])] + [
        {"@type": "Course", "name": s["name"], "description": s["text"], "provider": {"@type": "Organization", "name": SCHULE["langname"], "sameAs": BASE},
         "offers": {"@type": "Offer", "price": f'{s["preis"]:.2f}', "priceCurrency": "EUR", "category": "Paid"},
         "hasCourseInstance": [{"@type": "CourseInstance", "courseMode": "onsite", "startDate": t, "location": {"@type": "Place", "name": FORMATE[s["fmt"]]["ort"], "address": {"@type": "PostalAddress", "addressLocality": "Hamburg", "addressCountry": "DE"}}} for t, st in s["termine"]]}
        for s in SEMINARE]
    return ("/kurse/seminare/", "Seminare: Wetter, Motor, Erste Hilfe an Bord | Ankerlicht",
            "Tagesseminare in Hamburg: Wetterkunde, Bootsmotor und Elektrik, Erste Hilfe an Bord, Schleusen und Spinnaker. Ab 89 € pro Person.",
            inhalt, ld)


# ---------------------------------------------------------------------------
def termine_seite(heute):
    eintraege = []
    for k in KURSE:
        for t in k["termine"]:
            if t["start"] < heute:
                continue
            preis = k.get("termin_preis", {}).get(t["format"], k["preis"])
            eintraege.append((t["start"], k["name"], k["kat"], FORMATE[t["format"]], t, preis, k["slug"], kurs_url(k)))
    for s in SEMINARE:
        for tt, st in s["termine"]:
            dd = d(tt)
            eintraege.append((dd, s["name"], "seminar", FORMATE[s["fmt"]], {"id": tt, "start": dd, "ende": dd, "status": st}, s["preis"], "seminar-" + s["slug"], "/kurse/seminare/#" + s["slug"]))
    eintraege.sort(key=lambda x: (x[0], x[1]))
    kats = {"fuehrerschein": "Führerscheine", "funk": "Funk und Pyro", "segeln": "Segeln lernen", "praxis": "Praxistraining", "toern": "Törns", "seminar": "Seminare"}
    rows = []
    for start, name, kat, f, t, preis, slug, url in eintraege:
        knopf = f'<a class="btn btn-secondary btn-small" href="/buchen/?kurs={slug}&amp;termin={t["id"]}" aria-label="{e(name)} am {e(zeitraum(t["start"], t["ende"]))} buchen">Buchen</a>' if t["status"] != "voll" else '<span class="small muted">Warteliste</span>'
        rows.append((start.month, f'''<li class="date-row" data-kat="{kat}" data-monat="{start.month}">
<div class="date-main"><span class="date-when">{e(zeitraum(t["start"], t["ende"]))}</span><a href="{url}"><strong>{e(name)}</strong></a><span class="date-meta">{e(f["name"])}, {e(f["ort"])}</span></div>
<div class="date-side"><span class="price small">{euro(preis)}</span>{status_html(t["status"])}{knopf}</div></li>'''))
    monate = sorted({x[0].month for x in eintraege})
    filter_html = f'''<form class="filters" id="termin-filter" aria-controls="terminliste">
  <div class="field"><label for="f-kat">Kursart</label><select id="f-kat"><option value="">Alle Kursarten</option>{"".join(f'<option value="{k}">{v}</option>' for k, v in kats.items())}</select></div>
  <div class="field"><label for="f-monat">Monat</label><select id="f-monat"><option value="">Alle Monate</option>{"".join(f'<option value="{m}">{MON[m-1]} 2027</option>' for m in monate)}</select></div>
  <button type="reset" class="btn btn-secondary">Filter zurücksetzen</button>
</form>'''
    # Preistabelle
    pz = []
    for k in KURSE:
        pr = k.get("pruefung")
        ges = k["preis"] + (pr or 0)
        pz.append(f'<tr><th scope="row"><a href="{kurs_url(k)}">{e(k["kurz"])}</a></th><td class="num">{preis_ab(k)}</td><td class="num">{euro(pr) if pr else "keine"}</td><td class="num">{euro(ges) if pr else "&ndash;"}</td></tr>')
    preise = f'''<section class="section section--surface" id="preise" aria-labelledby="h-preise"><div class="wrap">
  <div class="section-head"><h2 id="h-preise">Preise im Überblick</h2><p>Kursgebühr und amtliche Prüfungsgebühr, inklusive Mehrwertsteuer. Prüfungsgebühren der Prüfungsausschüsse, {PRUEF_STAND}.</p></div>
  <div class="table-wrap"><table><caption class="visually-hidden">Kurspreise und Prüfungsgebühren</caption>
  <thead><tr><th scope="col">Kurs</th><th scope="col" class="num">Kursgebühr</th><th scope="col" class="num">Prüfungsgebühr</th><th scope="col" class="num">Gesamt</th></tr></thead>
  <tbody>{"".join(pz)}</tbody></table></div>
  <p class="small muted mt-4">SSS: Die Prüfungsgebühr hängt von den Prüfungsteilen ab. Wir nennen sie Ihnen vor der Anmeldung. Seminare kosten 89 € bis 159 €, <a href="/kurse/seminare/">alle Seminare</a>.</p>
</div></section>'''
    inhalt = page_head([("/termine/", "Termine und Preise")], "Termine und Preise 2027",
                       "Alle Kurs-, Seminar- und Törntermine der Saison 2027. Filtern Sie nach Kursart oder Monat und buchen Sie direkt.") + f'''
<section class="section section--tight" aria-labelledby="h-liste"><div class="wrap">
  <h2 id="h-liste" class="visually-hidden">Terminliste</h2>
  {filter_html}
  <p class="result-count" id="termin-count" aria-live="polite">{len(rows)} Termine</p>
  <div id="terminliste">{"".join(f'<div class="month-group" data-monat="{m}"><h3 class="month-head">{MON[m-1]} 2027</h3><ul class="dates">{"".join(r for mm, r in rows if mm == m)}</ul></div>' for m in monate)}</div>
  <p class="mt-5 small muted" id="termin-leer" hidden>Für diese Auswahl gibt es keine Termine. Wählen Sie einen anderen Monat oder alle Kursarten.</p>
</div></section>''' + preise + cta_band("Kein passender Termin dabei?", "Für Gruppen ab vier Personen planen wir eigene Termine.")
    return ("/termine/", "Termine und Preise 2027 für Hamburg | Ankerlicht",
            "Alle Termine 2027 für SBF Binnen, SBF See, SKS, Funk, Segelkurse, Seminare und Törns in Hamburg, mit Kurspreis und amtlicher Prüfungsgebühr.",
            inhalt, [ld_breadcrumb([("/termine/", "Termine und Preise")])])


# ---------------------------------------------------------------------------
def toerns(heute):
    ks = [k for k in KURSE if k["kat"] == "toern"]
    inhalt = page_head([("/toerns/", "Törns")], "Törns und Mitsegeln auf Ostsee und Mittelmeer",
                       "Mit Skipper an Bord, ohne Vorkenntnisse oder als Ausbildung für den SKS. Sie steigen in Heiligenhafen an Bord, eine gute Autostunde von Hamburg.") + f'''
<section class="section section--tight"><div class="wrap"><div class="grid grid-2">{"".join(kurs_karte(k, mit_bild=True, sizes="(min-width: 640px) 50vw, 100vw", hl="h2") for k in ks)}</div></div></section>
<section class="section section--surface" aria-labelledby="h-yacht"><div class="wrap media-text">
  <div class="media">{bild("yacht", "(min-width: 900px) 560px, 100vw")}</div>
  <div><h2 id="h-yacht">Unsere Yacht „Leuchtfeuer“</h2>
  <p>Eine 12 Meter lange Segelyacht mit drei Doppelkabinen, zwei Bädern und Heizung. Auf jedem Törn segeln höchstens sechs Gäste mit.</p>
  {checklist(["Rettungswesten mit Lifebelt für jede Person", "Funkgerät mit Notruftaste und Rettungsinsel", "Bettwäsche und Handtücher an Bord", "Bordküche mit Kühlschrank und Gasherd"])}</div>
</div></section>
<section class="section" aria-labelledby="h-revier"><div class="wrap split">
  <div class="prose"><h2 id="h-revier">Das Revier: westliche Ostsee</h2>
  <p>Von Heiligenhafen erreichen Sie in einem Tag Fehmarn, Lolland oder die Kieler Bucht. In einer Woche segeln Sie bis in die Dänische Südsee mit ihren kleinen Inselhäfen.</p>
  <p>Die Ostsee hat kaum Gezeiten, dafür wechselhaftes Wetter. Genau deshalb lernen Sie hier viel: Reffen, Wetter lesen und Häfen bei Seitenwind anlaufen.</p>
  <h3>Mallorca im Frühjahr und Herbst</h3>
  <p>Im Mai und Oktober chartern wir eine Yacht ab Palma. Das Wasser ist warm, die Buchten sind leer und der Wind ist meist moderat.</p></div>
  <aside class="aside-card"><h2>Seemeilen für den SKS</h2><p>Jeder Törn zählt für Ihren Meilennachweis. Ihr Skipper bestätigt die Meilen im Meilenbuch.</p><p class="mb-0"><a class="link-arrow" href="/kurse/sks/">Mehr zum SKS {icon("arrow-right")}</a></p></aside>
</div></section>''' + cta_band("Eigene Crew? Ganze Yacht buchen", "Ab vier Personen chartern Sie die Yacht mit Skipper für Ihre Gruppe.")
    return ("/toerns/", "Törns und Mitsegeln Ostsee ab Heiligenhafen | Ankerlicht",
            "Mitsegeln mit Skipper: Kurztörns und Urlaubstörns auf der Ostsee, Mallorca im Frühjahr und Herbst, SKS-Ausbildungstörns. Ab 349 € je Koje.",
            inhalt, [ld_breadcrumb([("/toerns/", "Törns")])])


# ---------------------------------------------------------------------------
def buchen(heute):
    angebote = []
    for k in KURSE:
        tl = []
        for t in k["termine"]:
            if t["start"] < heute:
                continue
            f = FORMATE[t["format"]]
            tl.append({"id": t["id"], "label": zeitraum(t["start"], t["ende"]), "format": f["name"], "ort": f["ort"], "zeit": f["zeit"],
                       "status": t["status"], "preis": k.get("termin_preis", {}).get(t["format"], k["preis"])})
        angebote.append({"id": k["slug"], "name": k["name"], "kurz": k["kurz"], "gruppe": KAT_NAMEN[k["kat"]], "preis": k["preis"],
                         "alter": k["alter"], "pruefung": k.get("pruefung"), "einheit": "Koje" if k["kat"] == "toern" else "Person",
                         "termine": tl, "extras": [{"name": n, "preis": p} for n, p in k["extras"]], "url": kurs_url(k)})
    for s in SEMINARE:
        f = FORMATE[s["fmt"]]
        angebote.append({"id": "seminar-" + s["slug"], "name": "Seminar: " + s["name"], "kurz": s["name"], "gruppe": "Seminare", "preis": s["preis"], "alter": 16,
                         "pruefung": None, "einheit": "Person", "extras": [], "url": "/kurse/seminare/#" + s["slug"],
                         "termine": [{"id": t, "label": f"{datum_kurz(d(t))}{d(t).year}", "format": f["name"], "ort": f["ort"], "zeit": f["zeit"], "status": st, "preis": s["preis"]} for t, st in s["termine"]]})
    angebote.append({"id": "gutschein", "name": "Gutschein", "kurz": "Gutschein", "gruppe": "Gutscheine", "preis": 100, "alter": 0, "pruefung": None,
                     "einheit": "Gutschein", "extras": [], "url": "/gutscheine/", "gutschein": True,
                     "termine": [{"id": f"wert-{w}", "label": f"Wertgutschein {w} €", "format": "Als PDF zum Ausdrucken", "ort": "", "zeit": "3 Jahre gültig", "status": "frei", "preis": w} for w in (50, 100, 150, 250)]
                     + [{"id": f"kurs-{k}", "label": f"Kursgutschein {kurs(k)['kurz']}", "format": "Als PDF zum Ausdrucken", "ort": "", "zeit": "3 Jahre gültig, für jeden Termin", "status": "frei", "preis": kurs(k)["preis"]} for k in ("segelgrundkurs", "sbf-binnen-motor", "sbf-see")]})

    gruppen = []
    for g in ["Führerscheine", "Funk und Pyro", "Segeln lernen", "Praxistraining", "Törns und Skippertraining", "Seminare", "Gutscheine"]:
        opts = "".join(f'<option value="{a["id"]}">{e(a["name"])}</option>' for a in angebote if a["gruppe"] == g)
        gruppen.append(f'<optgroup label="{e(g)}">{opts}</optgroup>')

    inhalt = f'''<section class="page-head"><div class="wrap">{breadcrumb([("/buchen/", "Kurs buchen")])}<h1>Kurs buchen</h1>
<p class="lead">Sie buchen in vier kurzen Schritten. Bezahlen müssen Sie erst nach der Buchungsbestätigung per E-Mail.</p></div></section>
<section class="section section--tight" aria-label="Buchung"><div class="wrap booking">
<div>
  <ol class="progress" id="progress" aria-label="Fortschritt der Buchung">
    <li aria-current="step"><span class="p-label"><span class="p-num">1.</span> Kurs und Termin</span></li>
    <li><span class="p-label"><span class="p-num">2.</span> Teilnehmende</span></li>
    <li><span class="p-label"><span class="p-num">3.</span> Ihre Angaben</span></li>
    <li><span class="p-label"><span class="p-num">4.</span> Prüfen</span></li>
  </ol>
  <noscript><div class="note">{icon("info")}<div><p>Für die Online-Buchung brauchen Sie JavaScript. Sie können auch per E-Mail an <a href="mailto:{SCHULE["email"]}">{SCHULE["email"]}</a> oder telefonisch unter <a href="tel:{SCHULE["telefon_href"]}">{SCHULE["telefon"]}</a> buchen.</p></div></div></noscript>
  <form id="buchung" novalidate>
    <div class="step-panel" data-step="1">
      <h2 tabindex="-1">Kurs und Termin wählen</h2>
      <div class="form">
        <div class="field"><label for="b-kurs">Kurs</label><select id="b-kurs" name="kurs">{"".join(gruppen)}</select>
          <p class="hint"><a id="b-kurs-link" href="/kurse/">Kursdetails ansehen</a></p></div>
        <fieldset class="field"><legend id="b-termin-legend">Termin</legend><div class="choice-list" id="b-termine"></div>
          <p class="error" id="err-termin" hidden>{icon("circle-alert")}<span>Bitte wählen Sie einen Termin.</span></p></fieldset>
        <fieldset class="field" id="b-extras-wrap"><legend>Extras <span class="opt">(freiwillig)</span></legend><div class="choice-list" id="b-extras"></div></fieldset>
      </div>
      <div class="step-actions"><a class="link-arrow" href="/kurse/">{icon("chevron-left")} Zurück zu den Kursen</a><button class="btn btn-primary" type="button" data-next>Weiter zu Teilnehmenden</button></div>
    </div>
    <div class="step-panel" data-step="2" hidden>
      <h2 tabindex="-1">Wer nimmt teil?</h2>
      <div class="form">
        <div class="field"><span id="anzahl-label" class="field-label">Anzahl <span id="b-einheit">Personen</span></span>
          <div class="stepper" role="group" aria-labelledby="anzahl-label"><button type="button" id="b-minus" aria-label="Eine Person weniger">−</button><output id="b-anzahl" aria-live="polite">1</output><button type="button" id="b-plus" aria-label="Eine Person mehr">+</button></div>
          <p class="hint">Höchstens 4 Personen pro Buchung. Für Gruppen schreiben Sie uns.</p></div>
        <div id="b-teilnehmende" class="stack"></div>
      </div>
      <div class="step-actions"><button class="btn btn-secondary" type="button" data-prev>Zurück</button><button class="btn btn-primary" type="button" data-next>Weiter zu Ihren Angaben</button></div>
    </div>
    <div class="step-panel" data-step="3" hidden>
      <h2 tabindex="-1">Ihre Angaben</h2>
      <p class="muted">An diese Adresse schicken wir die Buchungsbestätigung und die Rechnung.</p>
      <div class="form">
        <div class="form-row form-row--2">
          <div class="field"><label for="k-vorname">Vorname</label><input type="text" id="k-vorname" name="vorname" autocomplete="given-name" required aria-describedby="err-k-vorname"><p class="error" id="err-k-vorname" hidden>{icon("circle-alert")}<span>Bitte geben Sie Ihren Vornamen ein.</span></p></div>
          <div class="field"><label for="k-nachname">Nachname</label><input type="text" id="k-nachname" name="nachname" autocomplete="family-name" required aria-describedby="err-k-nachname"><p class="error" id="err-k-nachname" hidden>{icon("circle-alert")}<span>Bitte geben Sie Ihren Nachnamen ein.</span></p></div>
        </div>
        <div class="form-row form-row--2">
          <div class="field"><label for="k-email">E-Mail</label><input type="email" id="k-email" name="email" autocomplete="email" inputmode="email" required aria-describedby="err-k-email"><p class="error" id="err-k-email" hidden>{icon("circle-alert")}<span>Bitte geben Sie eine gültige E-Mail-Adresse ein, etwa name@beispiel.de.</span></p></div>
          <div class="field"><label for="k-tel">Telefon <span class="opt">(freiwillig, für kurzfristige Änderungen)</span></label><input type="tel" id="k-tel" name="telefon" autocomplete="tel" inputmode="tel"></div>
        </div>
        <div class="field"><label for="k-strasse">Straße und Hausnummer</label><input type="text" id="k-strasse" name="strasse" autocomplete="address-line1" required aria-describedby="err-k-strasse"><p class="error" id="err-k-strasse" hidden>{icon("circle-alert")}<span>Bitte geben Sie Straße und Hausnummer ein.</span></p></div>
        <div class="form-row form-row--plz">
          <div class="field"><label for="k-plz">PLZ</label><input type="text" id="k-plz" name="plz" autocomplete="postal-code" inputmode="numeric" required aria-describedby="err-k-plz"><p class="error" id="err-k-plz" hidden>{icon("circle-alert")}<span>Bitte fünf Ziffern.</span></p></div>
          <div class="field"><label for="k-ort">Ort</label><input type="text" id="k-ort" name="ort" autocomplete="address-level2" required aria-describedby="err-k-ort"><p class="error" id="err-k-ort" hidden>{icon("circle-alert")}<span>Bitte geben Sie Ihren Wohnort ein.</span></p></div>
        </div>
        <fieldset class="field"><legend>Zahlungsart</legend><div class="choice-list">
          <label class="choice"><input type="radio" name="zahlung" value="rechnung" checked><span><span class="choice-title">Rechnung per E-Mail</span><span class="choice-meta">Überweisung innerhalb von 14 Tagen nach der Bestätigung</span></span><span></span></label>
          <label class="choice"><input type="radio" name="zahlung" value="paypal"><span><span class="choice-title">PayPal</span><span class="choice-meta">Sie bekommen den Zahlungslink mit der Bestätigung</span></span><span></span></label>
        </div></fieldset>
        <div class="field"><label for="k-bemerkung">Nachricht an uns <span class="opt">(freiwillig)</span></label><textarea id="k-bemerkung" name="bemerkung" rows="4"></textarea></div>
      </div>
      <div class="step-actions"><button class="btn btn-secondary" type="button" data-prev>Zurück</button><button class="btn btn-primary" type="button" data-next>Weiter zur Übersicht</button></div>
    </div>
    <div class="step-panel" data-step="4" hidden>
      <h2 tabindex="-1">Bitte prüfen Sie Ihre Buchung</h2>
      <dl class="review-list" id="b-review"></dl>
      <div class="form">
        <label class="check"><input type="checkbox" id="b-agb" required aria-describedby="err-agb"><span>Ich habe die <a href="/agb/" target="_blank" rel="noopener">AGB</a> und die <a href="/widerruf/" target="_blank" rel="noopener">Widerrufsbelehrung</a> gelesen und bin einverstanden.</span></label>
        <p class="error" id="err-agb" hidden>{icon("circle-alert")}<span>Bitte bestätigen Sie die AGB, damit wir Ihre Buchung annehmen können.</span></p>
        <label class="check"><input type="checkbox" id="b-news"><span>Ich möchte etwa einmal im Monat Termine und Tipps per E-Mail erhalten. Abbestellen geht jederzeit mit einem Klick.</span></label>
      </div>
      <div class="step-actions"><button class="btn btn-secondary" type="button" data-prev>Zurück</button><button class="btn btn-primary" type="submit" id="b-submit">Zahlungspflichtig buchen</button></div>
    </div>
    <div class="done-panel" id="b-done" hidden tabindex="-1">
      <h2>{icon("circle-check-big")}<span>Hier endet die Musterbuchung</span></h2>
      <p>In einer echten Schule wäre Ihre Buchung jetzt verbindlich. Sie bekämen sofort eine Bestätigung per E-Mail mit Rechnung, Lernzugang und den nächsten Schritten.</p>
      <p>Diese Website ist eine erfundene Musterschule. Es wurde nichts gesendet und nichts gespeichert.</p>
      <p class="mb-0"><a class="btn btn-secondary" href="/">Zur Startseite</a></p>
    </div>
  </form>
</div>
<aside class="summary" id="b-summary" aria-labelledby="h-sum">
  <h2 id="h-sum">Ihre Buchung</h2>
  <dl id="b-sum-list"></dl>
  <p class="sum-note" id="b-sum-note"></p>
  <p class="sum-note">{icon("shield-check")} Kostenlos umbuchen bis 14 Tage vor Kursbeginn.</p>
</aside>
</div></section>
<script type="application/json" id="buchungs-daten">{json.dumps(angebote, ensure_ascii=False)}</script>'''
    return ("/buchen/", "Kurs buchen | Ankerlicht Segel- und Motorbootschule",
            "Kurs, Seminar, Törn oder Gutschein in vier Schritten online buchen. Bezahlung erst nach der Bestätigung per E-Mail.",
            inhalt, [ld_breadcrumb([("/buchen/", "Kurs buchen")])])


# ---------------------------------------------------------------------------
def gutscheine(heute):
    inhalt = page_head([("/gutscheine/", "Gutscheine")], "Gutscheine für Kurse, Törns und Seminare",
                       "Verschenken Sie einen Segeltag, einen Bootsführerschein oder einen festen Betrag. Sie erhalten den Gutschein sofort als PDF.") + f'''
<section class="section section--tight"><div class="wrap grid grid-2">
  <div class="card"><h2 class="h3">Wertgutschein</h2><p>Ein fester Betrag, den die beschenkte Person für jeden Kurs, Törn oder jedes Seminar einlöst.</p>
  {checklist(["50 €, 100 €, 150 € oder 250 €", "3 Jahre gültig", "auch für Lernmaterial und Bootsverleih"])}
  <p class="mt-4 mb-0"><a class="btn btn-primary" href="/buchen/?kurs=gutschein&amp;termin=wert-100">Wertgutschein bestellen</a></p></div>
  <div class="card"><h2 class="h3">Kursgutschein</h2><p>Ein bestimmter Kurs, den die beschenkte Person zu einem Wunschtermin einlöst.</p>
  {checklist(["Grundkurs Segeln für 290 €", "SBF Binnen Motor für 349 €", "SBF See für 429 €"])}
  <p class="mt-4 mb-0"><a class="btn btn-secondary" href="/buchen/?kurs=gutschein&amp;termin=kurs-segelgrundkurs">Kursgutschein bestellen</a></p></div>
</div></section>
<section class="section section--surface"><div class="wrap split"><div class="prose"><h2>So funktioniert es</h2>
<ol><li>Sie wählen Gutschein und Betrag und bezahlen per Rechnung oder PayPal.</li><li>Nach dem Zahlungseingang erhalten Sie den Gutschein als PDF mit Code.</li><li>Die beschenkte Person gibt den Code bei der Buchung in der Nachricht an uns an.</li></ol>
<p>Ist der Kurs teurer als der Gutschein, zahlt die beschenkte Person nur den Rest.</p></div>
<aside class="aside-card"><h2>Gutschein in letzter Minute?</h2><p class="mb-0">Bestellen Sie bis 12 Uhr per Rechnung. Dann kommt der Gutschein noch am selben Tag.</p></aside></div></section>''' + cta_band()
    return ("/gutscheine/", "Gutschein für Segelkurs und Bootsführerschein | Ankerlicht",
            "Segeltag, Bootsführerschein oder Wertgutschein ab 50 € verschenken. Sofort als PDF, drei Jahre gültig, für alle Kurse und Törns.",
            inhalt, [ld_breadcrumb([("/gutscheine/", "Gutscheine")])])


def bootsverleih(heute):
    rows = [("Jolle (2 bis 3 Personen)", "SBF Binnen Segeln oder Grundkurs", "29 €", "120 €"),
            ("Jollenkreuzer (bis 5 Personen)", "SBF Binnen Segeln", "45 €", "190 €"),
            ("Motorboot 15 PS (bis 4 Personen)", "kein Schein nötig, Einweisung vor Ort", "39 €", "160 €"),
            ("Motorboot 40 PS (bis 5 Personen)", "SBF Binnen Motor", "59 €", "240 €")]
    tbl = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td class="num">{c}</td><td class="num">{dd}</td></tr>' for a, b, c, dd in rows)
    inhalt = page_head([("/bootsverleih/", "Bootsverleih")], "Bootsverleih an der Dove-Elbe",
                       "Jollen und Motorboote zum Mieten, direkt am Bootshaus. Mit Schein ab der ersten Stunde, ohne Schein im 15-PS-Boot.") + f'''
<section class="section section--tight"><div class="wrap">
  <div class="table-wrap"><table><caption class="visually-hidden">Mietpreise Boote</caption>
  <thead><tr><th scope="col">Boot</th><th scope="col">Voraussetzung</th><th scope="col" class="num">je Stunde</th><th scope="col" class="num">je Tag</th></tr></thead>
  <tbody>{tbl}</tbody></table></div>
  <p class="small muted mt-4">Preise inklusive Rettungswesten, Kraftstoff und Mehrwertsteuer. 10er-Karte für Jollen: 249 € statt 290 €.</p>
</div></section>
<section class="section section--surface"><div class="wrap split">
  <div class="prose"><h2>So mieten Sie ein Boot</h2>
  <p>Rufen Sie uns an oder schreiben Sie eine Nachricht mit Wunschtag und Boot. Wir halten das Boot zwei Stunden ab der vereinbarten Zeit für Sie bereit.</p>
  <p>Vor der ersten Fahrt zeigen wir Ihnen Boot und Revier. Bringen Sie Ihren Führerschein und einen Ausweis mit.</p>
  <h3>Liegeplätze</h3><p>Am Bootshaus vermieten wir zwölf Liegeplätze für Jollen und Motorboote bis 7 Meter. Freie Plätze für 2027 nennen wir Ihnen auf Anfrage.</p></div>
  <aside class="aside-card"><h2>Öffnungszeiten Bootshaus</h2><p>{e(P["zeiten"])}</p><p class="mb-0"><a class="link-arrow" href="tel:{SCHULE["telefon_href"]}">{icon("phone")} {SCHULE["telefon"]}</a></p></aside>
</div></section>''' + cta_band()
    return ("/bootsverleih/", "Bootsverleih Hamburg: Jollen und Motorboote | Ankerlicht",
            "Jollen, Jollenkreuzer und Motorboote mieten an der Dove-Elbe in Hamburg, ab 29 € je Stunde. Motorboot mit 15 PS auch ohne Führerschein.",
            inhalt, [ld_breadcrumb([("/bootsverleih/", "Bootsverleih")])])


def lernmaterial(heute):
    tbl = "".join(f'<tr><th scope="row">{e(n)}<br><span class="small muted">{e(t)}</span></th><td class="num">{euro(p)}</td></tr>' for n, p, t in LERNMATERIAL)
    inhalt = page_head([("/lernmaterial/", "Lernmaterial")], "Lernmaterial für Führerschein und Funk",
                       "Bücher, Karten und die Lern-App, die wir im Unterricht nutzen. Sie bestellen das Material bei der Kursbuchung mit und erhalten es am ersten Kurstag.") + f'''
<section class="section section--tight"><div class="wrap split">
  <div><div class="table-wrap"><table><caption class="visually-hidden">Lernmaterial und Preise</caption>
  <thead><tr><th scope="col">Material</th><th scope="col" class="num">Preis</th></tr></thead><tbody>{tbl}</tbody></table></div></div>
  <aside class="aside-card"><h2>Lern-App im Kurs enthalten</h2><p>Bei allen Führerschein- und Funkkursen ist die Lern-App für 12 Monate im Preis enthalten. Die Bücher brauchen Sie nicht, viele lernen gern mit Papier.</p>
  <p class="mb-0"><a class="link-arrow" href="/wissen/downloads/">Kostenlose Downloads {icon("arrow-right")}</a></p></aside>
</div></section>''' + cta_band()
    return ("/lernmaterial/", "Lernmaterial: Bücher, Seekarten und Lern-App | Ankerlicht",
            "Lehrbücher für SBF Binnen, SBF See und SKS, Navigationsbesteck, Übungskarte und Lern-App. Bestellen Sie mit der Kursbuchung mit.",
            inhalt, [ld_breadcrumb([("/lernmaterial/", "Lernmaterial")])])


def firmen(heute):
    inhalt = page_head([("/firmen-und-gruppen/", "Firmen und Gruppen")], "Segeln für Firmen, Vereine und Gruppen",
                       "Ein Nachmittag auf dem Wasser, ein Teamtag mit Regatta oder ein Wochenende auf der Ostsee. Ab sechs Personen planen wir das Programm für Sie.") + f'''
<section class="section section--tight"><div class="wrap"><ul class="features">
  <li><div class="feature-icon">{icon("sailboat")}</div><h2 class="h3">Segelnachmittag</h2><p>Drei Stunden auf Jollenkreuzern mit Skipper, ohne Vorkenntnisse. Ab 49 € pro Person.</p></li>
  <li><div class="feature-icon">{icon("users")}</div><h2 class="h3">Teamtag mit Regatta</h2><p>Morgens lernen, nachmittags gegeneinander segeln, zum Schluss Grillen am Bootshaus. Ab 129 € pro Person.</p></li>
  <li><div class="feature-icon">{icon("ship")}</div><h2 class="h3">Wochenende auf der Ostsee</h2><p>Zwei Tage mit eigener Yacht und Skipper ab Heiligenhafen. Ab 1.890 € für bis zu sechs Personen.</p></li>
</ul></div></section>
<section class="section section--surface"><div class="wrap media-text">
  <div class="media">{bild("jolle", "(min-width: 900px) 560px, 100vw")}</div>
  <div><h2>So planen wir Ihren Tag</h2>{checklist(["Sie nennen uns Gruppengröße, Wunschtermin und Ziel des Tages", "Sie bekommen innerhalb von zwei Werktagen ein Angebot mit Festpreis", "Bei schlechtem Wetter verschieben Sie kostenlos oder wählen unser Programm an Land"])}
  <p class="mt-5 mb-0"><a class="btn btn-primary" href="/kontakt/?thema=gruppe">Angebot anfragen</a></p></div>
</div></section>'''
    return ("/firmen-und-gruppen/", "Teamevent Segeln Hamburg für Firmen und Gruppen | Ankerlicht",
            "Segelnachmittag, Teamtag mit Regatta oder Ostsee-Wochenende für Firmen, Vereine und Gruppen ab 6 Personen in Hamburg. Festpreis-Angebot in zwei Tagen.",
            inhalt, [ld_breadcrumb([("/firmen-und-gruppen/", "Firmen und Gruppen")])])


# ---------------------------------------------------------------------------
WISSEN = [
    ("/wissen/einstieg/", "Segeln und Motorboot: So fangen Sie an", "Welcher Weg passt, wenn Sie noch nie gesegelt sind oder ein Boot gesteuert haben.", "compass"),
    ("/wissen/fuehrerscheine/", "Welcher Bootsführerschein für welches Revier?", "Alle Scheine im Vergleich, von SBF Binnen bis SHS.", "file-text"),
    ("/wissen/pruefung/", "Die Prüfung: Ablauf, Unterlagen, Gebühren", "Was Sie für die Anmeldung brauchen und wie der Prüfungstag abläuft.", "graduation-cap"),
    ("/wissen/seemannsknoten/", "Die sieben wichtigsten Seemannsknoten", "Schritt für Schritt erklärt, mit Einsatz an Bord.", "anchor"),
    ("/wissen/faq/", "Häufige Fragen", "Antworten zu Kursen, Prüfung, Kosten und Buchung.", "info"),
    ("/wissen/downloads/", "Downloads und Fragenkataloge", "Checklisten zum Ausdrucken und die amtlichen Fragen.", "download"),
]


def wissen_hub(heute):
    karten = "".join(f'''<article class="card card-link"><div class="feature-icon">{icon(ic)}</div><h2 class="h3"><a href="{u}">{e(t)}</a></h2><p class="muted mb-0">{e(x)}</p></article>''' for u, t, x, ic in WISSEN)
    inhalt = page_head([("/wissen/", "Wissen")], "Wissen rund um Bootsführerschein und Segeln",
                       "Antworten, die Sie vor der Buchung und vor der Prüfung brauchen.") + f'''
<section class="section section--tight"><div class="wrap"><div class="grid grid-3">{karten}</div></div></section>''' + cta_band()
    return ("/wissen/", "Wissen: Bootsführerschein, Prüfung, Knoten | Ankerlicht",
            "Welcher Bootsführerschein passt, wie läuft die Prüfung ab, welche Unterlagen brauchen Sie? Dazu Seemannsknoten, Downloads und häufige Fragen.",
            inhalt, [ld_breadcrumb([("/wissen/", "Wissen")])])


def wissen_einstieg(heute):
    teile = [("/wissen/", "Wissen"), ("/wissen/einstieg/", "So fangen Sie an")]
    inhalt = page_head(teile, "Segeln und Motorboot fahren lernen: So fangen Sie an",
                       "Ohne Vorkenntnisse, ohne eigenes Boot. Drei Wege, je nachdem, was Sie vorhaben.") + f'''
<section class="section section--tight"><div class="wrap split"><div class="prose">
<h2>Sie möchten erst mal ausprobieren</h2>
<p>Im <a href="/kurse/segelgrundkurs/">Grundkurs Segeln</a> segeln Sie an einem Wochenende selbst eine Jolle. Sie merken schnell, ob Ihnen das Segeln gefällt. Wenn ja, rechnen wir den Grundkurs auf den Segelschein an.</p>
<p>Wer lieber gleich aufs Meer möchte, bucht einen <a href="/toerns/toern-kurz/">Kurztörn auf der Ostsee</a>. Dort segeln Sie mit Skipper und brauchen keinen Schein.</p>
<h2>Sie möchten ein Motorboot mieten</h2>
<p>Für Boote bis 15 PS brauchen Sie in Deutschland keinen Schein. Auf Flüssen und Seen brauchen Sie für stärkere Boote den <a href="/kurse/sbf-binnen-motor/">SBF Binnen</a>. An der Küste gilt der <a href="/kurse/sbf-see/">SBF See</a>.</p>
<p>Wer beides möchte, spart mit dem <a href="/kurse/sbf-kombi/">Kombikurs</a> einen Theorietag und rund 100 € Prüfungsgebühr.</p>
<h2>Sie möchten später selbst eine Yacht chartern</h2>
<p>Der Weg führt über den SBF See zum <a href="/kurse/sks/">Sportküstenschifferschein</a>. Planen Sie dafür etwa eine Saison ein: Theorie im Winter, Törns im Sommer.</p>
<p>Dazu brauchen Sie auf Charteryachten meist das <a href="/kurse/funk/">Funkzeugnis SRC</a>.</p>
</div><aside class="aside-card aside-sticky"><h2>In drei Fragen zum Kurs</h2><p>Der Kursfinder zeigt Ihnen den passenden Schein mit Preis und Terminen.</p><p class="mb-0"><a class="btn btn-primary btn-block" href="/kurse/kursfinder/">Kursfinder öffnen</a></p></aside></div></section>''' + cta_band()
    return ("/wissen/einstieg/", "Segeln lernen für Anfänger: So fangen Sie an | Ankerlicht",
            "Segeln oder Motorboot fahren lernen ohne Vorkenntnisse: Grundkurs, Bootsführerschein oder Mitsegeln. Welcher Weg zu Ihren Plänen passt.",
            inhalt, [ld_breadcrumb(teile)])


def wissen_fuehrerscheine(heute):
    teile = [("/wissen/", "Wissen"), ("/wissen/fuehrerscheine/", "Führerscheine im Vergleich")]
    rows = [
        ("SBF Binnen Motor", "Binnenschifffahrtsstraßen, Motor über 15 PS", "16 Jahre", "keiner", "/kurse/sbf-binnen-motor/"),
        ("SBF Binnen Segeln", "Binnengewässer unter Segeln, wo ein Schein Pflicht ist", "14 Jahre", "keiner", "/kurse/sbf-binnen-segel/"),
        ("SBF See", "Seeschifffahrtsstraßen, Motor über 15 PS", "16 Jahre", "keiner", "/kurse/sbf-see/"),
        ("SKS", "Küstengewässer bis 12 Seemeilen, Yachten unter Segel und Motor", "16 Jahre", "SBF See, 300 Seemeilen", "/kurse/sks/"),
        ("SSS", "Küstengewässer bis 30 Seemeilen", "16 Jahre", "SKS, danach 700 Seemeilen", "/kurse/sss/"),
        ("SHS", "weltweite Fahrt", "18 Jahre", "SSS, 1.000 weitere Seemeilen", None),
        ("SRC", "UKW-Seefunk", "15 Jahre", "keiner", "/kurse/funk/"),
        ("UBI", "UKW-Binnenfunk", "15 Jahre", "keiner", "/kurse/funk/"),
        ("FKN", "Seenotsignalmittel kaufen und nutzen", "16 Jahre", "keiner", "/kurse/fkn/"),
    ]
    tb = "".join(f'<tr><th scope="row">{f"<a href={chr(34)}{u}{chr(34)}>{e(n)}</a>" if u else e(n)}</th><td>{e(w)}</td><td>{e(a)}</td><td>{e(v)}</td></tr>' for n, w, a, v, u in rows)
    inhalt = page_head(teile, "Welcher Bootsführerschein für welches Revier?",
                       "Alle Bootsführerscheine und Funkzeugnisse im Vergleich: Revier, Mindestalter und Voraussetzungen.") + f'''
<section class="section section--tight"><div class="wrap">
<div class="table-wrap"><table><caption class="visually-hidden">Bootsführerscheine im Vergleich</caption>
<thead><tr><th scope="col">Schein</th><th scope="col">Gilt für</th><th scope="col">Mindestalter</th><th scope="col">Voraussetzung</th></tr></thead>
<tbody>{tb}</tbody></table></div>
<p class="small muted mt-4">Mindestalter für SBF laut Sportbootführerscheinverordnung (§ 6): 16 Jahre für Motor, 14 Jahre für Segeln. Den SHS bilden wir nicht aus.</p>
</div></section>
<section class="section section--surface"><div class="wrap split"><div class="prose">
<h2>Brauche ich unter 15 PS einen Schein?</h2><p>Nein. Für Motorboote bis 15 PS (11,03 kW) brauchen Sie meist keinen Führerschein. Ausnahmen gelten etwa auf dem Rhein, dem Bodensee und auf Berliner Gewässern für Segelboote.</p>
<h2>Gilt der SBF See auch auf dem Mittelmeer?</h2><p>Der SBF See ist ein deutscher Schein. Viele Vercharterer im Mittelmeer akzeptieren ihn für Motorboote. Für Segelyachten verlangen die meisten den SKS oder ein Segelnachweis-Formular.</p>
<h2>Kann ich Binnen und See zusammen machen?</h2><p>Ja, mit dem <a href="/kurse/sbf-kombi/">Kombikurs</a>. Sie legen dann nur eine praktische Prüfung ab.</p>
</div><aside class="aside-card"><h2>Noch unsicher?</h2><p>Der Kursfinder zeigt den passenden Schein in drei Fragen.</p><p class="mb-0"><a class="link-arrow" href="/kurse/kursfinder/">Kursfinder öffnen {icon("arrow-right")}</a></p></aside></div></section>''' + cta_band()
    return ("/wissen/fuehrerscheine/", "Bootsführerscheine im Vergleich: SBF, SKS, SSS | Ankerlicht",
            "SBF Binnen, SBF See, SKS, SSS, SHS und Funkzeugnisse im Vergleich: wofür sie gelten, Mindestalter und Voraussetzungen auf einen Blick.",
            inhalt, [ld_breadcrumb(teile)])


def wissen_pruefung(heute):
    teile = [("/wissen/", "Wissen"), ("/wissen/pruefung/", "Prüfung")]
    gebuehren = [("SBF Binnen", 130.78), ("SBF See", 148.38), ("SBF See und Binnen zusammen", 178.61), ("SBF Binnen, wenn Sie den SBF See schon haben", 83.43),
                 ("SKS (Theorie und Praxis)", 244.58), ("SRC", 127.88), ("UBI", 108.71), ("FKN", 28.89)]
    tb = "".join(f'<tr><th scope="row">{e(n)}</th><td class="num">{euro(p)}</td></tr>' for n, p in gebuehren)
    inhalt = page_head(teile, "Die Prüfung: Ablauf, Unterlagen und Gebühren",
                       "Was Sie für die Anmeldung brauchen und wie ein Prüfungstag bei uns abläuft.") + f'''
<section class="section section--tight"><div class="wrap split"><div class="prose">
<h2>Diese Unterlagen brauchen Sie</h2>
{checklist(["Ärztliches Zeugnis über Seh- und Hörvermögen, nicht älter als ein Jahr. Das Formular finden Sie unter Downloads.", "Ein aktuelles Passbild", "Personalausweis oder Reisepass", "Kopie Ihres Autoführerscheins oder ein Auszug aus dem Fahreignungsregister", "Unter 18 Jahren: schriftliche Zustimmung der Eltern"])}
<p>Bringen Sie die Unterlagen zum ersten Kurstag mit. Wir prüfen sie und schicken die Anmeldung an den Prüfungsausschuss.</p>
<h2>So läuft der Prüfungstag ab</h2>
<ol><li>Sie beantworten 30 Fragen im Ankreuzverfahren, beim SBF See kommt eine Kartenaufgabe dazu.</li><li>Danach folgt die praktische Prüfung: etwa 20 Minuten, mit Prüfer und Lehrkraft an Bord.</li><li>Am Ende erhalten Sie Ihr Ergebnis. Den Schein schickt Ihnen der Prüfungsausschuss per Post.</li></ol>
<h2>Prüfungsgebühren</h2>
<p>Die Gebühren zahlen Sie am Prüfungstag direkt an den Prüfungsausschuss, nicht an uns.</p>
<div class="table-wrap"><table><caption class="visually-hidden">Amtliche Prüfungsgebühren</caption><thead><tr><th scope="col">Prüfung</th><th scope="col" class="num">Gebühr</th></tr></thead><tbody>{tb}</tbody></table></div>
<p class="small muted">Gebühren der Prüfungsausschüsse, {PRUEF_STAND}. Wer nicht erscheint oder zu spät absagt, zahlt 25 €.</p>
<h2>Und wenn ich durchfalle?</h2>
<p>Dann wiederholen Sie nur den Teil, der nicht bestanden ist. Eine Wiederholung kostet die Gebühr für diesen Teil. Zusätzliche Fahrstunden buchen Sie bei Bedarf für 69 €.</p>
</div><aside class="aside-card aside-sticky"><h2>Nächste Prüfungstermine</h2><p>Von März bis Oktober an jedem zweiten Samstag im Monat, im Bootshaus und im Schulungsraum.</p><p class="mb-0"><a class="link-arrow" href="/wissen/downloads/">Checkliste zum Ausdrucken {icon("arrow-right")}</a></p></aside></div></section>''' + cta_band()
    return ("/wissen/pruefung/", "Bootsführerschein-Prüfung: Ablauf und Kosten | Ankerlicht",
            "Welche Unterlagen Sie für die Prüfung zum Sportbootführerschein brauchen, wie der Prüfungstag abläuft und was die Prüfung kostet. Gebühren 2026.",
            inhalt, [ld_breadcrumb(teile)])


def wissen_knoten(heute):
    teile = [("/wissen/", "Wissen"), ("/wissen/seemannsknoten/", "Seemannsknoten")]
    knoten = [
        ("Palstek", "Feste Schlaufe, die sich nicht zuzieht, etwa zum Festmachen an einem Poller", ["Legen Sie ein kleines Auge in die feste Part.", "Führen Sie das lose Ende von unten durch das Auge.", "Führen Sie es hinter der festen Part herum.", "Stecken Sie es zurück durch das Auge und ziehen Sie fest."]),
        ("Webeleinenstek", "Leine schnell an einem Pfahl oder einer Reling festmachen", ["Legen Sie die Leine einmal um den Pfahl.", "Kreuzen Sie sie über die erste Windung.", "Führen Sie das Ende unter der Kreuzung durch und ziehen Sie fest."]),
        ("Achtknoten", "Stopperknoten am Ende einer Schot, damit sie nicht aus dem Block rutscht", ["Legen Sie eine Bucht.", "Führen Sie das Ende einmal um die feste Part.", "Stecken Sie es von oben durch die Bucht und ziehen Sie fest."]),
        ("Kreuzknoten", "Zwei gleich dicke Leinen verbinden, etwa beim Reffen", ["Legen Sie die Enden übereinander und schlingen Sie sie einmal.", "Legen Sie sie erneut übereinander, diesmal anders herum.", "Ziehen Sie beide Enden gleichmäßig fest."]),
        ("Schotstek", "Zwei unterschiedlich dicke Leinen verbinden", ["Legen Sie mit der dickeren Leine eine Bucht.", "Führen Sie die dünnere von unten durch die Bucht und einmal herum.", "Stecken Sie sie unter sich selbst durch."]),
        ("Klampenschlag", "Leine an einer Klampe belegen", ["Führen Sie die Leine einmal um den Fuß der Klampe.", "Legen Sie zwei Kreuzschläge über die Hörner.", "Schließen Sie mit einem Kopfschlag ab."]),
        ("Rundtörn mit zwei halben Schlägen", "Leine unter Last an einem Ring oder Pfahl belegen", ["Legen Sie die Leine zweimal um den Ring.", "Machen Sie einen halben Schlag um die feste Part.", "Machen Sie einen zweiten halben Schlag in dieselbe Richtung."]),
    ]
    k = "".join(f'<article class="card knot"><h2 class="h3">{i}. {e(n)}</h2><p class="use">{e(u)}</p><ol>{"".join(f"<li>{e(s)}</li>" for s in st)}</ol></article>' for i, (n, u, st) in enumerate(knoten, 1))
    inhalt = page_head(teile, "Die sieben wichtigsten Seemannsknoten",
                       "Diese Knoten kommen in der Prüfung zum Sportbootführerschein dran. Mit einem Stück Leine üben Sie sie in zehn Minuten.") + f'''
<section class="section section--tight"><div class="wrap"><div class="knots">{k}</div>
<div class="note mt-6">{icon("info")}<div><p>Im Kurs üben Sie alle Knoten mit eigenem Tauwerk, das Sie behalten. In der Prüfung zeigen Sie sie einzeln dem Prüfer.</p></div></div></div></section>''' + cta_band()
    return ("/wissen/seemannsknoten/", "Seemannsknoten: die 7 wichtigsten erklärt | Ankerlicht",
            "Palstek, Webeleinenstek, Achtknoten und vier weitere Seemannsknoten für den Sportbootführerschein, Schritt für Schritt erklärt.",
            inhalt, [ld_breadcrumb(teile)])


def wissen_faq(heute):
    teile = [("/wissen/", "Wissen"), ("/wissen/faq/", "Häufige Fragen")]
    inhalt = page_head(teile, "Häufige Fragen", "Antworten zu Kursen, Prüfung, Kosten und Buchung. Ihre Frage fehlt? Schreiben Sie uns.") + f'''
<section class="section section--tight"><div class="wrap">{faq_html(FAQ_ALLGEMEIN)}</div></section>''' + cta_band("Ihre Frage war nicht dabei?")
    return ("/wissen/faq/", "Häufige Fragen zu Bootsführerschein und Kursen | Ankerlicht",
            "Was kostet der Bootsführerschein, geht die Theorie online, wie schnell gibt es Praxistermine? Antworten auf die häufigsten Fragen.",
            inhalt, [ld_breadcrumb(teile), faq_ld(FAQ_ALLGEMEIN)])


def wissen_downloads(heute):
    teile = [("/wissen/", "Wissen"), ("/wissen/downloads/", "Downloads")]
    inhalt = page_head(teile, "Downloads und Fragenkataloge", "Checklisten zum Ausdrucken und die amtlichen Fragen zum Lernen.") + f'''
<section class="section section--tight"><div class="wrap grid grid-2">
  <article class="card"><h2 class="h3">Checkliste Prüfungsunterlagen</h2><p class="muted">Alle Unterlagen für die Anmeldung zum SBF, zum Abhaken. PDF, 1 Seite.</p><p class="mb-0"><a class="link-arrow" href="/assets/downloads/checkliste-pruefung.pdf" download>{icon("download")} Checkliste herunterladen (PDF)</a></p></article>
  <article class="card"><h2 class="h3">Packliste für Törns</h2><p class="muted">Was Sie für einen Törn auf der Ostsee einpacken. PDF, 1 Seite.</p><p class="mb-0"><a class="link-arrow" href="/assets/downloads/packliste-toern.pdf" download>{icon("download")} Packliste herunterladen (PDF)</a></p></article>
  <article class="card"><h2 class="h3">Amtliche Fragenkataloge</h2><p class="muted">Alle Prüfungsfragen für SBF Binnen und SBF See veröffentlicht das Bundesministerium für Verkehr bei ELWIS.</p><p class="mb-0"><a class="link-arrow" href="https://www.elwis.de/DE/Sportschifffahrt/Sportbootfuehrerscheine/Sportbootfuehrerscheine-node.html" rel="noopener">{icon("external-link")} Zu den Fragenkatalogen bei ELWIS</a></p></article>
  <article class="card"><h2 class="h3">Formular ärztliches Zeugnis</h2><p class="muted">Das amtliche Formular für Ihre Ärztin oder Ihren Arzt, ebenfalls bei ELWIS.</p><p class="mb-0"><a class="link-arrow" href="https://www.elwis.de/DE/Sportschifffahrt/Sportbootfuehrerscheine/Sportbootfuehrerscheine-node.html" rel="noopener">{icon("external-link")} Zum Formular bei ELWIS</a></p></article>
</div></section>''' + cta_band()
    return ("/wissen/downloads/", "Downloads: Checklisten und Fragenkataloge | Ankerlicht",
            "Checkliste für die Prüfungsanmeldung, Packliste für Törns sowie Links zu den amtlichen Fragenkatalogen und zum ärztlichen Zeugnis.",
            inhalt, [ld_breadcrumb(teile)])


# ---------------------------------------------------------------------------
def ueber_uns(heute):
    teile = [("/ueber-uns/", "Über uns")]
    team_liste = "".join(f'''<li><div class="team-photo">{bild(b, "(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw")}</div><h3>{e(n)}</h3><p class="role">{e(r)}</p><p>{e(t)}</p><p class="small muted">{e(q)}</p></li>''' for n, b, r, t, q in TEAM)
    inhalt = page_head(teile, "Über Ankerlicht", f"Seit {SCHULE['seit']} bilden wir in Hamburg Bootsfahrerinnen und Bootsfahrer aus. Über 6.000 Menschen haben bei uns ihren Schein gemacht.") + f'''
<section class="section section--tight"><div class="wrap media-text">
  <div class="media">{bild("hafen", "(min-width: 900px) 560px, 100vw")}</div>
  <div class="prose"><h2>Wie wir ausbilden</h2>
  <p>Wir möchten, dass Sie nach dem Kurs sicher fahren, nicht nur die Prüfung bestehen. Deshalb steuern Sie in jeder Fahrstunde selbst. Sie üben auch Anlegen bei Wind, Fahren bei Dunkelheit und Hilfe holen.</p>
  <p>Die Theorie halten wir so knapp wie möglich und so ausführlich wie nötig. Fragen stellen Sie jederzeit, auch im Online-Kurs.</p></div>
</div></section>
<section class="section section--surface"><div class="wrap">
  <div class="section-head"><h2>Woran Sie gute Ausbildung erkennen</h2></div>
  <ul class="features">
    <li><div class="feature-icon">{icon("badge-check")}</div><h3>Geprüfte Qualität</h3><p>Wir sind Mitglied im Verband Deutscher Sportbootschulen (VDS) und vom Deutschen Segler-Verband als Ausbildungsstätte anerkannt.</p></li>
    <li><div class="feature-icon">{icon("life-buoy")}</div><h3>Sichere Boote</h3><p>Unsere Boote prüft jedes Frühjahr eine Werft. Rettungswesten und Erste-Hilfe-Ausrüstung sind auf jedem Boot.</p></li>
    <li><div class="feature-icon">{icon("graduation-cap")}</div><h3>Erfahrene Lehrkräfte</h3><p>Alle Lehrkräfte haben mindestens den SKS und fahren selbst regelmäßig. Zweimal im Jahr bilden wir uns gemeinsam weiter.</p></li>
  </ul>
</div></section>
<section class="section"><div class="wrap">{quotes()}</div></section>
<section class="section section--surface" aria-labelledby="team"><div class="wrap">
  <div class="section-head"><h2 id="team">Unser Team</h2><p>Mit diesen Menschen lernen Sie im Schulungsraum, auf der Elbe und auf der Ostsee.</p></div>
  <ul class="team team--auto">{team_liste}</ul>
  <p class="mt-6 muted">Dazu kommen fünf Lehrkräfte für Praxis und Jugendkurse. Im Büro beantworten zwei Kolleginnen Ihre Fragen zu Buchung und Prüfung.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="prose"><h2>Lehrkraft werden</h2><p>Sie haben den SKS und unterrichten gern? Für die Saison 2027 suchen wir Verstärkung für Praxis und Jugendkurse.</p><p class="mb-0"><a class="link-arrow" href="/kontakt/?thema=bewerbung">Jetzt bewerben {icon("arrow-right")}</a></p></div>
</div></section>''' + cta_band()
    return ("/ueber-uns/", "Über uns: Segel- und Motorbootschule seit 2004 | Ankerlicht",
            "Ankerlicht bildet seit 2004 in Hamburg Bootsfahrerinnen und Bootsfahrer aus: VDS-Mitglied, DSV-anerkannt, 4,9 Sterne aus 214 Google-Bewertungen.",
            inhalt, [ld_breadcrumb(teile)])


def kontakt(heute):
    teile = [("/kontakt/", "Kontakt")]
    inhalt = page_head(teile, "Kontakt und Anfahrt", "Rufen Sie an, schreiben Sie uns oder kommen Sie während der Bürozeiten vorbei.") + f'''
<section class="section section--tight"><div class="wrap split">
  <div>
    <h2>Nachricht schreiben</h2>
    <form class="form" id="kontaktform" novalidate>
      <div class="form-row form-row--2">
        <div class="field"><label for="c-name">Name</label><input type="text" id="c-name" name="name" autocomplete="name" required aria-describedby="err-c-name"><p class="error" id="err-c-name" hidden>{icon("circle-alert")}<span>Bitte geben Sie Ihren Namen ein.</span></p></div>
        <div class="field"><label for="c-email">E-Mail</label><input type="email" id="c-email" name="email" autocomplete="email" required aria-describedby="err-c-email"><p class="error" id="err-c-email" hidden>{icon("circle-alert")}<span>Bitte geben Sie eine gültige E-Mail-Adresse ein, etwa name@beispiel.de.</span></p></div>
      </div>
      <div class="field"><label for="c-thema">Thema</label><select id="c-thema" name="thema"><option value="kurs">Frage zu einem Kurs</option><option value="pruefung">Prüfung und Unterlagen</option><option value="gruppe">Angebot für eine Gruppe</option><option value="verleih">Bootsverleih und Liegeplätze</option><option value="bewerbung">Bewerbung als Lehrkraft</option><option value="sonstiges">Etwas anderes</option></select></div>
      <div class="field"><label for="c-nachricht">Ihre Nachricht</label><textarea id="c-nachricht" name="nachricht" rows="6" required aria-describedby="err-c-nachricht"></textarea><p class="error" id="err-c-nachricht" hidden>{icon("circle-alert")}<span>Bitte schreiben Sie uns kurz Ihr Anliegen.</span></p></div>
      <p class="small muted mb-0">Wir nutzen Ihre Angaben nur, um Ihre Anfrage zu beantworten. Mehr dazu in der <a href="/datenschutz/">Datenschutzerklärung</a>.</p>
      <div><button class="btn btn-primary" type="submit">Nachricht senden</button></div>
      <div class="done-panel" id="c-done" hidden tabindex="-1"><h2>{icon("circle-check-big")}<span>Hier endet die Musteranfrage</span></h2><p class="mb-0">In einer echten Schule wäre Ihre Nachricht jetzt unterwegs, mit einer Antwort innerhalb eines Werktags. Diese Musterschule hat nichts gesendet und nichts gespeichert.</p></div>
    </form>
  </div>
  <aside class="aside-card aside-sticky">
    <h2>Direkt erreichen</h2>
    <ul class="contact-list">
      <li>{icon("phone")}<a href="tel:{SCHULE["telefon_href"]}">{SCHULE["telefon"]}</a></li>
      <li>{icon("message-circle")}<a href="{SCHULE["whatsapp_href"]}" rel="noopener">WhatsApp</a></li>
      <li>{icon("mail")}<a href="mailto:{SCHULE["email"]}">{SCHULE["email"]}</a></li>
    </ul>
    <p class="small muted mb-0">{e(T["zeiten"])}. Außerhalb der Bürozeiten antworten wir innerhalb eines Werktags.</p>
  </aside>
</div></section>
<section class="section section--surface" aria-labelledby="h-anfahrt"><div class="wrap">
  <h2 id="h-anfahrt">Anfahrt</h2>
  <div class="grid grid-2">
    <div class="card"><h3>{e(T["name"])}</h3><p class="muted">Theorie, Büro und Prüfungen</p><address>{e(T["strasse"])}<br>{T["plz"]} {e(T["ort"])}</address>
      <p class="mt-4">S-Bahn bis Altona, dann 5 Minuten zu Fuß. Fahrradbügel vor dem Haus, der Schulungsraum liegt im Erdgeschoss und ist stufenlos erreichbar.</p>
      <p class="mb-0"><a class="link-arrow" href="https://www.openstreetmap.org/?mlat={T["geo"][0]}&amp;mlon={T["geo"][1]}#map=17/{T["geo"][0]}/{T["geo"][1]}" rel="noopener">{icon("map-pin")} Auf der Karte zeigen</a></p></div>
    <div class="card"><h3>{e(P["name"])}</h3><p class="muted">Praxis, Bootsverleih und Liegeplätze</p><address>{e(P["strasse"])}<br>{P["plz"]} {e(P["ort"])}</address>
      <p class="mt-4">S-Bahn bis Bergedorf, dann Bus 228 bis Achterdeich. Kostenlose Parkplätze direkt am Bootshaus.</p>
      <p class="mb-0"><a class="link-arrow" href="https://www.openstreetmap.org/?mlat={P["geo"][0]}&amp;mlon={P["geo"][1]}#map=16/{P["geo"][0]}/{P["geo"][1]}" rel="noopener">{icon("map-pin")} Auf der Karte zeigen</a></p></div>
  </div>
  <p class="small muted mt-4">Die Kartenlinks öffnen OpenStreetMap. Wir binden keine Karte ein. So gehen beim Besuch keine Daten an Kartendienste.</p>
</div></section>'''
    ld = org_ld() + [ld_breadcrumb(teile), {"@type": "ContactPage", "name": "Kontakt", "url": BASE + "kontakt/"}]
    return ("/kontakt/", "Kontakt und Anfahrt: Segelschule Hamburg | Ankerlicht",
            "Telefon 040 66969 412, WhatsApp oder E-Mail. Schulungsraum in Hamburg-Altona, Bootshaus an der Dove-Elbe. Bürozeiten und Anfahrt.",
            inhalt, ld)


# ---------------------------------------------------------------------------
def rechtliches(heute):
    out = []
    imp = f'''<section class="section section--tight"><div class="wrap prose legal">
<h2>Angaben nach § 5 DDG</h2>
<p>{e(SCHULE["langname"])} GmbH<br>{e(T["strasse"])}<br>{T["plz"]} {e(T["ort"])}</p>
<p>Vertreten durch die Geschäftsführung: Henrik Brandt, Jule Petersen</p>
<h2>Kontakt</h2><p>Telefon: <a href="tel:{SCHULE["telefon_href"]}">{SCHULE["telefon"]}</a><br>E-Mail: <a href="mailto:{SCHULE["email"]}">{SCHULE["email"]}</a></p>
<h2>Registereintrag</h2><p>Amtsgericht Hamburg, HRB 000000 (Muster)</p>
<h2>Umsatzsteuer</h2><p>Umsatzsteuer-ID nach § 27a UStG: DE000000000 (Muster)</p>
<h2>Verantwortlich für den Inhalt</h2><p>Jule Petersen, Anschrift wie oben</p>
<h2>Mitgliedschaften</h2><p>{"<br>".join(e(m) for m in SCHULE["mitglied"])}</p>
<h2>Bildnachweis</h2><p>Fotos von Unsplash (Unsplash-Lizenz): {", ".join(sorted({v[1] for v in BILDER.values()}))}.</p>
<h2>Hinweis zu dieser Website</h2><p>Ankerlicht ist eine erfundene Musterschule. Alle Namen, Adressen, Registerangaben, Termine, Preise und Bewertungen sind frei erfunden. Die Telefonnummer stammt aus einem Rufnummernblock, den die Bundesnetzagentur für Film und Fernsehen freihält. Die amtlichen Prüfungsgebühren entsprechen dem Stand Dezember 2026.</p>
<h2>Streitschlichtung</h2><p>Wir nehmen nicht an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teil.</p>
</div></section>'''
    out.append(("/impressum/", "Impressum", "Impressum der Ankerlicht Segel- und Motorbootschule in Hamburg: Anschrift, Kontakt, Registereintrag und Bildnachweis.", imp))

    ds = f'''<section class="section section--tight"><div class="wrap prose legal">
<p>Diese Muster-Datenschutzerklärung beschreibt, wie die Website technisch arbeitet. Für eine echte Schule ersetzt sie keine Rechtsberatung.</p>
<h2>Verantwortlich</h2><p>{e(SCHULE["langname"])} GmbH, {e(T["strasse"])}, {T["plz"]} {e(T["ort"])}, <a href="mailto:{SCHULE["email"]}">{SCHULE["email"]}</a></p>
<h2>Was beim Besuch passiert</h2><p>Beim Aufruf jeder Seite verarbeitet der Hosting-Anbieter Ihre IP-Adresse, Datum, Uhrzeit und die aufgerufene Seite. Das ist nötig, um Ihnen die Website auszuliefern (Art. 6 Abs. 1 lit. f DSGVO). Die Protokolle löscht der Anbieter nach spätestens 14 Tagen.</p>
<h2>Keine Cookies, kein Tracking</h2><p>Wir setzen keine Cookies, nutzen keine Analyse-Werkzeuge und binden keine Inhalte fremder Server ein. Schriften und Bilder liegen auf unserem eigenen Server. Deshalb zeigen wir auch keinen Cookie-Hinweis.</p>
<h2>Buchung und Kontaktformular</h2><p>Ihre Angaben aus Buchung und Kontaktformular nutzen wir nur, um den Vertrag zu erfüllen oder Ihre Anfrage zu beantworten (Art. 6 Abs. 1 lit. b DSGVO). Buchungsdaten bewahren wir so lange auf, wie Steuer- und Handelsrecht es verlangen.</p>
<h2>Karten und externe Links</h2><p>Links zu OpenStreetMap und WhatsApp öffnen erst nach Ihrem Klick die Seite des jeweiligen Anbieters. Vorher geht keine Verbindung dorthin.</p>
<h2>Ihre Rechte</h2><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Außerdem können Sie sich bei einer Aufsichtsbehörde beschweren. In Hamburg ist das der Hamburgische Beauftragte für Datenschutz und Informationsfreiheit.</p>
</div></section>'''
    out.append(("/datenschutz/", "Datenschutzerklärung", "Datenschutz bei Ankerlicht: keine Cookies, kein Tracking, keine Inhalte fremder Server. Wie wir Buchungs- und Kontaktdaten verarbeiten.", ds))

    agb = '''<section class="section section--tight"><div class="wrap prose legal">
<p>Muster-AGB einer Sportbootschule. Für eine echte Schule ersetzen sie keine Rechtsberatung.</p>
<h2>1. Vertragsschluss</h2><p>Mit dem Klick auf „Zahlungspflichtig buchen“ geben Sie ein verbindliches Angebot ab. Der Vertrag kommt mit unserer Bestätigung per E-Mail zustande.</p>
<h2>2. Preise und Zahlung</h2><p>Alle Preise enthalten die Mehrwertsteuer. Die Kursgebühr ist 14 Tage nach der Bestätigung fällig, spätestens zum Kursbeginn. Amtliche Prüfungsgebühren zahlen Sie direkt an den Prüfungsausschuss.</p>
<h2>3. Umbuchen und Absagen</h2><p>Bis 14 Tage vor Kursbeginn buchen Sie kostenlos auf einen anderen Termin um. Bei einer Absage bis 14 Tage vorher erstatten wir die Kursgebühr abzüglich 25 € Bearbeitung. Danach erstatten wir 50 %, ab dem Kursbeginn nichts mehr, außer Sie nennen eine Ersatzperson.</p>
<h2>4. Verpasste Termine</h2><p>Verpasste Theorie holen Sie in einem späteren Kurs kostenlos nach. Fahrstunden sagen Sie bis 24 Stunden vorher kostenlos ab, danach berechnen wir die Stunde.</p>
<h2>5. Wetter</h2><p>Bei Sturm, Gewitter oder Flaute verschieben wir Praxis und Törns kostenlos. Die Entscheidung trifft die Lehrkraft oder der Skipper vor Ort.</p>
<h2>6. Prüfung</h2><p>Das Bestehen der Prüfung können wir nicht zusichern. Der Prüfungsausschuss entscheidet unabhängig.</p>
<h2>7. Haftung</h2><p>Wir haften für Vorsatz und grobe Fahrlässigkeit sowie für Schäden an Leben, Körper und Gesundheit unbeschränkt. Im Übrigen nach den gesetzlichen Vorschriften.</p>
</div></section>'''
    out.append(("/agb/", "Allgemeine Geschäftsbedingungen", "AGB der Ankerlicht Segel- und Motorbootschule: Buchung, Zahlung, Umbuchen und Absagen, verpasste Termine, Wetter und Prüfung.", agb))

    wid = f'''<section class="section section--tight"><div class="wrap prose legal">
<h2>Widerrufsrecht</h2><p>Sie können Ihre Buchung innerhalb von 14 Tagen ohne Angabe von Gründen widerrufen. Die Frist beginnt mit dem Vertragsschluss. Schicken Sie uns dazu eine eindeutige Erklärung per E-Mail an <a href="mailto:{SCHULE["email"]}">{SCHULE["email"]}</a> oder per Post an {e(SCHULE["langname"])} GmbH, {e(T["strasse"])}, {T["plz"]} {e(T["ort"])}.</p>
<h2>Folgen des Widerrufs</h2><p>Wir erstatten alle Zahlungen spätestens 14 Tage nach Eingang Ihres Widerrufs, auf demselben Weg, auf dem Sie gezahlt haben.</p>
<h2>Vorzeitiges Erlöschen</h2><p>Beginnt der Kurs auf Ihren Wunsch vor Ablauf der Widerrufsfrist, zahlen Sie für die bis zum Widerruf erbrachten Leistungen einen anteiligen Betrag.</p>
<h2>Muster-Widerrufsformular</h2><p>An {e(SCHULE["langname"])} GmbH, {e(T["strasse"])}, {T["plz"]} {e(T["ort"])}, {SCHULE["email"]}:<br>Hiermit widerrufe ich den von mir abgeschlossenen Vertrag über die folgende Leistung: … / gebucht am: … / Name: … / Anschrift: … / Datum: …</p>
</div></section>'''
    out.append(("/widerruf/", "Widerrufsbelehrung", "Widerrufsbelehrung und Muster-Widerrufsformular für Kursbuchungen bei Ankerlicht.", wid))

    bf = f'''<section class="section section--tight"><div class="wrap prose legal">
<p>Wir möchten, dass alle Menschen unsere Website nutzen und Kurse buchen können. Diese Website folgt den Web Content Accessibility Guidelines (WCAG) 2.2, Stufe AA.</p>
<h2>Was wir dafür tun</h2>
{checklist(["Alle Funktionen, auch die Buchung, bedienen Sie vollständig mit der Tastatur.", "Texte haben ausreichend Kontrast und lassen sich auf 200 % vergrößern.", "Bilder haben Textbeschreibungen, Formularfelder sichtbare Beschriftungen.", "Bewegungen auf der Seite entfallen, wenn Ihr Gerät reduzierte Bewegung eingestellt hat.", "Die Seiten funktionieren ab 320 Pixel Breite ohne seitliches Scrollen."])}
<h2>Bekannte Einschränkungen</h2><p>Die verlinkten Seiten externer Anbieter, etwa ELWIS oder OpenStreetMap, liegen nicht in unserer Hand.</p>
<h2>Barriere melden</h2><p>Stoßen Sie auf eine Barriere? Schreiben Sie uns an <a href="mailto:{SCHULE["email"]}">{SCHULE["email"]}</a> oder rufen Sie an unter <a href="tel:{SCHULE["telefon_href"]}">{SCHULE["telefon"]}</a>. Wir antworten innerhalb von zwei Wochen. Auf Wunsch buchen wir Ihren Kurs auch telefonisch.</p>
<p>Stand der Erklärung: Dezember 2026.</p>
</div></section>'''
    out.append(("/barrierefreiheit/", "Erklärung zur Barrierefreiheit", "So setzt Ankerlicht Barrierefreiheit nach WCAG 2.2 AA um und so melden Sie eine Barriere.", bf))

    res = []
    for pfad, h1, meta, body in out:
        teile = [(pfad, h1)]
        inhalt = page_head(teile, h1, "") .replace('<p class="lead"></p>', "") + body
        res.append((pfad, (f"{h1} | Ankerlicht Segel- und Motorbootschule" if len(h1) < 25 else f"{h1} | Ankerlicht"), meta, inhalt, [ld_breadcrumb(teile)]))
    return res


def nicht_gefunden(heute):
    inhalt = f'''<section class="not-found"><div class="wrap prose"><h1>Diese Seite gibt es nicht</h1>
<p class="lead">Vielleicht hat sich die Adresse geändert. Von hier aus finden Sie weiter:</p>
<ul><li><a href="/kurse/">Alle Kurse</a></li><li><a href="/termine/">Termine und Preise</a></li><li><a href="/kontakt/">Kontakt</a></li></ul>
<p><a class="btn btn-primary" href="/">Zur Startseite</a></p></div></section>'''
    return ("/404.html", "Seite nicht gefunden | Ankerlicht", "Diese Seite gibt es nicht. Hier geht es zu Kursen, Terminen und Kontakt.", inhalt, None)


def alle(heute):
    res = [startseite(heute), kurse_uebersicht(heute), kursfinder(heute), seminare(heute), termine_seite(heute), toerns(heute),
           buchen(heute), gutscheine(heute), bootsverleih(heute), lernmaterial(heute), firmen(heute), wissen_hub(heute),
           wissen_einstieg(heute), wissen_fuehrerscheine(heute), wissen_pruefung(heute), wissen_knoten(heute), wissen_faq(heute),
           wissen_downloads(heute), ueber_uns(heute), kontakt(heute), nicht_gefunden(heute)]
    res += rechtliches(heute)
    return res
