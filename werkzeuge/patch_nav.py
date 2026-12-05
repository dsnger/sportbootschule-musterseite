import re
# icons
p='icons.py'; s=open(p).read()
if '"chevron-down"' not in s:
    s=s.replace('"chevron-left": ','"chevron-down": "<path d=\\"m6 9 6 6 6-6\\" />",\n"chevron-left": ',1); open(p,'w').write(s)

p='rahmen.py'; s=open(p).read()
a=s.index('def header(pfad):'); b=s.index("    marke = (f'<a class=\"brand\"")
neu='''UNTERMENUE = {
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
    nav = "".join(nav)
'''
s=s[:a]+neu+s[b:]
s=s.replace('<ul class="mobile-nav-list">{"".join(mob)}</ul>','<ul class="mobile-nav-list">{"".join(mob)}</ul>')
open(p,'w').write(s)

# Team in Über uns
p='seiten_inhalt.py'; s=open(p).read()
s=s.replace('href="/ueber-uns/team/">Das ganze Team','href="/ueber-uns/#team">Das ganze Team')
alt_split=s[s.index('<section class="section section--surface"><div class="wrap split">\n  <div><h2>Das Team</h2>'):]
alt_split=alt_split[:alt_split.index("</div></section>'''")+len("</div></section>'''")]
neu_team='''<section class="section section--surface" aria-labelledby="team"><div class="wrap">
  <div class="section-head"><h2 id="team">Unser Team</h2><p>Mit diesen Menschen lernen Sie im Schulungsraum, auf der Elbe und auf der Ostsee.</p></div>
  <ul class="team team--auto">{team_liste}</ul>
  <p class="mt-6 muted">Dazu kommen fünf Lehrkräfte für Praxis und Jugendkurse. Im Büro beantworten zwei Kolleginnen Ihre Fragen zu Buchung und Prüfung.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="prose"><h2>Lehrkraft werden</h2><p>Sie haben den SKS und unterrichten gern? Für die Saison 2027 suchen wir Verstärkung für Praxis und Jugendkurse.</p><p class="mb-0"><a class="link-arrow" href="/kontakt/?thema=bewerbung">Jetzt bewerben {icon("arrow-right")}</a></p></div>
</div></section>\'\'\''''
s=s.replace(alt_split,neu_team)
s=s.replace('''def ueber_uns(heute):
    teile = [("/ueber-uns/", "Über uns")]
''','''def ueber_uns(heute):
    teile = [("/ueber-uns/", "Über uns")]
    team_liste = "".join(f\'\'\'<li><div class="team-photo">{bild(b, "(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw")}</div><h3>{e(n)}</h3><p class="role">{e(r)}</p><p>{e(t)}</p><p class="small muted">{e(q)}</p></li>\'\'\' for n, b, r, t, q in TEAM)
''')
s=s.replace('ueber_uns(heute), team(heute), kontakt(heute)','ueber_uns(heute), kontakt(heute)')
open(p,'w').write(s)
