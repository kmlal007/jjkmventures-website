# -*- coding: utf-8 -*-
"""Static site generator for jjkmventures.com (v3).
Usage:  python website/_build/build.py
Writes every page into website/ as <slug>/index.html, keeping the original site's URLs."""
import html, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from content import SITE, SERVICE_GROUPS, SERVICES, INDUSTRIES, APPROACH, FAQ, FAQ_TOPICS
import tms

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# JJKM_OUT=artifact builds a copy with explicit index.html links for hosts that do not resolve folder URLs
ARTIFACT = os.environ.get("JJKM_OUT") == "artifact"
OUT = os.path.join(ROOT, "_build", "artifact") if ARTIFACT else ROOT
# Path the site is served from. Only the 404 page needs it (it is shown at any URL depth).
# GitHub Pages project site: "/jjkmventures-website/". Change to "/" once www.jjkmventures.com points here.
SITE_PATH = "/jjkmventures-website/"
CREDITS = json.load(open(os.path.join(ROOT, "assets", "img", "credits.json"), encoding="utf8"))
CREDIT_BY = {c["file"]: c for c in CREDITS}
VERSION = str(int(time.time()))
e = html.escape
GROUP_NAME = {k: n for k, n, _ in SERVICE_GROUPS}

ALT = {
    "kolkata-howrah": "Howrah Bridge over the Hooghly river, Kolkata",
    "kolkata-night": "Kolkata riverfront at night",
    "port-jnpt": "Container cranes at Jawaharlal Nehru Port, Navi Mumbai",
    "port-cranes": "Row of ship-to-shore cranes loading container vessels",
    "port-ship": "Container ship berthed under gantry cranes",
    "port-aerial": "Aerial view of a container ship at a terminal",
    "steel-coils-rail": "Steel coils loaded on a railway flat wagon",
    "steel-coils-store": "Stacked steel coils in a storage shed",
    "lng-carrier": "LNG carrier with spherical cargo tanks",
    "lng-dusk": "LNG terminal at dusk",
    "lng-terminal": "Gas tanker berthed at a terminal",
    "gas-carrier": "Red-hulled gas carrier at anchor",
    "road-freight": "Flatbed truck carrying cargo on an Indian highway",
    "road-highway": "Truck on a highway through open country in India",
    "rail-india": "Indian Railways WAG-9 electric locomotive hauling freight",
    "rail-india-2": "Freight train with an Indian Railways electric locomotive",
    "rail-tank-wagons": "Rake of railway tank wagons",
    "rail-wagons": "Freight train at Anakapalle, Andhra Pradesh",
    "refinery": "Refinery columns beneath hills",
    "refinery-dusk": "Refinery lit up at dusk across the water",
    "heavy-lift": "Reactor being lifted into place at the Visakhapatnam refinery project",
    "chemical-plant": "Process units at a chemical plant",
    "plant-interior": "Pipework and machinery inside an industrial plant",
    "warehouse": "Racked warehouse with pallets and a forklift",
    "solar-park": "Bhadla solar park, Rajasthan",
    "wind-road": "Road leading towards wind turbines",
    "container-port": "Container ship alongside cranes at a port",
    "container-aerial": "Aerial view of a loaded container ship",
    "factory-line": "Automated production line inside a modern factory",
    "harbour-dusk": "Ship lit up in harbour at dusk",
    "engineer": "Site engineer in a hard hat checking drawings",
    "warehouse-aisle": "Aisle of pallet racking in a large warehouse",
    "rail-yard-night": "Rail yard with tank wagons beside a refinery at dusk",
    "highway-india": "Truck on National Highway 65 near Hyderabad",
    "kolkata-victoria": "General Post Office and Reserve Bank of India buildings, Kolkata",
    "kolkata-skyline": "New Town skyline, Kolkata",
    "gas-plant": "Absorption towers and pipework at a coking plant",
    "gas-tankers": "LNG tanker trucks at a port terminal",
    "gas-regulators": "Pressure regulators fitted to industrial gas cylinders",
    "control-room": "Operator at monitoring screens in a control room",
    "control-room-2": "Control room with a large wall of monitoring screens",
    "warehouse-scan": "Warehouse worker scanning pallets with a handheld scanner",
    "scanner": "Handheld barcode scanner in a warehouse",
    "dc-forklifts": "Forklifts moving pallets in a distribution centre",
}

def icon(name, cls=""):
    p = {
        "arrow": '<path d="M4 12h15M13 6l6 6-6 6"/>',
        "chev": '<path d="M5 9l7 7 7-7"/>',
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
        "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
        "swap": '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
        "scale": '<path d="M12 4v16M6 20h12M5 8h14M5 8l-2.5 6a3 3 0 0 0 5 0L5 8zM19 8l-2.5 6a3 3 0 0 0 5 0L19 8z"/>',
        "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5a4 4 0 0 0-2-2z"/>',
        "handshake": '<path d="M3 12l4-4 4 2 3-2 4 1 3 3M7 8v6l4 4 2-1 2 1 3-3M11 18l-2-2"/>',
        "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    }
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p[name]}</svg>'

LOGO_MARK = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="11" fill="#0B1F33"/>'
             '<g transform="translate(0.6 2.2)"><path d="M29.5 19v11a7.5 7.5 0 0 1-15 0v-3" fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M29.5 3.6s4.6 5.3 4.6 7.8a4.6 4.6 0 0 1-9.2 0c0-2.5 4.6-7.8 4.6-7.8z" fill="#8CC63F"/></g></svg>')

def brand(p):
    return f'<a class="brand" href="{p.url("")}" aria-label="JJKM Ventures LLP, home">{LOGO_MARK}<span class="brand-word"><b>JJKM</b><span>VENTURES</span></span></a>'

class Page:
    def __init__(self, slug):
        self.slug = slug
        self.depth = 0 if slug in ("", "404") else 1
    @property
    def pre(self): return "../" * self.depth
    def url(self, slug):
        if ARTIFACT: return f"{self.pre}index.html" if slug == "" else f"{self.pre}{slug}/index.html"
        return (self.pre or "./") if slug == "" else f"{self.pre}{slug}/"
    def asset(self, path): return f"{self.pre}assets/{path}"
    def img(self, name, small=False): return self.asset(f"img/photo/{name}{'-sm' if small else ''}.jpg")
    def picture(self, name, alt=None, cls="", sizes="100vw", eager=False):
        c = CREDIT_BY[name]
        load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
        a = ALT.get(name, "") if alt is None else alt
        return (f'<img class="{cls}" src="{self.img(name)}" srcset="{self.img(name, True)} 960w, {self.img(name)} {min(c["w"], 1920)}w" '
                f'sizes="{sizes}" width="{c["w"]}" height="{c["h"]}" alt="{e(a)}" {load}>')

def credit_line(name):
    c = CREDIT_BY[name]
    return f'Photo: {e(c["author"] or "Wikimedia Commons")}, {e(c["license"])}'

# ---------------------------------------------------------------- chrome
def head(p, title, desc, og_img="port-cranes", extra="", body_cls=""):
    full = title if "JJKM" in title else f"{title} | JJKM Ventures"
    canon = SITE["domain"] + ("/" + p.slug + "/" if p.slug and p.slug != "404" else "/")
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="claude:search" content="Website of JJKM Ventures LLP, a supply chain and logistics consultancy in Kolkata, India. Visitors browse services, industries, the firm's approach and FAQs, and contact the firm. Navy and green corporate design with full-width industrial photography, a hero slideshow and scroll animations. A consulting firm website.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0b1f33">
<meta property="og:type" content="website">
<meta property="og:site_name" content="JJKM Ventures">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE['domain']}/assets/img/photo/{og_img}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{p.asset('img/logo-mark.svg')}">
<link rel="icon" type="image/png" sizes="32x32" href="{p.asset('img/favicon-32.png')}">
<link rel="apple-touch-icon" href="{p.asset('img/apple-touch-icon.png')}">
<link rel="preload" href="{p.asset('fonts/source-sans-3-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p.asset('fonts/source-serif-4-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p.asset('css/site.css')}{'' if ARTIFACT else '?v=' + VERSION}">
{extra}
</head>
<body class="{body_cls}">
<a class="skip-link" href="#main">Skip to content</a>
"""

def nav(p, current):
    cur = lambda k: ' aria-current="page"' if k == current else ""
    is_cur = lambda keys: " is-current" if current in keys else ""
    cols = ""
    for gk, gname, _ in SERVICE_GROUPS:
        lis = "".join(f'<li><a href="{p.url(s["slug"])}"{cur(s["slug"])}>{e(s["name"])}</a></li>' for s in SERVICES if s["group"] == gk)
        cols += f"<div><h3>{e(gname)}</h3><ul>{lis}</ul></div>"
    ind = "".join(f'<li><a href="{p.url(i["slug"])}"{cur(i["slug"])}>{e(i["name"])}<small>{e(i["short"])}</small></a></li>' for i in INDUSTRIES)
    return f"""<header class="site-header">
  <div class="wrap">
    {brand(p)}
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul>
        <li class="nav-item"><a class="nav-link" href="{p.url('about-us-supply-chain-optimization-3pl-services')}"{cur('about-us-supply-chain-optimization-3pl-services')}>About us</a></li>
        <li class="nav-item{is_cur(['services'] + [s['slug'] for s in SERVICES])}" data-dropdown>
          <button class="nav-link" type="button" aria-expanded="false" aria-controls="mega-svc">Services {icon('chev', 'chev')}</button>
          <div class="mega" id="mega-svc">{cols}<div class="mega-foot"><span class="muted">Ten service areas</span><a class="link" href="{p.url('services')}">View all services</a></div></div>
        </li>
        <li class="nav-item{is_cur(['industries-collaboration'] + [i['slug'] for i in INDUSTRIES])}" data-dropdown>
          <button class="nav-link" type="button" aria-expanded="false" aria-controls="mega-ind">Industries {icon('chev', 'chev')}</button>
          <div class="mega mega--narrow" id="mega-ind"><ul>{ind}</ul><div class="mega-foot"><a class="link" href="{p.url('industries-collaboration')}">View all industries</a></div></div>
        </li>
        <li class="nav-item"><a class="nav-link" href="{p.url('transport-management-system')}"{cur('transport-management-system')}>JJKM TMS</a></li>
        <li class="nav-item"><a class="nav-link" href="{p.url('')}#approach">Our approach</a></li>
        <li class="nav-item"><a class="nav-link" href="{p.url('faq-supply-chain-management')}"{cur('faq-supply-chain-management')}>FAQ</a></li>
        <li class="nav-cta"><a class="btn btn--primary" href="{p.url('contact-call-us-now')}">Contact us</a></li>
      </ul>
    </nav>
  </div>
</header>
<main id="main">
"""

def cta(p, img="harbour-dusk"):
    return f"""<section class="cta-photo section" aria-labelledby="cta-h">
  {p.picture(img, '', sizes='100vw')}
  <div class="wrap cta-grid">
    <div data-reveal="left">
      <span class="kicker">Connect with us</span>
      <h2 class="h-2xl" id="cta-h">Let's discuss your supply chain</h2>
      <p class="lede">To find out how we can help streamline your supply chain, send us your details through the contact form or call us. We will get in touch to understand your specific needs.</p>
      <p style="margin-top:2rem"><a class="btn btn--primary" href="{p.url('contact-call-us-now')}">Send an enquiry</a></p>
    </div>
    <ul class="contact-lines" data-stagger="90">
      <li><a href="tel:{SITE['phone_href']}">{icon('phone')}<span><small>Phone</small><strong>{SITE['phone']}</strong></span></a></li>
      <li><a href="mailto:{SITE['email']}">{icon('mail')}<span><small>Email</small><strong>{SITE['email']}</strong></span></a></li>
      <li><span class="row">{icon('pin')}<span><small>Office</small><strong>Kolkata, West Bengal, India</strong></span></span></li>
    </ul>
  </div>
</section>
"""

def footer(p):
    svc = "".join(f'<li><a href="{p.url(s["slug"])}">{e(s["name"])}</a></li>' for s in SERVICES[:6])
    ind = "".join(f'<li><a href="{p.url(i["slug"])}">{e(i["name"])}</a></li>' for i in INDUSTRIES)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-top">
      <div>
        {brand(p)}
        <p>JJKM Ventures LLP is a supply chain and logistics consultancy based in Kolkata, working with clients across India and Southeast Asia.</p>
        <p><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a><br><a href="mailto:{SITE['email']}">{SITE['email']}</a><br><a href="mailto:{SITE['email_2']}">{SITE['email_2']}</a></p>
      </div>
      <div><h2>Services</h2><ul>{svc}<li><a href="{p.url('services')}">All services</a></li></ul></div>
      <div><h2>Industries</h2><ul>{ind}</ul></div>
      <div><h2>Company</h2><ul>
        <li><a href="{p.url('about-us-supply-chain-optimization-3pl-services')}">About us</a></li>
        <li><a href="{p.url('transport-management-system')}">JJKM TMS</a></li>
        <li><a href="{p.url('')}#approach">Our approach</a></li>
        <li><a href="{p.url('faq-supply-chain-management')}">FAQ</a></li>
        <li><a href="{p.url('contact-call-us-now')}">Contact us</a></li>
      </ul></div>
    </div>
    <div class="foot-bottom">
      <span>&copy; <span data-year>2026</span> JJKM Ventures LLP. Kolkata, West Bengal, India.</span>
      <ul><li><a href="{p.url('privacy-policy')}">Privacy policy</a></li><li><a href="{p.url('terms-and-conditions')}">Terms and conditions</a></li><li><a href="{p.url('credits')}">Photo credits</a></li></ul>
    </div>
  </div>
</footer>
<script src="{p.asset('js/site.js')}{'' if ARTIFACT else '?v=' + VERSION}" defer></script>
</body>
</html>
"""

def crumbs(p, trail):
    items = f'<li><a href="{p.url("")}">Home</a></li>'
    for label, slug in trail[:-1]:
        items += f'<li><a href="{p.url(slug)}">{e(label)}</a></li>'
    items += f'<li aria-current="page">{e(trail[-1][0])}</li>'
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{items}</ol></nav>'

def page_hero(p, trail, title, lede, img=None, kicker=None):
    bg = p.picture(img, "", sizes="100vw", eager=True) if img else ""
    credit = f'<p class="credit">{credit_line(img)}</p>' if img else ""
    k = f'<span class="kicker">{e(kicker)}</span>' if kicker else ""
    return f"""<section class="page-hero{'' if img else ' page-hero--plain'}">
  {bg}
  <div class="wrap">
    {crumbs(p, trail)}
    <div data-reveal>{k}<h1>{e(title)}</h1>{f'<p class="lede">{e(lede)}</p>' if lede else ''}</div>
  </div>
  {credit}
</section>
"""

def svc_card(p, s, show_group=True):
    g = f'<span class="grp">{e(GROUP_NAME[s["group"]])}</span>' if show_group else ""
    return f"""<a class="svc-card" href="{p.url(s['slug'])}">
      <figure>{p.picture(s['img'], '', sizes='(max-width:700px) 100vw, 25vw')}</figure>
      <div class="body">{g}<h3>{e(s['name'])}</h3><p>{e(s['short'])}</p><span class="more">Learn more {icon('arrow')}</span></div>
    </a>"""

def ind_tile(p, i, sizes="(max-width:700px) 100vw, 50vw"):
    return f"""<a class="ind-tile" href="{p.url(i['slug'])}">{p.picture(i['img'], '', sizes=sizes)}<div class="inner"><h3>{e(i['name'])}</h3><p>{e(i['short'])}</p><span class="more">Explore {icon('arrow')}</span></div></a>"""

def write(slug, content):
    path = os.path.join(OUT, "index.html") if slug == "" else os.path.join(OUT, "404.html") if slug == "404" else os.path.join(OUT, slug, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8", newline="\n") as f:
        f.write(content)
    return path

def render_body(blocks):
    h = ""
    for kind, val in blocks:
        if kind == "p": h += f"<p>{e(val)}</p>"
        elif kind == "h2": h += f"<h2>{e(val)}</h2>"
        elif kind == "pull": h += f'<p class="pull">{e(val)}</p>'
        elif kind == "grid": h += '<ul class="grid-list" data-stagger="70">' + "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in val) + "</ul>"
        elif kind == "chips": h += '<ul class="chips">' + "".join(f"<li>{e(x)}</li>" for x in val) + "</ul>"
    return h

def steps_html():
    out = ""
    for n, (title, when, points) in enumerate(APPROACH, 1):
        out += f"""<li class="step" data-reveal style="--d:{(n-1)*160}ms"><span class="step-num" style="--d:{300 + (n-1)*350}ms">{n}</span>
          <h3>{e(title)}</h3>{f'<span class="when">{e(when)}</span>' if when else ''}
          <ul>{''.join(f'<li>{e(x)}</li>' for x in points)}</ul></li>"""
    return f'<ol class="steps"><span class="track" aria-hidden="true"></span>{out}</ol>'

# ---------------------------------------------------------------- home
SLIDES = [
    ("gas-plant", "Industrial gases", "Production, storage and distribution"),
    ("control-room", "Tracking and visibility", "Real-time monitoring of operations"),
    ("dc-forklifts", "Third-party logistics", "Warehousing and distribution"),
    ("rail-india", "Steel and bulk freight", "Rail and road logistics"),
    ("lng-dusk", "LNG and green hydrogen", "Cryogenic supply chains"),
]

def page_home():
    p = Page("")
    ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": SITE["legal"], "url": SITE["domain"],
          "logo": SITE["domain"] + "/assets/img/logo-512.png", "telephone": SITE["phone"], "email": SITE["email"],
          "address": {"@type": "PostalAddress", "addressLocality": "Kolkata", "addressRegion": "West Bengal", "addressCountry": "IN"},
          "areaServed": ["India", "Southeast Asia"],
          "description": "Supply chain and logistics consulting for manufacturing, 3PL, chemicals, oil and gas, steel and new energy."}
    out = head(p, "JJKM Ventures | Supply Chain & Logistics Consulting in India",
               "JJKM Ventures LLP is a Kolkata-based supply chain and logistics consultancy with over 75 years of combined experience across industrial gases, oil and gas, steel, chemicals, 3PL and new energy.",
               og_img="rail-india", extra=f'<script type="application/ld+json">{json.dumps(ld)}</script>', body_cls="is-home")
    out += nav(p, "home")
    slides = "".join(f'<figure class="hero-slide{" is-active" if i == 0 else ""}" data-credit="{credit_line(n)}" aria-hidden="{"false" if i == 0 else "true"}">{p.picture(n, ALT[n], sizes="100vw", eager=(i == 0))}</figure>' for i, (n, _, _) in enumerate(SLIDES))
    tabs = "".join(f'<button type="button" class="hero-tab{" is-active" if i == 0 else ""}" aria-label="Show slide {i+1}: {e(t)}"><b>{e(t)}</b>{e(s)}</button>' for i, (_, t, s) in enumerate(SLIDES))
    cards = "".join(svc_card(p, s) for s in SERVICES)
    tiles = "".join(ind_tile(p, i) for i in INDUSTRIES)
    why = [
        ("briefcase", "Senior industry experience", "Our consultants have held senior leadership and board-level roles, and several have led the supply chain organisations of major shippers."),
        ("swap", "Both sides of the table", "Our experts have worked on both the shipper and the carrier side, so we understand what drives the providers you negotiate with."),
        ("scale", "Technology that fits", "We recommend technology sized to your business goals, and offer our own transport management system, the JJKM TMS."),
        ("wrench", "Support through implementation", "We don't stop at recommendations. We work with your team, and a Project Champion on your side, until the changes are in place."),
        ("handshake", "Mergers and acquisitions", "Our network in the 3PL sector gives us access to acquisition-ready targets and to clients who are looking to acquire."),
        ("shield", "Safety first", "We help make sure operations prevent injuries, accidents, spills, product loss and environmental damage."),
    ]
    why_html = "".join(f'<div class="why-item"><span class="ico">{icon(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in why)
    out += f"""
<section class="hero" data-slides="7000" aria-labelledby="hero-h">
  <div class="hero-slides">{slides}</div>
  <p class="hero-credit" aria-live="off">{credit_line(SLIDES[0][0])}</p>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <span class="kicker" data-in style="--d:100ms">Supply chain and logistics consulting</span>
      <h1 class="h-hero" id="hero-h" data-in style="--d:200ms">Logistics and supply chain expertise for Indian industry</h1>
      <p class="lede" data-in style="--d:350ms">We are an India-based firm run by industry professionals with many years of collective experience in supply chain management. We help companies across sectors streamline and improve their supply chain operations.</p>
      <div class="hero-actions" data-in style="--d:500ms">
        <a class="btn btn--primary" href="{p.url('contact-call-us-now')}">Contact us</a>
        <a class="btn btn--ghost" href="{p.url('services')}">View our services</a>
      </div>
    </div>
    <div class="hero-bar" data-in style="--d:700ms">{tabs}<button type="button" class="hero-pause" aria-label="Pause slideshow"></button></div>
  </div>
</section>

<section class="section" aria-labelledby="intro-h">
  <div class="wrap intro">
    <div data-reveal>
      <span class="kicker">About JJKM Ventures</span>
      <h2 class="visually-hidden" id="intro-h">About JJKM Ventures</h2>
      <p class="intro-statement">With over three decades of supply chain experience, we work across industrial gases, oil and gas, iron and steel, 3PL services, new energy and automotive.</p>
      <p class="muted">Our consultants have held senior leadership roles, including at board level, and have been recognised nationally and internationally. We design and manage supply chains, solve complex operational problems, and set up logistics functions and distribution networks.</p>
      <p><a class="link" href="{p.url('about-us-supply-chain-optimization-3pl-services')}">More about us</a></p>
    </div>
    <div class="figs" data-stagger="100">
      <div class="fig"><b data-count="75" data-suffix="+">75+</b><span>Years of combined experience</span></div>
      <div class="fig"><b data-count="10">10</b><span>Service areas</span></div>
      <div class="fig"><b data-count="6">6</b><span>Industry sectors</span></div>
      <div class="fig"><b data-count="4">4</b><span>Stages in every engagement</span></div>
    </div>
  </div>
</section>

<section class="section section--mist" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="head" data-reveal>
      <div><span class="kicker">Services</span><h2 class="h-2xl" id="svc-h">Integrated supply services</h2>
      <p class="lede">We offer supply chain management services focused on efficiency, cost reduction and strategic expansion in Southeast Asia, particularly India.</p></div>
      <a class="btn btn--outline" href="{p.url('services')}">All services</a>
    </div>
    <div class="svc-grid svc-grid--10" data-stagger="60">{cards}</div>
  </div>
</section>

<section class="section" aria-labelledby="ind-h">
  <div class="wrap">
    <div class="head" data-reveal>
      <div><span class="kicker">Industries</span><h2 class="h-2xl" id="ind-h">Industries we serve</h2>
      <p class="lede">We have extensive experience in chemicals, hydrocarbons, renewables, steel and automobiles, and tailor our work to the needs of each sector.</p></div>
      <a class="btn btn--outline" href="{p.url('industries-collaboration')}">All industries</a>
    </div>
    <div class="ind-mosaic" data-stagger="80">{tiles}</div>
  </div>
</section>

<section class="section on-navy tms-band" aria-labelledby="tmsb-h">
  <div class="wrap tms-band-grid">
    <div data-reveal="left">
      <span class="kicker">Our product</span>
      <h2 class="h-2xl" id="tmsb-h">JJKM TMS</h2>
      <p class="lede">Our own transport management system for road transport, covering order intake, planning, live tracking, control tower, proof of delivery and billing.</p>
      <p style="margin-top:2rem;display:flex;gap:1rem;flex-wrap:wrap"><a class="btn btn--primary" href="{p.url('transport-management-system')}">See the interactive demo</a><a class="btn btn--ghost" href="{p.url('contact-call-us-now')}?service=transport-management-system">Request a demo</a></p>
    </div>
    <ol class="tms-chain" data-stagger="90">{''.join(f'<li><span>{i}</span>{tms.ico(m["id"], "fl-ico")}<b>{e(m["name"])}</b></li>' for i, m in enumerate(tms.MODULES, 1))}</ol>
  </div>
</section>

<section class="section section--mist" id="approach" aria-labelledby="ap-h">
  <div class="wrap">
    <div class="head" data-reveal>
      <div><span class="kicker">Our approach</span><h2 class="h-2xl" id="ap-h">A structured approach to every engagement</h2>
      <p class="lede">It keeps us aligned with your expectations, in regular contact with your team and focused on measurable outcomes throughout the transformation.</p></div>
    </div>
    {steps_html()}
  </div>
</section>

<section class="split on-navy" aria-labelledby="ne-h">
  <figure class="split-media img-reveal">{p.picture('lng-carrier', ALT['lng-carrier'], sizes='(max-width:1100px) 100vw, 50vw')}<figcaption>{credit_line('lng-carrier')}</figcaption></figure>
  <div class="split-body">
    <span class="kicker" data-reveal>Pioneering green energy</span>
    <h2 class="h-2xl" id="ne-h" data-reveal style="--d:80ms">Experience in LNG and hydrogen supply chains</h2>
    <p data-reveal style="--d:160ms;margin-top:1.25rem">Many of our team members have designed and implemented supply chain processes for LNG and hydrogen, in India and internationally. They were among the pioneers who designed, implemented and ran India's first LNG logistics network. Today we are working on infrastructure for LNG and green hydrogen supply chains across India.</p>
    <div class="figures" data-stagger="120">
      <div class="figure"><b class="tnum">5<small>MMTPA</small></b><span>India's green hydrogen production target for 2030</span></div>
      <div class="figure"><b class="tnum">₹17,490<small>crore</small></b><span>Outlay for the SIGHT incentive programme</span></div>
    </div>
    <p class="source">Source: National Green Hydrogen Mission (January 2023) and SIGHT programme (June 2023).</p>
    <p data-reveal style="margin-top:1.5rem"><a class="btn btn--ghost" href="{p.url('green-energy-hydrogen-supply-chain-india')}">Green hydrogen and LNG</a></p>
  </div>
</section>

<section class="section" aria-labelledby="why-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Why JJKM</span><h2 class="h-2xl" id="why-h">Why clients work with us</h2></div></div>
    <div class="why" data-stagger="70">{why_html}</div>
  </div>
</section>
"""
    out += cta(p) + footer(p)
    return write("", out)

# ---------------------------------------------------------------- service / industry details
def page_service(s):
    p = Page(s["slug"])
    out = head(p, s["title"], s["desc"], og_img=s["img"]) + nav(p, s["slug"])
    others = [x for x in SERVICES if x["group"] == s["group"] and x["slug"] != s["slug"]]
    others += [x for x in SERVICES if x["group"] != s["group"]]
    covers = "".join(f"<li>{e(c)}</li>" for c in s["covers"])
    out += page_hero(p, [("Services", "services"), (s["name"], s["slug"])], s["name"], s["lede"], img=s["img"], kicker=GROUP_NAME[s["group"]])
    out += f"""
<section class="section">
  <div class="wrap detail">
    <article class="prose" data-reveal>{render_body(s['body'])}{tms_callout(p) if s['slug'] == 'technology-logistics-optimization' else ''}</article>
    <aside class="aside-card" data-reveal="right" aria-labelledby="cov-h">
      <h2 id="cov-h">{e(s.get('covers_title', 'What this covers'))}</h2>
      <ul class="ticks">{covers}</ul>
      <a class="btn btn--primary" href="{p.url('contact-call-us-now')}?service={s['slug']}">Discuss this service</a>
      <div class="contact-mini"><span class="muted">Or contact us directly</span><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a><a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
    </aside>
  </div>
</section>
<section class="section section--mist" aria-labelledby="rel-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Related services</span><h2 class="h-xl" id="rel-h">Services that often go together</h2></div><a class="btn btn--outline" href="{p.url('services')}">All services</a></div>
    <div class="svc-grid" data-stagger="80">{''.join(svc_card(p, o) for o in others[:4])}</div>
  </div>
</section>
"""
    out += cta(p) + footer(p)
    return write(s["slug"], out)

def page_industry(ind):
    p = Page(ind["slug"])
    hero_img = ind.get("hero", ind["img"])
    out = head(p, ind["title"], ind["desc"], og_img=hero_img) + nav(p, ind["slug"])
    out += page_hero(p, [("Industries", "industries-collaboration"), (ind["name"], ind["slug"])], ind["name"], ind["lede"], img=hero_img, kicker="Industry")
    stats = ""
    if ind["stats"]:
        stats = '<div class="stats" data-stagger="90">' + "".join(f'<div class="stat"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in ind["stats"]) + "</div>"
        stats += f'<p class="source">{e(ind.get("stats_note", ""))}</p>'
    ch = ""
    if ind["challenges"]:
        gap = f'<p class="lede">{e(ind["gap"])}</p>' if ind.get("gap") else ""
        ch = f"""<section class="section section--mist" aria-labelledby="ch-h"><div class="wrap">
          <div class="head" data-reveal><div><span class="kicker">Challenges</span><h2 class="h-xl" id="ch-h">Supply chain challenges</h2>{gap}</div></div>
          <div class="challenges" data-stagger="70">{''.join(f'<div class="challenge"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in ind['challenges'])}</div>
        </div></section>"""
    helps = "".join(f'<li><span class="n">{n:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for n, (a, b) in enumerate(ind["help"], 1))
    k = INDUSTRIES.index(ind)
    others = [INDUSTRIES[(k + j) % len(INDUSTRIES)] for j in (1, 2, 3)]
    out += f"""
<section class="section" aria-labelledby="ctx-h">
  <div class="wrap detail">
    <div class="prose" data-reveal>
      <h2 id="ctx-h">The sector in India</h2>
      {''.join(f'<p>{e(x)}</p>' for x in ind['context'])}
      {stats}
    </div>
    <aside class="aside-card" data-reveal="right">
      <h2>{e(ind['fact'][0])}</h2>
      <p class="muted small" style="margin:0">{e(ind['fact'][1])}</p>
      <a class="btn btn--primary" href="{p.url('contact-call-us-now')}?industry={ind['slug']}">Discuss your requirement</a>
      <div class="contact-mini"><span class="muted">Or contact us directly</span><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a><a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
    </aside>
  </div>
</section>
{ch}
<section class="section" aria-labelledby="help-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">How we help</span><h2 class="h-2xl" id="help-h">Where we support the industry</h2></div></div>
    <ul class="grid-list grid-list--3" data-stagger="60">{helps}</ul>
  </div>
</section>
<section class="section section--mist" aria-labelledby="rel-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">More industries</span><h2 class="h-xl" id="rel-h">Other industries we serve</h2></div><a class="btn btn--outline" href="{p.url('industries-collaboration')}">All industries</a></div>
    <div class="ind-grid" data-stagger="80">{''.join(ind_tile(p, o, '(max-width:700px) 100vw, 33vw') for o in others)}</div>
  </div>
</section>
"""
    out += cta(p) + footer(p)
    return write(ind["slug"], out)

def tms_callout(p):
    return f'''<div class="callout"><h2>JJKM TMS</h2><p>Alongside our advisory work, we offer our own transport management system, covering order intake, planning, tracking, control tower, proof of delivery and billing.</p><p><a class="btn btn--primary" href="{p.url('transport-management-system')}">See the JJKM TMS demo</a></p></div>'''

def page_tms():
    p = Page("transport-management-system")
    out = head(p, "JJKM TMS: Transport Management System", "JJKM TMS is the transport management system from JJKM Ventures, covering omni-channel order intake, planning and scheduling, trip and asset tracking, control tower operations, electronic proof of delivery and freight billing.", og_img="control-room") + nav(p, p.slug)
    out += page_hero(p, [("JJKM TMS", p.slug)], "JJKM TMS", "Our own transport management system for the full cycle of road transport, from the moment an order arrives to the invoice. Orders, plans, trips, exceptions, proof of delivery and billing stay in one place, so everyone works from the same information.", img="control-room", kicker="Transport management system")
    out += tms.body(p, icon, p.url("contact-call-us-now") + "?service=transport-management-system", p.url("") + "#approach")
    out += cta(p) + footer(p)
    return write(p.slug, out)

# ---------------------------------------------------------------- other pages
def page_services_index():
    p = Page("services")
    out = head(p, "Supply Chain Consulting Services", "Ten supply chain and logistics consulting services for shippers, transport providers and investors: design, market analysis, M&A, productivity, procurement, site selection, technology and safety.", og_img="port-cranes") + nav(p, "services")
    out += page_hero(p, [("Services", "services")], "Our services", "Whether you are a shipper, transport provider or investor, we offer a range of services tailored to your needs, issues and opportunities. We offer many of the services customary in logistics and supply chain consulting, but we recognise that every organisation is different.", img="refinery-dusk", kicker="Services")
    for gk, gname, gdesc in SERVICE_GROUPS:
        cards = "".join(svc_card(p, s, show_group=False) for s in SERVICES if s["group"] == gk)
        out += f"""<section class="section{' section--mist' if gk == 'cost' else ''}" aria-labelledby="g-{gk}"><div class="wrap">
          <div class="head" data-reveal><div><h2 class="h-xl" id="g-{gk}">{e(gname)}</h2><p class="lede">{e(gdesc)}</p></div></div>
          <div class="svc-grid" data-stagger="70">{cards}</div></div></section>"""
    out += cta(p) + footer(p)
    return write("services", out)

def page_industries_index():
    p = Page("industries-collaboration")
    out = head(p, "Industries We Serve", "Supply chain consulting for green hydrogen and LNG, third-party logistics, manufacturing, chemicals, oil and gas, and iron and steel in India.", og_img="port-cranes") + nav(p, "industries-collaboration")
    out += page_hero(p, [("Industries", "industries-collaboration")], "Industries we serve", "In today's industrial environment, the efficiency of supply chain and logistics functions plays a central role in the success of manufacturing operations. From improving processes and reducing costs to entering new markets and making strategic investments, we support your business objectives.", img="port-cranes", kicker="Industries")
    out += f"""<section class="section"><div class="wrap"><div class="ind-grid" data-stagger="80">{''.join(ind_tile(p, i, '(max-width:700px) 100vw, 33vw') for i in INDUSTRIES)}</div></div></section>
<section class="section section--mist" aria-labelledby="ctx-h">
  <div class="wrap detail">
    <div class="prose" data-reveal>
      <h2 id="ctx-h">Logistics and India's growth</h2>
      <p>The logistics industry is a critical part of India's economy, moving goods and services across the country. Manufacturing in particular relies on robust logistics, from raw material procurement to finished goods distribution.</p>
      <p>As the world shifts towards sustainable practices, integrating green energy into logistics and supply chain operations is becoming essential. Renewable energy, better energy efficiency and a smaller carbon footprint bring cost savings, support compliance with new regulations and make the supply chain more resilient.</p>
      <p>With decades of experience in the manufacturing sector, our consultants bring deep market insight to every project, so that our analysis and solutions are practical and suited to the demands of the manufacturing supply chain.</p>
    </div>
    <aside class="aside-card" data-reveal="right"><h2>Discuss your sector</h2><p class="muted small" style="margin:0">Tell us about your operations and the challenges you face.</p><a class="btn btn--primary" href="{p.url('contact-call-us-now')}">Contact us</a></aside>
  </div>
</section>"""
    out += cta(p) + footer(p)
    return write("industries-collaboration", out)

def page_about():
    p = Page("about-us-supply-chain-optimization-3pl-services")
    out = head(p, "About Us: Supply Chain Optimisation and 3PL Services", "JJKM Ventures LLP is a Kolkata-based supply chain consultancy with over 75 years of combined experience across industrial gases, oil and gas, steel, 3PL, new energy and automotive.", og_img="kolkata-victoria") + nav(p, p.slug)
    out += page_hero(p, [("About us", p.slug)], "About JJKM Ventures", "Welcome to JJKM Ventures LLP. With over three decades of supply chain experience and industry-specific expertise, we work across industrial gases, oil and gas, iron and steel, 3PL services, new energy and automotive.", img="kolkata-victoria", kicker="About us")
    sectors = ["Industrial gases", "Oil and gas", "Iron and steel", "Chemicals", "Third-party logistics", "LNG and green hydrogen", "Automotive", "Bioethanol"]
    out += f"""
<section class="section">
  <div class="wrap detail">
    <div class="prose" data-reveal>
      <h2>Who we are</h2>
      <p>Our consultants have a wealth of experience in supply chain management. They have earned national and international recognition and served in senior leadership roles, including board-level positions. We design and manage supply chains, address complex challenges, and set up logistics functions and distribution networks.</p>
      <p>We have been early adopters of automation and digitisation in supply chain management, using technology to streamline operations, improve visibility and raise productivity. Our expertise extends to mergers and acquisitions, with comprehensive due diligence and integration support. We also work on sustainable projects, including bioethanol and green hydrogen units.</p>
      <p class="pull">We help new entrants establish their business in India, and help existing companies grow through mergers and acquisitions, drawing on industry insight and a wide network of service providers.</p>
      <h2>Our team in new energy</h2>
      <p>Many of our team members have been at the forefront of designing and implementing supply chain processes for LNG and hydrogen, both in India and internationally. Individually, they were among the pioneers who designed, implemented and executed India's first LNG logistics network.</p>
    </div>
    <aside class="aside-card" data-reveal="right">
      <h2>Sectors we have worked in</h2>
      <ul class="ticks">{''.join(f'<li>{e(s)}</li>' for s in sectors)}</ul>
      <a class="btn btn--primary" href="{p.url('contact-call-us-now')}">Contact us</a>
    </aside>
  </div>
</section>
<section class="section section--mist" id="approach" aria-labelledby="ap-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Our approach</span><h2 class="h-2xl" id="ap-h">How we deliver advisory work</h2><p class="lede">Our approach is structured and thorough, so that we meet our clients' needs at every stage.</p></div></div>
    {steps_html()}
  </div>
</section>
"""
    out += cta(p) + footer(p)
    return write(p.slug, out)

def page_faq():
    p = Page("faq-supply-chain-management")
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in FAQ]}
    out = head(p, "FAQ: Supply Chain Management & Optimisation Services", "Answers to common questions about JJKM Ventures' supply chain consulting, M&A support, industries, safety and how to get started.", extra=f'<script type="application/ld+json">{json.dumps(ld)}</script>') + nav(p, p.slug)
    out += page_hero(p, [("FAQ", p.slug)], "Frequently asked questions", "How we work, what we cover and how to get started.", img="highway-india", kicker="FAQ")
    chips = "".join(f'<button type="button" class="chip" data-topic="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(n)}</button>' for k, n in FAQ_TOPICS)
    items = "".join(f'<details class="faq-item" data-topic="{t}"><summary>{e(q)}<span class="plus" aria-hidden="true"></span></summary><div class="faq-answer"><p>{e(a)}</p></div></details>' for t, q, a in FAQ)
    out += f"""<section class="section" data-faq><div class="wrap faq-layout">
  <div class="faq-side">
    <label class="h-md" for="faq-q" style="font-weight:650;color:var(--navy-900)">Search questions</label>
    <div class="faq-search">{icon('search')}<input id="faq-q" type="search" placeholder="For example, safety or cross-border" autocomplete="off"></div>
    <div class="faq-topics" role="group" aria-label="Filter by topic">{chips}</div>
    <p class="small muted" style="margin-top:1rem" aria-live="polite" data-count-label></p>
  </div>
  <div class="faq-list">{items}<p class="faq-empty" hidden>No questions match your search. Try another word, or <a class="link" href="{p.url('contact-call-us-now')}">send us your question</a>.</p></div>
</div></section>"""
    out += cta(p) + footer(p)
    return write(p.slug, out)

def page_contact():
    p = Page("contact-call-us-now")
    out = head(p, "Contact Us", "Contact JJKM Ventures in Kolkata. Call +91 97487 32676 or email jjkmventures@gmail.com.", og_img="kolkata-skyline") + nav(p, p.slug)
    out += page_hero(p, [("Contact us", p.slug)], "Contact us", "Fill out the form with your details and we will get in touch to understand your specific needs. You can also call or email us directly.", img="kolkata-skyline", kicker="Contact")
    svc_opts = '<option value="JJKM TMS (transport management system)" data-slug="transport-management-system">JJKM TMS (transport management system)</option>' + "".join(f'<option value="{e(s["name"])}" data-slug="{s["slug"]}">{e(s["name"])}</option>' for s in SERVICES)
    ind_opts = "".join(f'<option value="{e(i["name"])}" data-slug="{i["slug"]}">{e(i["name"])}</option>' for i in INDUSTRIES) + "<option>Automotive</option><option>Other</option>"
    out += f"""<section class="section"><div class="wrap contact-grid">
  <div class="office" data-reveal="left">
    <h2 class="h-xl" style="margin-bottom:1.5rem;color:var(--navy-900)">JJKM Ventures LLP</h2>
    <dl>
      <div><dt>Phone</dt><dd><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{SITE['email']}">{SITE['email']}</a><br><a href="mailto:{SITE['email_2']}">{SITE['email_2']}</a></dd></div>
      <div><dt>Office</dt><dd>Kolkata<span>West Bengal, India</span></dd></div>
      <div><dt>Region</dt><dd>India and Southeast Asia</dd></div>
    </dl>
  </div>
  <form class="form" data-contact-form novalidate data-reveal>
    <h2 class="h-lg field--full" style="color:var(--navy-900)">Send an enquiry</h2>
    <div class="field"><label for="name">Name</label><input id="name" name="name" autocomplete="name" required aria-describedby="name-err"><span class="err" id="name-err"></span></div>
    <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required aria-describedby="email-err"><span class="err" id="email-err"></span></div>
    <div class="field"><label for="phone">Contact number</label><input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="phone-err"><span class="err" id="phone-err"></span></div>
    <div class="field"><label for="company">Company <span class="opt">(optional)</span></label><input id="company" name="company" autocomplete="organization"></div>
    <div class="field"><label for="service">Service required <span class="opt">(optional)</span></label><select id="service" name="service"><option value="">Not sure yet</option>{svc_opts}</select></div>
    <div class="field"><label for="industry">Industry</label><select id="industry" name="industry" required aria-describedby="industry-err"><option value="">Choose an industry</option>{ind_opts}</select><span class="err" id="industry-err"></span></div>
    <div class="field field--full"><label for="message">Message</label><textarea id="message" name="message" required aria-describedby="message-err"></textarea><span class="err" id="message-err"></span></div>
    <div class="form-foot"><p class="form-note">We use your details only to respond to your enquiry. See our <a class="link" href="{p.url('privacy-policy')}">privacy policy</a>.</p><button class="btn btn--primary" type="submit">Send enquiry</button></div>
    <p class="form-status" role="status" hidden></p>
  </form>
</div></section>
<script>(function(){{var q=new URLSearchParams(location.search);["service","industry"].forEach(function(k){{var v=q.get(k);if(!v)return;var s=document.getElementById(k);for(var i=0;i<s.options.length;i++)if(s.options[i].dataset.slug===v)s.selectedIndex=i;}});}})();</script>
"""
    out += footer(p)
    return write(p.slug, out)

LEGAL_SRC = os.path.join(ROOT, "_source", "original-site-content.txt")
def sentence_case(t):
    if "Act" in t or "Regulation" in t or "(" in t: return t
    w = t.split(" ")
    return " ".join([w[0]] + [x if (x.isupper() and len(x) > 1) else x.lower() for x in w[1:]])

def legal_sections(name):
    txt = open(LEGAL_SRC, encoding="utf8").read()
    start = txt.index(f"######## PAGE: {name}"); end = txt.index("######## PAGE:", start + 10)
    lines = [l for l in txt[start:end].split("\n")[2:] if l and not l.startswith("IMAGES")]
    h, in_list = "", False
    for l in lines:
        l = l.replace("[insert contact email]", SITE["email"]).replace("hereby accessible from", "accessible at").replace(" .", ".").replace(" :", ":").replace(" ,", ",")
        if l.startswith("Part "):
            if in_list: h += "</ul>"; in_list = False
            h += f"<h2>{e(sentence_case(l.split(':', 1)[1].strip() if ':' in l else l))}</h2>"
        elif l.startswith("- "):
            if not in_list: h += "<ul>"; in_list = True
            h += f"<li>{e(l[2:])}</li>"
        else:
            if in_list: h += "</ul>"; in_list = False
            if (len(l) < 70 and l.rstrip().endswith(":")) or (l[:2].strip(".").isdigit() and len(l) < 60):
                h += f"<h3>{e(sentence_case(l.rstrip(':').strip()))}</h3>"
            else:
                h += f"<p>{e(l)}</p>"
    if in_list: h += "</ul>"
    return h

def page_legal(slug, title, desc):
    p = Page(slug)
    out = head(p, title, desc) + nav(p, slug) + page_hero(p, [(title, slug)], title, "JJKM Ventures LLP, Kolkata, West Bengal, India.")
    out += f'<section class="section"><div class="wrap"><article class="prose" style="max-width:780px">{legal_sections(slug)}</article></div></section>' + footer(p)
    return write(slug, out)

def page_credits():
    p = Page("credits")
    used = set()
    for fn in os.listdir(OUT):
        pth = os.path.join(OUT, fn, "index.html") if os.path.isdir(os.path.join(OUT, fn)) else os.path.join(OUT, fn)
        if pth.endswith(".html") and os.path.exists(pth):
            used |= set(re.findall(r"img/photo/([a-z0-9-]+?)(?:-sm)?\.jpg", open(pth, encoding="utf8").read()))
    rows = "".join(f'<tr><td>{e(ALT.get(c["file"], c["file"]))}</td><td>{e(c["author"] or "Unknown")}</td><td>{e(c["license"])}</td><td><a class="link" href="{e(c["source"])}" rel="noopener">Source</a></td></tr>' for c in CREDITS if c["file"] in used)
    out = head(p, "Photo Credits", "Credits and licences for the photographs used on this website.") + nav(p, "credits")
    out += page_hero(p, [("Photo credits", "credits")], "Photo credits", "Photographs are from Wikimedia Commons and are used under the licences listed below. Some have been cropped, resized or colour-adjusted.")
    out += f'<section class="section"><div class="wrap" style="overflow-x:auto"><table class="credits"><thead><tr><th>Photo</th><th>Author</th><th>Licence</th><th>Link</th></tr></thead><tbody>{rows}</tbody></table></div></section>' + footer(p)
    return write("credits", out)

def page_404():
    p = Page("404")
    out = head(p, "Page not found", "This page could not be found.") + nav(p, "")
    out += f"""<section class="section lost"><div class="wrap">
  <p class="code" aria-hidden="true">404</p>
  <h1 class="h-2xl" style="margin-top:1.5rem;color:var(--navy-900)">Page not found</h1>
  <p class="lede" style="margin-top:1rem">The page may have moved when the website was updated.</p>
  <p style="margin-top:2rem;display:flex;gap:1.25rem;flex-wrap:wrap;align-items:center"><a class="btn btn--primary" href="./">Go to the home page</a><a class="link" href="services/">Services</a><a class="link" href="contact-call-us-now/">Contact us</a></p>
</div></section>""" + footer(p)
    out = re.sub(r'(href|src)="(?!/|https?:|mailto:|tel:|#|data:)(\.\/)?', rf'\1="{SITE_PATH}', out)
    return write("404", out)

def sitemap(paths):
    urls = "".join(f"<url><loc>{SITE['domain']}/{s + '/' if s else ''}</loc></url>" for s in paths)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf8").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf8").write(f"User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /_source/\nSitemap: {SITE['domain']}/sitemap.xml\n")

if __name__ == "__main__":
    built = [page_home(), page_about(), page_services_index(), page_industries_index(), page_faq(), page_contact(),
             page_legal("privacy-policy", "Privacy policy", "How JJKM Ventures LLP collects, uses and protects personal data."),
             page_legal("terms-and-conditions", "Terms and conditions", "Terms and conditions for using the JJKM Ventures LLP website."),
             *([] if ARTIFACT else [page_404()])]
    built += [page_service(s) for s in SERVICES] + [page_industry(i) for i in INDUSTRIES] + [page_tms()]
    built.append(page_credits())
    if not ARTIFACT: sitemap([""] + ["about-us-supply-chain-optimization-3pl-services", "services", "industries-collaboration", "faq-supply-chain-management", "contact-call-us-now"]
            + [s["slug"] for s in SERVICES] + [i["slug"] for i in INDUSTRIES] + ["transport-management-system", "privacy-policy", "terms-and-conditions", "credits"])
    print(f"Built {len(built)} pages into {OUT}")
