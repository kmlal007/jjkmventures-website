# -*- coding: utf-8 -*-
"""JJKM TMS, JJKM's own transport management system: solution page, module copy and the interactive demo screens.
All demo data is illustrative sample data and is labelled as such on the page."""
import html
e = html.escape

MODULES = [
    {
        "id": "orders", "name": "Omni-channel order intake", "short": "Orders from all channels in a single queue.",
        "points": [
            "Orders arrive from email, the customer portal, ERP integration (API or EDI) and spreadsheet upload.",
            "Addresses, material, quantities and delivery windows are validated automatically.",
            "Duplicates and missing data are flagged before an order reaches planning.",
            "One order queue, with status visible to your team and your customers.",
        ],
    },
    {
        "id": "plan", "name": "Planning and scheduling", "short": "Load and trip planning that makes good use of vehicles.",
        "points": [
            "Orders are consolidated into loads by lane, product compatibility and vehicle type.",
            "Vehicles and drivers are assigned against availability, permits and hazardous-goods training.",
            "Loading slots and delivery windows are scheduled together.",
            "Plans are compared on cost and vehicle utilisation before dispatch.",
        ],
    },
    {
        "id": "track", "name": "Trip and asset tracking", "short": "Live position, ETA and sensor data for each trip.",
        "points": [
            "Live GPS position of every vehicle, with an ETA for each stop.",
            "Geofence events record arrival, loading, unloading and halts.",
            "Sensor readings such as temperature and pressure for cryogenic and hazardous loads.",
            "Asset records for vehicles, trailers and tanks, including maintenance due dates.",
        ],
    },
    {
        "id": "tower", "name": "Control tower operations", "short": "Monitoring of all trips and handling of exceptions.",
        "points": [
            "A single view of all active trips and their on-time status.",
            "Alerts for delays, route deviations, long halts and sensor readings out of range.",
            "Escalation rules assign each exception to a person until it is closed.",
            "Daily performance reports by lane, transporter and customer.",
        ],
    },
    {
        "id": "pod", "name": "Proof of delivery", "short": "Electronic proof of delivery from the driver's phone.",
        "points": [
            "Electronic POD on the driver's phone, with signature, photos and OTP confirmation.",
            "Every delivery is stamped with time and location.",
            "Shortages, damages and returns are recorded at the point of delivery.",
            "The POD reaches your customer and your billing team immediately.",
        ],
    },
    {
        "id": "bill", "name": "Billing", "short": "Freight invoices based on rate cards and trip data.",
        "points": [
            "Freight is calculated from contracted rate cards.",
            "Detention, tolls, multi-drop and other charges are added from trip data.",
            "Invoices are raised automatically once the POD is confirmed.",
            "Transporter bills are checked against trips and rates before payment.",
        ],
    },
]

ICONS = {
    "orders": '<path d="M4 4h16v12H4z"/><path d="M4 13h4l2 3h4l2-3h4"/>',
    "plan": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M7 14h5M7 17h9"/>',
    "track": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "tower": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l6-6"/>',
    "pod": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M10 13l2 2 3-4M11 18h2"/>',
    "bill": '<path d="M6 2h12v20l-3-2-3 2-3-2-3 2z"/><path d="M9 7h6M9 11h6M9 15h4"/>',
}

def ico(k, cls="m-ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'

def frame(title, inner, actions=""):
    side = "".join(f'<span class="app-nav{" on" if k == title else ""}" title="{e(m["name"])}">{ico(k, "")}</span>' for k, m in ((m["id"], m) for m in MODULES))
    return f"""<div class="app">
  <div class="app-side" aria-hidden="true"><span class="app-logo">J</span>{side}</div>
  <div class="app-main">
    <div class="app-top"><b>{e(next(m['name'] for m in MODULES if m['id'] == title))}</b><span class="app-actions">{actions}</span></div>
    {inner}
  </div>
</div>"""

ORDERS = [
    ("Email", "SO-24817", "Steel plant, Jamshedpur", "Haldia → Jamshedpur", "Liquid nitrogen, 18 t", "Today 16:00–20:00", "ok"),
    ("Portal", "SO-24816", "Hospital, Kolkata", "Kalyani → Kolkata", "Medical oxygen, 40 cyl.", "Today 14:00–15:00", "ok"),
    ("API", "SO-24815", "Chemical unit, Haldia", "Durgapur → Haldia", "Caustic soda, 22 t", "Tomorrow 09:00–12:00", "warn"),
    ("Upload", "SO-24814", "Fabrication works, Asansol", "Haldia → Asansol", "Argon, 12 t", "Tomorrow 10:00–13:00", "ok"),
    ("Email", "SO-24813", "Glass plant, Kharagpur", "Haldia → Kharagpur", "Liquid oxygen, 16 t", "Tomorrow 07:00–09:00", "dup"),
]
STATUS = {"ok": ("Validated", "s-ok"), "warn": ("Missing PIN code", "s-warn"), "dup": ("Possible duplicate", "s-bad")}

def demo_orders():
    rows = "".join(f"""<tr><td><span class="ch ch-{c.lower()}">{e(c)}</span></td><td class="mono">{e(o)}</td><td>{e(cu)}<small>{e(l)}</small></td><td>{e(m)}<small>{e(w)}</small></td><td><span class="st {STATUS[s][1]}">{STATUS[s][0]}</span></td></tr>""" for c, o, cu, l, m, w, s in ORDERS)
    inner = f"""<div class="app-chips"><span class="on">All channels</span><span>Email</span><span>Portal</span><span>API / EDI</span><span>Upload</span></div>
    <div class="app-kpis"><div><b data-orders-today>128</b><span>Orders today</span></div><div><b>96%</b><span>Auto-validated</span></div><div><b data-orders-flag>2</b><span>Need attention</span></div></div>
    <div class="app-table-wrap"><table class="app-table" data-order-table><thead><tr><th>Channel</th><th>Order</th><th>Customer and lane</th><th>Material and window</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table></div>"""
    return frame("orders", inner, '<span class="app-btn">+ New order</span>')

GANTT = [
    ("WB 23 K 4410", "20 t cryogenic tanker", [(6, 11, "T-901 Haldia → Jamshedpur", "a"), (13, 18, "T-905 Jamshedpur → Haldia", "b")], 86),
    ("WB 11 C 4821", "Cylinder truck, 40 cyl.", [(7, 10, "T-902 Kalyani → Kolkata", "a"), (12, 15, "T-906 Kolkata local, 3 drops", "c")], 74),
    ("WB 37 B 2209", "22 t chemical tanker", [(8, 14, "T-903 Durgapur → Haldia", "b")], 58),
    ("WB 41 F 7735", "16 t cryogenic tanker", [], 0),
]

def demo_plan():
    hours = "".join(f"<span>{h:02d}:00</span>" for h in range(6, 23, 2))
    rows = ""
    for veh, typ, trips, util in GANTT:
        bars = "".join(f'<span class="bar bar-{c}" style="--s:{(a-6)/16*100:.2f}%;--w:{(b-a)/16*100:.2f}%">{e(t)}</span>' for a, b, t, c in trips)
        rows += f'<div class="g-row"><div class="g-veh"><b class="mono">{e(veh)}</b><small>{e(typ)}</small></div><div class="g-track" data-track>{bars}</div><div class="g-util"><i style="--u:{util}%"></i><span>{util}%</span></div></div>'
    unplanned = "".join(f'<span class="chip-o">{e(x)}</span>' for x in ("SO-24814 Argon 12 t", "SO-24813 LOX 16 t", "SO-24812 LIN 9 t"))
    inner = f"""<div class="plan-un"><span class="plan-lbl">Unplanned orders <b data-unplanned>3</b></span><div class="plan-chips" data-plan-chips>{unplanned}</div></div>
    <div class="gantt"><div class="g-head"><span></span><div class="g-hours">{hours}</div><span>Utilisation</span></div>{rows}</div>
    <div class="app-foot"><span>Fleet utilisation <b data-fleet-util>55%</b></span><span>Planned distance <b data-plan-km>1,180 km</b></span><span class="muted-s">Constraints: hazardous-goods permits, driver hours, delivery windows</span></div>"""
    return frame("plan", inner, '<button type="button" class="app-btn app-btn--go" data-autoplan>Auto-plan</button>')

def demo_track():
    # stylised network of eastern India hubs (not to scale)
    nodes = {"Kolkata": (300, 190), "Haldia": (285, 300), "Kharagpur": (175, 255), "Durgapur": (170, 115), "Asansol": (110, 95), "Jamshedpur": (60, 220), "Kalyani": (320, 120)}
    roads = [("Haldia", "Kolkata"), ("Kolkata", "Durgapur"), ("Durgapur", "Asansol"), ("Kolkata", "Kharagpur"), ("Kharagpur", "Jamshedpur"), ("Kalyani", "Kolkata"), ("Haldia", "Kharagpur")]
    svg = ['<svg class="map" viewBox="0 0 380 340" role="img" aria-label="Sample map of trips between Haldia, Kolkata, Durgapur, Kharagpur and Jamshedpur">',
           '<rect width="380" height="340" fill="var(--map-bg)"/>',
           '<path d="M330 0 C310 80 360 140 330 210 C305 270 330 300 300 340 L380 340 L380 0Z" fill="var(--map-water)"/>']
    for a, b in roads:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="road"/>')
    routes = {
        "r1": f"M{nodes['Haldia'][0]},{nodes['Haldia'][1]} L{nodes['Kharagpur'][0]},{nodes['Kharagpur'][1]} L{nodes['Jamshedpur'][0]},{nodes['Jamshedpur'][1]}",
        "r2": f"M{nodes['Kalyani'][0]},{nodes['Kalyani'][1]} L{nodes['Kolkata'][0]},{nodes['Kolkata'][1]}",
        "r3": f"M{nodes['Durgapur'][0]},{nodes['Durgapur'][1]} L{nodes['Kolkata'][0]},{nodes['Kolkata'][1]} L{nodes['Haldia'][0]},{nodes['Haldia'][1]}",
    }
    for k, d in routes.items():
        svg.append(f'<path id="{k}" d="{d}" class="route" data-route="{k}"/>')
    svg.append('<circle cx="215" cy="152" r="16" class="fence"/>')
    for n, (x, y) in nodes.items():
        svg.append(f'<circle cx="{x}" cy="{y}" r="4" class="hub"/><text x="{x + 7}" y="{y - 6}" class="hub-t">{n}</text>')
    for k, dur, col in (("r1", 26, "t1"), ("r2", 12, "t2"), ("r3", 30, "t3")):
        svg.append(f'<g class="truck {col}" data-truck="{k}"><circle r="7"/><circle r="12" class="halo"/><animateMotion dur="{dur}s" repeatCount="indefinite" rotate="0"><mpath href="#{k}"/></animateMotion></g>')
    svg.append("</svg>")
    trips = [
        ("r1", "T-901", "WB 23 K 4410", "Haldia → Jamshedpur", "On time", "ETA 15:40", "LIN tank −191 °C", "s-ok"),
        ("r2", "T-902", "WB 11 C 4821", "Kalyani → Kolkata", "Arriving", "ETA 14:05", "40 cylinders", "s-ok"),
        ("r3", "T-903", "WB 37 B 2209", "Durgapur → Haldia", "Delayed 25 min", "ETA 17:25", "Halt near Panagarh", "s-warn"),
    ]
    lst = "".join(f'<button type="button" class="trip{" on" if i == 0 else ""}" data-trip="{r}"><span class="mono">{e(t)}</span><b>{e(l)}</b><small class="mono">{e(v)}</small><span class="st {c}">{e(s)}</span><small>{e(eta)} · {e(x)}</small></button>' for i, (r, t, v, l, s, eta, x, c) in enumerate(trips))
    inner = f'<div class="track-grid"><div class="map-wrap">{"".join(svg)}<span class="map-note">Live positions, sample data</span></div><div class="trip-list">{lst}</div></div>'
    return frame("track", inner, '<span class="app-btn">Map</span><span class="app-btn ghost">List</span>')

def demo_tower():
    kpis = [("42", "Active trips", ""), ("91.4%", "On time", "s-ok"), ("3", "Delayed", "s-warn"), ("5", "Open exceptions", "s-bad")]
    k = "".join(f'<div class="kpi {c}"><b>{e(v)}</b><span>{e(l)}</span></div>' for v, l, c in kpis)
    ex = [
        ("High", "Temperature above threshold", "T-911 · LOX tanker · NH 16 near Kolaghat", "4 min ago", "sev-hi"),
        ("Medium", "Long halt, 48 min", "T-903 · WB 37 B 2209 · NH 19 near Panagarh", "12 min ago", "sev-md"),
        ("Medium", "Delivery window at risk", "T-907 · ETA 17:40 against window 17:00", "18 min ago", "sev-md"),
        ("Low", "Route deviation, 3.2 km", "T-904 · Diversion near Bardhaman", "31 min ago", "sev-lo"),
    ]
    rows = "".join(f'<li class="exc"><span class="sev {c}">{e(s)}</span><div><b>{e(t)}</b><small>{e(d)}</small></div><small class="ago">{e(a)}</small><button type="button" class="app-btn ghost" data-assign>Assign</button></li>' for s, t, d, a, c in ex)
    bars = "".join(f'<div class="lane"><span>{e(n)}</span><i style="--u:{v}%"></i><b>{v}%</b></div>' for n, v in (("Haldia → Jamshedpur", 96), ("Kalyani → Kolkata", 93), ("Durgapur → Haldia", 81), ("Haldia → Asansol", 89)))
    inner = f'<div class="kpis">{k}</div><div class="tower-grid"><div><p class="app-h">Exceptions</p><ul class="exc-list" data-exc>{rows}</ul></div><div><p class="app-h">On-time delivery by lane, last 30 days</p>{bars}</div></div>'
    return frame("tower", inner, '<span class="app-btn ghost">Today</span><span class="app-btn">Report</span>')

def demo_pod():
    phone = """<div class="phone"><div class="ph-top">T-902 · Stop 1 of 1</div>
      <div class="ph-body">
        <p class="ph-h">Hospital, Kolkata</p><p class="ph-s">Medical oxygen, 40 cylinders</p>
        <ul class="ph-steps"><li class="done">Arrived at site <small>13:58 · geofence</small></li><li class="done">OTP verified <small>Customer OTP 4 digits</small></li>
        <li data-step="sign">Signature <svg viewBox="0 0 200 60" class="sig"><path d="M8 40 C 25 10, 40 55, 55 30 S 85 15, 95 38 S 120 50, 135 22 S 165 30, 190 34" /></svg></li>
        <li data-step="photo">Photos <small>2 attached</small></li>
        <li data-step="exc">Shortage or damage <small>None reported</small></li></ul>
        <button type="button" class="ph-btn" data-pod-submit>Submit POD</button>
        <p class="ph-done" data-pod-done hidden>POD submitted at 14:06. Invoice triggered.</p>
      </div></div>"""
    rows = "".join(f'<tr><td class="mono">{e(t)}</td><td>{e(c)}</td><td><span class="st {k}">{e(s)}</span></td></tr>' for t, c, s, k in (
        ("T-902", "Hospital, Kolkata", "Awaiting POD", "s-warn"), ("T-898", "Steel plant, Jamshedpur", "POD received", "s-ok"),
        ("T-897", "Chemical unit, Haldia", "POD received", "s-ok"), ("T-895", "Glass plant, Kharagpur", "Short by 1 cylinder", "s-bad")))
    inner = f'<div class="pod-grid">{phone}<div><p class="app-h">Today\'s deliveries</p><table class="app-table" data-pod-table><thead><tr><th>Trip</th><th>Customer</th><th>POD</th></tr></thead><tbody>{rows}</tbody></table></div></div>'
    return frame("pod", inner, '<span class="app-btn ghost">Driver app</span>')

LINES = [("Base freight, Haldia → Durgapur, 22 t", 38500), ("Detention at unloading, 3 h", 1500), ("Toll charges, from trip", 1860), ("Additional drop, Bardhaman", 1200)]

def demo_bill():
    rows = "".join(f'<tr data-line><td>{e(d)}</td><td class="num">₹{a:,}</td></tr>' for d, a in LINES)
    sub = sum(a for _, a in LINES)
    inner = f"""<div class="bill-grid"><div class="invoice">
      <div class="inv-h"><div><b>Freight invoice</b><small class="mono">INV-FR-0412 · Trip T-903</small></div><span class="st s-ok" data-inv-status>Draft</span></div>
      <table class="inv-t"><tbody>{rows}
      <tr class="tot"><td>Total before GST</td><td class="num" data-inv-total data-total="{sub}">₹{sub:,}</td></tr>
      <tr><td>GST</td><td class="num">As applicable</td></tr></tbody></table>
      <button type="button" class="app-btn app-btn--go" data-inv-go>Raise invoice</button></div>
      <div><p class="app-h">Checks before invoicing</p><ul class="checks"><li>POD received and signed</li><li>Rate card matched: contract RC-2025-07</li><li>Toll and detention taken from trip data</li><li>No open exceptions on the trip</li></ul>
      <p class="app-h" style="margin-top:1rem">Transporter bill audit</p><div class="audit"><span>Billed ₹47,380</span><span>Expected ₹45,060</span><b class="s-bad st">Difference ₹2,320 held</b></div></div></div>"""
    return frame("bill", inner, '<span class="app-btn ghost">Rate cards</span>')

DEMOS = {"orders": demo_orders, "plan": demo_plan, "track": demo_track, "tower": demo_tower, "pod": demo_pod, "bill": demo_bill}

def body(p, icon, contact_url, approach_url):
    flow = "".join(f'<li><a href="#mod-{m["id"]}" data-goto="{m["id"]}"><span class="fl-n">{i}</span>{ico(m["id"], "fl-ico")}<b>{e(m["name"])}</b><small>{e(m["short"])}</small></a></li>' for i, m in enumerate(MODULES, 1))
    tabs = "".join(f'<button type="button" role="tab" class="mod-tab" id="tab-{m["id"]}" aria-controls="mod-{m["id"]}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{ico(m["id"])}<span><b>{e(m["name"])}</b><small>{e(m["short"])}</small></span></button>' for i, m in enumerate(MODULES))
    panels = ""
    for i, m in enumerate(MODULES):
        pts = "".join(f"<li>{e(x)}</li>" for x in m["points"])
        panels += f"""<section class="mod-panel" role="tabpanel" id="mod-{m['id']}" aria-labelledby="tab-{m['id']}" data-mod="{m['id']}">
          <div class="mod-screen">{DEMOS[m['id']]()}</div>
          <div class="mod-copy"><h3>{e(m['name'])}</h3><ul class="ticks">{pts}</ul></div>
        </section>"""
    gains = [
        ("Visibility", "Every order, trip and delivery is visible in one place, to your team and, where you choose, to your customers."),
        ("Lower freight cost", "Better load planning raises vehicle utilisation, and transporter bills are checked against trips before payment."),
        ("Faster billing", "Invoices are raised as soon as the POD is confirmed, with charges taken from trip data."),
        ("Safer operations", "Driver compliance checks and sensor alerts support the safe movement of hazardous and cryogenic loads."),
        ("Better customer service", "Accurate ETAs, proactive delay alerts and instant POD reduce follow-up calls."),
        ("Reliable data", "Performance by lane, transporter and customer comes from the same records, ready for review."),
    ]
    gain_html = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in gains)
    steps = [
        ("Discovery", "We study your current transport process, order channels, lanes, fleet and contracts."),
        ("Configuration", "We set up masters, rate cards, workflows and integrations with your ERP and GPS devices."),
        ("Pilot", "We run the system on selected lanes, measure results and adjust before rollout."),
        ("Rollout and support", "We train your team and drivers, roll out across lanes and stay involved after go-live."),
    ]
    step_html = "".join(f'<li class="step" data-reveal style="--d:{i*140}ms"><span class="step-num" style="--d:{300 + i*350}ms">{i+1}</span><h3>{e(a)}</h3><ul><li>{e(b)}</li></ul></li>' for i, (a, b) in enumerate(steps))
    return f"""
<section class="section" aria-labelledby="flow-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">From order to invoice</span><h2 class="h-2xl" id="flow-h">The six modules</h2>
    <p class="lede">Each step hands its data to the next, so an order entered once moves through planning, tracking, delivery and billing without being keyed in again.</p></div></div>
    <ol class="flow" data-stagger="70">{flow}</ol>
  </div>
</section>

<section class="section section--mist" id="demo" aria-labelledby="demo-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Interactive demo</span><h2 class="h-2xl" id="demo-h">See how it works</h2>
    <p class="lede">Select a module to see a sample screen. You can try the Auto-plan, Assign, Submit POD and Raise invoice buttons.</p></div>
    <p class="demo-note">All names, vehicles and figures are sample data.</p></div>
    <div class="mods" data-mods>
      <div class="mod-tabs" role="tablist" aria-label="TMS modules">{tabs}</div>
      <div class="mod-panels">{panels}</div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="gain-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Benefits</span><h2 class="h-2xl" id="gain-h">Benefits for your operation</h2></div></div>
    <ul class="grid-list grid-list--3" data-stagger="60">{gain_html}</ul>
  </div>
</section>

<section class="section section--mist" aria-labelledby="impl-h">
  <div class="wrap">
    <div class="head" data-reveal><div><span class="kicker">Implementation</span><h2 class="h-2xl" id="impl-h">How we implement it</h2>
    <p class="lede">We follow the same structured approach we use in every engagement, and connect the system to the tools you already use. <a class="link" href="{approach_url}">Read about our approach</a>.</p></div>
    <a class="btn btn--primary" href="{contact_url}">Request a demo</a></div>
    <ol class="steps"><span class="track" aria-hidden="true"></span>{step_html}</ol>
  </div>
</section>
"""
