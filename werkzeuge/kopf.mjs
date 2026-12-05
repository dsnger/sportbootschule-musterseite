import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
for (const w of [320, 360, 390, 414]) {
  const p = await b.newPage({ viewport: { width: w, height: 700 } });
  await p.goto('http://localhost:8080/');
  console.log(w, await p.evaluate(() => { const m = document.querySelector('.site-header .menu-btn').getBoundingClientRect(); const br = document.querySelector('.site-header .brand').getBoundingClientRect(); return [Math.round(br.right), Math.round(m.left), Math.round(m.right), innerWidth]; }));
  if (w === 390) await p.screenshot({ path: '/tmp/kopf.png', clip: { x: 0, y: 0, width: 390, height: 80 } });
}
await b.close();
