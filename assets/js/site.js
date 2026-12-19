/* JJKM Ventures — progressive enhancement (v3). Every page reads fine without this file. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var canObserve = "IntersectionObserver" in window;
  if (!reduce && canObserve) doc.classList.add("js-motion");

  /* ---------- header ---------- */
  var header = document.querySelector(".site-header");
  var onScroll = function () { if (header) header.classList.toggle("is-scrolled", window.scrollY > 24); };
  onScroll(); window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------- navigation ---------- */
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      toggle.setAttribute("aria-label", open ? "Open menu" : "Close menu");
      nav.classList.toggle("is-open", !open);
      document.body.classList.toggle("menu-open", !open);
    });
  }
  var items = Array.prototype.slice.call(document.querySelectorAll(".nav-item[data-dropdown]"));
  var hoverable = window.matchMedia("(hover: hover) and (min-width: 1101px)");
  function closeAll(except) {
    items.forEach(function (it) {
      if (it === except) return;
      it.classList.remove("is-open");
      var b = it.querySelector("[aria-expanded]"); if (b) b.setAttribute("aria-expanded", "false");
    });
  }
  items.forEach(function (it) {
    var btn = it.querySelector("button.nav-link"), timer;
    var set = function (open) { it.classList.toggle("is-open", open); btn.setAttribute("aria-expanded", String(open)); };
    btn.addEventListener("click", function () { var o = !it.classList.contains("is-open"); closeAll(it); set(o); });
    it.addEventListener("mouseenter", function () { if (!hoverable.matches) return; clearTimeout(timer); closeAll(it); set(true); });
    it.addEventListener("mouseleave", function () { if (!hoverable.matches) return; timer = setTimeout(function () { set(false); }, 160); });
    it.addEventListener("keydown", function (e) { if (e.key === "Escape") { set(false); btn.focus(); } });
  });
  document.addEventListener("click", function (e) { if (!e.target.closest(".nav-item[data-dropdown]")) closeAll(); });

  /* ---------- stagger: children of [data-stagger] get increasing delays ---------- */
  document.querySelectorAll("[data-stagger]").forEach(function (group) {
    var step = parseInt(group.getAttribute("data-stagger"), 10) || 80;
    Array.prototype.forEach.call(group.querySelectorAll(":scope > *"), function (el, i) {
      if (!el.hasAttribute("data-reveal")) el.setAttribute("data-reveal", "");
      el.style.setProperty("--d", (i * step) + "ms");
    });
  });

  /* ---------- count-up for figures ---------- */
  function countUp(el) {
    var target = parseFloat(el.getAttribute("data-count")), suffix = el.getAttribute("data-suffix") || "", t0 = null, dur = 1400;
    if (reduce || isNaN(target)) return;
    var fmt = function (n) { return Math.round(n).toLocaleString("en-IN") + suffix; };
    el.textContent = fmt(0);
    var tick = function (t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(target * eased);
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  /* ---------- one observer drives every scroll reveal ---------- */
  var targets = document.querySelectorAll("[data-reveal], .img-reveal, .steps, .viz, [data-count]");
  if (canObserve && !reduce) {
    /* a clip-path'd element never reports as intersecting, so clipped reveals watch their parent */
    var proxy = new Map();
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = proxy.get(en.target) || en.target;
        el.classList.add("is-in");
        if (el.hasAttribute("data-count")) countUp(el);
        io.unobserve(en.target);
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    targets.forEach(function (el) {
      var watch = el.classList.contains("img-reveal") ? el.parentElement : el;
      if (watch !== el) proxy.set(watch, el);
      io.observe(watch);
    });
  } else {
    targets.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ---------- home hero: slideshow with tabs and pause ---------- */
  var hero = document.querySelector(".hero[data-slides]");
  if (hero) {
    var slides = hero.querySelectorAll(".hero-slide");
    var tabs = hero.querySelectorAll(".hero-tab");
    var pauseBtn = hero.querySelector(".hero-pause");
    var credit = hero.querySelector(".hero-credit");
    var ms = parseInt(hero.getAttribute("data-slides"), 10) || 7000;
    var idx = 0, timer = null, paused = reduce;
    hero.style.setProperty("--slide-ms", ms + "ms");
    var show = function (i) {
      idx = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle("is-active", k === idx); s.setAttribute("aria-hidden", String(k !== idx)); });
      tabs.forEach(function (t, k) {
        t.classList.remove("is-active"); void t.offsetWidth; /* restart progress bar */
        t.classList.toggle("is-active", k === idx); t.setAttribute("aria-current", k === idx ? "true" : "false");
      });
      if (credit) credit.textContent = slides[idx].getAttribute("data-credit") || "";
      schedule();
    };
    var schedule = function () { clearTimeout(timer); if (!paused) timer = setTimeout(function () { show(idx + 1); }, ms); };
    var setPaused = function (p) {
      paused = p; hero.classList.toggle("is-paused", p);
      if (pauseBtn) {
        pauseBtn.setAttribute("aria-label", p ? "Play slideshow" : "Pause slideshow");
        pauseBtn.innerHTML = p ? '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M4 2.5v11l9-5.5z"/></svg>' : '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><rect x="3.5" y="2.5" width="3" height="11"/><rect x="9.5" y="2.5" width="3" height="11"/></svg>';
      }
      schedule();
    };
    tabs.forEach(function (t, k) { t.addEventListener("click", function () { show(k); }); });
    if (pauseBtn) pauseBtn.addEventListener("click", function () { setPaused(!paused); });
    hero.addEventListener("focusin", function () { clearTimeout(timer); });
    hero.addEventListener("focusout", function () { schedule(); });
    document.addEventListener("visibilitychange", function () { if (document.hidden) clearTimeout(timer); else schedule(); });
    setPaused(paused);
    show(0);
    requestAnimationFrame(function () { requestAnimationFrame(function () { hero.classList.add("is-ready"); }); });
  }

  /* ---------- FAQ: search + topic filter ---------- */
  var faq = document.querySelector("[data-faq]");
  if (faq) {
    var input = faq.querySelector("input[type=search]");
    var chips = Array.prototype.slice.call(faq.querySelectorAll(".chip"));
    var qs = Array.prototype.slice.call(faq.querySelectorAll(".faq-item"));
    var empty = faq.querySelector(".faq-empty");
    var count = faq.querySelector("[data-count-label]");
    var topic = "all";
    var run = function () {
      var term = (input.value || "").trim().toLowerCase(), shown = 0;
      qs.forEach(function (q) {
        var ok = (topic === "all" || q.dataset.topic === topic) && (!term || q.textContent.toLowerCase().indexOf(term) > -1);
        q.hidden = !ok; if (ok) shown++;
      });
      empty.hidden = shown !== 0;
      if (count) count.textContent = shown + (shown === 1 ? " question" : " questions");
    };
    input.addEventListener("input", run);
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        topic = c.dataset.topic;
        chips.forEach(function (x) { x.setAttribute("aria-pressed", String(x === c)); });
        run();
      });
    });
    run();
  }

  /* ---------- contact form: validate, then hand off to the visitor's mail app ---------- */
  var form = document.querySelector("[data-contact-form]");
  if (form) {
    var status = form.querySelector(".form-status");
    var rules = {
      name: function (v) { return v.trim().length > 1 || "Enter your name."; },
      email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) || "Enter an email address like name@company.com."; },
      phone: function (v) { return v.replace(/[^\d]/g, "").length >= 8 || "Enter a phone number with at least 8 digits."; },
      industry: function (v) { return !!v || "Choose your industry."; },
      message: function (v) { return v.trim().length >= 10 || "Tell us briefly what you need (10 characters or more)."; }
    };
    var check = function (el) {
      var rule = rules[el.name]; if (!rule) return true;
      var res = rule(el.value), err = document.getElementById(el.name + "-err"), ok = res === true;
      el.setAttribute("aria-invalid", String(!ok)); if (err) err.textContent = ok ? "" : res;
      return ok;
    };
    form.querySelectorAll("input, select, textarea").forEach(function (el) {
      el.addEventListener("blur", function () { if (el.value) check(el); });
      el.addEventListener("input", function () { if (el.getAttribute("aria-invalid") === "true") check(el); });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var first = null;
      form.querySelectorAll("input, select, textarea").forEach(function (el) { if (!check(el) && !first) first = el; });
      if (first) { first.focus(); return; }
      var f = new FormData(form), endpoint = form.getAttribute("data-endpoint");
      if (endpoint) {
        var btn = form.querySelector("button[type=submit]"); btn.disabled = true; btn.textContent = "Sending…";
        fetch(endpoint, { method: "POST", body: f, headers: { Accept: "application/json" } }).then(function (r) {
          if (!r.ok) throw new Error();
          form.reset(); status.hidden = false; status.textContent = "Thank you. Your enquiry has been sent.";
        }).catch(function () {
          status.hidden = false; status.textContent = "Your enquiry could not be sent. Please email angshuman@jjkmventures.com or call +91 97487 32676.";
        }).finally(function () { btn.disabled = false; btn.textContent = "Send enquiry"; });
        return;
      }
      var body = ["Name: " + f.get("name"), "Email: " + f.get("email"), "Phone: " + f.get("phone"), "Company: " + (f.get("company") || "-"),
        "Service: " + (f.get("service") || "Not sure yet"), "Industry: " + f.get("industry"), "", f.get("message")].join("\n");
      var subject = "Enquiry: " + (f.get("service") || f.get("industry"));
      window.location.href = "mailto:angshuman@jjkmventures.com?cc=chatterjee@jjkmventures.com&subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      status.hidden = false;
      status.textContent = "Your email app should open with the enquiry filled in. If it doesn't, email angshuman@jjkmventures.com or call +91 97487 32676.";
    });
  }

  var y = document.querySelector("[data-year]"); if (y) y.textContent = new Date().getFullYear();
})();

/* ---------- TMS solution page: module tabs + interactive demo ---------- */
(function () {
  "use strict";
  var root = document.querySelector("[data-mods]");
  if (!root) return;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
  var panels = Array.prototype.slice.call(root.querySelectorAll('[role="tabpanel"]'));
  root.classList.add("js-tabs");
  var current = "orders";
  function select(id, focus) {
    current = id;
    tabs.forEach(function (t) {
      var on = t.id === "tab-" + id;
      t.setAttribute("aria-selected", String(on)); t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    panels.forEach(function (p) { p.hidden = p.id !== "mod-" + id; });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { select(t.id.slice(4)); });
    t.addEventListener("keydown", function (e) {
      var k = e.key, n = null;
      if (k === "ArrowDown" || k === "ArrowRight") n = tabs[(i + 1) % tabs.length];
      if (k === "ArrowUp" || k === "ArrowLeft") n = tabs[(i - 1 + tabs.length) % tabs.length];
      if (k === "Home") n = tabs[0]; if (k === "End") n = tabs[tabs.length - 1];
      if (n) { e.preventDefault(); select(n.id.slice(4), true); }
    });
  });
  document.querySelectorAll("[data-goto]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault(); select(a.getAttribute("data-goto"));
      document.getElementById("demo").scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    });
  });
  select("orders");

  var visible = true;
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }, { threshold: 0.05 }).observe(root);
  }
  var live = function (id) { return !reduce && visible && !document.hidden && current === id; };

  /* order intake: new orders arrive from different channels */
  var table = root.querySelector("[data-order-table] tbody");
  var todayEl = root.querySelector("[data-orders-today]");
  var feed = [
    ["Portal", "Paper mill, Titagarh", "Haldia → Titagarh", "Liquid oxygen, 14 t", "Tomorrow 08:00–10:00"],
    ["API", "Auto components unit, Jamshedpur", "Kharagpur → Jamshedpur", "Argon, 6 t", "Tomorrow 11:00–13:00"],
    ["Email", "Nursing home, Howrah", "Kalyani → Howrah", "Medical oxygen, 24 cyl.", "Today 18:00–19:00"],
    ["Upload", "Pharma plant, Kalyani", "Haldia → Kalyani", "Liquid nitrogen, 10 t", "Tomorrow 15:00–18:00"]
  ];
  var seq = 24818, fi = 0, today = 128;
  if (table) setInterval(function () {
    if (!live("orders")) return;
    var f = feed[fi++ % feed.length];
    var tr = document.createElement("tr"); tr.className = "new";
    tr.innerHTML = '<td><span class="ch ch-' + f[0].toLowerCase() + '"></span></td><td class="mono"></td><td><small></small></td><td><small></small></td><td><span class="st s-ok">Validated</span></td>';
    tr.cells[0].firstChild.textContent = f[0];
    tr.cells[1].textContent = "SO-" + (seq++);
    tr.cells[2].insertBefore(document.createTextNode(f[1]), tr.cells[2].firstChild); tr.cells[2].lastChild.textContent = f[2];
    tr.cells[3].insertBefore(document.createTextNode(f[3]), tr.cells[3].firstChild); tr.cells[3].lastChild.textContent = f[4];
    table.insertBefore(tr, table.firstChild);
    if (table.rows.length > 6) table.deleteRow(table.rows.length - 1);
    if (todayEl) todayEl.textContent = String(++today);
  }, 3200);

  /* planning: auto-plan places unplanned orders on the Gantt */
  var planBtn = root.querySelector("[data-autoplan]");
  if (planBtn) planBtn.addEventListener("click", function () {
    planBtn.disabled = true; planBtn.textContent = "Planning…";
    var chips = root.querySelectorAll("[data-plan-chips] .chip-o");
    chips.forEach(function (c, i) { setTimeout(function () { c.classList.add("go"); }, i * 180); });
    var tracks = root.querySelectorAll("[data-track]");
    var adds = [[3, 6, 11, "T-908 Haldia → Asansol, argon 12 t"], [3, 13, 17, "T-909 Haldia → Kharagpur, LOX 16 t"], [2, 15, 19, "T-910 Haldia → Kalyani, LIN 9 t"]];
    setTimeout(function () {
      adds.forEach(function (a, i) {
        setTimeout(function () {
          var s = document.createElement("span"); s.className = "bar bar-n grow"; s.textContent = a[3];
          s.style.setProperty("--s", ((a[1] - 6) / 16 * 100).toFixed(2) + "%"); s.style.setProperty("--w", ((a[2] - a[1]) / 16 * 100).toFixed(2) + "%");
          tracks[a[0]].appendChild(s);
        }, i * 260);
      });
      var utils = root.querySelectorAll(".g-util"); var vals = [86, 74, 83, 79];
      utils.forEach(function (u, i) { u.querySelector("i").style.setProperty("--u", vals[i] + "%"); u.querySelector("span").textContent = vals[i] + "%"; });
      root.querySelector("[data-unplanned]").textContent = "0";
      root.querySelector("[data-fleet-util]").textContent = "81%";
      root.querySelector("[data-plan-km]").textContent = "1,640 km";
      planBtn.textContent = "Plan ready";
    }, 700);
  });

  /* tracking: highlight the selected trip on the map */
  var trips = root.querySelectorAll("[data-trip]");
  function focusTrip(r) {
    trips.forEach(function (t) { t.classList.toggle("on", t.getAttribute("data-trip") === r); });
    root.querySelectorAll("[data-route]").forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-route") === r); });
    root.querySelectorAll("[data-truck]").forEach(function (g) { g.classList.toggle("on", g.getAttribute("data-truck") === r); });
  }
  trips.forEach(function (t) { t.addEventListener("click", function () { focusTrip(t.getAttribute("data-trip")); }); });
  if (trips.length) focusTrip("r1");
  if (reduce) root.querySelectorAll(".map animateMotion").forEach(function (a) { a.remove(); });

  /* control tower: assign exceptions, new ones arrive */
  var exc = root.querySelector("[data-exc]");
  function bindAssign(li) {
    var b = li.querySelector("[data-assign]");
    b.addEventListener("click", function () { li.classList.add("done"); b.textContent = "Assigned to control desk"; b.disabled = true; });
  }
  if (exc) {
    exc.querySelectorAll(".exc").forEach(bindAssign);
    var incoming = [["Low", "Unplanned stop, 12 min", "T-912 · Fuel station near Kolaghat", "sev-lo"], ["Medium", "Driver hours near limit", "T-905 · 9 h 20 min driven today", "sev-md"]];
    var ii = 0;
    setInterval(function () {
      if (!live("tower") || ii >= incoming.length) return;
      var x = incoming[ii++];
      var li = document.createElement("li"); li.className = "exc new";
      li.innerHTML = '<span class="sev ' + x[3] + '"></span><div><b></b><small></small></div><small class="ago">Just now</small><button type="button" class="app-btn ghost" data-assign>Assign</button>';
      li.querySelector(".sev").textContent = x[0]; li.querySelector("b").textContent = x[1]; li.querySelector("div small").textContent = x[2];
      exc.insertBefore(li, exc.firstChild); bindAssign(li);
    }, 6000);
  }

  /* POD: submit signs and confirms delivery */
  var podBtn = root.querySelector("[data-pod-submit]");
  if (podBtn) podBtn.addEventListener("click", function () {
    podBtn.disabled = true;
    var steps = ["sign", "photo", "exc"];
    steps.forEach(function (s, i) { setTimeout(function () { root.querySelector('[data-step="' + s + '"]').classList.add("done"); }, i * 450); });
    setTimeout(function () {
      podBtn.textContent = "POD submitted"; root.querySelector("[data-pod-done]").hidden = false;
      var row = root.querySelector("[data-pod-table] tbody tr .st");
      if (row) { row.textContent = "POD received"; row.className = "st s-ok"; }
    }, steps.length * 450 + 200);
  });

  /* billing: raise invoice */
  var invBtn = root.querySelector("[data-inv-go]");
  if (invBtn) invBtn.addEventListener("click", function () {
    invBtn.disabled = true;
    root.querySelectorAll("[data-line]").forEach(function (r, i) { setTimeout(function () { r.classList.add("in"); }, i * 200); });
    var tot = root.querySelector("[data-inv-total]"), target = parseInt(tot.getAttribute("data-total"), 10), t0 = null;
    var step = function (t) {
      if (!t0) t0 = t; var p = Math.min(1, (t - t0) / 900);
      tot.textContent = "₹" + Math.round(target * (reduce ? 1 : p)).toLocaleString("en-IN");
      if (p < 1 && !reduce) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
    setTimeout(function () {
      var st = root.querySelector("[data-inv-status]"); st.textContent = "Sent to customer"; invBtn.textContent = "Invoice raised";
    }, 1000);
  });
})();
