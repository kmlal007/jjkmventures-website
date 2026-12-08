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
  var targets = document.querySelectorAll("[data-reveal], .img-reveal, .steps, [data-count]");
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
          status.hidden = false; status.textContent = "Your enquiry could not be sent. Please email jjkmventures@gmail.com or call +91 97487 32676.";
        }).finally(function () { btn.disabled = false; btn.textContent = "Send enquiry"; });
        return;
      }
      var body = ["Name: " + f.get("name"), "Email: " + f.get("email"), "Phone: " + f.get("phone"), "Company: " + (f.get("company") || "-"),
        "Service: " + (f.get("service") || "Not sure yet"), "Industry: " + f.get("industry"), "", f.get("message")].join("\n");
      var subject = "Enquiry: " + (f.get("service") || f.get("industry"));
      window.location.href = "mailto:jjkmventures@gmail.com?cc=angshuman@jjkmventures.com&subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      status.hidden = false;
      status.textContent = "Your email app should open with the enquiry filled in. If it doesn't, email jjkmventures@gmail.com or call +91 97487 32676.";
    });
  }

  var y = document.querySelector("[data-year]"); if (y) y.textContent = new Date().getFullYear();
})();
