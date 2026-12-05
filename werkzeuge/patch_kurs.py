import os
os.chdir('/home/user/muster/src')
p = 'build.py'
s = open(p).read()
s = s.replace('''    zukunft = [t for t in k["termine"] if t["start"] >= HEUTE]''',
              '''    zukunft = sorted((t for t in k["termine"] if t["start"] >= HEUTE), key=lambda t: t["start"])''')
alt = '''  <p>Theorie und Praxis buchen Sie getrennt: Hier wählen Sie {"Ihren Törn" if k["kat"] == "toern" else "den Theorie- oder Kurstermin"}.{" Die Fahrstunden legen Sie danach im Online-Kalender selbst fest." if k["kat"] == "fuehrerschein" and k["slug"] not in ("sss",) else ""}</p></div>'''
neu = '''  <p>{termin_text}</p></div>'''
assert alt in s
s = s.replace(alt, neu)
s = s.replace('''    termine_sec = f\'\'\'<section class="section" id="termine"''', '''    if k["kat"] == "toern":
        termin_text = "Wählen Sie Ihren Törn. Jeder Termin ist eine Woche oder ein Wochenende an Bord, An- und Abreise wie angegeben."
    elif k["kat"] == "fuehrerschein" and k["slug"] != "sss":
        termin_text = "Hier wählen Sie Ihren Theorietermin. Die Fahrstunden legen Sie danach selbst im Online-Kalender fest."
    else:
        termin_text = "Wählen Sie Ihren Termin. Freie Plätze sehen Sie direkt in der Liste."
    termine_sec = f\'\'\'<section class="section" id="termine"''', 1)
s = s.replace('''        vor.append("Schwimmen können" if k["slug"] != "jugend" else "Schwimmen mindestens mit Seepferdchen")''',
              '''        vor.append("Schwimmen können" if k["slug"] != "jugend" else "Schwimmabzeichen Bronze (Freischwimmer)")
    if k["kat"] == "toern":
        vor += ["Keine Vorkenntnisse nötig, außer beim Skippertraining", "Schwimmen können", "Wetterfeste Kleidung, unsere Packliste hilft"]''')
s = s.replace('''Bis 14 Tage vor Kursbeginn buchen Sie kostenlos um. Verpasste Theorie holen Sie in einem späteren Kurs ohne Aufpreis nach. Die Einzelheiten''',
              '''Bis 14 Tage vor Kursbeginn buchen Sie kostenlos um.{" Verpasste Theorie holen Sie in einem späteren Kurs ohne Aufpreis nach." if k["kat"] in ("fuehrerschein", "funk") else ""} Die Einzelheiten''')
open(p, 'w').write(s)
c = open('assets/css/stil.css').read()
c += '.page-head .chips { margin-top: var(--s5); }\n'
open('assets/css/stil.css', 'w').write(c)
