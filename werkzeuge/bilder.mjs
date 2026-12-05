import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
for (const [w, dpr] of [[390, 3], [1440, 1], [1920, 1], [1920, 2]]) {
  const p = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: dpr });
  const bad = [];
  for (const u of ['', 'kurse/', 'kurse/sks/', 'toerns/', 'ueber-uns/', 'ueber-uns/team/', 'firmen-und-gruppen/', 'wissen/']) {
    await p.goto('http://localhost:8080/' + u);
    await p.evaluate(() => document.querySelectorAll('img').forEach(i => i.loading = 'eager'));
    await p.waitForLoadState('networkidle');
    const r = await p.evaluate(() => [...document.querySelectorAll('img')].filter(i => i.width > 0).map(i => ({ s: i.currentSrc.split('/').pop(), f: +(i.getBoundingClientRect().width / i.naturalWidth).toFixed(2), h: +(i.getBoundingClientRect().height / i.naturalHeight).toFixed(2) })));
    r.filter(x => Math.max(x.f, x.h) > 1.25).forEach(x => bad.push(u + ' ' + JSON.stringify(x)));
  }
  console.log(w, 'dpr', dpr, bad.length ? bad : 'alle scharf (CSS-Pixel)');
  await p.close();
}
await b.close();
