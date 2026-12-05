p='assets/js/seite.js'; s=open(p).read()
s=s.replace('''  /* Buchungsleiste auf Kursseiten (nur Handy) */''','''  /* Kopf-Button: nur ein roter Haupt-Button im Blick. Ist ein roter Button im Inhalt sichtbar, tritt der Kopf-Button zurück. */
  var kopfCta = $(".site-header .header-cta");
  var roteImInhalt = $$("main .btn-primary");
  if (kopfCta && roteImInhalt.length && "IntersectionObserver" in window) {
    var sichtbar = new Set();
    var kopfHoehe = ($(".site-header") || {}).offsetHeight || 72;
    var io = new IntersectionObserver(function (eintraege) {
      eintraege.forEach(function (en) { if (en.isIntersecting) sichtbar.add(en.target); else sichtbar.delete(en.target); });
      var leise = sichtbar.size > 0;
      kopfCta.classList.toggle("btn-primary", !leise);
      kopfCta.classList.toggle("btn-secondary", leise);
    }, { rootMargin: "-" + kopfHoehe + "px 0px 0px 0px" });
    roteImInhalt.forEach(function (b) { io.observe(b); });
  }

  /* Buchungsleiste auf Kursseiten (nur Handy) */''')
open(p,'w').write(s)
