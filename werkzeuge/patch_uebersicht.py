p='seiten_inhalt.py'; s=open(p).read()
# Startseite: 3 Teaser statt 6, Törns als Teaser ohne Kachel-Dublette
s=s.replace('top = [kurs(s) for s in ("sbf-binnen-motor", "sbf-see", "sbf-binnen-segel", "sks", "sbf-kombi", "funk")]','top = [kurs(s) for s in ("sbf-binnen-motor", "sbf-see", "sks")]')
s=s.replace('<a class="link-arrow" href="/kurse/">Alle Kurse ansehen {icon("arrow-right")}</a></div>','<a class="link-arrow" href="/kurse/">Alle 15 Kurse vergleichen {icon("arrow-right")}</a></div>')
a=s.index('    toerns = [kurs(s) for s in ("toern-kurz", "toern-ausbildung", "toern-urlaub")]')
b=s.index("    stimmen = f'''")
s=s[:a]+'''    toern_sec = f\'\'\'<section class="section" aria-labelledby="h-toerns"><div class="wrap media-text">
  <div class="media">{bild(kurs("toern-kurz")["bild"], "(min-width: 900px) 560px, 100vw")}</div>
  <div><h2 id="h-toerns">Mitsegeln auf Ostsee und Mittelmeer</h2>
  <p>Auf unseren Törns segeln Sie mit Skipper. Sie sammeln Seemeilen für den SKS oder genießen Urlaub an Bord.</p>
  <p>Vom Kurztörn ab Heiligenhafen bis zur Woche in der Dänischen Südsee, ohne Vorkenntnisse ab {euro(kurs("toern-kurz")["preis"])}.</p>
  <p class="mb-0"><a class="link-arrow" href="/toerns/">Törns ansehen {icon("arrow-right")}</a></p></div>
</div></section>\'\'\'

'''+s[b:]
# Kursübersicht: Vergleichszeilen statt Kachel-Dubletten
s=s.replace('''  <div class="grid grid-3">{"".join(kurs_karte(k) for k in ks)}</div>
</div></section>\'\'\')''','''  <div class="compare-list">{"".join(vergleich_zeile(k) for k in ks)}</div>
</div></section>\'\'\')''')
s=s.replace('''def kurse_uebersicht(heute):''','''def vergleich_zeile(k):
    nt = naechster_termin(k)
    termin = f"{datum_kurz(nt['start'])}{nt['start'].year}" if nt else "auf Anfrage"
    vor = k.get("voraussetzung") or "keine"
    return f\'\'\'<article class="compare-row card-link">
  <div class="cmp-main"><h3><a href="{kurs_url(k)}">{e(k["name"])}</a></h3><p class="small muted">{e(k["lead"])}</p></div>
  <dl class="cmp-facts">
    <div><dt>Dauer</dt><dd>{e(k["dauer"])}</dd></div>
    <div><dt>Voraussetzung</dt><dd>{e(vor)}, ab {k["alter"]} Jahren</dd></div>
    <div><dt>Nächster Termin</dt><dd>{e(termin)}</dd></div>
  </dl>
  <div class="cmp-price"><span class="price">{preis_ab(k)}</span><span class="link-arrow" aria-hidden="true">Details {icon("arrow-right")}</span></div>
</article>\'\'\'


def kurse_uebersicht(heute):''')
open(p,'w').write(s)

p='assets/css/stil.css'; s=open(p).read()
s+='''
/* Kursübersicht: Vergleichszeilen */
.compare-list { display: grid; gap: var(--s3); }
.compare-row { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 2fr) auto; gap: var(--s4) var(--s6); align-items: center; padding: var(--s5); background: var(--surface); border-radius: var(--r-lg); }
.section--surface .compare-row { background: var(--white); box-shadow: var(--shadow); }
.compare-row h3 { margin-bottom: var(--s1); }
.compare-row .cmp-main p { margin: 0; }
.cmp-facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s4); margin: 0; font-size: .9375rem; }
.cmp-facts div { min-width: 0; }
.cmp-facts dt { font-size: .8125rem; color: var(--muted); }
.cmp-facts dd { margin: 2px 0 0; font-weight: 600; line-height: 1.4; }
.cmp-price { display: grid; justify-items: end; gap: var(--s1); }
@media (max-width: 1023px) { .compare-row { grid-template-columns: minmax(0, 1fr) auto; } .cmp-facts { grid-column: 1 / -1; grid-row: 2; } .cmp-price { grid-row: 1; grid-column: 2; } }
@media (max-width: 639px) { .compare-row { grid-template-columns: minmax(0, 1fr); padding: var(--s4); } .cmp-facts { grid-template-columns: minmax(0, 1fr); gap: var(--s2); grid-row: auto; } .cmp-price { grid-row: auto; grid-column: auto; display: flex; justify-content: space-between; align-items: center; } }

/* Abstand nach Tabellen */
.table-wrap + * { margin-top: var(--s4); }

/* Untermenü: Übersichts-Link rechts in normaler Breite */
.nav-sub--wide { display: flex; flex-direction: column; }
.nav-sub--wide[hidden] { display: none; }
.nav-list .nav-sub--wide .nav-all { align-self: flex-end; }
'''
open(p,'w').write(s)
