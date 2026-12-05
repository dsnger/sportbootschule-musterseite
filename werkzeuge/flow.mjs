import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: 390, height: 844 } });
const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
const log = (...a) => console.log(...a);
await p.goto('http://localhost:8080/buchen/?kurs=sbf-see&termin=2027-01-22-wochenende3');
log('Termin vorgewählt:', await p.isChecked('input[name=termin][value="2027-01-22-wochenende3"]'));
await p.click('[data-step="1"] [data-next]');
log('Schritt 2 sichtbar:', await p.isVisible('[data-step="2"]'));
await p.click('[data-step="2"] [data-next]');
log('Fehler Name:', await p.isVisible('#err-p-name-0'), 'Fokus:', await p.evaluate(() => document.activeElement.id));
await p.click('#b-plus');
await p.fill('#p-name-0', 'Erika Muster'); await p.fill('#p-geb-0', '1990-05-01');
await p.fill('#p-name-1', 'Tim Muster'); await p.fill('#p-geb-1', '2012-03-01');
await p.click('[data-step="2"] [data-next]');
log('Altersfehler:', await p.textContent('#err-p-geb-1'));
await p.fill('#p-geb-1', '2008-03-01');
await p.click('[data-step="2"] [data-next]');
log('Schritt 3:', await p.isVisible('[data-step="3"]'));
await p.click('[data-step="3"] [data-next]');
log('Fehler Vorname:', await p.isVisible('#err-k-vorname'));
await p.fill('#k-vorname', 'Erika'); await p.fill('#k-nachname', 'Muster'); await p.fill('#k-email', 'erika@beispiel.de');
await p.fill('#k-strasse', 'Musterweg 1'); await p.fill('#k-plz', '2276'); await p.fill('#k-ort', 'Hamburg');
await p.click('[data-step="3"] [data-next]');
log('PLZ-Fehler:', await p.isVisible('#err-k-plz'));
await p.fill('#k-plz', '22767');
await p.click('[data-step="3"] [data-next]');
log('Review:', (await p.textContent('#b-review')).replace(/\s+/g, ' ').slice(0, 400));
log('Summe:', (await p.textContent('#b-sum-list')).replace(/\s+/g, ' '));
await p.click('#b-submit');
log('AGB-Fehler:', await p.isVisible('#err-agb'));
await p.check('#b-agb'); await p.click('#b-submit');
log('Fertig:', await p.isVisible('#b-done'));
// Kursfinder
await p.goto('http://localhost:8080/kurse/kursfinder/');
for (const [w, o, s] of [['motor','see','keiner'],['segel','binnen','keiner'],['beides','beides','binnen'],['probieren','see','keiner'],['segel','see','see']]) {
  await p.check(`input[name=was][value=${w}]`); await p.check(`input[name=wo][value=${o}]`); await p.check(`input[name=schein][value=${s}]`);
  log('Finder', w, o, s, '->', await p.textContent('#fr-name'), await p.getAttribute('#fr-link', 'href'));
}
// Terminfilter
await p.goto('http://localhost:8080/termine/');
await p.selectOption('#f-kat', 'toern'); log('Filter Törns:', await p.textContent('#termin-count'));
await p.selectOption('#f-monat', '1'); log('Törns Jan:', await p.textContent('#termin-count'), 'leer sichtbar', await p.isVisible('#termin-leer'));
// Menü
await p.goto('http://localhost:8080/');
await p.click('.site-header .menu-btn'); log('Menü offen:', await p.isVisible('#mobilmenue'), await p.evaluate(() => document.activeElement.textContent.trim().slice(0, 20)));
await p.keyboard.press('Escape'); log('Menü zu:', !(await p.isVisible('#mobilmenue')), await p.evaluate(() => document.activeElement.className));
// Book-bar
await p.goto('http://localhost:8080/kurse/sks/'); await p.waitForTimeout(300);
log('Bar oben sichtbar:', await p.getAttribute('#book-bar', 'aria-hidden'));
await p.evaluate(() => window.scrollTo(0, 1400)); await p.waitForTimeout(400);
log('Bar nach Scroll:', await p.getAttribute('#book-bar', 'aria-hidden'));
// Kontakt
await p.goto('http://localhost:8080/kontakt/?thema=gruppe'); log('Thema:', await p.inputValue('#c-thema'));
await p.fill('#c-name', 'A'); await p.fill('#c-email', 'a@b.de'); await p.fill('#c-nachricht', 'Hallo'); await p.click('#kontaktform [type=submit]');
log('Kontakt fertig:', await p.isVisible('#c-done'));
log('JS-Fehler:', errs);
await b.close();
