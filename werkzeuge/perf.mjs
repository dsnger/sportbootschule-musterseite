import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
for (const u of ['', 'kurse/sbf-binnen-motor/', 'termine/', 'buchen/']) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
  const p = await ctx.newPage();
  const cdp = await ctx.newCDPSession(p);
  await cdp.send('Network.enable');
  await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6 * 1024 * 1024 / 8, uploadThroughput: 750 * 1024 / 8 });
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  let bytes = 0; p.on('response', async r => { try { bytes += (await r.body()).length; } catch {} });
  await p.goto('http://localhost:8080/' + u, { waitUntil: 'load' });
  await p.waitForTimeout(1500);
  const m = await p.evaluate(() => new Promise(res => { let lcp = 0, cls = 0;
    new PerformanceObserver(l => l.getEntries().forEach(e => lcp = e.startTime)).observe({ type: 'largest-contentful-paint', buffered: true });
    new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) cls += e.value; })).observe({ type: 'layout-shift', buffered: true });
    setTimeout(() => res({ lcp: Math.round(lcp), cls: +cls.toFixed(3) }), 500); }));
  console.log(u || '/', m, Math.round(bytes / 1024) + ' KB');
  await ctx.close();
}
await b.close();
