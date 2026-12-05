import { chromium } from '/home/user/muster/node_modules/playwright-core/index.mjs'
import fs from 'fs'; import path from 'path'
const dist='/home/user/sportbootschule-musterseite/dist'; const seiten=[]
const lauf=(d)=>{for(const f of fs.readdirSync(d)){const p=path.join(d,f); if(fs.statSync(p).isDirectory()) lauf(p); else if(f==='index.html') seiten.push(path.relative(dist,path.dirname(p)))}}; lauf(dist)
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' })
let n=0, fehl=0
for (const w of [390,1440]) { const p = await b.newPage({ viewport: { width: w, height: 900 } })
for (const s of seiten) { await p.goto('http://localhost:8765/' + (s? s+'/':''))
  const r = await p.evaluate(() => {
    const out = []
    for (const c of document.querySelectorAll('.card-link')) { c.scrollIntoView({block:'start'}); const q=c.getBoundingClientRect()
      for (const [fx,fy] of [[.05,.05],[.5,.3],[.95,.6],[.5,.97],[.9,.97]]) { const y=q.top+q.height*fy; if (y<70||y>innerHeight-5) continue; const el=document.elementFromPoint(q.left+q.width*fx,y); out.push(el && el.closest('a') && c.contains(el.closest('a')) && getComputedStyle(el).cursor==='pointer' ? 'ok' : 'FEHLT '+(el?.outerHTML.slice(0,80))) } }
    // Pfeil-Texte ohne Link
    for (const sp of document.querySelectorAll('span.link-arrow')) if (!sp.closest('.card-link')) out.push('PFEIL ohne Karte: '+sp.textContent.trim())
    return out })
  for (const x of r) { n++; if (x!=='ok') { fehl++; console.log(w,'/'+s,x) } } } }
console.log('Punkte', n, 'Fehler', fehl); await b.close()
