/* Ankerlicht Musterschule: Navigation, Filter, Kursfinder und Musterbuchung. Ohne Fremdskripte. */
(function () {
  "use strict";
  var script = document.currentScript;
  var ROOT = script ? script.src.replace(/assets\/js\/seite\.js.*$/, "") : "/";
  function url(p) { return ROOT + String(p).replace(/^\//, ""); }
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function euro(n) {
    var ganz = Math.round(n * 100) % 100 === 0;
    return n.toLocaleString("de-DE", { minimumFractionDigits: ganz ? 0 : 2, maximumFractionDigits: 2 }) + " €";
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function json(id) { var el = document.getElementById(id); return el ? JSON.parse(el.textContent) : null; }
  var params = new URLSearchParams(location.search);

  /* Kopfzeile: Schatten beim Scrollen */
  var kopf = $("#kopf");
  if (kopf) {
    var onScroll = function () { kopf.classList.toggle("is-scrolled", window.scrollY > 4); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Mobilmenü als Dialog mit Fokusfalle */
  var menu = $("#mobilmenue");
  var opener = $(".site-header .menu-btn");
  if (menu && opener) {
    var lastFocus = null;
    var focusables = function () { return $$("a[href], button:not([disabled])", menu).filter(function (el) { return el.tabIndex !== -1 && el.getClientRects().length > 0; }); };
    var close = function () {
      menu.hidden = true; menu.classList.remove("is-open");
      opener.setAttribute("aria-expanded", "false");
      document.documentElement.style.overflow = "";
      if (lastFocus) lastFocus.focus();
    };
    var open = function () {
      lastFocus = document.activeElement;
      menu.hidden = false; menu.classList.add("is-open");
      opener.setAttribute("aria-expanded", "true");
      document.documentElement.style.overflow = "hidden";
      var f = focusables(); if (f.length) f[0].focus();
    };
    opener.addEventListener("click", open);
    $(".menu-close", menu).addEventListener("click", close);
    menu.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") { ev.preventDefault(); close(); return; }
      if (ev.key !== "Tab") return;
      var f = focusables(), first = f[0], last = f[f.length - 1];
      if (ev.shiftKey && document.activeElement === first) { ev.preventDefault(); last.focus(); }
      else if (!ev.shiftKey && document.activeElement === last) { ev.preventDefault(); first.focus(); }
    });
    menu.addEventListener("click", function (ev) { var a = ev.target.closest("a[href^='#']"); if (a) close(); });
    window.matchMedia("(min-width: 1220px)").addEventListener("change", function (m) { if (m.matches && !menu.hidden) close(); });
  }

  /* Untermenüs: Disclosure-Muster. Klick und Tastatur öffnen, Escape schließt, Hover nur mit Maus */
  var toggles = $$(".nav-toggle, .mobile-toggle");
  var setze = function (btn, auf) {
    var p = document.getElementById(btn.getAttribute("aria-controls"));
    btn.setAttribute("aria-expanded", auf ? "true" : "false");
    if (p) p.hidden = !auf;
  };
  /* In einer festen Seitenleiste bleiben Untermenüs offen, bis man sie selbst schließt (kein Hover, kein Klick daneben) */
  var inLeiste = function (t) { return !!t.closest("[data-seitenleiste]") && window.matchMedia("(min-width: 1220px)").matches; };
  var schliesseAlle = function (ausser) { toggles.forEach(function (t) { if (t !== ausser && t.classList.contains("nav-toggle") && !inLeiste(t)) setze(t, false); }); };
  toggles.forEach(function (btn) {
    var li = btn.parentElement;
    btn.addEventListener("click", function () {
      if (btn.dataset.hover) { btn.dataset.hover = ""; setze(btn, true); return; }
      var auf = btn.getAttribute("aria-expanded") !== "true";
      if (btn.classList.contains("nav-toggle")) schliesseAlle(btn);
      setze(btn, auf);
    });
    if (!btn.classList.contains("nav-toggle")) return;
    li.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && btn.getAttribute("aria-expanded") === "true") { ev.preventDefault(); setze(btn, false); btn.focus(); }
    });
    li.addEventListener("focusout", function (ev) { if (!inLeiste(btn) && ev.relatedTarget && !li.contains(ev.relatedTarget)) setze(btn, false); });
    var zu = null;
    li.addEventListener("pointerenter", function (ev) { if (ev.pointerType !== "mouse" || inLeiste(btn)) return; clearTimeout(zu); schliesseAlle(btn); if (btn.getAttribute("aria-expanded") !== "true") btn.dataset.hover = "1"; setze(btn, true); });
    li.addEventListener("pointerleave", function (ev) { if (ev.pointerType !== "mouse" || inLeiste(btn)) return; btn.dataset.hover = ""; zu = setTimeout(function () { setze(btn, false); }, 200); });
  });
  document.addEventListener("click", function (ev) { if (!ev.target.closest(".has-sub")) schliesseAlle(null); });
  /* Mobil und in der Seitenleiste: Bereich der aktuellen Seite aufgeklappt zeigen */
  $$(".mobile-toggle, [data-seitenleiste] .nav-toggle").forEach(function (btn) {
    var p = document.getElementById(btn.getAttribute("aria-controls"));
    if (p && p.querySelector('[aria-current="page"]')) setze(btn, true);
  });

  /* Kopf-Button: nur ein roter Haupt-Button im Blick. Ist ein roter Button im Inhalt sichtbar, tritt der Kopf-Button zurück. */
  var kopfCta = $(".site-header .header-cta");
  var roteImInhalt = $$("main .btn-primary");
  if (kopfCta && !kopfCta.hasAttribute("data-fest") && "IntersectionObserver" in window) {
    var sichtbar = new Set();
    var kopf2 = $(".site-header");
    /* Eine Seitenleiste verdeckt oben nichts; ein Kopf über die ganze Breite schon */
    var kopfHoehe = !kopf2 ? 72 : (kopf2.getBoundingClientRect().width < window.innerWidth / 2 ? 0 : kopf2.offsetHeight);
    var io = new IntersectionObserver(function (eintraege) {
      eintraege.forEach(function (en) { if (en.isIntersecting) sichtbar.add(en.target); else sichtbar.delete(en.target); });
      var leise = sichtbar.size > 0;
      kopfCta.classList.toggle("btn-primary", !leise);
      kopfCta.classList.toggle("btn-secondary", leise);
    }, { rootMargin: "-" + kopfHoehe + "px 0px 0px 0px" });
    roteImInhalt.forEach(function (b) { io.observe(b); });
    /* Später eingefügte Haupt-Buttons (z. B. Ergebnis im Kursfinder) ebenfalls beobachten */
    if ("MutationObserver" in window) {
      new MutationObserver(function () {
        $$("main .btn-primary").forEach(function (b) { if (roteImInhalt.indexOf(b) < 0) { roteImInhalt.push(b); io.observe(b); } });
      }).observe($("main"), { childList: true, subtree: true });
    }
  }

  /* Buchungsleiste auf Kursseiten (nur Handy) */
  var bar = $("#book-bar"), heroActions = $("#hero-actions");
  if (bar && heroActions && "IntersectionObserver" in window) {
    var barLink = $("a", bar);
    var termine = $("#termine");
    var heroVisible = true, termineVisible = false;
    var update = function () {
      var show = !heroVisible && !termineVisible;
      bar.classList.toggle("is-visible", show);
      bar.setAttribute("aria-hidden", show ? "false" : "true");
      barLink.tabIndex = show ? 0 : -1;
    };
    new IntersectionObserver(function (e) { heroVisible = e[0].isIntersecting; update(); }).observe(heroActions);
    if (termine) new IntersectionObserver(function (e) { termineVisible = e[0].isIntersecting; update(); }).observe(termine);
    /* Tastatur: ein fokussiertes Element darf nicht unter der Buchungsleiste liegen */
    var freiLegen = function (el) {
      if (!el || el === document.body || !bar.classList.contains("is-visible") || bar.contains(el) || !el.matches(":focus-visible")) return;
      var q = el.getBoundingClientRect(), bq = bar.getBoundingClientRect();
      if (q.bottom > bq.top - 8 && q.top < bq.bottom) window.scrollBy({ top: q.bottom - bq.top + 16, behavior: "auto" });
    };
    document.addEventListener("focusin", function (ev) {
      var el = ev.target;
      requestAnimationFrame(function () { freiLegen(el); });
      setTimeout(function () { if (document.activeElement === el) freiLegen(el); }, 350);
    });
    bar.addEventListener("transitionend", function () { freiLegen(document.activeElement); });
    window.addEventListener("scrollend", function () { freiLegen(document.activeElement); });
  }

  /* Sprungnavigation: aktiver Abschnitt */
  var anchorLinks = $$(".anchor-nav a");
  if (anchorLinks.length && "IntersectionObserver" in window) {
    var map = {};
    anchorLinks.forEach(function (a) { var s = document.getElementById(a.hash.slice(1)); if (s) map[s.id] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        anchorLinks.forEach(function (a) { a.classList.remove("is-active"); a.removeAttribute("aria-current"); });
        var a = map[en.target.id]; if (a) { a.classList.add("is-active"); a.setAttribute("aria-current", "location"); }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }

  /* Terminfilter */
  var tf = $("#termin-filter");
  if (tf) {
    var rows = $$("#terminliste li.date-row"), gruppen = $$("#terminliste .month-group"), count = $("#termin-count"), leer = $("#termin-leer");
    var fKat = $("#f-kat"), fMon = $("#f-monat");
    if (params.get("kat")) fKat.value = params.get("kat");
    var apply = function () {
      var n = 0;
      rows.forEach(function (r) {
        var ok = (!fKat.value || r.dataset.kat === fKat.value) && (!fMon.value || r.dataset.monat === fMon.value);
        r.hidden = !ok; if (ok) n++;
      });
      gruppen.forEach(function (g) { g.hidden = !$$("li.date-row", g).some(function (r) { return !r.hidden; }); });
      count.textContent = n === 1 ? "1 Termin" : n + " Termine";
      leer.hidden = n > 0;
    };
    fKat.addEventListener("change", apply); fMon.addEventListener("change", apply);
    tf.addEventListener("reset", function () { setTimeout(apply, 0); });
    tf.addEventListener("submit", function (ev) { ev.preventDefault(); });
    apply();
  }

  /* Kursfinder */
  var finder = $("#finder");
  if (finder) {
    var kurse = json("finder-daten");
    var regel = function (was, wo, schein) {
      if (was === "probieren") {
        if (wo === "see") return ["toern-kurz", "Ein Wochenende an Bord einer Yacht auf der Ostsee, ohne Vorkenntnisse und ohne Prüfung.", "segelgrundkurs"];
        return ["segelgrundkurs", "Zwei Wochenenden in der Jolle auf der Dove-Elbe. Danach wissen Sie, ob Segeln Ihr Ding ist.", "motorboot-praxis"];
      }
      if (schein === "sks") {
        if (was === "motor") return ["skippertraining", "Mit dem SKS fehlt Ihnen kein Schein mehr. Im Training üben Sie Hafenmanöver und Notfälle mit eigener Crew.", "seminar"];
        return ["sss", "Der nächste Schritt nach dem SKS: für Yachten in küstennahen Seegewässern bis 30 Seemeilen.", "skippertraining"];
      }
      if (schein === "see") {
        if (was === "motor") return wo === "see" ? ["skippertraining", "Ihr Schein gilt schon auf See. Im Training gewinnen Sie Sicherheit bei Manövern und Wetter.", "funk"]
          : ["sbf-binnen-motor", "Mit dem SBF See fällt die Theorie für Binnen kürzer aus.", "funk"];
        return ["sks", "Der Sportküstenschifferschein: für Charteryachten an Nord- und Ostsee und im Mittelmeer.", "funk"];
      }
      if (schein === "binnen") {
        if (wo === "binnen") return was === "motor" ? ["motorboot-praxis", "Ihr Schein reicht für Flüsse und Seen. Eine Praxisstunde frischt Anlegen und Schleusen auf.", "seminar"]
          : ["segelgrundkurs", "Mehr Zeit an der Pinne: Wenden, Halsen und Anlegen bei verschiedenen Windstärken.", "sbf-binnen-segel"];
        return ["sbf-see", "Für Küste und Meer brauchen Sie zusätzlich den SBF See. Ihr Binnenschein verkürzt die Praxis nicht, die Theorie kennen Sie aber schon zum Teil.", "funk"];
      }
      if (was === "motor") {
        if (wo === "binnen") return ["sbf-binnen-motor", "Für Motorboote über 15 PS auf Flüssen, Kanälen und Seen in ganz Deutschland.", "motorboot-praxis"];
        if (wo === "see") return ["sbf-see", "Für Motorboote über 15 PS auf Nord- und Ostsee und für Charter im Ausland.", "funk"];
        return ["sbf-kombi", "Beide Scheine in einem Kurs, mit einem Prüfungstermin. Günstiger als zwei Einzelkurse.", "funk"];
      }
      if (was === "segel") {
        if (wo === "binnen") return ["sbf-binnen-segel", "Für Segelboote und Motorboote auf Binnengewässern, mit Praxis in der Jolle.", "segelgrundkurs"];
        if (wo === "see") return ["sbf-see", "Der erste Schein für Yachten auf See. Danach folgt der SKS für Charteryachten.", "toern-ausbildung"];
        return ["sbf-kombi", "Binnen und See in einem Kurs. Segeln lernen Sie danach im Grundkurs oder auf dem Ausbildungstörn.", "segelgrundkurs"];
      }
      if (wo === "binnen") return ["sbf-binnen-segel", "Der Segelschein Binnen gilt auch für Motorboote. Ein Kurs, eine Prüfung.", "sbf-binnen-motor"];
      return ["sbf-kombi", "Binnen und See in einem Kurs, für Motor und als Grundlage für den SKS.", "sks"];
    };
    var renderFinder = function () {
      var v = function (n) { var el = $("input[name='" + n + "']:checked", finder); return el ? el.value : ""; };
      var r = regel(v("was"), v("wo"), v("schein"));
      var k = kurse[r[0]];
      $("#fr-name").textContent = k.name;
      $("#fr-why").textContent = r[1];
      $("#fr-preis").textContent = k.preis;
      $("#fr-dauer").textContent = k.dauer;
      var link = $("#fr-link"); link.href = url(k.url) + "#termine";
      var alt = $("#fr-alt");
      if (r[2] === "seminar") alt.innerHTML = 'Auch interessant: <a href="' + url("/kurse/seminare/") + '">Seminare für Skipper</a>';
      else if (kurse[r[2]]) alt.innerHTML = 'Auch interessant: <a href="' + url(kurse[r[2]].url) + '">' + esc(kurse[r[2]].name) + "</a>";
      else alt.textContent = "";
    };
    finder.addEventListener("change", renderFinder);
    finder.addEventListener("submit", function (ev) { ev.preventDefault(); });
    renderFinder();
  }

  /* Kontaktformular (Muster, sendet nichts) */
  var kf = $("#kontaktform");
  if (kf) {
    var thema = params.get("thema");
    if (thema && $("#c-thema option[value='" + thema + "']")) $("#c-thema").value = thema;
    kf.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var ok = pruefeFelder([["c-name", nichtLeer], ["c-email", istMail], ["c-nachricht", nichtLeer]]);
      if (!ok) return;
      $$(".field, .form-row, button[type=submit], p.small", kf).forEach(function (el) { if (!el.closest("#c-done")) el.hidden = true; });
      var d = $("#c-done"); d.hidden = false; d.focus();
    });
  }

  function nichtLeer(v) { return v.trim().length > 0; }
  function istMail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()); }
  function istPlz(v) { return /^\d{5}$/.test(v.trim()); }
  function setzeFehler(input, fehler) {
    var err = document.getElementById("err-" + input.id);
    if (fehler) input.setAttribute("aria-invalid", "true"); else input.removeAttribute("aria-invalid");
    if (err) err.hidden = !fehler;
  }
  function pruefeFelder(liste) {
    var erster = null;
    liste.forEach(function (p) {
      var el = document.getElementById(p[0]);
      var bad = !p[1](el.value);
      setzeFehler(el, bad);
      if (bad && !erster) erster = el;
      if (!el.dataset.live) {
        el.dataset.live = "1";
        el.addEventListener("input", function () { if (el.getAttribute("aria-invalid")) setzeFehler(el, !p[1](el.value)); });
      }
    });
    if (erster) erster.focus();
    return !erster;
  }

  /* Musterbuchung */
  var form = $("#buchung");
  if (!form) return;
  var daten = json("buchungs-daten");
  var byId = {}; daten.forEach(function (a) { byId[a.id] = a; });
  var KEY = "ankerlicht-musterbuchung";
  var state = { kurs: daten[0].id, termin: "", extras: [], anzahl: 1, personen: [{}], step: 1 };
  try { var saved = JSON.parse(sessionStorage.getItem(KEY) || "null"); if (saved && byId[saved.kurs]) state = saved; } catch (e) { /* ohne Speicher */ }
  if (params.get("kurs") && byId[params.get("kurs")]) {
    if (state.kurs !== params.get("kurs")) { state.kurs = params.get("kurs"); state.termin = ""; state.extras = []; }
    if (params.get("termin")) state.termin = params.get("termin");
    state.step = 1;
  }
  var save = function () { try { sessionStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* egal */ } };

  var selKurs = $("#b-kurs"), boxTermine = $("#b-termine"), boxExtras = $("#b-extras");
  var steps = $$(".step-panel", form), progress = $$("#progress li");

  var angebot = function () { return byId[state.kurs]; };
  var termin = function () { var a = angebot(); for (var i = 0; i < a.termine.length; i++) if (a.termine[i].id === state.termin) return a.termine[i]; return null; };

  function renderKurs() {
    var a = angebot();
    selKurs.value = a.id;
    $("#b-kurs-link").href = url(a.url);
    $("#b-kurs-link").textContent = a.gutschein ? "Mehr über Gutscheine" : "Kursdetails ansehen";
    $("#b-termin-legend").textContent = a.gutschein ? "Gutschein" : "Termin";
    if (a.termine.every(function (t) { return t.id !== state.termin || t.status === "voll"; })) state.termin = "";
    boxTermine.innerHTML = a.termine.map(function (t) {
      var voll = t.status === "voll";
      var st = { frei: "Plätze frei", wenig: "Wenige Plätze", voll: "Ausgebucht" }[t.status];
      var meta = [t.format, t.ort, t.zeit].filter(Boolean).join(", ");
      return '<label class="choice"><input type="radio" name="termin" value="' + esc(t.id) + '"' + (t.id === state.termin ? " checked" : "") + (voll ? " disabled" : "") + ">" +
        '<span><span class="choice-title">' + esc(t.label) + '</span><span class="choice-meta">' + esc(meta) + "</span>" +
        (a.gutschein ? "" : '<span class="status status--' + t.status + '">' + st + "</span>") + "</span>" +
        '<span class="choice-price">' + euro(t.preis) + "</span></label>";
    }).join("") || '<p class="muted">Für diesen Kurs gibt es gerade keine Termine. Schreiben Sie uns, wir melden uns bei neuen Terminen.</p>';
    $("#b-extras-wrap").hidden = !a.extras.length;
    boxExtras.innerHTML = a.extras.map(function (x, i) {
      return '<label class="choice"><input type="checkbox" name="extra" value="' + i + '"' + (state.extras.indexOf(i) > -1 ? " checked" : "") + ">" +
        '<span><span class="choice-title">' + esc(x.name) + "</span></span>" +
        '<span class="choice-price">+ ' + euro(x.preis) + "</span></label>";
    }).join("");
    $("#b-einheit").textContent = a.gutschein ? "Gutscheine" : a.einheit === "Koje" ? "Kojen" : "Personen";
    $("#err-termin").hidden = true;
  }

  function renderPersonen() {
    var a = angebot();
    $("#b-anzahl").textContent = state.anzahl;
    $("#b-minus").disabled = state.anzahl <= 1;
    $("#b-plus").disabled = state.anzahl >= 4;
    var wort = a.gutschein ? "Gutschein" : "Person";
    $("#b-minus").setAttribute("aria-label", "Ein" + (a.gutschein ? "en Gutschein" : "e Person") + " weniger");
    $("#b-plus").setAttribute("aria-label", "Ein" + (a.gutschein ? "en Gutschein" : "e Person") + " mehr");
    while (state.personen.length < state.anzahl) state.personen.push({});
    state.personen.length = state.anzahl;
    var box = $("#b-teilnehmende");
    if (a.gutschein) {
      box.innerHTML = state.personen.map(function (p, i) {
        return '<fieldset class="card card--flat"><legend class="h3">' + wort + " " + (i + 1) + "</legend>" +
          '<div class="field"><label for="p-name-' + i + '">Name der beschenkten Person <span class="opt">(freiwillig, steht auf dem Gutschein)</span></label>' +
          '<input type="text" id="p-name-' + i + '" data-i="' + i + '" data-f="name" value="' + esc(p.name || "") + '"></div></fieldset>';
      }).join("");
    } else {
      box.innerHTML = state.personen.map(function (p, i) {
        return '<fieldset class="card card--flat"><legend class="h3">Person ' + (i + 1) + "</legend><div class=\"form-row form-row--2\">" +
          '<div class="field"><label for="p-name-' + i + '">Vor- und Nachname</label><input type="text" id="p-name-' + i + '" data-i="' + i + '" data-f="name" autocomplete="' + (i === 0 ? "name" : "off") + '" required aria-describedby="err-p-name-' + i + '" value="' + esc(p.name || "") + '">' +
          '<p class="error" id="err-p-name-' + i + '" hidden><span>Bitte geben Sie den Namen ein.</span></p></div>' +
          '<div class="field"><label for="p-geb-' + i + '">Geburtsdatum</label><input type="date" id="p-geb-' + i + '" data-i="' + i + '" data-f="geb" required min="1920-01-01" max="2026-12-31" aria-describedby="hint-p-geb-' + i + " err-p-geb-" + i + '" value="' + esc(p.geb || "") + '">' +
          '<p class="hint" id="hint-p-geb-' + i + '">' + (a.alter ? "Mindestalter am Prüfungs- oder Kurstag: " + a.alter + " Jahre" : "Für Versicherung und Teilnahmebescheinigung") + "</p>" +
          '<p class="error" id="err-p-geb-' + i + '" hidden><span>Bitte geben Sie das Geburtsdatum ein.</span></p></div></div></fieldset>';
      }).join("");
    }
    $$("input", box).forEach(function (inp) {
      inp.addEventListener("input", function () { state.personen[+inp.dataset.i][inp.dataset.f] = inp.value; if (inp.getAttribute("aria-invalid")) pruefePersonen(false); save(); renderSumme(); });
    });
  }

  function alterAm(geb, tag) {
    var g = new Date(geb), t = new Date(tag);
    var j = t.getFullYear() - g.getFullYear();
    if (t.getMonth() < g.getMonth() || (t.getMonth() === g.getMonth() && t.getDate() < g.getDate())) j--;
    return j;
  }

  function pruefePersonen(fokus) {
    var a = angebot(); if (a.gutschein) return true;
    var t = termin(), erster = null;
    state.personen.forEach(function (p, i) {
      var n = document.getElementById("p-name-" + i), g = document.getElementById("p-geb-" + i);
      var badN = !nichtLeer(n.value);
      n.toggleAttribute("aria-invalid", badN); if (badN) n.setAttribute("aria-invalid", "true");
      document.getElementById("err-p-name-" + i).hidden = !badN;
      var errG = document.getElementById("err-p-geb-" + i), msg = "";
      if (!g.value) msg = "Bitte geben Sie das Geburtsdatum ein.";
      else if (a.alter && t && alterAm(g.value, t.id.slice(0, 10)) < a.alter) msg = "Am Kurstag ist diese Person jünger als " + a.alter + " Jahre. Rufen Sie uns an, oft gibt es eine Lösung.";
      $("span", errG).textContent = msg; errG.hidden = !msg;
      if (msg) g.setAttribute("aria-invalid", "true"); else g.removeAttribute("aria-invalid");
      if (!erster && badN) erster = n; if (!erster && msg) erster = g;
    });
    if (erster && fokus) erster.focus();
    return !erster;
  }

  function preise() {
    var a = angebot(), t = termin();
    var basis = t ? t.preis : a.preis;
    var extras = state.extras.reduce(function (s, i) { return s + (a.extras[i] ? a.extras[i].preis : 0); }, 0);
    return { basis: basis, extras: extras, gesamt: (basis + extras) * state.anzahl };
  }

  function renderSumme() {
    var a = angebot(), t = termin(), p = preise();
    var zeilen = [["Angebot", a.gutschein ? "Gutschein" : a.kurz], [a.gutschein ? "Art" : "Termin", t ? t.label : "noch offen"]];
    zeilen.push([a.gutschein ? "Anzahl" : a.einheit === "Koje" ? "Kojen" : "Personen", String(state.anzahl)]);
    zeilen.push([a.gutschein ? "Wert je Stück" : "Preis je " + a.einheit, euro(p.basis)]);
    state.extras.forEach(function (i) { if (a.extras[i]) zeilen.push([a.extras[i].name, "+ " + euro(a.extras[i].preis)]); });
    $("#b-sum-list").innerHTML = zeilen.map(function (z) { return "<div><dt>" + esc(z[0]) + "</dt><dd>" + esc(z[1]) + "</dd></div>"; }).join("") +
      '<div class="sum-total"><dt>Gesamt</dt><dd>' + euro(p.gesamt) + "</dd></div>";
    $("#b-sum-note").textContent = a.pruefung
      ? "Inklusive Mehrwertsteuer. Die amtliche Prüfungsgebühr von " + euro(a.pruefung) + " pro Person zahlen Sie direkt an den Prüfungsausschuss."
      : "Inklusive Mehrwertsteuer. Keine weiteren Gebühren.";
  }

  function renderReview() {
    var a = angebot(), t = termin(), p = preise();
    var v = function (id) { return document.getElementById(id).value.trim(); };
    var zahl = $("input[name=zahlung]:checked", form).value === "paypal" ? "PayPal" : "Rechnung per E-Mail";
    var bloecke = [
      [1, a.gutschein ? "Gutschein" : "Kurs und Termin", "<strong>" + esc(a.name) + "</strong><br>" + esc(t.label) + (t.ort ? ", " + esc(t.ort) : "") +
        (state.extras.length ? "<br>Extras: " + state.extras.map(function (i) { return esc(a.extras[i].name); }).join(", ") : "")],
      [2, a.gutschein ? "Gutscheine" : "Teilnehmende", state.personen.map(function (x, i) {
        if (a.gutschein) return esc(state.anzahl > 1 ? (i + 1) + ". " : "") + esc(x.name || "ohne Namen");
        return esc(x.name) + (x.geb ? ", geboren " + esc(new Date(x.geb).toLocaleDateString("de-DE")) : "");
      }).join("<br>")],
      [3, "Ihre Angaben", esc(v("k-vorname") + " " + v("k-nachname")) + "<br>" + esc(v("k-strasse")) + ", " + esc(v("k-plz") + " " + v("k-ort")) + "<br>" + esc(v("k-email")) + (v("k-tel") ? "<br>" + esc(v("k-tel")) : "") + "<br>Zahlung: " + zahl],
      [0, "Gesamtpreis", "<strong>" + euro(p.gesamt) + "</strong>" + (a.pruefung ? "<br>zuzüglich amtlicher Prüfungsgebühr " + euro(a.pruefung) + " pro Person" : "")]
    ];
    $("#b-review").innerHTML = bloecke.map(function (b) {
      return "<div><dt>" + b[1] + "</dt>" + (b[0] ? '<dd class="review-edit"><button type="button" class="btn-link" data-goto="' + b[0] + '" aria-label="' + b[1] + ' ändern">Ändern</button></dd>' : "<dd></dd>") +
        '<dd class="review-val">' + b[2] + "</dd></div>";
    }).join("");
  }

  function zeige(n, fokus) {
    state.step = n; save();
    steps.forEach(function (s) { s.hidden = +s.dataset.step !== n; });
    progress.forEach(function (li, i) {
      if (i + 1 === n) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current");
      li.classList.toggle("is-done", i + 1 < n);
    });
    if (n === 2) renderPersonen();
    if (n === 4) renderReview();
    if (fokus) {
      var h = $("h2", steps[n - 1]); h.focus();
      var top = form.getBoundingClientRect().top + window.scrollY - 120;
      if (window.scrollY > top) window.scrollTo(0, top);
    }
  }

  function weiterErlaubt(n) {
    if (n === 1) {
      var ok = !!termin();
      $("#err-termin").hidden = ok;
      if (!ok) { var r = $("input[name=termin]:not(:disabled)", boxTermine); if (r) r.focus(); }
      return ok;
    }
    if (n === 2) return pruefePersonen(true);
    if (n === 3) return pruefeFelder([["k-vorname", nichtLeer], ["k-nachname", nichtLeer], ["k-email", istMail], ["k-strasse", nichtLeer], ["k-plz", istPlz], ["k-ort", nichtLeer]]);
    return true;
  }

  // Ereignisse
  selKurs.addEventListener("change", function () { state.kurs = selKurs.value; state.termin = ""; state.extras = []; renderKurs(); renderSumme(); save(); });
  boxTermine.addEventListener("change", function (ev) { if (ev.target.name === "termin") { state.termin = ev.target.value; $("#err-termin").hidden = true; renderSumme(); save(); } });
  boxExtras.addEventListener("change", function () { state.extras = $$("input:checked", boxExtras).map(function (i) { return +i.value; }); renderSumme(); save(); });
  $("#b-minus").addEventListener("click", function () { if (state.anzahl > 1) { state.anzahl--; renderPersonen(); renderSumme(); save(); } });
  $("#b-plus").addEventListener("click", function () { if (state.anzahl < 4) { state.anzahl++; renderPersonen(); renderSumme(); save(); } });
  form.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-next],[data-prev],[data-goto]");
    if (!b) return;
    if (b.hasAttribute("data-next")) { if (weiterErlaubt(state.step)) zeige(state.step + 1, true); }
    else if (b.hasAttribute("data-prev")) zeige(state.step - 1, true);
    else zeige(+b.dataset.goto, true);
  });
  ["k-vorname", "k-nachname", "k-email", "k-tel", "k-strasse", "k-plz", "k-ort", "k-bemerkung"].forEach(function (id) {
    var el = document.getElementById(id);
    if (state[id]) el.value = state[id];
    el.addEventListener("input", function () { state[id] = el.value; save(); });
  });
  $("#b-agb").addEventListener("change", function () { if (this.checked) { $("#err-agb").hidden = true; this.removeAttribute("aria-invalid"); } });
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (state.step !== 4) { if (weiterErlaubt(state.step)) zeige(state.step + 1, true); return; }
    var agb = $("#b-agb");
    if (!agb.checked) { $("#err-agb").hidden = false; agb.setAttribute("aria-invalid", "true"); agb.focus(); return; }
    steps.forEach(function (s) { s.hidden = true; });
    progress.forEach(function (li) { li.removeAttribute("aria-current"); li.classList.add("is-done"); });
    var d = $("#b-done"); d.hidden = false; d.focus();
    try { sessionStorage.removeItem(KEY); } catch (e) { /* egal */ }
  });

  renderKurs();
  renderSumme();
  form.classList.add("is-ready"); $("#b-summary").classList.add("is-ready");
  // Bei gespeicherten Schritten nur bis zum letzten gültigen Schritt springen
  var ziel = state.step || 1;
  zeige(1, false);
  for (var s = 1; s < ziel; s++) { if (!weiterErlaubtStill(s)) break; zeige(s + 1, false); }
  function weiterErlaubtStill(n) {
    if (n === 1) return !!termin();
    if (n === 2) return angebot().gutschein || state.personen.every(function (p) { return p.name && p.geb; });
    if (n === 3) return ["k-vorname", "k-nachname", "k-strasse", "k-ort"].every(function (id) { return nichtLeer(document.getElementById(id).value); }) && istMail($("#k-email").value) && istPlz($("#k-plz").value);
    return true;
  }
})();
