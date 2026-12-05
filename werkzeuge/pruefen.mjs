// Crawlt alle Seiten: Konsolenfehler, kaputte interne Links, axe, Screenshots
import { chromium } from 'playwright-core';
import fs from 'fs';
const BASE = process.env.BASE || 'http://localhost:8080/';
const axe = fs.readFileSync('node_modules/axe-core/axe.min.js', 'utf8');
const shots = process.argv.includes('--shots');
const only = process.argv.find(a => a.startsWith('--nur='))?.slice(6);
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
const p = await ctx.newPage();
const errs = [];
p.on('console', m => { if (m.type() === 'error') errs.push(p.url() + ' :: ' + m.text()); });
p.on('pageerror', e => errs.push(p.url() + ' :: ' + e.message));
const seen = new Set(), queue = only ? [BASE + only] : [BASE], broken = [], axeOut = {};
const status = {};
while (queue.length) {
  const u = queue.shift(); if (seen.has(u)) continue; seen.add(u);
  const r = await p.goto(u, { waitUntil: 'load' });
  status[u] = r.status();
  if (r.status() >= 400) { broken.push(u); continue; }
  if (!r.headers()['content-type']?.includes('html')) continue;
  const links = await p.$$eval('a[href], link[href], img[src], source[srcset]', els => els.flatMap(e => e.srcset ? e.srcset.split(',').map(s => new URL(s.trim().split(' ')[0], location.href).href) : [e.href || e.src]));
  for (const l of links.filter(x => typeof x === 'string')) {
    const x = l.split('#')[0];
    if (x.startsWith(BASE) && !x.includes('?') && !seen.has(x) && !only) {
      if (/\.(html|\/)$/.test(x) || x.endsWith('/') || !/\.[a-z0-9]+$/i.test(new URL(x).pathname)) queue.push(x);
      else if (!status[x]) { const rr = await ctx.request.get(x); status[x] = rr.status(); if (rr.status() >= 400) broken.push(x + ' (von ' + u + ')'); }
    }
  }
  // Anker prüfen
  const badAnchors = await p.$$eval('a[href*="#"]', as => as.filter(a => a.origin === location.origin && a.pathname === location.pathname && a.hash.length > 1 && !document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a => a.getAttribute('href')));
  if (badAnchors.length) broken.push(u + ' Anker: ' + badAnchors.join(', '));
  await p.addScriptTag({ content: axe });
  const res = await p.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map(v => ({ id: v.id, n: v.nodes.length, t: v.nodes.slice(0, 3).map(n => n.target.join(' ')) })));
  if (res.length) axeOut[u.replace(BASE, '/')] = res;
}
console.log('Seiten:', [...seen].filter(u => status[u] < 400).length);
console.log('Kaputt:', broken.length ? broken : 'keine');
console.log('Konsole:', errs.length ? errs : 'keine');
console.log('axe:', JSON.stringify(axeOut, null, 1));
fs.writeFileSync('/tmp/seiten.json', JSON.stringify([...seen].filter(u => status[u] === 200 && !/\.\w+$/.test(new URL(u).pathname) || u.endsWith('.html'))));
await b.close();
