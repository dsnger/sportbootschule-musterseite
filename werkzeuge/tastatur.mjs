import { chromium } from '/home/user/muster/node_modules/playwright-core/index.mjs'
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' })
for (const [w,h] of [[1440,900],[390,844]]) { const p = await b.newPage({ viewport: { width: w, height: h } })
for (const s of ['', 'kurse/sks/', 'termine/', 'buchen/', 'kontakt/']) {
  await p.goto('http://localhost:8765/'+s); await p.waitForTimeout(200)
  const probleme = new Set(); let n=0, erste=null, wieder=false
  for (let i=0;i<400;i++) { await p.keyboard.press('Tab'); await p.waitForTimeout(15)
    const r = await p.evaluate(() => { const a=document.activeElement; if (!a || a===document.body) return null; const q=a.getBoundingClientRect(); const c=getComputedStyle(a); const kopf=document.querySelector('.site-header').getBoundingClientRect().bottom; const bar=document.querySelector('.book-bar'); const bq=bar?bar.getBoundingClientRect():null
      const sichtbar = c.outlineStyle!=='none' && parseFloat(c.outlineWidth)>=2 || c.boxShadow!=='none' && a.matches(':focus-visible')
      const verdeckt = (a.closest('.site-header')||a.closest('.book-bar')||a.closest('.anchor-nav')) ? false : (q.top < kopf-2 || (bq && bq.top < innerHeight-2 && q.bottom > bq.top+2))
      return { id: (a.textContent||a.getAttribute('aria-label')||a.name||a.tagName).trim().slice(0,30)+'|'+a.tagName, sichtbar, verdeckt, w:q.width } })
    if (!r) continue; n++
    if (erste===null) erste=r.id; else if (r.id===erste && n>3) { wieder=true; break }
    if (!r.sichtbar && r.w>0) probleme.add('kein Fokusrahmen: '+r.id)
    if (r.verdeckt) probleme.add('verdeckt: '+r.id) }
  // rückwärts
  let back=0; for (let i=0;i<5;i++){ await p.keyboard.press('Shift+Tab'); back++ }
  console.log(w, '/'+s, 'Tab-Stopps', n, wieder?'(Runde komplett)':'(nicht komplett)', [...probleme].slice(0,8)) } }
await b.close()
