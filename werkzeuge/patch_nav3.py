p='assets/js/seite.js'; s=open(p).read()
s=s.replace('''    btn.addEventListener("click", function () {
      var auf''','''    btn.addEventListener("click", function () {
      if (btn.dataset.hover) { btn.dataset.hover = ""; setze(btn, true); return; }
      var auf''')
s=s.replace('schliesseAlle(btn); setze(btn, true); });','schliesseAlle(btn); if (btn.getAttribute("aria-expanded") !== "true") btn.dataset.hover = "1"; setze(btn, true); });')
s=s.replace('zu = setTimeout(function () { setze(btn, false); }, 200); });','btn.dataset.hover = ""; zu = setTimeout(function () { setze(btn, false); }, 200); });')
open(p,'w').write(s)
