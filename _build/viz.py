# -*- coding: utf-8 -*-
"""Animated, service-specific visuals for the service pages.
Every visual is HTML + inline SVG animated with CSS only. Animation starts when the .viz element
gets .is-in from the scroll observer in site.js; without JavaScript, or with reduced motion,
the final state is shown. Labels use the service's own wording; nothing here is client data."""
import html

e = html.escape

_I = {
    "team": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2A5 5 0 0 1 21 19"/>',
    "order": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
    "truck": '<path d="M2 6h11v10H2zM13 10h4l3 3v3h-7z"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
    "radar": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l6-6"/><circle cx="12" cy="12" r="1"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 14l2 2 4-4"/>',
    "stock": '<path d="M3 9l9-5 9 5-9 5z"/><path d="M3 9v6l9 5 9-5V9M12 14v6"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><path d="M8 15l4-4 3 3 5-6"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "handshake": '<path d="M3 12l4-4 4 2 3-2 4 1 3 3M7 8v6l4 4 2-1 2 1 3-3M11 18l-2-2"/>',
    "system": '<rect x="4" y="3" width="16" height="7" rx="1.5"/><rect x="4" y="14" width="16" height="7" rx="1.5"/><path d="M8 6.5h.01M8 17.5h.01"/>',
    "warehouse": '<path d="M3 21V9l9-5 9 5v12"/><path d="M7 21v-8h10v8M7 17h10"/>',
    "route": '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h7a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h7"/>',
    "support": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1"/><rect x="17" y="14" width="4" height="6" rx="1"/>',
    "factory": '<path d="M3 21V11l5 3v-3l5 3v-3l5 3V5h3v16z"/>',
    "store": '<path d="M4 10v10h16V10M3 10l2-6h14l2 6zM9 20v-5h6v5"/>',
    "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l7-7"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5a4 4 0 0 0-2-2z"/>',
}

def ico(name, cls="vz-ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_I[name]}</svg>'

def _fig(cls, body, note=None):
    n = f'<figcaption class="vz-note">{e(note)}</figcaption>' if note else ""
    return f'<figure class="viz {cls}">{body}{n}</figure>'

# ---------------------------------------------------------------- 4PL: one operating framework
def orbit():
    nodes = [("team", "People", "Operating team deployed and managed against agreed service levels"),
             ("gear", "Processes", "Order, dispatch, delivery and documentation aligned with your processes"),
             ("screen", "Technology", "Tracking, control tower, reporting and dashboards"),
             ("truck", "Transporters", "Vehicle deployment, capacity planning and performance"),
             ("handshake", "Service providers", "Vendors and other providers coordinated and monitored"),
             ("system", "Your system", "Validated POD/ePOD transmitted for your invoicing")]
    pos = [(50, 10), (84, 30), (84, 70), (50, 90), (16, 70), (16, 30)]
    # the .orbit box is 2:1, so a 200 x 100 viewBox maps node percentages exactly (x * 2, y)
    lines = "".join(f'<line class="spoke" x1="100" y1="50" x2="{x * 2}" y2="{y}" pathLength="100" style="--i:{i}"/>'
                    f'<line class="pulse" x1="100" y1="50" x2="{x * 2}" y2="{y}" pathLength="100" style="--i:{i}"/>' for i, (x, y) in enumerate(pos))
    lis = "".join(f'<li style="--x:{x}%;--y:{y}%;--i:{i}">{ico(k)}<b>{e(t)}</b><small>{e(d)}</small></li>' for i, ((k, t, d), (x, y)) in enumerate(zip(nodes, pos)))
    body = f'''<div class="orbit">
  <svg class="orbit-lines" viewBox="0 0 200 100" aria-hidden="true">{lines}</svg>
  <div class="orbit-hub"><span class="ring" aria-hidden="true"></span><b>JJKM 4PL</b><span>One operating framework</span></div>
  <ul class="orbit-nodes">{lis}</ul>
</div>'''
    return _fig("vz-orbit", body)

# ---------------------------------------------------------------- consulting: network redesign
def network():
    lp = [(40, 70), (40, 150), (40, 230)]
    rp = [(370, 70), (370, 150), (370, 230)]
    cy = [40, 85, 130, 175, 220, 265]
    hubs = [(485, 105), (485, 205)]
    old = [(0, 0), (0, 2), (0, 4), (1, 1), (1, 3), (1, 5), (1, 0), (2, 2), (2, 5), (2, 1)]
    seg = []
    for n, (a, b) in enumerate(old):
        x1, y1 = lp[a]; seg.append(f'<path class="nw-old" d="M{x1 + 9},{y1} L262,{cy[b]}" pathLength="100" style="--i:{n}"/>')
    new = [(rp[0], hubs[0]), (rp[1], hubs[0]), (rp[1], hubs[1]), (rp[2], hubs[1])]
    new += [(hubs[0], (600, cy[k])) for k in (0, 1, 2)] + [(hubs[1], (600, cy[k])) for k in (3, 4, 5)]
    for n, ((x1, y1), (x2, y2)) in enumerate(new):
        d = f"M{x1},{y1} L{x2},{y2}"
        seg.append(f'<path class="nw-new" d="{d}" pathLength="100" style="--i:{n}"/><path class="nw-pulse" d="{d}" pathLength="100" style="--i:{n}"/>')
    shapes = "".join(f'<rect class="nw-plant" x="{x - 9}" y="{y - 9}" width="18" height="18" rx="2"/>' for x, y in lp + rp)
    shapes += "".join(f'<circle class="nw-cust" cx="{x}" cy="{y}" r="6"/>' for x in (270, 600) for y in cy)
    shapes += "".join(f'<circle class="nw-hub" cx="{x}" cy="{y}" r="12"/>' for x, y in hubs)
    stages = "".join(f'<li style="--i:{i}"><span>{i + 1}</span>{e(s)}</li>' for i, s in enumerate(["Strategy", "Network design", "Operating model", "Transformation"]))
    body = f'''<div class="nw-labels"><span>Today: direct, fragmented flows</span><span>Future-state design: consolidated through hubs</span></div>
<svg class="nw-svg" viewBox="0 0 640 300" aria-hidden="true">{''.join(seg)}<path class="nw-arrow" d="M300,150 h26 m-8,-8 l8,8 l-8,8"/>{shapes}</svg>
<ul class="nw-legend"><li><i class="sq"></i>Plant or supplier</li><li><i class="hub"></i>Warehouse or hub</li><li><i class="dot"></i>Customer</li></ul>
<ol class="nw-stages">{stages}</ol>'''
    return _fig("vz-network", body, "Illustration")

# ---------------------------------------------------------------- 3PL: flow of goods
def flow():
    st = [("truck", "Transportation", "Planned movement of goods"), ("warehouse", "Warehousing", "Receiving, storage and handling"), ("route", "Distribution", "Delivery to customers and sites")]
    lis = "".join(f'<li style="--i:{i}">{ico(k)}<b>{e(t)}</b><small>{e(d)}</small></li>' for i, (k, t, d) in enumerate(st))
    body = f'''<div class="fl-track" aria-hidden="true"><span class="fl-runner">{ico("truck", "fl-truck")}</span></div>
<ol class="fl-stages">{lis}</ol>
<div class="fl-support">{ico("support")}<b>Operational support</b><span>Documentation, coordination and reporting throughout</span></div>'''
    return _fig("vz-flow", body)

# ---------------------------------------------------------------- renewable energy: four chains
def energy():
    steps = ["Source", "Production", "Storage", "Transport", "End use"]
    lanes = ["Bioenergy", "Biofuels", "LNG", "Green hydrogen"]
    head = "".join(f"<span>{e(s)}</span>" for s in steps)
    rows = "".join(f'<li style="--i:{i}"><b>{e(l)}</b><div class="en-track">{"".join(f"<i style=--j:{j}></i>" for j in range(5))}</div></li>' for i, l in enumerate(lanes))
    body = f'<div class="en-head" aria-hidden="true"><span></span>{head}</div><ol class="en-lanes">{rows}</ol>'
    return _fig("vz-energy", body)

# ---------------------------------------------------------------- road safety: risk matrix
def risk():
    tone = lambda s: "low" if s <= 4 else "med" if s <= 9 else "high" if s <= 14 else "crit"
    cells = "".join(f'<span class="c-{tone(l * s)}" style="--d:{(5 - l) + s}"></span>' for l in range(5, 0, -1) for s in range(1, 6))
    # (code, label, control, severity, likelihood before, likelihood after)
    marks = [("R1", "Route risk", "Route risk assessment and planning", 4, 4, 2),
             ("R2", "Unsafe parking", "Safe parking protocols", 3, 5, 2),
             ("R3", "Driver behaviour", "Training, monitoring and engagement", 5, 3, 1)]
    pins = "".join(f'<b class="rk-pin" style="--c:{s};--r:{6 - a};--r2:{6 - b};--i:{i}">{c}</b>' for i, (c, _, _, s, a, b) in enumerate(marks))
    legend = "".join(f'<li style="--i:{i}"><b>{c}</b><span><strong>{e(t)}</strong>{e(k)}</span></li>' for i, (c, t, k, _, _, _) in enumerate(marks))
    body = f'''<div class="rk">
  <div class="rk-plot"><span class="rk-y">Likelihood</span><div class="rk-grid" aria-hidden="true">{cells}{pins}</div><span class="rk-x">Severity</span></div>
  <div class="rk-side"><h3>Risk and control</h3><ul>{legend}</ul><p class="rk-key"><i class="c-high"></i>High <i class="c-med"></i>Medium <i class="c-low"></i>Low</p></div>
</div>'''
    return _fig("vz-risk", body, "Illustration: controls move each risk from the high zone to the low zone.")

# ---------------------------------------------------------------- control tower
def tower():
    routes = ["M30,210 C110,200 150,120 230,110 S350,60 380,40", "M20,60 C90,80 160,90 220,150 S320,230 385,225", "M40,140 C120,150 200,190 270,180 S360,120 390,130"]
    paths = "".join(f'<path class="tw-route" d="{d}"/><path class="tw-comet" d="{d}" pathLength="100" style="--i:{i}"/>' for i, d in enumerate(routes))
    ends = "".join(f'<circle class="tw-end" cx="{x}" cy="{y}" r="4"/>' for x, y in [(30, 210), (380, 40), (20, 60), (385, 225), (40, 140), (390, 130)])
    feed = [("ok", "Shipment dispatched", "Tracking"), ("warn", "Running behind plan", "Exception"), ("warn", "Escalated to transporter", "Escalation"),
            ("ok", "Delivered, POD validated", "Closed"), ("info", "Daily performance report", "Reporting")]
    rows = "".join(f'<li class="is-{k}" style="--i:{i}"><i></i><span>{e(t)}</span><em>{e(g)}</em></li>' for i, (k, t, g) in enumerate(feed))
    body = f'''<div class="tw">
  <div class="tw-map"><svg viewBox="0 0 400 260" aria-hidden="true"><defs><pattern id="twdots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1"/></pattern></defs>
    <rect class="tw-grid" width="400" height="260" fill="url(#twdots)"/>{paths}{ends}<circle class="tw-ping" cx="220" cy="150" r="7"/><circle class="tw-alert" cx="220" cy="150" r="5"/></svg>
    <span class="tw-legend"><i class="on"></i>In transit <i class="late"></i>Exception</span></div>
  <div class="tw-feed"><h3>Control tower log</h3><ul>{rows}</ul></div>
</div>'''
    return _fig("vz-tower", body, "Illustration")

# ---------------------------------------------------------------- ESG: risk scan across the chain
def esg():
    st = [("factory", "Suppliers", "Labour practices"), ("truck", "Inbound transport", "Road safety"), ("warehouse", "Operations and warehousing", "Energy use"),
          ("route", "Outbound distribution", "Emissions"), ("store", "Customers", "Packaging waste")]
    lis = "".join(f'<li style="--i:{i}">{ico(k)}<b>{e(t)}</b><span class="flag">{ico("check", "ck")}{e(r)}</span></li>' for i, (k, t, r) in enumerate(st))
    body = f'<div class="es"><span class="es-scan" aria-hidden="true"></span><ol>{lis}</ol></div>'
    return _fig("vz-esg", body, "Illustration: example risks at each stage, flagged and then addressed.")

# ---------------------------------------------------------------- productivity: cost levers
def levers():
    bars = [("total", "Current cost to serve", 0, 100), ("lever", "Asset utilisation", 93, 7), ("lever", "Process and labour productivity", 87, 6),
            ("lever", "Procurement and contracts", 82, 5), ("lever", "Energy and resources", 78, 4), ("total", "Target cost to serve", 0, 78)]
    cols = "".join(f'<li style="--i:{i}"><span class="wf-area"><i class="wf-bar wf-{k}" style="--b:{b};--h:{h}"></i></span><span class="wf-label">{e(t)}</span></li>' for i, (k, t, b, h) in enumerate(bars))
    return _fig("vz-levers", f'<ol class="wf">{cols}</ol>', "Illustration of the method, not to scale. It is not a result or a promised saving.")

# ---------------------------------------------------------------- M&A and market entry: staged path
def _path(stages, extra="", mod=""):
    lis = "".join(f'<li style="--i:{i}"><span class="pt-dot">{i + 1}</span><b>{e(t)}</b><small>{e(d)}</small></li>' for i, (t, d) in enumerate(stages))
    return f'<div class="pt {mod}"><span class="pt-line" aria-hidden="true"><i></i></span><ol>{lis}</ol></div>{extra}'

def deal():
    checks = ["Market and customers", "Operations and assets", "People and safety", "Risks and mitigations", "Inputs to valuation"]
    cl = "".join(f'<li style="--i:{i}">{ico("check", "ck")}{e(c)}</li>' for i, c in enumerate(checks))
    extra = f'<div class="pt-checks"><b>Due diligence covers</b><ul>{cl}</ul></div>'
    stages = [("Evaluation", "Commercial and operational evaluation"), ("Due diligence", "Business due diligence"),
              ("Transaction", "Transaction support"), ("Integration", "Post-acquisition integration support")]
    return _fig("vz-deal", _path(stages, extra))

def entry():
    stages = [("Understand", "Market, demand and service landscape"), ("Establish", "Entry plan and business setup"),
              ("Set up operations", "Logistics, processes and service providers"), ("Scale and develop", "New locations and markets")]
    extra = f'<p class="pt-region">{ico("pin")}India and the wider Indian Subcontinent, the Middle East and South East Asia</p>'
    return _fig("vz-entry", _path(stages, extra, "pt--route"))

VIZ = {"orbit": orbit, "network": network, "flow": flow, "energy": energy, "risk": risk, "tower": tower,
       "esg": esg, "levers": levers, "deal": deal, "entry": entry}

# ---------------------------------------------------------------- 4PL delivery model (seven parts + operating principle)
def model(parts, principle, link=None):
    """parts: (icon, title, text[, url]). A url adds a link to that card."""
    cards = "".join(f'<li><span class="md-n">{n:02d}</span>{ico(k)}<h3>{e(t)}</h3><p>{e(d)}</p>'
                    f'{f"""<a class="link" href="{u[0]}">Learn more</a>""" if u and u[0] else ""}</li>' for n, (k, t, d, *u) in enumerate(parts, 1))
    more = f'<a class="link" href="{link}">More about our 4PL services</a>' if link else ""
    cards += f'<li class="md-rule md-wide">{ico("shield")}<h3>Operating principle</h3><p>{e(principle)}</p>{more}</li>'
    return f'<ol class="model" data-stagger="70">{cards}</ol>'
