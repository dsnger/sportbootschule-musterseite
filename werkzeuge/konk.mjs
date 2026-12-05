import { chromium } from '/home/user/muster/node_modules/playwright-core/index.mjs'
import fs from 'fs'; import path from 'path'
const dist='/home/user/sportbootschule-musterseite/dist'; const seiten=[]
const lauf=(d)=>{for(const f of fs.readdirSync(d)){const p=path.join(d,f); if(fs.statSync(p).isDirectory()) lauf(p); else if(f==='index.html') seiten.push(path.relative(dist,path.dirname(p)))}}; lauf(dist)
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' })
const ergebnis = {}
for (const [w,h] of [[390,844],[1440,900]]) { const p = await b.newPage({ viewport: { width: w, height: h } })
for (const s of seiten) { await p.goto('http://localhost:8765/' + (s? s+'/':'')); await p.waitForTimeout(100)
  const H = await p.evaluate(()=>document.documentElement.scrollHeight)
  for (let y=0; y<H; y+=Math.round(h*0.8)) { await p.evaluate(y=>scrollTo(0,y), y); await p.waitForTimeout(250)
    const r = await p.evaluate(() => [...document.querySelectorAll('.btn-primary')].filter(b => { const q=b.getBoundingClientRect(); const c=getComputedStyle(b); return q.width && q.bottom>0 && q.top<innerHeight && c.visibility!=='hidden' && !b.closest('[hidden]') && c.backgroundColor==='rgb(178, 63, 14)' }).map(b=>b.textContent.trim().slice(0,30)))
    if (r.length>1) { const k=`${w} /${s} | ${r.join(' + ')}`; ergebnis[k]=(ergebnis[k]||0)+1 } } } }
for (const k of Object.keys(ergebnis)) console.log(k)
await b.close()
