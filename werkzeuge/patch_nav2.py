p='assets/css/stil.css'; s=open(p).read()
s="\n".join(l for l in s.split("\n") if not l.startswith(".mobile-nav-sub"))
s=s.replace('.mobile-nav-list .nav-sub { padding: 0 0 var(--s3) var(--s4); }','.mobile-nav-list .nav-sub { position: static; transform: none; width: auto; min-width: 0; padding: 0 0 var(--s3) var(--s4); background: none; border-radius: 0; box-shadow: none; }\n.mobile-nav-list .nav-sub::before { display: none; }')
open(p,'w').write(s)
p='assets/js/seite.js'; s=open(p).read()
s=s.replace('var focusables = function () { return $$("a[href], button:not([disabled])", menu).filter(function (el) { return el.tabIndex !== -1; }); };',
 'var focusables = function () { return $$("a[href], button:not([disabled])", menu).filter(function (el) { return el.tabIndex !== -1 && el.getClientRects().length > 0; }); };')
s=s.replace('''  /* Buchungsleiste auf Kursseiten (nur Handy) */''','''  /* Untermenüs: Disclosure-Muster. Klick und Tastatur öffnen, Escape schließt, Hover nur mit Maus */
  var toggles = $$(".nav-toggle, .mobile-toggle");
  var setze = function (btn, auf) {
    var p = document.getElementById(btn.getAttribute("aria-controls"));
    btn.setAttribute("aria-expanded", auf ? "true" : "false");
    if (p) p.hidden = !auf;
  };
  var schliesseAlle = function (ausser) { toggles.forEach(function (t) { if (t !== ausser && t.classList.contains("nav-toggle")) setze(t, false); }); };
  toggles.forEach(function (btn) {
    var li = btn.parentElement;
    btn.addEventListener("click", function () {
      var auf = btn.getAttribute("aria-expanded") !== "true";
      if (btn.classList.contains("nav-toggle")) schliesseAlle(btn);
      setze(btn, auf);
    });
    if (!btn.classList.contains("nav-toggle")) return;
    li.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && btn.getAttribute("aria-expanded") === "true") { ev.preventDefault(); setze(btn, false); btn.focus(); }
    });
    li.addEventListener("focusout", function (ev) { if (ev.relatedTarget && !li.contains(ev.relatedTarget)) setze(btn, false); });
    var zu = null;
    li.addEventListener("pointerenter", function (ev) { if (ev.pointerType !== "mouse") return; clearTimeout(zu); schliesseAlle(btn); setze(btn, true); });
    li.addEventListener("pointerleave", function (ev) { if (ev.pointerType !== "mouse") return; zu = setTimeout(function () { setze(btn, false); }, 200); });
  });
  document.addEventListener("click", function (ev) { if (!ev.target.closest(".has-sub")) schliesseAlle(null); });
  /* Mobil: Bereich der aktuellen Seite aufgeklappt zeigen */
  $$(".mobile-toggle").forEach(function (btn) {
    var p = document.getElementById(btn.getAttribute("aria-controls"));
    if (p && p.querySelector('[aria-current="page"]')) setze(btn, true);
  });

  /* Buchungsleiste auf Kursseiten (nur Handy) */''')
open(p,'w').write(s)
