// Prüft Abschnittsköpfe mit Link rechts: schließt der Link bündig mit dem Inhalt darunter ab?
import { chromium } from 'playwright-core'
import fs from 'fs'; import path from 'path'
const dist = process.argv[2], base = process.argv[3]
const seiten = []
const lauf = (d) => { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); if (fs.statSync(p).isDirectory()) lauf(p); else if (f === 'index.html') seiten.push(path.relative(dist, path.dirname(p))) } }
lauf(dist)
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' })
for (const w of (process.argv[4] || '768,1024,1440,1920').split(',').map(Number)) {
  const pg = await b.newPage({ viewport: { width: w, height: 900 } })
  for (const s of seiten) {
    await pg.goto(base + (s ? s + '/' : ''))
    const r = await pg.evaluate(() => [...document.querySelectorAll('.section-head--row')].map((h) => {
      const link = h.querySelector(':scope > a'); if (!link) return null
      const wrap = h.parentElement.getBoundingClientRect()
      let rechts = 0
      for (const el of [...h.parentElement.children].filter((x) => x !== h)) for (const k of [el, ...el.querySelectorAll('*')]) { const q = k.getBoundingClientRect(); if (q.width) rechts = Math.max(rechts, q.right) }
      return { kopf: h.querySelector('h2')?.textContent.trim(), link: Math.round(link.getBoundingClientRect().right), inhalt: Math.round(rechts) }
    }).filter(Boolean))
    for (const x of r) if (Math.abs(x.link - x.inhalt) > 2) console.log(w, '/' + s, x)
  }
}
await b.close()
