import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: +process.argv[2], height: 844 } });
for (const pg of process.argv.slice(3)) {
await p.goto('http://localhost:8080/' + pg);
const r = await p.evaluate(() => { const W = document.documentElement.clientWidth; return [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); if (!(r.right > W + 1 && r.width > 0)) return false; for (let a = e.parentElement; a; a = a.parentElement) { const o = getComputedStyle(a).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden') return false; } return true; }).slice(0, 8).map(e => e.tagName + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().right)); });
const sw = await p.evaluate(() => document.documentElement.scrollWidth); console.log(pg || '/', sw, JSON.stringify(r));
}
await b.close();
