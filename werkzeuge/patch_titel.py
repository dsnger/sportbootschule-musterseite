import os, glob
os.chdir('/home/user/muster/src')
R = {
 "Allgemeine Geschäftsbedingungen | Ankerlicht Segel- und Motorbootschule": "AGB | Ankerlicht Segel- und Motorbootschule Hamburg",
 "Erklärung zur Barrierefreiheit | Ankerlicht Segel- und Motorbootschule": "Barrierefreiheit | Ankerlicht Segelschule Hamburg",
 "Bootsverleih Hamburg Dove-Elbe: Jollen und Motorboote | Ankerlicht": "Bootsverleih Hamburg: Jollen und Motorboote | Ankerlicht",
 "Gutscheine: Segelkurs und Bootsführerschein verschenken | Ankerlicht": "Gutschein für Segelkurs und Bootsführerschein | Ankerlicht",
 "Funkschein SRC und UBI Hamburg: Kurs am Wochenende | Ankerlicht": "Funkschein SRC und UBI in Hamburg am Wochenende | Ankerlicht",
 "Kurse: Bootsführerschein, Segeln, Funk in Hamburg | Ankerlicht": "Kurse: Bootsführerschein und Segeln Hamburg | Ankerlicht",
 "Motorboot-Praxistraining Hamburg: Fahrstunden 69 € | Ankerlicht": "Motorboot-Fahrstunden in Hamburg ab 69 € | Ankerlicht",
 "Segeln lernen in Hamburg: Grundkurs am Wochenende | Ankerlicht": "Segeln lernen Hamburg: Grundkurs an zwei Tagen | Ankerlicht",
 "Sportküstenschifferschein SKS Hamburg: Theorie und Törn | Ankerlicht": "SKS in Hamburg: Theorie und Ausbildungstörn | Ankerlicht",
 "Sportseeschifferschein SSS: Theoriekurs live online | Ankerlicht": "SSS Sportseeschifferschein: Kurs live online | Ankerlicht",
 "Termine und Preise 2027: Bootsführerschein Hamburg | Ankerlicht": "Termine und Preise 2027 für Hamburg | Ankerlicht",
 "Skippertraining Ostsee: Manöver für Eigner und Charter | Ankerlicht": "Skippertraining Ostsee für Eigner und Charter | Ankerlicht",
 "Segelurlaub mit Skipper: Dänische Südsee und Mallorca | Ankerlicht": "Segelurlaub mit Skipper: Ostsee und Mallorca | Ankerlicht",
 "Bootsführerschein Prüfung: Ablauf, Unterlagen, Gebühren | Ankerlicht": "Bootsführerschein-Prüfung: Ablauf und Kosten | Ankerlicht",
 "Seemannsknoten: Die 7 wichtigsten Knoten erklärt | Ankerlicht": "Seemannsknoten: die 7 wichtigsten erklärt | Ankerlicht",
}
src = {f: open(f).read() for f in glob.glob('*.py')}
for a, b in R.items():
    assert len(b) <= 60, b
    hit = [f for f, s in src.items() if a in s]
    if not hit: print('fehlt', a)
    for f in hit: src[f] = src[f].replace(a, b)
for f, s in src.items(): open(f, 'w').write(s)
