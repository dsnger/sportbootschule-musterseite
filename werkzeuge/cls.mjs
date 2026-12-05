import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: +(process.argv[3]||390), height: +(process.argv[4]||844) } });
await p.goto('http://localhost:8080/' + (process.argv[2] || 'buchen/'), { waitUntil: 'load' }); await p.waitForTimeout(1000);
console.log(JSON.stringify(await p.evaluate(() => new Promise(res => { const out = [];
  new PerformanceObserver(l => l.getEntries().forEach(e => out.push({ v: +e.value.toFixed(3), t: Math.round(e.startTime), src: e.sources.map(s => (s.node && (s.node.id || s.node.className || s.node.nodeName)) + ' ' + JSON.stringify([s.previousRect.y, s.currentRect.y])) }))).observe({ type: 'layout-shift', buffered: true });
  setTimeout(() => res(out), 300); })), null, 1));
await b.close();
