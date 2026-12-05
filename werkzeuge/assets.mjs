import { chromium } from 'playwright-core';
import fs from 'fs';
const svg = fs.readFileSync('src/assets/img/favicon.svg', 'utf8');
const font = 'file://' + process.cwd() + '/src/assets/fonts/figtree.woff2';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage();
async function png(size, file, pad = 0, bg = 'transparent') {
  await p.setViewportSize({ width: size, height: size });
  await p.setContent(`<html><body style="margin:0;background:${bg}"><div style="width:${size}px;height:${size}px;display:grid;place-items:center">${svg.replace('<svg ', `<svg width="${size - 2 * pad}" height="${size - 2 * pad}" `)}</div></body></html>`);
  await p.screenshot({ path: file, omitBackground: bg === 'transparent' });
}
await png(32, 'src/assets/img/favicon-32.png');
await png(180, 'src/assets/img/apple-touch-icon.png', 0, '#163a52');
await png(512, 'src/assets/img/logo-512.png');
// OG-Bild
await p.setViewportSize({ width: 1200, height: 630 });
const hero = 'file://' + process.cwd() + '/src/assets/img/hero-1200.webp';
await p.setContent(`<html><head><style>@font-face{font-family:F;src:url(${font})}body{margin:0;font-family:F}</style></head><body>
<div style="width:1200px;height:630px;position:relative;background:url(${hero}) center/cover">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(16,36,50,.85),rgba(16,36,50,.2) 70%)"></div>
<div style="position:absolute;left:72px;top:80px;width:680px;color:#fff">
<div style="display:flex;align-items:center;gap:20px">${svg.replace('<svg ', '<svg width="72" height="72" ')}<div style="font-size:34px;font-weight:750">Ankerlicht</div></div>
<div style="font-size:64px;font-weight:760;line-height:1.1;margin-top:56px">Segel- und Motorbootschule Hamburg</div>
<div style="font-size:28px;margin-top:24px;line-height:1.4">Bootsführerscheine, Funk, Segelkurse und Törns</div></div></div></body></html>`);
await p.waitForTimeout(300);
await p.screenshot({ path: 'src/assets/img/og.jpg', type: 'jpeg', quality: 82 });
// PDFs
fs.mkdirSync('src/assets/downloads', { recursive: true });
const css = `@font-face{font-family:F;src:url(${font})}body{font-family:F;color:#102432;font-size:12pt;line-height:1.5;margin:0}h1{font-size:22pt;margin:0 0 6pt}p{margin:0 0 10pt}.k{color:#4a5d6b}ul{list-style:none;padding:0}li{display:flex;gap:10pt;padding:6pt 0}li::before{content:"";flex:0 0 12pt;height:12pt;border:1.5pt solid #163a52;border-radius:3pt;margin-top:3pt}h2{font-size:14pt;margin:16pt 0 4pt}.f{margin-top:24pt;font-size:9pt;color:#4a5d6b}`;
const kopf = `<div style="display:flex;align-items:center;gap:12pt;margin-bottom:24pt">${svg.replace('<svg ', '<svg width="40" height="40" ')}<div><strong>Ankerlicht</strong><br><span class="k">Segel- und Motorbootschule Hamburg</span></div></div>`;
const fuss = `<p class="f">Ankerlicht Segel- und Motorbootschule ist eine erfundene Musterschule. Alle Angaben sind Beispiele.</p>`;
const li = a => '<ul>' + a.map(x => `<li><span>${x}</span></li>`).join('') + '</ul>';
async function pdf(file, title, html) {
  await p.setContent(`<html lang="de"><head><title>${title}</title><style>${css}</style></head><body>${kopf}${html}${fuss}</body></html>`);
  await p.waitForTimeout(200);
  await p.pdf({ path: file, format: 'A4', margin: { top: '20mm', bottom: '20mm', left: '20mm', right: '20mm' }, tagged: true });
}
await pdf('src/assets/downloads/checkliste-pruefung.pdf', 'Checkliste für den Prüfungstag', `<h1>Checkliste für den Prüfungstag</h1><p class="k">Legen Sie alles am Abend vorher bereit.</p>
<h2>Unterlagen</h2>${li(['Personalausweis oder Reisepass', 'Antrag auf Zulassung, unterschrieben', 'Ärztliches Zeugnis, nicht älter als ein Jahr', 'Ein aktuelles Passbild', 'Kopie des Autoführerscheins oder Auszug aus dem Fahreignungsregister', 'Nachweis der Prüfungsgebühr'])}
<h2>Für die Theorie</h2>${li(['Zwei Kugelschreiber', 'Navigationsbesteck: Kursdreieck und Zirkel (SBF See)', 'Lesebrille, falls nötig'])}
<h2>Für die Praxis</h2>${li(['Wetterfeste Kleidung und rutschfeste Schuhe', 'Etwas zu trinken', 'Ruhe: Die Prüfer wollen sehen, dass Sie sicher fahren'])}`);
await pdf('src/assets/downloads/packliste-toern.pdf', 'Packliste für den Törn', `<h1>Packliste für den Törn</h1><p class="k">Packen Sie in eine weiche Tasche, Koffer passen nicht in die Backskiste.</p>
<h2>Kleidung</h2>${li(['Segeljacke und Segelhose', 'Zwei Fleecepullover', 'Mütze, Handschuhe, Sonnenhut', 'Bootsschuhe mit heller Sohle', 'Gummistiefel bei Nordsee-Törns'])}
<h2>An Bord</h2>${li(['Schlafsack und Kopfkissenbezug', 'Handtuch und Waschzeug', 'Sonnencreme und Sonnenbrille mit Band', 'Mittel gegen Seekrankheit', 'Ladekabel und Powerbank'])}
<h2>Papiere</h2>${li(['Ausweis', 'Bootsführerschein und Funkzeugnis, falls vorhanden', 'Krankenversicherungskarte'])}`);
await b.close();
console.log('ok');
