// Prüft jede Seite einer Variante bei 1440 und 390 px: nie zwei Haupt-Buttons zugleich im Bild,
// Klickflächen ab 24 px, kein waagrechter Überlauf, keine fehlgeschlagenen Anfragen (auch Fotos aus dem Wurzelordner).
// Aufruf: node varianten_pruefen.mjs http://localhost:8080/variante-a/ ../dist-variante-a
import { chromium } from 'playwright-core';
import fs from 'fs'; import path from 'path';
const [,, base, dist] = process.argv;
const seiten = [];
const lauf = d => { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); if (fs.statSync(p).isDirectory()) { if (!p.includes('assets')) lauf(p); } else if (f === 'index.html') seiten.push(path.relative(dist, path.dirname(p))); } };
lauf(dist);
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const funde = [];
for (const w of [1440, 390]) {
  const ctx = await b.newContext({ viewport: { width: w, height: w > 500 ? 900 : 844 } });
  const p = await ctx.newPage();
  p.on('response', r => { if (r.status() >= 400) funde.push(`${w} ${r.status()} ${r.url()}`); });
  for (const s of seiten) {
    const url = base + (s ? s + '/' : '');
    await p.goto(url, { waitUntil: 'networkidle' });
    const r = await p.evaluate(async () => {
      const out = [];
      if (document.documentElement.scrollWidth > innerWidth + 1) out.push('Überlauf ' + document.documentElement.scrollWidth);
      const sichtbar = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); const kh = (document.querySelector('.site-header') || {}).offsetHeight || 0; return r.width > 0 && r.height > 0 && r.bottom > kh && r.top < innerHeight && cs.visibility !== 'hidden' && !el.closest('[hidden]') && cs.opacity !== '0'; };
      const H = document.documentElement.scrollHeight;
      for (let y = 0; y < H; y += Math.round(innerHeight / 2)) {
        window.scrollTo(0, y); await new Promise(r => setTimeout(r, 380));
        const prim = [...document.querySelectorAll('.btn-primary')].filter(sichtbar).filter(el => { const t = getComputedStyle(el.closest('.book-bar') || el).transform; return !el.closest('.book-bar') || t === 'none'; });
        if (prim.length > 1) out.push(`2 Haupt-Buttons bei y=${y}: ` + prim.map(e => e.textContent.trim()).join(' | '));
      }
      window.scrollTo(0, 0);
      for (const el of document.querySelectorAll('a[href], button, summary, input, select')) {
        const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
        if (!r.width || cs.display === 'inline' || el.closest('[hidden]') || cs.visibility === 'hidden' || el.classList.contains('skip')) continue;
        if (el.type === 'checkbox' || el.type === 'radio') continue;
        if (r.width < 24 || r.height < 24) out.push(`klein ${Math.round(r.width)}x${Math.round(r.height)} ${el.tagName} ${el.className} „${el.textContent.trim().slice(0, 30)}“`);
      }
      return [...new Set(out)];
    });
    r.forEach(x => funde.push(`${w} /${s} ${x}`));
  }
  await ctx.close();
}
await b.close();
console.log(seiten.length, 'Seiten je Breite');
console.log(funde.length ? funde.join('\n') : 'keine Funde');
