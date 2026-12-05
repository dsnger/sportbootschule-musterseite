// Erzeugt für eine Variante: PNG-Icons, og.jpg und die beiden PDFs im Stil der Variante.
// Aufruf: node marke_varianten.mjs ../dist-variante-a ../src/assets/img
import { chromium } from 'playwright-core';
import fs from 'fs';
import path from 'path';
const dist = path.resolve(process.argv[2]);
const fotos = path.resolve(process.argv[3]);
const img = path.join(dist, 'assets', 'img');
const svg = fs.readFileSync(path.join(img, 'favicon.svg'), 'utf8');
const start = fs.readFileSync(path.join(dist, 'index.html'), 'utf8');
const name = start.match(/<span class="brand-name">([^<]+)</)[1];
const css = [...start.matchAll(/<link rel="stylesheet" href="([^"?]+)/g)].map(m => m[1]);
const bodyClass = (start.match(/<body class="([^"]+)"/) || [, ''])[1];
const kopf = `<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">${css.map(c => `<link rel="stylesheet" href="${c}">`).join('')}
<style>body{margin:0} .brand svg{width:56px;height:56px}</style></head>`;
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage();

// Icons
for (const [g, datei] of [[32, 'favicon-32.png'], [180, 'apple-touch-icon.png'], [512, 'logo-512.png']]) {
  await p.setViewportSize({ width: g, height: g });
  await p.setContent(`<html><body style="margin:0;background:transparent">${svg.replace('<svg ', `<svg width="${g}" height="${g}" `)}</body></html>`);
  await p.screenshot({ path: path.join(img, datei), omitBackground: true });
}

// Vorschaubild 1200 x 630
const tmp = path.join(dist, '_marke.html');
const og = `${kopf}<body class="${bodyClass}"><div style="width:1200px;height:630px;display:grid;grid-template-columns:1fr 520px;background:var(--navy-dark);color:#fff">
<div style="padding:72px;display:flex;flex-direction:column;justify-content:space-between">
<span class="brand" style="color:#fff">${svg}<span class="brand-text"><span class="brand-name" style="font-size:2rem">${name}</span></span></span>
<div><h1 style="color:#fff;font-size:3.5rem;margin:0 0 16px;line-height:1.05">Segel- und Motorbootschule Hamburg</h1>
<p style="margin:0;font-size:1.5rem;color:#d5dee6">Bootsführerscheine, Funk, Segelkurse und Törns</p></div></div>
<div style="background:url('file://${fotos}/hero-800.webp') center/cover"></div></div></body></html>`;
fs.writeFileSync(tmp, og);
await p.setViewportSize({ width: 1200, height: 630 });
await p.goto('file://' + tmp, { waitUntil: 'networkidle' });
await p.evaluate(() => document.fonts.ready);
await p.screenshot({ path: path.join(img, 'og.jpg'), type: 'jpeg', quality: 82 });

// PDFs
const listen = {
  'checkliste-pruefung': ['Checkliste für den Prüfungstag', 'Legen Sie alles am Abend vorher bereit.', [
    ['Unterlagen', ['Personalausweis oder Reisepass', 'Antrag auf Zulassung, unterschrieben', 'Ärztliches Zeugnis, nicht älter als ein Jahr', 'Ein aktuelles Passbild', 'Kopie des Autoführerscheins oder Auszug aus dem Fahreignungsregister', 'Nachweis der Prüfungsgebühr']],
    ['Für die Theorie', ['Zwei Kugelschreiber', 'Navigationsbesteck: Kursdreieck und Zirkel (SBF See)', 'Lesebrille, falls nötig']],
    ['Für die Praxis', ['Wetterfeste Kleidung und rutschfeste Schuhe', 'Etwas zu trinken', 'Ruhe: Die Prüfer wollen sehen, dass Sie sicher fahren']]]],
  'packliste-toern': ['Packliste für den Törn', 'Packen Sie in eine weiche Tasche, Koffer passen nicht in die Backskiste.', [
    ['Kleidung', ['Segeljacke und Segelhose', 'Zwei Fleecepullover', 'Mütze, Handschuhe, Sonnenhut', 'Bootsschuhe mit heller Sohle', 'Gummistiefel bei Nordsee-Törns']],
    ['An Bord', ['Schlafsack und Kopfkissenbezug', 'Handtuch und Waschzeug', 'Sonnencreme und Sonnenbrille mit Band', 'Mittel gegen Seekrankheit', 'Ladekabel und Powerbank']],
    ['Papiere', ['Ausweis', 'Bootsführerschein und Funkzeugnis, falls vorhanden', 'Krankenversicherungskarte']]]],
};
for (const [datei, [titel, lead, gruppen]] of Object.entries(listen)) {
  const html = `${kopf}<body class="${bodyClass}"><div style="padding:56px 64px">
<span class="brand">${svg}<span class="brand-text"><span class="brand-name">${name}</span><span class="brand-sub">Segel- und Motorbootschule Hamburg</span></span></span>
<h1 style="font-size:2.25rem;margin:48px 0 8px">${titel}</h1><p class="lead" style="margin-bottom:32px">${lead}</p>
${gruppen.map(([h, items]) => `<h2 style="font-size:1.25rem;margin:28px 0 12px">${h}</h2><ul style="list-style:none;padding:0;margin:0">${items.map(i => `<li style="display:grid;grid-template-columns:22px 1fr;gap:12px;margin:0 0 10px"><span style="width:18px;height:18px;margin-top:4px;border-radius:3px;box-shadow:inset 0 0 0 1.5px var(--navy)"></span><span>${i}</span></li>`).join('')}</ul>`).join('')}
<p class="small muted" style="margin-top:48px">${name} Segel- und Motorbootschule ist eine erfundene Musterschule. Alle Angaben sind Beispiele.</p></div></body></html>`;
  fs.writeFileSync(tmp, html);
  await p.goto('file://' + tmp, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(dist, 'assets', 'downloads', datei + '.pdf'), format: 'A4', printBackground: true });
}
fs.unlinkSync(tmp);
await b.close();
console.log('Marke erzeugt:', name);
