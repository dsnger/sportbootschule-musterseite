import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: 390, height: 844 } });
for (const u of ['', 'kurse/sbf-binnen-motor/', 'buchen/']) {
await p.goto('http://localhost:8080/' + u, { waitUntil: 'networkidle' });
console.log(u, await p.evaluate(() => {
  const b = document.querySelector('.btn-primary'); const s = getComputedStyle(b);
  const sichtbar = (e) => { const s = getComputedStyle(e); const r = e.getBoundingClientRect(); return s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05 && r.width > 2 && r.height > 2 };
  return [s.backgroundColor, s.paddingTop, s.transition, [...document.querySelectorAll('a[href],button')].filter(e => { if (!sichtbar(e)) return false; const r = e.getBoundingClientRect(); return r.width < 24 || r.height < 24 }).map(e => e.outerHTML.slice(0, 90) + ' ' + Math.round(e.getBoundingClientRect().height))];
}));
}
await b.close();
