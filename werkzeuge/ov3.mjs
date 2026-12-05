import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
await p.goto('http://localhost:8080/toerns/');
console.log(await p.evaluate(() => { const x = [...document.querySelectorAll('p')].find(p => p.textContent.includes('Von Heiligenhafen')); const s = getComputedStyle(x); return [x.outerHTML.slice(0, 80), s.maxWidth, x.getBoundingClientRect().width, s.fontSize]; }));
await b.close();
