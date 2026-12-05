import { chromium } from 'playwright-core';
const [,, w, ...pages] = process.argv;
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: +w, height: +w < 800 ? 844 : 900 }, deviceScaleFactor: 1 });
for (const pg of pages) {
  await p.goto('http://localhost:8080/' + pg, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager')); await p.waitForLoadState('networkidle'); await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } window.scrollTo(0, 0); });
  await p.waitForTimeout(200);
  const name = '/tmp/shot-' + w + '-' + (pg.replace(/[\/?=&]+/g, '_') || 'home') + '.png';
  await p.screenshot({ path: name, fullPage: true });
  console.log(name);
}
await b.close();
