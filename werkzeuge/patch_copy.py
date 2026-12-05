ers=[
('daten.py','Mit beiden Kursen legen Sie für den UBI nur eine kürzere Prüfung ab. Das spart Gebühren.','Mit beiden Kursen legen Sie für den UBI nur eine kürzere Prüfung ab. So sparen Sie Gebühren.'),
('daten.py','"Yachten in Gewässern bis 30 Seemeilen vor der Küste führen, etwa für Überfahrten in der Nordsee"','"Yachten bis 30 Seemeilen vor der Küste führen, etwa für Überfahrten in der Nordsee"'),
('seiten_inhalt.py','<p class="lead">Vier kurze Schritte. Bezahlen','<p class="lead">Sie buchen in vier kurzen Schritten. Bezahlen'),
('seiten_inhalt.py','Unsere Yacht liegt in Heiligenhafen, eine gute Autostunde von Hamburg.','Sie steigen in Heiligenhafen an Bord, eine gute Autostunde von Hamburg.'),
('seiten_inhalt.py','<p>Vom Kurztörn ab Heiligenhafen bis zur Woche in der Dänischen Südsee, ohne Vorkenntnisse ab {euro(kurs("toern-kurz")["preis"])}.</p>','<p>Den Kurztörn ab Heiligenhafen segeln Sie ohne Vorkenntnisse, ab {euro(kurs("toern-kurz")["preis"])}.</p>'),
('build.py','Jeder Termin ist eine Woche oder ein Wochenende an Bord, An- und Abreise wie angegeben.','An- und Abreise sehen Sie bei jedem Termin.'),
]
for f,a,b in ers:
    s=open(f).read(); assert s.count(a)==1,(f,a); s=s.replace(a,b); open(f,'w').write(s)
print('ok')
