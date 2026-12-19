# -*- coding: utf-8 -*-
"""Static site generator for jjkmventures.com (v3).
Usage:  python website/_build/build.py
Writes every page into website/ as <slug>/index.html, keeping the original site's URLs."""
import html, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from content import (SITE, SERVICE_GROUPS, SERVICES, INDUSTRIES, APPROACH, APPROACH_INTRO, FAQ, FAQ_TOPICS, HEADLINE, INTRO, HOME_INTRO, ABOUT, ABOUT_PAGE,
                     CAPABILITIES, CAPABILITIES_INTRO, CAPABILITY_STRIP, INDUSTRIES_INTRO, FOURPL, FOURPL_INTRO, FOURPL_PRINCIPLE, REDIRECTS, TEAM,
                     TEAM_INTRO, TEAM_COLLECTIVE, ABOUT_SEGMENTS, TECH, SAFETY, SIM)
import viz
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
    "auto-assembly": "Car bodies on an automobile assembly line",
    "wind-farm": "Wind turbines near Anantapur, Andhra Pradesh",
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
<meta name="claude:search" content="Website of JJKM Ventures LLP, an India-based supply chain consulting and 4PL services firm in Kolkata. Visitors browse services, industries, how the firm delivers advisory and 4PL work, and FAQs, and contact the firm. Navy and green corporate design with full-width industrial photography, a hero slideshow and animated service diagrams. A consulting firm website.">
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

SUBPAGES = {"4pl-services": [(TECH["slug"], TECH["name"])], "safety-supply-chain-management": [(SIM["slug"], SIM["menu"])]}

def nav(p, current):
    cur = lambda k: ' aria-current="page"' if k == current else ""
    is_cur = lambda keys: " is-current" if current in keys else ""
    cols = ""
    for gk, gname, _ in SERVICE_GROUPS:
        lis = "".join(f'<li><a href="{p.url(s["slug"])}"{cur(s["slug"])}>{e(s["name"])}</a></li>'
                      # pages that belong to a service sit right under it (not counted as service areas)
                      + "".join(f'<li><a href="{p.url(slug)}"{cur(slug)}>{e(label)}</a></li>' for slug, label in SUBPAGES.get(s["slug"], []))
                      for s in SERVICES if s["group"] == gk)
        cols += f"<div><h3>{e(gname)}</h3><ul>{lis}</ul></div>"
    ind = "".join(f'<li><a href="{p.url(i["slug"])}"{cur(i["slug"])}>{e(i["name"])}<small>{e(i["short"])}</small></a></li>' for i in INDUSTRIES)
    return f"""<header class="site-header">
  <div class="wrap">
    {brand(p)}
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul>
        <li class="nav-item"><a class="nav-link" href="{p.url('about-us-supply-chain-optimization-3pl-services')}"{cur('about-us-supply-chain-optimization-3pl-services')}>About us</a></li>
        <li class="nav-item{is_cur(['services', TECH['slug'], SIM['slug']] + [s['slug'] for s in SERVICES])}" data-dropdown>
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
        <p>JJKM Ventures LLP is an India-based supply chain consulting and 4PL services firm, based in Kolkata and working across {SITE['region']}.</p>
        <p><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a><br><a href="tel:{SITE['phone_2_href']}">{SITE['phone_2']}</a><br><a href="mailto:{SITE['email']}">{SITE['email']}</a><br><a href="mailto:{SITE['email_2']}">{SITE['email_2']}</a></p>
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
    for n, (title, text) in enumerate(APPROACH, 1):
        out += f"""<li class="step" data-reveal style="--d:{(n-1)*160}ms"><span class="step-num" style="--d:{300 + (n-1)*350}ms">{n}</span>
          <h3>{e(title)}</h3><p class="step-text">{e(text)}</p></li>"""
    return f'<ol class="steps"><span class="track" aria-hidden="true"></span>{out}</ol>'

def approach_section(p, mist=True, anchor=True):
    return f"""<section class="section{' section--mist' if mist else ''}"{' id="approach"' if anchor else ''} aria-labelledby="ap-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Our approach</span><h2 class="h-2xl" id="ap-h">How we deliver our advisory services</h2>
    <p class="lede">{e(APPROACH_INTRO)}</p></div></div>
    {steps_html()}
  </div>
</section>
"""

def fourpl_section(p, mist=False, link=True):
    return f"""<section class="section{' section--mist' if mist else ''}" id="4pl-model" aria-labelledby="m4-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">4PL delivery model</span><h2 class="h-2xl" id="m4-h">How we deliver our 4PL services</h2>
    <p class="lede">{e(FOURPL_INTRO[0])}</p></div></div>
    {viz.model([(*x[:3], p.url(x[3]) if len(x) > 3 else None) for x in FOURPL], FOURPL_PRINCIPLE, p.url('4pl-services') if link else None)}
  </div>
</section>
"""

# ---------------------------------------------------------------- home
SLIDES = [
    ("gas-plant", "Industrial gases", "Cryogenic supply chain and safety"),
    ("control-room", "Control tower", "Tracking and exception management"),
    ("dc-forklifts", "3PL and 4PL services", "Transport, warehousing and distribution"),
    ("rail-india", "Iron, steel and metals", "Rail and road logistics"),
    ("lng-dusk", "Renewable energy", "Bioenergy, biofuels, LNG and green hydrogen"),
]

def page_home():
    p = Page("")
    ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": SITE["legal"], "url": SITE["domain"],
          "logo": SITE["domain"] + "/assets/img/logo-512.png", "telephone": [SITE["phone"], SITE["phone_2"]], "email": SITE["email"],
          "address": {"@type": "PostalAddress", "addressLocality": "Kolkata", "addressRegion": "West Bengal", "addressCountry": "IN"},
          "areaServed": ["India", "Indian Subcontinent", "Middle East", "South East Asia"],
          "description": "Integrated supply chain consulting, 4PL services and transport safety."}
    out = head(p, "JJKM Ventures | Supply Chain Consulting, 4PL Services & Transport Safety",
               "JJKM Ventures LLP is an India-based supply chain consulting and 4PL services firm: supply chain consulting, 3PL and 4PL services, control tower, road and transport safety, renewable energy supply chains, ESG, M&A and market entry.",
               og_img="rail-india", extra=f'<script type="application/ld+json">{json.dumps(ld)}</script>', body_cls="is-home")
    out += nav(p, "home")
    slides = "".join(f'<figure class="hero-slide{" is-active" if i == 0 else ""}" data-credit="{credit_line(n)}" aria-hidden="{"false" if i == 0 else "true"}">{p.picture(n, ALT[n], sizes="100vw", eager=(i == 0))}</figure>' for i, (n, _, _) in enumerate(SLIDES))
    tabs = "".join(f'<button type="button" class="hero-tab{" is-active" if i == 0 else ""}" aria-label="Show slide {i+1}: {e(t)}"><b>{e(t)}</b>{e(s)}</button>' for i, (_, t, s) in enumerate(SLIDES))
    cards = "".join(svc_card(p, s) for s in SERVICES)
    tiles = "".join(ind_tile(p, i) for i in INDUSTRIES)
    why = [
        ("briefcase", "Senior industry experience", "Our team combines deep operational understanding with strategic and commercial expertise across logistics, distribution, new energy and industrial supply chains."),
        ("wrench", "From advice to execution", "We work from advisory and transformation through to hands-on 4PL execution, so recommendations become working operations."),
        ("radar", "Technology-enabled visibility", "Tracking and control tower operations give shipment visibility, exception monitoring and performance dashboards."),
        ("shield", "Transport safety", "Road and transport safety is a core service: strategy, safety management systems, risk assessment, driver engagement, training and audits."),
        ("leaf", "Sustainable growth", "We help clients improve efficiency, strengthen resilience and ESG practices, and grow sustainably."),
        ("pin", "India and the wider Indian Subcontinent, the Middle East and South East Asia", "We support businesses operating in these regions, and new entrants seeking to establish, scale or develop operations."),
    ]
    why_html = "".join(f'<div class="why-item"><span class="ico">{viz.ico(i, "")}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in why)
    chain = "".join(f'<li><span>{n}</span>{viz.ico(k, "fl-ico")}<b>{e(t)}</b></li>' for n, (k, t, *_) in enumerate(FOURPL, 1))
    chain += f'<li class="op-more"><a href="{p.url("4pl-services")}">See the 4PL model {icon("arrow")}</a></li>'
    out += f"""
<section class="hero" data-slides="7000" aria-labelledby="hero-h">
  <div class="hero-slides">{slides}</div>
  <p class="hero-credit" aria-live="off">{credit_line(SLIDES[0][0])}</p>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <h1 class="h-hero" id="hero-h" data-in style="--d:200ms">{e(HEADLINE)}</h1>
      <div class="hero-text" data-in style="--d:350ms">{"".join(f'<p class="lede">{e(t)}</p>' for t in INTRO)}</div>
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
    <div class="intro-head" data-reveal>
      <span class="kicker">About JJKM Ventures</span>
      <h2 class="visually-hidden" id="intro-h">About JJKM Ventures</h2>
      <p class="intro-statement">{e(HOME_INTRO[0])}</p>
    </div>
    <div data-reveal>
      <p class="muted">{e(HOME_INTRO[1])}</p>
      <p><a class="link" href="{p.url('about-us-supply-chain-optimization-3pl-services')}">More about us</a></p>
    </div>
    <div class="figs" data-stagger="100">
      <div class="fig"><b data-count="{len(SERVICES)}">{len(SERVICES)}</b><span>Service areas</span></div>
      <div class="fig"><b data-count="{len(INDUSTRIES)}">{len(INDUSTRIES)}</b><span>Focus industry segments</span></div>
      <div class="fig"><b data-count="{len(APPROACH)}">{len(APPROACH)}</b><span>Stages in every advisory engagement</span></div>
      <div class="fig"><b data-count="{len(FOURPL)}">{len(FOURPL)}</b><span>Parts of our 4PL delivery model</span></div>
    </div>
  </div>
</section>

<section class="section section--mist" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="head" data-reveal>
      <div><span class="kicker">Services</span><h2 class="h-2xl" id="svc-h">Our capabilities</h2>
      <p class="lede">{e(CAPABILITIES_INTRO.rstrip(':'))}.</p></div>
      <a class="btn btn--outline" href="{p.url('services')}">All services</a>
    </div>
    <div class="svc-grid svc-grid--10" data-stagger="60">{cards}</div>
  </div>
</section>

<section class="section" aria-labelledby="ind-h">
  <div class="wrap">
    <div class="head" data-reveal>
      <div><span class="kicker">Industries</span><h2 class="h-2xl" id="ind-h">Our focus industry segments</h2>
      <p class="lede">{e(INDUSTRIES_INTRO)}</p></div>
      <a class="btn btn--outline" href="{p.url('industries-collaboration')}">All industries</a>
    </div>
    <div class="ind-mosaic" data-stagger="80">{tiles}</div>
  </div>
</section>

<section class="section on-navy op-band" aria-labelledby="opb-h">
  <div class="wrap op-band-grid">
    <div data-reveal="left">
      <span class="kicker">4PL services</span>
      <h2 class="h-2xl" id="opb-h">How we deliver our 4PL services</h2>
      <p class="lede">{e(FOURPL_INTRO[1])}</p>
      <p class="op-rule">{e(FOURPL_PRINCIPLE)}</p>
      <p style="margin-top:2rem;display:flex;gap:1rem;flex-wrap:wrap"><a class="btn btn--primary" href="{p.url('4pl-services')}">Our 4PL services</a><a class="btn btn--ghost" href="{p.url('contact-call-us-now')}?service=4pl-services">Discuss your operation</a></p>
    </div>
    <ol class="op-chain" data-stagger="90">{chain}</ol>
  </div>
</section>

{approach_section(p)}

<section class="split on-navy" aria-labelledby="ne-h">
  <figure class="split-media img-reveal">{p.picture('lng-carrier', ALT['lng-carrier'], sizes='(max-width:1100px) 100vw, 50vw')}<figcaption>{credit_line('lng-carrier')}</figcaption></figure>
  <div class="split-body">
    <span class="kicker" data-reveal>Renewable energy supply chain</span>
    <h2 class="h-2xl" id="ne-h" data-reveal style="--d:80ms">Supply chains for bioenergy, biofuels, LNG and green hydrogen</h2>
    <p data-reveal style="--d:160ms;margin-top:1.25rem">We provide supply chain and logistics solutions for emerging energy businesses. Members of our team have designed and implemented supply chain processes for LNG and hydrogen, in India and internationally, and were among the pioneers who designed, implemented and ran India's first LNG logistics network.</p>
    <div class="figures" data-stagger="120">
      <div class="figure"><b class="tnum">5<small>MMTPA</small></b><span>India's green hydrogen production target for 2030</span></div>
      <div class="figure"><b class="tnum">₹17,490<small>crore</small></b><span>Outlay for the SIGHT incentive programme</span></div>
    </div>
    <p class="source">Source: National Green Hydrogen Mission (January 2023) and SIGHT programme (June 2023).</p>
    <p data-reveal style="margin-top:1.5rem"><a class="btn btn--ghost" href="{p.url('renewable-energy-supply-chain')}">Renewable energy supply chain</a></p>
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
def tms_callout(p):
    return f'''<div class="callout"><h2>JJKM TMS</h2><p>Alongside our advisory work, we offer our own transport management system, covering order intake, planning, tracking, control tower, proof of delivery and billing.</p><p><a class="btn btn--primary" href="{p.url('transport-management-system')}">See the JJKM TMS demo</a></p></div>'''

def page_tms():
    p = Page("transport-management-system")
    out = head(p, "JJKM TMS: Transport Management System", "JJKM TMS is the transport management system from JJKM Ventures, covering omni-channel order intake, planning and scheduling, trip and asset tracking, control tower operations, electronic proof of delivery and freight billing.", og_img="control-room") + nav(p, p.slug)
    out += page_hero(p, [("JJKM TMS", p.slug)], "JJKM TMS", "Our own transport management system for the full cycle of road transport, from the moment an order arrives to the invoice. Orders, plans, trips, exceptions, proof of delivery and billing stay in one place, so everyone works from the same information.", img="control-room", kicker="Transport management system")
    out += tms.body(p, icon, p.url("contact-call-us-now") + "?service=transport-management-system", p.url("") + "#approach")
    out += cta(p) + footer(p)
    return write(p.slug, out)

def safety_sections(p):
    """Our approach to road and transport safety: shown on the Road and transport safety service page."""
    t = SAFETY
    steps = "".join(f"""<li class="step" data-reveal style="--d:{(n-1)*140}ms"><span class="step-num" style="--d:{300 + (n-1)*300}ms">{n:02d}</span>
          <h3>{e(stage)}</h3><span class="when">{e(head_)}</span><p class="step-text">{e(text)}</p></li>""" for n, (stage, head_, text) in enumerate(t["stages"], 1))
    def score(card, cls):
        name, tag, items = card
        return f'<div class="score {cls}"><h3>{e(name)}</h3><span class="score-tag">{e(tag)}</span><ul class="ticks">{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>'
    rhythm = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in t["rhythm"])
    tech = "".join(f"<li>{viz.ico(k)}<h3>{e(name)}</h3><p>{e(d)}</p></li>" for k, name, d in t["tech"])
    tech += f'<li class="md-rule md-wide">{viz.ico("screen")}<h3>{e(t["simulator"][0])}</h3><p>{e(t["simulator"][1])}</p><a class="link" href="{p.url(SIM["slug"])}">See simulator-based driver training</a></li>'
    cycle = "".join(f"<li><span>{n:02d}</span><b>{e(a)}</b><small>{e(b)}</small></li>" for n, (a, b) in enumerate(t["cycle"], 1))
    outcomes = "".join(f"<li>{e(x)}</li>" for x in t["outcomes"])
    return f"""
<section class="section section--mist" id="approach" aria-labelledby="sa-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Our approach</span><h2 class="h-2xl" id="sa-h">{e(t['approach_title'])}</h2><p class="lede">{e(t['approach_intro'])}</p></div></div>
    <ol class="steps steps--5"><span class="track" aria-hidden="true"></span>{steps}</ol>
  </div>
</section>
<section class="section" aria-labelledby="sm-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Balanced scorecard</span><h2 class="h-2xl" id="sm-h">{e(t['measure_title'])}</h2><p class="lede">{e(t['measure_intro'])}</p></div></div>
    <div class="scorecard" data-stagger="90">{score(t['leading'], 'score--lead')}{score(t['lagging'], 'score--lag')}</div>
    <div class="rhythm-wrap" data-reveal><h3>{e(t['rhythm_title'])}</h3><ol class="rhythm">{rhythm}</ol></div>
  </div>
</section>
<section class="section section--mist" aria-labelledby="st-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Technology</span><h2 class="h-2xl" id="st-h">{e(t['tech_title'])}</h2><p class="lede">{e(t['tech_intro'])}</p></div></div>
    <ul class="model model--plain" data-stagger="70">{tech}</ul>
    <p class="safety-note" data-reveal>{e(t['tech_note'])}</p>
  </div>
</section>
<section class="section on-navy" aria-labelledby="sc-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Continuous improvement</span><h2 class="h-2xl" id="sc-h">{e(t['cycle_title'])}</h2><p class="lede">{e(t['cycle_intro'])}</p></div></div>
    <ol class="cycle" data-stagger="90">{cycle}</ol>
    <ul class="ticks outcomes" data-reveal>{outcomes}</ul>
  </div>
</section>
"""

def page_sim():
    t = SIM
    p = Page(t["slug"])
    out = head(p, "Simulator-Based Driver Training", t["intro"][0], og_img="driver-simulator") + nav(p, t["slug"])
    out += page_hero(p, [("Services", "services"), ("Road and transport safety", "safety-supply-chain-management"), ("Simulator-based driver training", t["slug"])],
                     t["name"], t["tagline"], img="driver-simulator", kicker="Road and transport safety")
    related = [("Our approach to road and transport safety", "safety-supply-chain-management", "#approach"), ("Road and transport safety", "safety-supply-chain-management", ""),
               ("Control tower and transport management", "technology-logistics-optimization", "")]
    rel = "".join(f'<li><a class="link" href="{p.url(s)}{f}">{e(n)}</a></li>' for n, s, f in related)
    inputs = "".join(f"<li>{e(x)}</li>" for x in t["inputs"])
    def card(title, items, cls=""):
        return f'<div class="score {cls}"><h3>{e(title)}</h3><ul class="ticks">{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
    groups = "".join(card(g, [f"<b>{e(a)}</b>: {e(b)}" for a, b in items]) for g, items in t["groups"])
    loop = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in t["loop"])
    pilot = "".join(f"<li><span>{n:02d}</span><b>{e(a)}</b><small>{e(b)}</small></li>" for n, (a, b) in enumerate(t["pilot"], 1))
    out += f"""
<section class="section" aria-labelledby="ov-h">
  <div class="wrap detail">
    <div class="prose about-copy" data-reveal><h2 id="ov-h">Overview</h2><p class="about-lead">{e(t['intro'][0])}</p><p>{e(t['intro'][1])}</p></div>
    <aside class="aside-card" data-reveal="right" aria-labelledby="rel-h">
      <h2 id="rel-h">Related</h2>
      <ul class="ticks">{rel}</ul>
      <a class="btn btn--primary" href="{p.url('contact-call-us-now')}?service=safety-supply-chain-management">Discuss driver training</a>
    </aside>
  </div>
</section>
<section class="section section--mist viz-section" aria-labelledby="sd-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Incident-led design</span><h2 class="h-2xl" id="sd-h">{e(t['design_title'])}</h2><p class="lede">{e(t['design_intro'])}</p></div></div>
    {viz._fig("vz-sim", viz._path(t["design"], mod="pt--many"))}
    <div class="sim-inputs" data-reveal><b>Key inputs</b><ul class="chips">{inputs}</ul></div>
  </div>
</section>
<section class="section" aria-labelledby="sm-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Simulator methodology</span><h2 class="h-2xl" id="sm-h">{e(t['method_title'])}</h2></div></div>
    <div class="scorecard scorecard--3" data-stagger="90">{groups}</div>
    <div class="rhythm-wrap" data-reveal><h3>The learning loop</h3><ol class="rhythm rhythm--5">{loop}</ol></div>
    <p class="safety-note" data-reveal>{e(t['standard'])}</p>
  </div>
</section>
<section class="section section--mist" aria-labelledby="sc-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">In-house capability</span><h2 class="h-2xl" id="sc-h">{e(t['centre_title'])}</h2><p class="lede">{e(t['centre_intro'])}</p></div></div>
    <div class="scorecard" data-stagger="90">{card(t['facility'][0], [e(x) for x in t['facility'][1]])}{card(t['delivery'][0], [e(x) for x in t['delivery'][1]], 'score--lag')}</div>
    <p class="safety-note" data-reveal>{e(t['outcome'])}</p>
  </div>
</section>
<section class="section on-navy" aria-labelledby="sp-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Pilot and implementation</span><h2 class="h-2xl" id="sp-h">{e(t['pilot_title'])}</h2><p class="lede">{e(t['pilot_intro'])}</p></div></div>
    <ol class="cycle cycle--7" data-stagger="70">{pilot}</ol>
    <p class="sim-decision" data-reveal>{e(t['pilot_decision'])}</p>
  </div>
</section>
"""
    out += cta(p) + footer(p)
    return write(p.slug, out)

def page_tech():
    t = TECH
    p = Page(t["slug"])
    out = head(p, "Technology and Digital Enablement for 4PL Operations", t["intro"], og_img="warehouse-scan") + nav(p, t["slug"])
    out += page_hero(p, [("Services", "services"), ("4PL services", "4pl-services"), (t["name"], t["slug"])], t["name"], t["tagline"], img="warehouse-scan", kicker="4PL services")
    mods = "".join(f'<li><span class="md-n">{n:02d}</span>{viz.ico(k)}<h3>{e(name)}</h3><p>{e(d)}</p></li>' for n, (k, name, d) in enumerate(t["modules"], 1))
    mods += f'<li class="md-rule">{viz.ico("system")}<p>{e(t["integration"])}</p></li>'
    related = [("JJKM TMS: our transport management system", "transport-management-system"), ("4PL services", "4pl-services"),
               ("Control tower and transport management", "technology-logistics-optimization")]
    rel = "".join(f'<li><a class="link" href="{p.url(s)}">{e(n)}</a></li>' for n, s in related)
    out += f"""
<section class="section" aria-labelledby="ov-h">
  <div class="wrap detail">
    <div class="prose about-copy" data-reveal><h2 id="ov-h">Overview</h2><p class="about-lead">{e(t['intro'])}</p></div>
    <aside class="aside-card" data-reveal="right" aria-labelledby="rel-h">
      <h2 id="rel-h">Related</h2>
      <ul class="ticks">{rel}</ul>
      <a class="btn btn--primary" href="{p.url('contact-call-us-now')}?service=4pl-services">Discuss your operation</a>
    </aside>
  </div>
</section>
<section class="section section--mist" aria-labelledby="pf-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Platform</span><h2 class="h-2xl" id="pf-h">Platform capabilities</h2><p class="lede">{e(t['modules_intro'])}</p></div></div>
    <ol class="model" data-stagger="70">{mods}</ol>
  </div>
</section>
<section class="section" aria-label="Outcome">
  <div class="wrap tech-outcome" data-reveal>
    <p class="intro-statement">{e(t['outcome'])}</p>
    <p class="tech-actions"><a class="btn btn--primary" href="{p.url('transport-management-system')}">Explore JJKM TMS</a><a class="btn btn--outline" href="{p.url('4pl-services')}">Our 4PL services</a></p>
  </div>
</section>
"""
    out += cta(p) + footer(p)
    return write(p.slug, out)

def page_service(s):
    p = Page(s["slug"])
    out = head(p, s["title"], s["desc"], og_img=s["img"]) + nav(p, s["slug"])
    others = [x for x in SERVICES if x["group"] == s["group"] and x["slug"] != s["slug"]]
    others += [x for x in SERVICES if x["group"] != s["group"]]
    covers = "".join(f"<li>{e(c)}</li>" for c in s["covers"])
    out += page_hero(p, [("Services", "services"), (s["name"], s["slug"])], s["name"], s["lede"], img=s["img"], kicker=GROUP_NAME[s["group"]])
    out += f"""
<section class="section" aria-labelledby="ov-h">
  <div class="wrap detail">
    <article class="prose" data-reveal><h2 id="ov-h">Overview</h2>{render_body(s['intro'])}{tms_callout(p) if s['slug'] == 'technology-logistics-optimization' else ''}</article>
    <aside class="aside-card" data-reveal="right" aria-labelledby="cov-h">
      <h2 id="cov-h">What this covers</h2>
      <ul class="ticks">{covers}</ul>
      <a class="btn btn--primary" href="{p.url('contact-call-us-now')}?service={s['slug']}">Discuss this service</a>
      <div class="contact-mini"><span class="muted">Or contact us directly</span><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a><a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
    </aside>
  </div>
</section>
<section class="section section--mist viz-section" aria-labelledby="vz-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">{e(s['viz_kicker'])}</span><h2 class="h-2xl" id="vz-h">{e(s['viz_title'])}</h2><p class="lede">{e(s['viz_lede'])}</p></div></div>
    {viz.VIZ[s['viz']](*[s['stages']] if 'stages' in s else [])}
  </div>
</section>
"""
    if s["includes"]:
        items = "".join(f'<li><span class="n">{n:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for n, (a, b) in enumerate(s["includes"], 1))
        cols = " grid-list--3" if len(s["includes"]) % 3 == 0 else ""
        out += f"""<section class="section" aria-labelledby="inc-h"><div class="wrap">
  <div class="head" data-reveal><div><span class="kicker">What we do</span><h2 class="h-2xl" id="inc-h">What the service includes</h2></div></div>
  <ul class="grid-list{cols}" data-stagger="60">{items}</ul>
</div></section>
"""
    if s["process"] == "4pl":
        out += fourpl_section(p, mist=False, link=False)
    elif s["process"] == "advisory":
        out += approach_section(p, mist=True, anchor=False)
    elif s["process"] == "safety":
        out += safety_sections(p)
    qs = "".join(f"<li>{e(q)}</li>" for q in s["questions"])
    oc = "".join(f"<li>{e(o)}</li>" for o in s["outcomes"])
    out += f"""<section class="section{' section--mist' if s['process'] not in ('advisory', 'safety') else ''}" aria-labelledby="q-h">
  <div class="wrap qa">
    <div data-reveal><span class="kicker">Questions we help answer</span><h2 class="h-xl" id="q-h">Where this service helps</h2><ul class="qlist" data-stagger="80">{qs}</ul></div>
    <div data-reveal="right"><h2 class="h-md qa-h">What we focus on</h2><ul class="chips chips--lg">{oc}</ul></div>
  </div>
</section>
<section class="section{' section--mist' if s['process'] in ('advisory', 'safety') else ''}" aria-labelledby="rel-h">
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

# ---------------------------------------------------------------- other pages
def page_services_index():
    p = Page("services")
    out = head(p, "Supply Chain Consulting and 4PL Services", "Ten services from JJKM Ventures: supply chain consulting, 4PL and 3PL services, renewable energy supply chain, road and transport safety, control tower, ESG, productivity, M&A and market entry.", og_img="port-cranes") + nav(p, "services")
    out += page_hero(p, [("Services", "services")], "Our services", CAPABILITIES_INTRO.rstrip(":") + ".", img="refinery-dusk", kicker="Services")
    for n, (gk, gname, gdesc) in enumerate(SERVICE_GROUPS):
        cards = "".join(svc_card(p, s, show_group=False) for s in SERVICES if s["group"] == gk)
        out += f"""<section class="section{' section--mist' if n % 2 else ''}" aria-labelledby="g-{gk}"><div class="wrap">
          <div class="head" data-reveal><div><h2 class="h-xl" id="g-{gk}">{e(gname)}</h2><p class="lede">{e(gdesc)}</p></div></div>
          <div class="svc-grid svc-grid--cat" data-stagger="70">{cards}</div></div></section>"""
    out += cta(p) + footer(p)
    return write("services", out)

def page_industries_index():
    p = Page("industries-collaboration")
    out = head(p, "Our Focus Industry Segments", "Supply chain consulting and 4PL services for industrial gases and cryogenics, oil, gas and chemicals, renewable energy, automotive, iron, steel and metals, manufacturing, and 3PL and logistics service providers.", og_img="port-cranes") + nav(p, "industries-collaboration")
    out += page_hero(p, [("Industries", "industries-collaboration")], "Our focus industry segments", INDUSTRIES_INTRO, img="port-cranes", kicker="Industries")
    out += f"""<section class="section"><div class="wrap"><div class="ind-mosaic" data-stagger="80">{''.join(ind_tile(p, i) for i in INDUSTRIES)}</div></div></section>
<section class="section section--mist" aria-labelledby="ctx-h">
  <div class="wrap detail">
    <div class="prose" data-reveal>
      <h2 id="ctx-h">Across asset-intensive, distribution-led and emerging industries</h2>
      <p>{e(ABOUT[1])}</p>
      <p>Whatever the sector, we bring the same mix of strategic advisory, operational execution and specialist industry expertise, from consulting and transformation to hands-on 4PL operations and road and transport safety.</p>
    </div>
    <aside class="aside-card" data-reveal="right"><h2>Discuss your sector</h2><p class="muted small" style="margin:0">Tell us about your operations and the challenges you face.</p><a class="btn btn--primary" href="{p.url('contact-call-us-now')}">Contact us</a></aside>
  </div>
</section>"""
    out += cta(p) + footer(p)
    return write("industries-collaboration", out)

def page_about():
    p = Page("about-us-supply-chain-optimization-3pl-services")
    out = head(p, "About Us: Supply Chain Consulting and 4PL Services", ABOUT[0], og_img="kolkata-victoria") + nav(p, p.slug)
    out += page_hero(p, [("About us", p.slug)], "About JJKM Ventures", "An India-based supply chain consulting and 4PL services firm, bringing together senior industry experience and practical execution capabilities.", img="kolkata-victoria", kicker="About us")
    caps = "".join(f'<li><a href="{p.url(slug)}"><span class="n">{n:02d}</span><b>{e(name)}</b>{icon("arrow")}</a></li>' for n, (name, slug) in enumerate(CAPABILITIES, 1))
    inds = "".join(f'<li><a class="link" href="{p.url(slug)}">{e(name)}</a></li>' for name, slug in ABOUT_SEGMENTS)
    strip = "".join(f"<li>{e(c)}</li>" for c in CAPABILITY_STRIP)

    def member(m):
        if m["photo"]:
            face = f'<img src="{p.asset("img/team/" + m["photo"])}" alt="{e(m["name"])}" loading="lazy" width="240" height="240">'
        else:  # initials badge until the client sends a photo
            face = f'<span aria-hidden="true">{e("".join(w[0] for w in m["name"].split()[:2]))}</span>'
        bio = "".join(f"<p>{e(x)}</p>" for x in m["bio"])
        return (f'<li class="team-card"><div class="team-id"><figure class="team-photo">{face}</figure>'
                f'<div><h3>{e(m["name"])}</h3><p class="team-role">{e(m["role"])}</p></div></div><div class="team-bio">{bio}</div></li>')
    team = "".join(member(m) for m in TEAM)
    out += f"""
<section class="section">
  <div class="wrap detail">
    <div class="prose about-copy" data-reveal>
      <h2>About us</h2>
      <p class="about-lead">{e(ABOUT_PAGE[0])}</p>
      <p>{e(ABOUT_PAGE[1])}</p>
      <div class="about-reach"><span class="ico">{viz.ico("pin", "")}</span><p>{e(ABOUT_PAGE[2])}</p></div>
    </div>
    <aside class="aside-card" data-reveal="right">
      <h2>Our focus industry segments</h2>
      <ul class="ticks">{inds}</ul>
      <a class="btn btn--primary" href="{p.url('contact-call-us-now')}">Contact us</a>
    </aside>
  </div>
</section>
<section class="section" aria-labelledby="team-h">
  <div class="wrap">
    <div class="head team-head" data-reveal><div><span class="kicker">Our team</span><h2 class="h-2xl" id="team-h">The people behind JJKM</h2><p class="team-tagline">{e(TEAM_INTRO[0])}</p><p class="team-intro">{e(TEAM_INTRO[1])}</p></div></div>
    <ul class="team" data-stagger="90">{team}</ul>
    <div class="team-collective" data-reveal><h3>{e(TEAM_COLLECTIVE[0])}</h3><div>{"".join(f"<p>{e(x)}</p>" for x in TEAM_COLLECTIVE[1:])}</div></div>
  </div>
</section>
<section class="section section--mist" aria-labelledby="cap-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Our capabilities</span><h2 class="h-2xl" id="cap-h">What we bring</h2><p class="lede">{e(CAPABILITIES_INTRO)}</p></div></div>
    <ul class="caps" data-stagger="50">{caps}</ul>
  </div>
</section>
{approach_section(p, mist=False)}
{fourpl_section(p, mist=True)}
<section class="cap-strip on-navy" aria-label="Capabilities">
  <div class="cap-track"><ul>{strip}</ul><ul aria-hidden="true">{strip}</ul></div>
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
    out = head(p, "Contact Us", f"Contact JJKM Ventures in Kolkata. Call {SITE['phone']} or email {SITE['email']}.", og_img="kolkata-skyline") + nav(p, p.slug)
    out += page_hero(p, [("Contact us", p.slug)], "Contact us", "Fill out the form with your details and we will get in touch to understand your specific needs. You can also call or email us directly.", img="kolkata-skyline", kicker="Contact")
    svc_opts = '<option value="JJKM TMS (transport management system)" data-slug="transport-management-system">JJKM TMS (transport management system)</option>' + "".join(f'<option value="{e(s["name"])}" data-slug="{s["slug"]}">{e(s["name"])}</option>' for s in SERVICES)
    ind_opts = "".join(f'<option value="{e(i["name"])}" data-slug="{i["slug"]}">{e(i["name"])}</option>' for i in INDUSTRIES) + "<option>Other</option>"
    out += f"""<section class="section"><div class="wrap contact-grid">
  <div class="office" data-reveal="left">
    <h2 class="h-xl" style="margin-bottom:1.5rem;color:var(--navy-900)">JJKM Ventures LLP</h2>
    <dl>
      <div><dt>Phone</dt><dd><a href="tel:{SITE['phone_href']}">{SITE['phone']}</a><br><a href="tel:{SITE['phone_2_href']}">{SITE['phone_2']}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{SITE['email']}">{SITE['email']}</a><br><a href="mailto:{SITE['email_2']}">{SITE['email_2']}</a></dd></div>
      <div><dt>Office</dt><dd>Kolkata<span>West Bengal, India</span></dd></div>
      <div><dt>Region</dt><dd>{SITE['region']}</dd></div>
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

def redirect(old, new):
    """Static redirect for a retired URL (GitHub Pages has no server-side redirects)."""
    p = Page(old)
    new, _, frag = new.partition("#")
    to = p.url(new) + (f"#{frag}" if frag else "")
    return write(old, f"""<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="utf-8"><title>Page moved | JJKM Ventures</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE['domain']}/{new}/"><link rel="icon" href="{p.asset('img/favicon-32.png')}">
<meta http-equiv="refresh" content="0; url={to}"></head>
<body><p>This page has moved to <a href="{to}">{SITE['domain']}/{new}/</a>.</p></body></html>
""")

def sitemap(paths):
    urls = "".join(f"<url><loc>{SITE['domain']}/{s + '/' if s else ''}</loc></url>" for s in paths)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf8").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf8").write(f"User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /_source/\nSitemap: {SITE['domain']}/sitemap.xml\n")

if __name__ == "__main__":
    built = [page_home(), page_about(), page_services_index(), page_industries_index(), page_faq(), page_contact(),
             page_legal("privacy-policy", "Privacy policy", "How JJKM Ventures LLP collects, uses and protects personal data."),
             page_legal("terms-and-conditions", "Terms and conditions", "Terms and conditions for using the JJKM Ventures LLP website."),
             *([] if ARTIFACT else [page_404()])]
    built += [page_service(s) for s in SERVICES] + [page_industry(i) for i in INDUSTRIES] + [page_tms(), page_tech(), page_sim()]
    moved = [redirect(o, n) for o, n in REDIRECTS.items()]
    built.append(page_credits())
    if not ARTIFACT: sitemap([""] + ["about-us-supply-chain-optimization-3pl-services", "services", "industries-collaboration", "faq-supply-chain-management", "contact-call-us-now"]
            + [s["slug"] for s in SERVICES] + [i["slug"] for i in INDUSTRIES] + ["transport-management-system", TECH["slug"], SIM["slug"], "privacy-policy", "terms-and-conditions", "credits"])
    print(f"Built {len(built)} pages and {len(moved)} redirects into {OUT}")
