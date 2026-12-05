import os
os.chdir('/home/user/muster/src')
p = 'seiten_inhalt.py'
s = open(p).read()
s = s.replace('''        rows.append(f\'\'\'<li class="date-row"''', '''        rows.append((start.month, f\'\'\'<li class="date-row"''')
s = s.replace('''<div class="date-side"><span class="price small">{euro(preis)}</span>{status_html(t["status"])}{knopf}</div></li>\'\'\')''',
              '''<div class="date-side"><span class="price small">{euro(preis)}</span>{status_html(t["status"])}{knopf}</div></li>\'\'\'))''')
s = s.replace('''  <ul class="dates" id="terminliste">{"".join(rows)}</ul>''',
              '''  <div id="terminliste">{"".join(f'<div class="month-group" data-monat="{m}"><h3 class="month-head">{MON[m-1]} 2027</h3><ul class="dates">{"".join(r for mm, r in rows if mm == m)}</ul></div>' for m in monate)}</div>''')
open(p, 'w').write(s)
j = 'assets/js/seite.js'
t = open(j).read()
t = t.replace('''var rows = $$("#terminliste > li")''', '''var rows = $$("#terminliste li.date-row"), gruppen = $$("#terminliste .month-group")''')
t = t.replace('''      count.textContent = n === 1''', '''      gruppen.forEach(function (g) { g.hidden = !$$("li.date-row", g).some(function (r) { return !r.hidden; }); });
      count.textContent = n === 1''')
open(j, 'w').write(t)
c = open('assets/css/stil.css').read()
c += '''.month-head { font-size: 1.0625rem; color: var(--muted); font-weight: 650; margin: var(--s6) 0 var(--s3); }
.month-group:first-child .month-head { margin-top: 0; }
.month-group[hidden] { display: none; }
main p, main li, main dd, main summary { max-width: 66ch; }
'''
open('assets/css/stil.css', 'w').write(c)
