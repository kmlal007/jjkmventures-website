# -*- coding: utf-8 -*-
"""All site copy lives here. Edit this file, then run:  python _build/build.py

Source order for the copy: the client's proposed website copy (_source/JJJM Website inputs.docx),
then text from the previous site that does not conflict with it. Where the two disagree, the
client's proposal wins. Lines marked TODO(client) still need the client's confirmation or detail."""

SITE = {
    "name": "JJKM Ventures",
    "legal": "JJKM Ventures LLP",
    "domain": "https://www.jjkmventures.com",
    "phone": "+91 97487 32676",
    "phone_href": "+919748732676",
    "phone_2": "+91 82408 53068",
    "phone_2_href": "+918240853068",
    "email": "angshuman@jjkmventures.com",
    "email_2": "chatterjee@jjkmventures.com",
    "city": "Kolkata, West Bengal, India",
    "region": "India and the wider Indian Subcontinent, the Middle East and South East Asia",
}

# ---------------------------------------------------------------- positioning (client proposal)
HEADLINE = "Supply chain consulting, 4PL solutions and transport safety partner"
# Client hero copy 2026-12-17: one paragraph each.
INTRO = [
    "JJKM partners with businesses to design, transform and manage integrated supply chain operations. Combining deep industry "
    "experience with strategic consulting, technology-enabled 4PL solutions and hands-on operational expertise, we help organisations "
    "improve efficiency, build resilient supply chains and strengthen road and transport safety.",
    "From supply chain strategy and 3PL/4PL solutions to end-to-end transport safety management, we deliver practical, sustainable "
    "solutions that create measurable business value.",
]
ABOUT = [
    "JJKM Ventures LLP is an India-based supply chain consulting and 4PL services firm, bringing together senior industry experience "
    "and practical execution capabilities. We partner with businesses to design, transform and manage end-to-end supply chains, "
    "improve operational performance, strengthen transport safety and enable sustainable growth.",
    "Our team combines deep operational understanding with strategic and commercial expertise across logistics, distribution, new energy "
    "and industrial supply chains. From advisory and transformation to hands-on 4PL execution, we help clients build resilient, efficient, "
    "visible and scalable operations across India and the wider Indian Subcontinent, the Middle East and South East Asia.",
]
# About page body (client copy 2026-12-17, first entered by hand into the built page): lead, expertise, regional reach.
ABOUT_PAGE = [
    "JJKM Ventures LLP is an India-based supply chain consulting and 4PL solutions firm, bringing together extensive senior industry "
    "experience, strategic insights and hands-on execution capabilities. We partner with businesses to design, transform and manage "
    "end-to-end supply chains, enhance operational performance and build safer, more resilient and sustainable operations.",
    "Our expertise spans a diverse range of industries, from established manufacturing and service sectors to emerging energy and "
    "next-generation businesses. Combining deep operational understanding with strategic and commercial acumen, we deliver integrated "
    "solutions across logistics, distribution, supply chain transformation and road and transport safety. We go beyond advisory, "
    "translating strategy into action through technology-enabled 4PL solutions, operational execution and continuous measurement and "
    "improvement of safety performance.",
    "With a strong understanding of regional markets and industry dynamics, we support businesses across India, the wider Indian "
    "Subcontinent, the Middle East and South East Asia, helping them improve efficiency, strengthen resilience, manage risk and "
    "achieve sustainable growth.",
]
# Home intro section under the hero: who JJKM is (the hero already says what it does), then the team paragraph.
HOME_INTRO = (ABOUT[0].split(". ")[0] + ".", ABOUT[1])
CAPABILITIES_INTRO = "We bring together strategic advisory, operational execution and specialist industry expertise across the following areas:"
# (name, link slug or None)
CAPABILITIES = [
    ("4PL: integrated supply chain management", "4pl-services"),
    ("3PL: logistics, warehousing and distribution", "3pl-services"),
    ("Cryogenic supply chain and safety", "industrial-gases-cryogenic-logistics"),
    ("Renewable energy supply chain", "renewable-energy-supply-chain"),
    ("Sustainability and ESG risk mitigation", "sustainability-esg-risk-mitigation"),
    ("Supply chain consulting and transformation", "supply-chain-design"),
    ("Productivity, cost and efficiency improvement", "efficiency-and-productivity-enhancement"),
    ("Market entry and business setup support for new entrants in the Indian Subcontinent, the Middle East and South East Asia", "market-analysis-industry-verticals"),
    ("Road and transport safety", "safety-supply-chain-management"),
    ("Control tower and transport management", "technology-logistics-optimization"),
    ("Mergers and acquisitions (M&A), business evaluation and due diligence", "m-and-a-with-due-diligence-acquisition-targets"),
]
CAPABILITY_STRIP = ["4PL services", "3PL services", "Renewable energy supply chain", "Sustainability and ESG risk mitigation",
                    "Supply chain consulting", "Productivity and efficiency improvement", "Market entry support",
                    "Road and transport safety", "Control tower", "M&A and due diligence"]
INDUSTRIES_INTRO = "Our experience and capabilities are relevant across asset-intensive, distribution-led and emerging industries."

# About page "Our focus industry segments" card (client list 2026-12-18; segments without their own page link to the nearest one).
# The 7 INDUSTRIES below still drive the industry pages, home tiles and the "7 focus industry segments" figure.
ABOUT_SEGMENTS = [
    ("Industrial Gases and Cryogenic Logistics", "industrial-gases-cryogenic-logistics"),
    ("Oil, Gas and Chemicals", "oil-and-gas-supply-chain-management"),
    ("Renewable and New Energy", "green-energy-hydrogen-supply-chain-india"),
    ("Automotive and Mobility", "automotive-supply-chain"),
    ("Iron, Steel and Metals", "iron-and-steel-industry-logistic-solutions"),
    ("Manufacturing, FMCG and Consumer Goods", "supply-chain-management"),
    ("Infrastructure, Engineering and Project Logistics", "supply-chain-management"),
    ("Agriculture, Food and Retail Supply Chains", "supply-chain-management"),
    ("3PL, 4PL and Logistics Service Providers", "the-third-party-e-commerce-logistics"),
    ("E-commerce and Distribution", "the-third-party-e-commerce-logistics"),
]

# ---------------------------------------------------------------- team (client copy 2026-12-18)
# photo: a file name in assets/img/team/ (for example "ranabir.jpg"); None shows the person's initials instead.
TEAM_INTRO = (
    "Experienced Leadership. Collective Expertise. Practical Execution.",
    "JJKM is led by two seasoned industry professionals, Ranabir Chatterjee and Angshuman Seal, bringing together decades of "
    "complementary experience across supply chain management, logistics, industrial operations, business transformation and "
    "transport safety. They are supported by a wider network of experienced industry professionals who contribute specialised "
    "knowledge, functional expertise and execution capabilities to the venture.",
)
# Shown after the founder cards (client copy 2026-12-18): heading, then two paragraphs.
TEAM_COLLECTIVE = (
    "The Strength of Our Collective Team",
    "Beyond its core leadership, JJKM draws upon a wider group of senior industry professionals and domain specialists with experience "
    "across manufacturing, industrial gases, oil and gas, chemicals, automotive, metals, logistics, infrastructure and emerging energy "
    "sectors. This collective expertise enables us to bring together the right capabilities for each engagement, combining strategic "
    "perspectives, technical knowledge and operational experience.",
    "Our strength lies in the ability to translate industry knowledge into practical business solutions, working alongside clients "
    "from strategy and transformation through implementation and continuous performance improvement.",
)
TEAM = [
    {"name": "Ranabir Chatterjee", "role": "Founder", "photo": None, "bio": [
        "With over three decades of leadership experience, Ranabir has worked with leading organisations including Colgate-Palmolive, "
        "Sembcorp Group, Reliance Industries, Linde plc and eTrans Solutions. He has held senior leadership positions spanning logistics, "
        "supply chain management, business operations, customer service, SHEQ and P&L management across India, South Asia and Southeast "
        "Asia. During his tenure at Linde, he led regional operations across multiple countries, served on the boards of two group "
        "subsidiaries and drove several strategic initiatives in supply chain transformation, operational excellence, sustainability and "
        "road and transport safety.",
        "His experience encompasses building and transforming logistics businesses, establishing 3PL operations, developing integrated "
        "retail supply chains, business restructuring, commercial management and implementing technology-enabled operating models. He "
        "brings a strong strategic and commercial perspective, combined with hands-on experience in managing large-scale and complex "
        "operations.",
    ]},
    {"name": "Angshuman Seal", "role": "Cryogenic & Supply Chain Operations Leader", "photo": None, "bio": [
        "A qualified Chemical Engineer with extensive experience in industrial and cryogenic operations, Angshuman brings deep technical "
        "and operational expertise to JJKM. He spent 25 years with Linde India (formerly BOC India), following earlier assignments with "
        "Sanderson Industries, Durgapur Projects and Allied Resins & Chemicals.",
        "His experience spans cryogenic plant operations, industrial gas distribution, liquid and cylinder logistics, fleet and transport "
        "management, logistics planning, transport safety, customer service and operational optimisation. He has also been closely "
        "involved in digitisation, process automation, analytics and productivity improvement initiatives. His strong understanding of "
        "both manufacturing processes and downstream supply chain operations brings valuable technical depth and practical execution "
        "capability to JJKM.",
    ]},
]

# ---------------------------------------------------------------- how we deliver (client proposal)
APPROACH_INTRO = ("Our advisory engagements follow a structured, collaborative and outcome-focused approach. We work closely with client "
                  "teams from diagnosis through implementation and continuous improvement.")
APPROACH = [
    ("Discovery and target operating model", "Understand business priorities, operational challenges and performance gaps; define the target operating model and desired outcomes."),
    ("Process mapping and validation", "Map existing processes, identify gaps and improvement opportunities, and develop practical future-state processes for management validation."),
    ("Implementation and governance", "Translate recommendations into an actionable implementation plan, with clear ownership, milestones, governance and performance measures."),
    ("Optimisation and continuous improvement", "Review outcomes, track agreed KPIs and continuously refine processes to sustain improvements in cost, service, productivity and safety."),
]

FOURPL_INTRO = [
    "Under our 4PL model, JJKM can take end-to-end operational responsibility for managing and coordinating defined supply chain activities on behalf of the client.",
    "We act as an integrated supply chain management partner, bringing together people, processes, technology, transporters and other service providers under a common operating framework.",
]
# (icon, title, text)
FOURPL = [
    ("team", "Operations management and manning", "Deploy and manage the operating team, define roles and responsibilities, and run day-to-day operations against agreed service levels."),
    ("order", "Order management and execution", "Coordinate order receipt, system-based validation, planning, scheduling, dispatch and delivery execution in alignment with the client's processes."),
    ("truck", "Fleet and vendor management", "Manage vehicle deployment, transporter and vendor coordination, capacity planning, performance monitoring and service-level compliance."),
    ("radar", "Tracking and control tower", "Provide shipment visibility, exception monitoring, escalation management, operational reporting and performance dashboards."),
    ("doc", "Documentation, POD validation and ePOD transfer", "Manage delivery documentation, validate proof of delivery (POD) and electronically transmit validated POD/ePOD information to the client's system for the client's invoicing process."),
    ("stock", "Inventory and stock reconciliation", "Coordinate stock movement records and reconcile inventory or delivery information, wherever applicable to the agreed scope."),
    ("chart", "Performance and continuous improvement", "Monitor agreed KPIs, identify operational gaps, manage corrective actions and drive improvements in cost, service, productivity and safety."),
    # optional 4th item: slug of a page the card links to
    ("screen", "Technology & Digital Enablement", "An integrated, AI-enabled Transport Management System (TMS) connecting planning, order management, transportation and delivery confirmation on a single digital platform.", "technology-digital-enablement"),
]
# Our approach to road and transport safety (client deck "JJKM- Approach Road Transport Safety.pptx", 2026-12-18).
# Shown as sections of the Road and transport safety service page (safety_sections in build.py) since 2026-12-19.
SAFETY = {
    "approach_title": "A structured, end-to-end safety approach",
    "approach_intro": "We work with clients to assess, manage, monitor and continuously improve transport safety across own and contracted fleets.",
    # (stage, headline, text): a sequence, shown as numbered steps
    "stages": [
        ("Assess", "Establish the baseline", "Review fleet operations, driver competency, contractor controls, incidents, journey risks and compliance."),
        ("Design", "Build the safety framework", "Strengthen the Transport Safety Management System, governance, accountability, procedures and risk controls."),
        ("Engage", "Driver Training & Simulator-Based Learning", "Driver induction, defensive driving and competency assessment, supported by simulator-based training using scenarios drawn from the client's recurring incidents and near misses."),
        ("Monitor", "Use technology and oversight", "Apply telematics, tracking, in-cab monitoring and alerts to identify risk and support timely intervention."),
        ("Improve", "Measure and act", "Review performance, investigate incidents, close corrective actions and drive continuous improvement."),
    ],
    "measure_title": "Measure what matters",
    "measure_intro": "A balanced scorecard combines preventive indicators with actual safety outcomes.",
    "leading": ("Leading indicators", "Prevention", ["Driver training and competency", "Speeding, fatigue and distraction", "Vehicle fitness and maintenance",
                                                     "Journey-plan compliance", "Contractor audits", "Near-miss reporting and action closure"]),
    "lagging": ("Lagging indicators", "Outcomes", ["Recordable incidents", "Major incidents", "Incident frequency and severity",
                                                  "Vehicle damage and loss events", "Trends by route, fleet, driver and operating location"]),
    "rhythm_title": "Performance is reviewed through a regular management rhythm",
    "rhythm": [("Baseline", "Understand current risk"), ("Targets", "Set measurable goals"), ("Reviews", "Track trends & gaps"), ("Actions", "Assign ownership & close gaps")],
    "tech_title": "Technology-enabled safety management",
    "tech_intro": "Digital tools strengthen visibility, identify risk patterns and help focus interventions where they matter most.",
    "tech": [
        ("radar", "Driver behaviour monitoring", "Identify speeding, harsh braking, distraction and fatigue indicators."),
        ("route", "Fleet & journey visibility", "Monitor vehicle status, route adherence and journey exceptions."),
        ("chart", "Risk profiling & analytics", "Use performance data to identify higher-risk drivers, routes and operating patterns."),
        ("wrench", "Targeted interventions", "Translate alerts and insights into coaching, corrective action and management review."),
    ],
    "simulator": ("Scenario-based simulator training", "Recreate situations based on the client's recurring incidents and near misses, helping drivers practise safer decisions and responses in a controlled environment."),
    "tech_note": "Technology is most effective when supported by clear processes, accountable ownership and consistent field-level engagement.",
    "cycle_title": "A continuous cycle of safety improvement",
    "cycle_intro": "Our objective is to move beyond compliance and embed a proactive, measurable and sustainable safety culture.",
    "cycle": [("Measure", "Establish baseline & KPIs"), ("Manage", "Set standards & accountability"), ("Monitor", "Track behaviour & performance"), ("Improve", "Intervene, learn & strengthen")],
    "outcomes": ["Safer drivers", "Better-controlled fleets", "Reduced exposure to risk", "Stronger operational accountability"],
}
# Simulator page: from the client's driver simulator deck (local docs folder, not published), made generic
# (no client name, no indicative durations, hardware list shortened). Linked from the Safety approach page.
SIM = {
    "slug": "simulator-driver-training",
    "name": "Simulator-Based Driver Training",
    "menu": "Simulator-based driver training",
    "tagline": "Practise high-risk decisions safely, realistically and repeatedly.",
    "intro": ["Simulation complements classroom and hands-on training. Drivers experience challenging conditions without exposing people, vehicles or cargo to actual risk.",
              "We build a customised programme around your actual incidents, near misses, fleet characteristics and operating routes, and help you run it in-house."],
    "design_title": "Turn your road-risk history into practical driver learning",
    "design_intro": "A customised programme built around actual incidents, near misses, fleet characteristics and operating routes.",
    "design": [
        ("Collect", "Historical incidents, near misses, vehicle damage, fleet and route data."),
        ("Classify", "Group by event type, severity, vehicle, route, time and contributing factors."),
        ("Analyse", "Identify repeat patterns, severity and exposure-adjusted risk trends."),
        ("Prioritise", "Rank risks by frequency, potential consequence and training suitability."),
        ("Design", "Build scenarios with clear objectives, decision points and scoring rules."),
        ("Validate", "Review realism and operational accuracy with your subject experts."),
        ("Evaluate", "Compare baseline and post-training competency; monitor fleet indicators."),
    ],
    "inputs": ["Incident and investigation records", "Near-miss and unsafe-act observations", "Fleet and driver profile", "Route and delivery-site risks", "Journey exposure"],
    "method_title": "What drivers practise",
    # (group, [(topic, detail)])
    "groups": [
        ("Road and route risk", [("Defensive driving", "spacing, speed, hazard scanning and braking"),
                                 ("Route risk", "narrow access, sharp bends, low clearance and turn-back decisions"),
                                 ("Night and adverse weather", "rain, glare, fog and low-friction surfaces")]),
        ("Vehicle and site control", [("Reversing and manoeuvring", "blind spots, yards and loading bays"),
                                      ("Heavy vehicle and tanker safety", "stability, centre of gravity, cornering and rollover risk"),
                                      ("Customer-site delivery", "pedestrians, congestion and safe positioning")]),
        ("Driver response and learning", [("Fatigue and distraction", "alertness, reaction and fitness to drive"),
                                          ("Emergency response", "unexpected hazards, controlled braking and loss of control"),
                                          ("Real incident recreation", "client-approved, anonymised events")]),
    ],
    "loop": [("Brief", "Objectives and hazards"), ("Simulate", "Driver makes decisions"), ("Capture", "Actions and event data"),
             ("Debrief", "Feedback and safer choices"), ("Reassess", "Repeat and verify improvement")],
    "standard": "Every scenario is realistic, controlled and repeatable, with observable behaviours and scoring criteria. Feedback explains the outcome and the safer alternative, and high-risk modules are validated by your subject experts.",
    "centre_title": "A driver safety and competency development centre",
    "centre_intro": "An enduring training platform, not simply an equipment purchase.",
    "facility": ("Simulator and facility", ["Commercial-vehicle cockpit, seating and controls, with manual or automatic transmission to match your fleet",
                                            "Panoramic multi-screen or immersive visuals, with vehicle dynamics representative of the vehicle class",
                                            "Scenario software with configurable conditions, repeatability and event logging",
                                            "Instructor station, assessment engine and individual performance reports"]),
    "delivery": ("Programme delivery and support", ["Supply, installation and commissioning of the simulator",
                                                    "Customised scenario and training-module development",
                                                    "Integration with physical and hands-on driving interventions",
                                                    "Driver competency assessment and performance reporting",
                                                    "Train-the-trainer for nominated operators, trainers and assessors",
                                                    "Ongoing technical, training and programme support"]),
    "outcome": "The result: consistent training records, visible competency gaps, internal trainer ownership and continuous improvement as risks and routes evolve.",
    "pilot_title": "Start with a risk-based pilot. Measure. Refine. Scale.",
    "pilot_intro": "Establish a competency baseline, validate customised scenarios and demonstrate training effectiveness before wider rollout.",
    "pilot": [("Baseline", "Initial knowledge and simulator assessment"), ("Brief", "Hazards, objectives and simulator instructions"),
              ("Practise", "Assigned scenarios with instructor guidance"), ("Feedback", "Review decisions, errors and safer alternatives"),
              ("Re-practise", "Repeat scenarios where gaps remain"), ("Assess", "Evaluate against agreed pass criteria"),
              ("Certify", "Programme completion and internal competency record")],
    "pilot_decision": "At the end of the pilot we compare baseline and post-training competency, review assessment evidence and relevant fleet indicators, then agree whether to go, adjust or scale.",
}
# Technology page (client copy 2026-12-18). modules: (icon, name, text), in execution order from planning to performance.
TECH = {
    "slug": "technology-digital-enablement",
    "name": "Technology & Digital Enablement",
    "tagline": "Intelligent Technology. Connected Operations. End-to-End Visibility.",
    "intro": "Technology is at the core of our 4PL operating model. JJKM leverages an integrated, AI-enabled Transport Management System "
             "(TMS) to manage and optimise the entire supply chain execution cycle, connecting planning, order management, transportation "
             "and delivery confirmation on a single digital platform.",
    "modules_intro": "Our technology-enabled platform supports:",
    "modules": [
        ("stock", "S&OP and Demand Planning", "Supporting demand and supply alignment, capacity planning and operational forecasting."),
        ("order", "Order Management", "Digital order capture, validation and processing, with integration into client systems."),
        ("route", "Planning & Scheduling", "Intelligent load planning, vehicle allocation, route optimisation and dispatch scheduling."),
        ("truck", "Fleet & Transport Management", "Transporter coordination, vehicle deployment, utilisation and capacity management."),
        ("radar", "Real-time Tracking & Monitoring", "Shipment visibility, vehicle tracking, milestone monitoring, exception alerts and control tower operations."),
        ("doc", "Digital Documentation & ePOD", "Electronic proof of delivery collection, validation and seamless transfer of delivery information to the client's ERP or invoicing system."),
        ("chart", "Analytics & Performance Management", "AI-enabled insights, operational dashboards, KPI monitoring, predictive analysis and continuous performance improvement."),
    ],
    "outcome": "By integrating people, processes and technology, we create a connected and transparent operating environment that improves "
               "decision-making, enhances asset utilisation, reduces operational inefficiencies and strengthens service reliability and "
               "transport safety.",
    "integration": "Our approach is designed to integrate with existing client ERP and business systems, enabling seamless information flow "
                   "and end-to-end operational visibility.",
}
FOURPL_PRINCIPLE = ("JJKM's 4PL role is focused on integrated management, coordination, execution and control. JJKM does not undertake "
                    "client invoicing under this model; validated POD/ePOD records are transmitted electronically to the client's system "
                    "to support the client's invoicing.")

# ---------------------------------------------------------------- services
SERVICE_GROUPS = [
    ("advisory", "Consulting and advisory", "Strategy, transformation, productivity, ESG, M&A and market entry."),
    ("operations", "Managed operations", "Integrated 4PL management, 3PL execution and control tower operations."),
    ("energy", "Energy and transport safety", "Supply chains for emerging energy, and road and transport safety."),
]

# Order follows section 6 of the client's proposal.
# Keys: viz = the animated visual on the page (see viz.py); process = "advisory" (four-stage approach), "4pl" (delivery model) or None.
SERVICES = [
    {
        "slug": "supply-chain-design", "group": "advisory", "img": "rail-wagons", "viz": "network", "process": "advisory",
        "name": "Supply chain consulting",
        "short": "Supply chain strategy, network design, operating model development and end-to-end transformation.",
        "title": "Supply Chain Consulting and Transformation in India",
        "desc": "Supply chain consulting from JJKM Ventures: supply chain strategy, network design, operating model development and end-to-end transformation, from diagnosis through implementation.",
        "lede": "Supply chain strategy, network design, operating model development and end-to-end transformation, delivered with your teams from diagnosis through implementation.",
        "intro": [
            ("p", "We help businesses design and transform their supply chains so they are efficient, resilient, visible and able to scale. Every engagement starts from your business priorities and the performance gaps you face."),
            ("p", "Our team combines deep operational understanding with strategic and commercial expertise across logistics, distribution, new energy and industrial supply chains, so each recommendation is tested against how operations really run."),
            ("pull", "Our analysis and solutions are practical. We draw on hands-on operating experience as well as data and modelling, so the design works on the ground."),
        ],
        "viz_kicker": "Network design", "viz_title": "From today's network to a future-state design",
        "viz_lede": "We map how goods move today, then design the network and operating model that balance cost, service and resilience.",
        "includes": [
            ("Supply chain strategy", "Align the supply chain with business priorities, growth plans and the service your customers expect."),
            ("Network design", "Review and redesign the flow of goods between plants, warehouses, depots and customers."),
            ("Operating model development", "Define roles, responsibilities, processes, governance and performance measures."),
            ("Process mapping and validation", "Map existing processes, find the gaps and develop practical future-state processes for management validation."),
            ("End-to-end transformation", "Turn recommendations into an implementation plan with clear ownership, milestones and governance."),
            ("Continuous improvement", "Track agreed KPIs after go-live and refine processes so the improvements last."),
        ],
        "questions": ["Is our network set up for where the business is going?", "Which parts of the operation drive most of our cost and service problems?", "What operating model, roles and governance do we need to run the supply chain well?", "How do we turn recommendations into changes that last?"],
        "outcomes": ["Efficiency", "Resilience", "Visibility", "Scalability", "Sustainable growth"],
        "covers": ["Supply chain strategy", "Network design", "Operating model development", "End-to-end transformation"],
    },
    {
        "slug": "4pl-services", "group": "operations", "img": "port-cranes", "viz": "orbit", "process": "4pl",
        "name": "4PL services",
        "short": "Integrated management and execution of supply chain operations, including operations management, fleet and vendor management, control tower, tracking, documentation and performance governance.",
        "title": "4PL Services: Integrated Supply Chain Management in India",
        "desc": "JJKM's 4PL services: integrated management and execution of supply chain operations, including operations management, fleet and vendor management, control tower, tracking, documentation and performance governance.",
        "lede": "Integrated management and execution of supply chain operations, including operations management, fleet and vendor management, control tower, tracking, documentation and performance governance.",
        "intro": [("p", FOURPL_INTRO[0]), ("p", FOURPL_INTRO[1]),
                  ("pull", "Our 4PL role is focused on integrated management, coordination, execution and control.")],
        "viz_kicker": "Operating framework", "viz_title": "One team coordinating the whole operation",
        "viz_lede": "People, processes, technology, transporters and other service providers work to one operating framework and agreed service levels.",
        "includes": None,  # the seven-part delivery model is shown instead
        "questions": ["Who coordinates our transporters, vendors and sites day to day?", "How do we get one view of shipments, exceptions and performance?", "How do validated proofs of delivery reach our system in time for invoicing?", "How do we hold service providers to agreed service levels?"],
        "outcomes": ["Cost", "Service", "Productivity", "Safety"],
        "covers": ["Operations management and manning", "Order management and execution", "Fleet and vendor management", "Tracking and control tower", "POD validation and ePOD transfer", "Inventory and stock reconciliation", "Performance and continuous improvement"],
    },
    {
        "slug": "3pl-services", "group": "operations", "img": "dc-forklifts", "viz": "flow", "process": None,
        "name": "3PL services",
        "short": "Logistics execution covering transportation, warehousing, distribution and associated operational support, through partner assets.",
        "title": "3PL Services: Transportation, Warehousing and Distribution",
        "desc": "3PL services from JJKM Ventures: logistics execution covering transportation, warehousing, distribution and associated operational support, delivered through a network of partner transporters and warehouses.",
        "lede": "Logistics execution solutions covering transportation, warehousing, distribution and associated operational support.",
        "intro": [
            ("p", "Our 3PL services cover the physical execution of logistics: moving goods, storing them and getting them to your customers, with the operational support that goes with it."),
            ("p", "We deliver them through a network of partner transporters, warehouses and service providers. JJKM selects the partners for your volumes and routes, coordinates the work and holds every partner to agreed service levels, so you deal with one team instead of many providers."),
            ("pull", "Partner assets, managed by JJKM to one standard."),
            ("p", "Where you need more than execution, our 4PL services add integrated management and control across every provider involved."),
        ],
        "viz_kicker": "Logistics execution", "viz_title": "Transportation, warehousing and distribution",
        "viz_lede": "One flow of goods, from movement to storage to delivery, run on partner assets with operational support throughout.",
        "includes": [
            ("Transportation", "Partner vehicles matched to your volumes, routes and delivery requirements."),
            ("Warehousing", "Partner warehouses for receiving, storing and handling goods, with accurate stock records."),
            ("Distribution", "Getting orders to your customers and sites as scheduled."),
            ("Partner selection and management", "We select and onboard transporters and warehouse partners, and manage them against agreed service levels."),
            ("Operational support", "The documentation, coordination and reporting that keep day-to-day logistics running."),
            ("Performance reporting", "Regular reporting on delivery, stock and service performance across all partners."),
        ],
        "questions": ["Do we have the transport and warehousing capacity for our volumes?", "How do we keep deliveries on schedule as the business grows?", "How do we get one point of accountability across several logistics providers?"],
        "outcomes": ["Cost", "Service", "Productivity", "Safety"],
        "covers": ["Transportation", "Warehousing", "Distribution", "Associated operational support", "Delivered through partner assets"],
    },
    {
        "slug": "renewable-energy-supply-chain", "group": "energy", "img": "solar-park", "viz": "energy", "process": "advisory",
        "name": "Renewable energy supply chain",
        "short": "Supply chain and logistics solutions for bioenergy, biofuels, LNG and green hydrogen.",
        "title": "Renewable Energy Supply Chain: Bioenergy, Biofuels, LNG and Green Hydrogen",
        "desc": "Supply chain and logistics solutions for emerging energy businesses in India, including bioenergy, biofuels, LNG and green hydrogen.",
        "lede": "Supply chain and logistics solutions for emerging energy businesses, including bioenergy, biofuels, LNG and green hydrogen.",
        "intro": [
            ("p", "Emerging energy businesses need supply chains built around their products: feedstock sourced reliably, product stored and moved safely, and operations that keep pace with developing regulation."),
            ("p", "Members of our team have designed and implemented supply chain processes for LNG and hydrogen, in India and internationally, and were among the pioneers who designed, implemented and ran India's first LNG logistics network."),
            ("pull", "We bring that experience of cryogenic liquids and safety-critical logistics to bioenergy, biofuels, LNG and green hydrogen."),
        ],
        "viz_kicker": "Energy supply chains", "viz_title": "Four energy chains, from source to end use",
        "viz_lede": "Each chain needs its own design for sourcing, production, storage, transport and delivery, with safety built into every step.",
        "includes": [
            ("Supply chain design", "Design the flow from source to end user: feedstock, production, storage, transport and delivery."),
            ("Cryogenic handling", "Processes for storing and moving cryogenic liquids safely, with minimal losses."),
            ("Safety protocols", "Measures for handling volatile and hazardous products, based on cryogenic logistics experience."),
            ("Logistics networks", "Networks that move product reliably from production sites to end users at lower cost."),
            ("Risk management", "Identify supply risks and build mitigations such as diversified supply and contingency plans."),
            ("Regulatory compliance", "Keep operations aligned with standards in a fast-changing regulatory landscape."),
        ],
        "questions": ["How do we secure feedstock reliably and at a sensible cost?", "What does safe storage and transport look like for our product?", "Which risks in the chain could stop production, and how do we mitigate them?"],
        "outcomes": ["Safety", "Reliability", "Cost", "Compliance"],
        "covers": ["Bioenergy", "Biofuels", "LNG", "Green hydrogen"],
    },
    {
        "slug": "safety-supply-chain-management", "group": "energy", "img": "highway-india", "viz": "risk", "process": "safety",
        "name": "Road and transport safety",
        "short": "Transport safety strategy, safety management systems, risk assessment, driver engagement, training and audits.",
        "title": "Road and Transport Safety Consulting",
        "desc": "Road and transport safety services: transport safety strategy, safety management systems, risk assessment, driver engagement, training, audits and implementation support.",
        "lede": "Transport safety strategy, safety management systems, risk assessment, driver engagement, training, audits and implementation support.",
        "intro": [
            ("p", "Safety is the foundation of any successful operation. We help make sure your transport activities prevent injuries, accidents, spills, product loss and environmental damage."),
            ("p", "By analysing your transport operations, we identify where the risks are, recommend controls that work in practice and help you put them in place."),
            ("pull", "Safety is built into every engagement, not added at the end."),
        ],
        "viz_kicker": "Risk assessment", "viz_title": "Bringing transport risks down",
        "viz_lede": "Each risk is assessed for likelihood and severity. Controls such as route planning, safe parking and driver training bring it down.",
        "includes": [
            ("Transport safety strategy", "Set the direction, standards and priorities for safety across your transport operations."),
            ("Safety management systems", "Policies, procedures, responsibilities and reviews that make safety part of how operations run."),
            ("Risk assessment", "Assess routes, vehicles, loads and practices, including route risk assessment and safe parking."),
            ("Driver engagement", "Involve drivers in safety, and monitor and manage driver behaviour."),
            ("Training", "Driver training, including defensive driving, and training for supervisors and site teams."),
            ("Audits and implementation", "Audit operations and transporters against your standards, and help put controls in place."),
        ],
        "questions": ["Where are the highest risks in our transport operations?", "Do our transporters and drivers follow the standards we set?", "Is our safety management system working in practice?"],
        "outcomes": ["Transport safety", "Driver engagement", "Compliance", "Audits"],
        "covers": ["Transport safety strategy", "Safety management systems", "Risk assessment", "Driver engagement and training", "Audits", "Implementation support"],
    },
    {
        "slug": "technology-logistics-optimization", "group": "operations", "img": "control-room", "viz": "tower", "process": None,
        "name": "Control tower and transport management",
        "short": "Technology-enabled visibility, shipment tracking, exception management, operational control and performance reporting.",
        "title": "Control Tower and Transport Management",
        "desc": "Control tower and transport management from JJKM Ventures: technology-enabled visibility, shipment tracking, exception management, operational control and performance reporting.",
        "lede": "Technology-enabled visibility, shipment tracking, exception management, operational control and performance reporting.",
        "intro": [
            ("p", "A control tower gives one view of shipments in motion, so problems are seen and handled before they reach the customer."),
            ("p", "We combine tracking technology with operating discipline: who watches what, when an exception is escalated, and how performance is reported."),
            ("p", "It can run on its own or as part of our 4PL services, where tracking and control tower is one part of the delivery model."),
        ],
        "viz_kicker": "Control tower", "viz_title": "Track, act and report",
        "viz_lede": "Shipments are tracked continuously. Exceptions are flagged, escalated and closed, and performance is reported back to you.",
        "includes": [
            ("Shipment visibility", "Track shipments in transit and see where every load stands against plan."),
            ("Exception monitoring", "Spot delays, deviations and missed milestones as they happen."),
            ("Escalation management", "Agreed escalation paths, so the right person acts on each exception."),
            ("Operational control", "Day-to-day control of transport operations against agreed service levels."),
            ("Performance reporting", "Operational reports and performance dashboards for your teams and management."),
            ("Integration with your systems", "Bring tracking data into your ERP and other systems."),
        ],
        "questions": ["Where are our shipments right now?", "Which deliveries are at risk today, and who is acting on them?", "How are our transporters performing against agreed service levels?"],
        "outcomes": ["Visibility", "Exception management", "Operational control", "Performance reporting"],
        "covers": ["Shipment tracking", "Exception management", "Escalation management", "Operational control", "Performance reporting"],
    },
    {
        "slug": "sustainability-esg-risk-mitigation", "group": "advisory", "img": "wind-farm", "viz": "esg", "process": "advisory",
        "name": "Sustainability and ESG risk mitigation",
        "short": "Identify and mitigate supply chain sustainability risks, strengthen ESG practices, reduce environmental impact and build resilience.",
        "title": "Sustainability and ESG Risk Mitigation in the Supply Chain",
        "desc": "Support to identify and mitigate supply chain sustainability risks, measure logistics emissions, strengthen ESG practices with suppliers and transporters, reduce environmental impact and build operational resilience.",
        "lede": "Support to identify and mitigate supply chain sustainability risks, strengthen ESG practices, reduce environmental impact and build operational resilience.",
        # TODO(client): draft written from general knowledge at the client's request; replace with JJKM's own scope.
        "intro": [
            ("p", "For most businesses, the largest share of environmental and social risk sits outside their own sites: with suppliers, in transport and warehousing, and in distribution to customers. Customers, lenders and regulators increasingly expect companies to know where those risks are and what is being done about them."),
            ("p", "We help you map sustainability risks across the supply chain, measure the emissions from your logistics, and agree practical actions with your suppliers and transporters. Because we work in supply chain operations every day, the actions we recommend are ones operations teams can carry out."),
            ("pull", "Better resource use, lower emissions and safe, compliant operations also reduce cost and make the supply chain more resilient."),
            ("p", "Where you report on sustainability, for example under SEBI's Business Responsibility and Sustainability Reporting (BRSR), we help you gather reliable supply chain and value-chain data to support it."),
        ],
        "viz_kicker": "Risk review", "viz_title": "Sustainability risks across the supply chain",
        "viz_lede": "We review each stage of the chain, flag where sustainability risks sit and agree the actions to address them.",
        "includes": [
            ("Supply chain ESG risk assessment", "Review suppliers, transport, warehousing and distribution for environmental, social and governance risks, ranked by likelihood and impact."),
            ("Logistics emissions baseline", "Measure transport and warehousing emissions using recognised methods such as the GLEC Framework and ISO 14083, and find the biggest sources."),
            ("Green logistics", "Reduce emissions through load consolidation, route planning, mode shift to rail, fuel efficiency and cleaner vehicles."),
            ("Supplier and transporter standards", "Codes of conduct, onboarding checks and audits covering safety, labour practices and environmental compliance."),
            ("Reporting support", "Reliable supply chain data for BRSR and other sustainability disclosures."),
            ("Operational resilience", "Identify concentration and climate-related risks, and build mitigations such as alternative suppliers and contingency plans."),
        ],
        "questions": ["Where are the sustainability risks in our supply chain?", "What are the emissions from our logistics, and how can we reduce them?", "How do we raise ESG standards with our suppliers and transporters?", "Do we have the supply chain data we need for sustainability reporting?"],
        "outcomes": ["Sustainability risks", "Logistics emissions", "ESG practices", "Operational resilience"],
        "covers": ["Supply chain ESG risk assessment", "Logistics emissions baseline", "Green logistics", "Supplier and transporter standards", "Reporting support", "Operational resilience"],
    },
    {
        "slug": "efficiency-and-productivity-enhancement", "group": "advisory", "img": "steel-coils-store", "viz": "levers", "process": "advisory",
        "name": "Productivity and efficiency improvement",
        "short": "Operational diagnostics and improvement programmes focused on cost, asset utilisation, service levels and productivity.",
        "title": "Productivity and Efficiency Improvement",
        "desc": "Operational diagnostics and improvement programmes focused on cost, asset utilisation, service levels and productivity.",
        "lede": "Operational diagnostics and improvement programmes focused on cost, asset utilisation, service levels and productivity.",
        "intro": [
            ("p", "Our aim is to deliver cost savings and better profitability through targeted improvement programmes, with no compromise on safety or quality."),
            ("p", "We start with an operational diagnostic, using data analysis, site visits and interviews to find where cost, time and capacity are lost. Then we build a programme of improvements, ranked by impact."),
        ],
        "viz_kicker": "Diagnostic", "viz_title": "Breaking cost down by lever",
        "viz_lede": "The diagnostic shows how much each lever contributes to cost, so the improvement programme targets the biggest opportunities first.",
        "includes": [
            ("Operational diagnostics", "An assessment of freight spend, assets, processes, inventory and the distribution network."),
            ("Asset utilisation", "Get more from the vehicles, equipment and facilities you already have."),
            ("Service levels", "Improve reliability and on-time performance without adding cost."),
            ("Process automation and digitisation", "Automate repetitive tasks and digitise processes to reduce manual effort and errors."),
            ("Labour productivity", "Training, better tools and streamlined workflows."),
            ("Procurement and contracts", "Renegotiate contracts and rationalise the supplier base for better terms and service."),
        ],
        "questions": ["Where are we losing cost, time and capacity?", "Which improvements will pay back first?", "How do we sustain the gains once the programme ends?"],
        "outcomes": ["Cost", "Asset utilisation", "Service levels", "Productivity"],
        "covers": ["Operational diagnostics", "Cost reduction", "Asset utilisation", "Service levels", "Productivity"],
    },
    {
        "slug": "m-and-a-with-due-diligence-acquisition-targets", "group": "advisory", "img": "kolkata-victoria", "viz": "deal", "process": None,
        "name": "M&A and due diligence",
        "short": "Commercial and operational evaluation, buy-side and sell-side advisory, buyer–seller identification, valuation support, transaction facilitation, business due diligence and post-acquisition integration.",
        "title": "M&A and Due Diligence in Transportation & Logistics",
        "desc": "Mergers and acquisitions support: commercial and operational evaluation, buy-side and sell-side advisory, buyer–seller identification, valuation support, transaction facilitation, business due diligence and post-acquisition integration.",
        "lede": "Commercial and operational evaluation, buy-side and sell-side advisory, buyer–seller identification, valuation support, transaction facilitation, business due diligence and post-acquisition integration.",
        "intro": [
            ("p", "We work with businesses, investors and promoters across the M&A lifecycle, supporting acquisitions, divestments, investments and business exits."),
            ("p", "We identify suitable buyers for sellers and acquisition opportunities for buyers, based on their strategic and commercial objectives. We handhold both parties through the transaction process, facilitating discussions, due diligence and negotiations, while providing fact-based valuation support to help achieve a fair and mutually acceptable deal."),
            ("p", "Our involvement extends from initial evaluation through transaction closure and, where required, post-acquisition integration."),
        ],
        "viz_kicker": "Deal stages", "viz_title": "From first evaluation to integration",
        "viz_lede": "Each stage builds on the last, so what diligence finds shapes the deal and the integration plan.",
        "stages": [
            ("Buy-side advisory", "Identifying and evaluating suitable acquisition opportunities."),
            ("Sell-side advisory", "Identifying and engaging potential buyers and strategic investors."),
            ("Buyer–seller identification", "Connecting businesses with suitable transaction counterparts based on strategic, commercial and investment objectives."),
            ("Valuation and transaction support", "Supporting fair, fact-based business valuation, deal structuring and commercial negotiations."),
            ("Commercial and operational due diligence", "Evaluating business performance, operations, assets, market position and risks."),
            ("Transaction facilitation", "Coordinating the transaction process and handholding parties through key stages."),
            ("Post-acquisition integration", "Supporting transition, restructuring and value realisation following the transaction."),
        ],
        "includes": [],
        "questions": ["Is this business as strong commercially and operationally as it looks?", "Which risks affect the price or the structure of the deal?", "What needs to happen in the first months after completion?"],
        "outcomes": ["Evaluation", "Due diligence", "Transaction support", "Integration"],
        "covers": ["Buy-side and sell-side advisory", "Buyer–seller identification", "Valuation and transaction support", "Commercial and operational due diligence", "Transaction facilitation", "Post-acquisition integration"],
    },
    {
        "slug": "market-analysis-industry-verticals", "group": "advisory", "img": "port-jnpt", "viz": "entry", "process": "advisory",
        "name": "Market entry and business setup",
        "short": "Practical support for new entrants to establish, scale or develop operations in India.",
        "title": "Market Entry and Business Setup in India",
        "desc": "Practical support for new entrants seeking to establish, scale or develop operations in India.",
        "lede": "Practical support for new entrants seeking to establish, scale or develop operations in India.",
        "intro": [
            ("p", "Entering a new market takes more than a business plan. New entrants need to understand the market, set up operations and logistics, and find reliable service providers."),
            ("p", "We help new entrants establish their business in India, drawing on industry insight and a wide network of service providers."),
            ("p", "We understand our industry verticals both as service providers and as customers of those services, which lets us assess a market from both sides."),
        ],
        "viz_kicker": "Entry roadmap", "viz_title": "Establish, scale and develop",
        # Stages, lede and focus come from the client's deck docs/JJKMMarketEntry.pptx.
        "viz_lede": "We help businesses evaluate new markets, shape the right entry strategy and establish operations, combining market insight, local partnerships and hands-on implementation.",
        "stages": [
            ("Market assessment", "Assess market potential, industry landscape, customers, competition and regulatory environment."),
            ("Entry strategy", "Evaluate entry models, investment needs, commercial viability and local partnership options."),
            ("Business set-up", "Support entity set-up, partner identification, infrastructure, resources and operational readiness."),
            ("Launch and development", "Support initial operations, customer and supplier relationships, distribution and business development."),
            ("Growth and expansion", "Track performance, identify growth opportunities, strengthen partnerships and support expansion."),
        ],
        "includes": [],
        "questions": ["Is there room for us in this market, and where should we start?", "How should we set up operations and logistics?", "Which service providers can we rely on?"],
        "outcomes": ["Market access", "Local partnerships", "Business establishment", "Commercial development", "Sustainable growth"],
        "covers": ["Market assessment", "Entry strategy", "Business set-up", "Launch and development", "Growth and expansion"],
    },
]

# ---------------------------------------------------------------- industries (order follows the client's proposal)
INDUSTRIES = [
    {
        "slug": "industrial-gases-cryogenic-logistics", "img": "gas-tankers", "hero": "gas-plant",
        "name": "Industrial gases and cryogenic logistics",
        "title": "Industrial Gases and Cryogenic Logistics",
        "desc": "Supply chain, logistics and safety support for industrial gases and cryogenic liquids in India: bulk liquid distribution, cylinder logistics, cryogenic handling, transport safety and control tower operations.",
        "short": "Bulk liquid, cylinder and cryogenic logistics with transport safety.",
        "lede": "Industrial gases and cryogenic liquids need supply chains where safety, product integrity and reliable delivery come first. Cryogenic supply chain and safety is one of our core capabilities.",
        # TODO(client): draft written from general knowledge at the client's request; replace with the team's own experience.
        "fact": ("Cryogenic supply chain and safety", "One of our core capabilities, alongside road and transport safety and control tower operations."),
        "context": [
            "Industrial gases such as oxygen, nitrogen, argon, carbon dioxide and hydrogen are essential to steel, chemicals, healthcare, electronics, food and many other industries. The cryogenic liquid and gas segment is expanding as these industries use more liquefied gases.",
            "Gases reach customers in three main ways: as bulk cryogenic liquid in specialised road tankers, in high-pressure cylinders, and by pipeline or on-site plants for the largest users. Each needs its own logistics, and cryogenic liquids must be kept at very low temperatures and handled as hazardous goods throughout.",
            "Our team's experience in industrial gas supply chains covers bulk liquid distribution, cylinder logistics and the safety systems around them, and members of the team were among those who designed and ran India's first LNG logistics network.",
        ],
        "stats": [],
        "challenges": [
            ("Product integrity", "Cryogenic products must stay cold through storage and transport, with boil-off losses kept to a minimum."),
            ("Safety-critical handling", "Hazardous goods need strict procedures, trained drivers, safe equipment and compliance with PESO rules for pressure vessels and cylinders."),
            ("Reliable supply", "Customers such as hospitals and plants depend on deliveries arriving before their tanks run low."),
            ("Asset utilisation", "Cryogenic tankers and cylinders are expensive, so idle time and empty running cost a great deal."),
            ("Cylinder tracking", "Cylinders circulate between filling plants, distributors and customers, and are easily lost without good tracking."),
            ("Demand swings", "Demand can rise sharply, as the medical oxygen shortage of 2021 showed, so the network needs surge capacity and contingency plans."),
        ],
        "help": [
            ("Bulk liquid distribution", "Plan tanker routes and delivery schedules around customer tank levels, including telemetry-based replenishment."),
            ("Cylinder logistics", "Filling, distribution, tracking and the return of empty cylinders, with fewer losses."),
            ("Cryogenic handling", "Processes for storing and transporting cryogenic liquids safely, with minimal losses."),
            ("Road and transport safety", "Safety management systems, driver training, route risk assessment and audits for hazardous goods."),
            ("Control tower", "Vehicle and shipment tracking, with exceptions managed as they happen."),
            ("Regulatory compliance", "Operations aligned with the SMPV(U) Rules, the Gas Cylinders Rules and other standards that apply."),
        ],
    },
    {
        "slug": "oil-and-gas-supply-chain-management", "img": "gas-carrier", "hero": "refinery-dusk",
        "name": "Oil, gas and chemicals",
        "title": "Oil, Gas and Chemicals Supply Chain Management in India",
        "desc": "Supply chain management for India's oil, gas and chemical industries: procurement, logistics, distribution, hazardous goods safety and regulatory compliance.",
        "short": "Upstream to downstream logistics and safe handling of chemicals.",
        "lede": "Supply chain management is essential in India's oil, gas and chemical industries. We help optimise procurement, logistics and distribution so products move efficiently, safely and in line with regulation.",
        "fact": ("6th largest", "India's rank among the world's chemical producers (3rd in Asia)."),
        "context": [
            "The Indian oil and gas industry is set for significant growth, driven by rising demand for petroleum products and expanding gas pipeline capacity. The downstream sector in particular is expected to grow with energy demand.",
            "The chemical industry covers bulk chemicals, specialty chemicals, agrochemicals, petrochemicals, polymers and fertilisers, and is one of the largest chemical sectors in the world.",
        ],
        "stats": [("~₹20 lakh cr", "Size of India's chemical industry in 2023"), ("₹37–41 lakh cr", "Projected size by 2030"), ("₹92 lakh cr", "Projected size by 2040, at the upper end")],
        "stats_note": "Source: NITI Aayog, Chemical Industry: Powering India's Participation in Global Value Chains (July 2025). Published in US dollars (US$220 bn, US$400–450 bn and up to US$1 tn); converted at about ₹92 per US$, the RBI reference rate in December 2026.",
        "challenges": [
            ("Transport intensity", "Longer supply lines make distribution transport-heavy."),
            ("Complex logistics", "Shipping lines, transporters and environmental agencies all add complexity."),
            ("Regulatory compliance", "Meeting safety and environmental regulation is critical."),
        ],
        "help": [
            ("Safety protocols", "Handling, storing and transporting hazardous materials safely, including cryogenic liquids and chemicals."),
            ("Process optimisation", "Streamlined procurement, transport and storage for efficiency and lower cost."),
            ("Distribution networks", "Distribution that improves tracking and shortens lead times."),
            ("Demand forecasting", "Anticipate demand, set inventory and avoid stock-outs and overstocks."),
            ("Real-time monitoring", "Asset and shipment tracking for safety, quality and cost control."),
            ("Risk management", "Strategies to reduce the impact of disruptions and market volatility."),
            ("Regulatory compliance", "Adherence to regulations such as the Globally Harmonized System (GHS)."),
            ("Sustainability", "Lower emissions and better use of resources."),
            ("Cost management", "Savings in transport, warehousing and inventory while protecting service."),
        ],
    },
    {
        "slug": "green-energy-hydrogen-supply-chain-india", "img": "lng-dusk", "hero": "solar-park",
        "name": "Renewable energy",
        "title": "Renewable Energy Supply Chain in India: Bioenergy, Biofuels, LNG and Green Hydrogen",
        "desc": "Supply chain consulting for renewable energy in India, including bioenergy, biofuels, LNG and green hydrogen: cryogenic handling, safety, risk management and logistics network design.",
        "short": "Bioenergy, biofuels, LNG and green hydrogen.",
        "lede": "Renewable energy, including bioenergy, biofuels, LNG and green hydrogen, needs new supply chains. Members of our team were among the pioneers who designed, implemented and ran India's first LNG logistics network.",
        "fact": ("5 million tonnes a year", "India's green hydrogen production target for 2030 under the National Green Hydrogen Mission."),
        "context": [
            "India's green hydrogen story formally began with the National Green Hydrogen Mission (NGHM) in January 2023. Its aim is to make India a global hub for producing, using and exporting green hydrogen and its derivatives.",
            "The government followed with a supply-side incentive programme, Strategic Interventions for Green Hydrogen Transition (SIGHT), in June 2023. It supports domestic manufacturing of electrolysers and the production of green hydrogen.",
            "By early 2026, about 8.62 lakh tonnes a year of green hydrogen production had been awarded under SIGHT, but only around 8,000 tonnes a year had been commissioned. Building the supply chains to store, move and deliver the product is one of the steps between the two.",
        ],
        "stats": [("5 MMTPA", "Green hydrogen production target by 2030"), ("8.62 lakh TPA", "Production capacity awarded under SIGHT"), ("~8,000 TPA", "Production capacity commissioned by February 2026")],
        "stats_note": "Sources: Ministry of New and Renewable Energy, National Green Hydrogen Mission progress updates (December 2025 and February 2026).",
        "challenges": [
            ("Infrastructure gaps", "There is little dedicated infrastructure for hydrogen yet."),
            ("Technology barriers", "Efficient production and distribution need advanced technology."),
            ("Regulatory hurdles", "The regulatory landscape is complex and still developing."),
            ("Market demand", "Stable markets for new fuels still have to be built."),
            ("Supply chain integration", "Fitting new energy into existing chains takes investment and coordination."),
            ("High production cost", "Green hydrogen remains expensive to produce."),
        ],
        "gap": "Handling and moving new fuels safely, especially holding cryogenic temperatures, is not yet fully understood or developed in India, and logistics expertise and infrastructure are limited.",
        "help": [
            ("Safety protocols", "Robust measures to handle volatile products and prevent accidents, based on deep cryogenic logistics experience."),
            ("Cryogenic handling", "Efficient processes for producing, storing and transporting cryogenic products safely, with minimal losses."),
            ("Risk management", "Identifying risks and building mitigations, such as diversified supply and contingency plans."),
            ("Logistics design", "Logistics networks that move product reliably from production sites to end users at lower cost."),
            ("Sustainability", "Sustainable practices that optimise resource use and reduce emissions."),
            ("Regulatory compliance", "Keeping operations aligned with standards in a fast-changing landscape."),
        ],
    },
    {
        "slug": "automotive-supply-chain", "img": "auto-assembly", "hero": "auto-assembly",
        "name": "Automobile and automotive",
        "title": "Automobile and Automotive Supply Chain Consulting",
        "desc": "Supply chain consulting and 4PL support for automobile and automotive supply chains in India: inbound parts logistics, in-plant material flow, finished vehicle distribution, spare parts, visibility and transport safety.",
        "short": "Parts, plants and distribution on tight schedules.",
        "lede": "Automotive supply chains run on tight schedules, with parts arriving from many suppliers and finished vehicles going out to dealers and customers. We help make them efficient, visible and safe.",
        # TODO(client): draft written from general knowledge at the client's request; replace with the team's own experience.
        "fact": ("3rd largest", "India's rank among the world's automobile markets by vehicle sales."),
        "context": [
            "India is one of the world's largest automobile markets and manufacturing bases, across two-wheelers, passenger vehicles, commercial vehicles and tractors, with a growing electric vehicle segment and a large component industry serving both domestic plants and exports.",
            "Automotive supply chains link many tiers of suppliers to assembly plants, and plants to dealers and customers. Lines run on just-in-time and often just-in-sequence supply, so a delay anywhere in the chain can stop production or hold up deliveries.",
            "Our team's automotive experience covers inbound parts logistics, in-plant material flow and outbound distribution, which makes visibility, reliable transport and close coordination with service providers the focus of our work.",
        ],
        "stats": [],
        "challenges": [
            ("Just-in-time supply", "Parts must arrive on time and in sequence, with little buffer stock at the line."),
            ("Multi-tier visibility", "Problems at second- and third-tier suppliers are often seen too late."),
            ("Damage-free delivery", "Finished vehicles and sensitive parts need careful handling and inspection at every hand-over."),
            ("Dealer network spread", "Dealers are spread across the country, from metros to small towns, with uneven volumes."),
            ("Spare parts availability", "Aftermarket parts must be available quickly across a long tail of part numbers."),
            ("Electric vehicle transition", "Batteries bring new handling, storage and safety requirements."),
        ],
        "help": [
            ("Inbound parts logistics", "Milk runs, supplier consolidation and scheduled deliveries that keep the line supplied."),
            ("In-plant logistics", "Material flow from receiving to the line, with less handling and shorter lead times."),
            ("Finished vehicle distribution", "Car-carrier and dealer delivery planning, with damage and transit time under control."),
            ("Spare parts distribution", "Warehouse and distribution networks for aftermarket parts."),
            ("Control tower and vendor management", "Shipment visibility, exception management and transporter performance across the chain."),
            ("Road and transport safety", "Safety management systems, driver training and audits for your transporters."),
        ],
    },
    {
        "slug": "iron-and-steel-industry-logistic-solutions", "img": "rail-india-2", "hero": "rail-india",
        "name": "Iron, steel and metals",
        "title": "Logistics Solutions for the Iron, Steel and Metals Industry",
        "desc": "Supply chain and logistics consulting for India's iron, steel and metals industry: raw material procurement, inventory, quality, logistics, risk and safety.",
        "short": "Procurement, inventory, logistics and safety for steel and metals.",
        "lede": "Supply chain management is central to the steel and metals industry, for cost efficiency, inventory management and quality control. We help producers improve all three.",
        "fact": ("2nd largest", "India's rank among the world's crude steel producers."),
        "context": [
            "Supply chain management underpins cost efficiency, inventory management and quality control in steel. It keeps production scheduling smooth, mitigates risk, supports sustainability and gets high-quality products to customers on time.",
            "The Indian steel industry is broadly classified into major producers, main producers and secondary producers, each with distinct logistics needs.",
        ],
        "stats": [("168.4 MT", "Crude steel production in FY2025-26, up 10.7%"), ("~164 MT", "Finished steel consumption in FY2025-26, up 7–8%"), ("~220 MT", "Installed steelmaking capacity, FY2025-26")],
        "stats_note": "Source: Ministry of Steel, FY2025-26 data.",
        "challenges": [],
        "help": [
            ("Inventory management", "Inventory control systems that balance supply with demand and minimise holding costs."),
            ("Procurement", "Streamlined sourcing of iron ore and coal to cut cost and protect quality."),
            ("Quality assurance", "Robust quality control for raw materials and finished products."),
            ("Logistics", "Transport and distribution strategies for on-time delivery at lower cost."),
            ("Sustainability", "Better resource use and lower emissions."),
            ("Risk mitigation", "Strategies for disruption, price volatility and regulatory change."),
            ("Cost reduction", "Identifying cost-saving opportunities across the supply chain."),
            ("Visibility and control", "Automation and real-time tracking for efficiency."),
            ("Safety", "Protocols for handling, storing and moving materials safely and compliantly."),
        ],
    },
    {
        "slug": "supply-chain-management", "img": "plant-interior", "hero": "heavy-lift",
        "name": "Manufacturing and industrial goods",
        "title": "Supply Chain Consultant for Manufacturing and Industrial Goods in India",
        "desc": "Supply chain management consulting for India's manufacturing and industrial goods sector: streamlining operations, reducing cost, managing risk and supporting sustainability.",
        "short": "Efficient, cost-effective supply chains for manufacturers.",
        "lede": "Manufacturing is a key driver of India's growth, across automotive, engineering, chemicals, pharmaceuticals and consumer durables. We help manufacturers build supply chains that are efficient, cost-effective and resilient.",
        "fact": ("Under 14% of GVA", "Manufacturing's share of India's gross value added, down from about 18% two decades ago."),
        "context": [
            "Advanced technology and digital transformation are now essential to staying competitive, making manufacturing more automated and process-driven.",
            "Effective supply chain management streamlines operations, reduces cost, protects quality and adds flexibility. It supports sustainability by using resources better and cutting emissions, and it keeps deliveries on time and customers satisfied.",
        ],
        "stats": [("<14%", "Manufacturing's share of gross value added"), ("₹26.9 lakh cr", "Gross value added by registered manufacturing in 2024-25, up 9.6%")],
        "stats_note": "Sources: V. Anantha Nageswaran and Rose Mary Abraham, Mint (September 2025); MoSPI, Annual Survey of Industries 2024-25.",
        "challenges": [],
        "help": [
            ("Optimising operations", "Find inefficiencies and recommend improvements."),
            ("Supplier relationships", "Negotiate better contracts with suppliers."),
            ("Visibility", "Better inventory management and real-time tracking."),
            ("Risk management", "Strategies to mitigate supply risk."),
            ("Sustainability", "Better resource use and environmental compliance."),
            ("Change management", "Smooth transitions to new processes and technology."),
        ],
    },
    {
        "slug": "the-third-party-e-commerce-logistics", "img": "warehouse-aisle", "hero": "warehouse-scan",
        "name": "3PL and logistics service providers",
        "title": "3PL and Logistics Service Provider Consulting in India",
        "desc": "Consulting for third-party logistics (3PL) companies and logistics service providers in India: strategy, operations, technology, compliance and both organic and inorganic growth.",
        "short": "Strategy, operations and growth for logistics companies.",
        "lede": "India's 3PL industry is growing fast, driven by more complex supply chains, globalisation and the push to cut cost. We help 3PL companies and logistics service providers grow, both organically and through acquisitions.",
        "fact": ("~₹3.3 lakh crore", "Estimated size of India's 3PL market in 2025 (about US$36 billion)."),
        "context": [
            "The market covers domestic and international transportation management, value-added warehousing, cold chain, coastal shipping and container freight stations. Growth in manufacturing, new energy, FMCG, retail and e-commerce is driving demand.",
            "E-commerce, government programmes such as Make in India and the National Infrastructure Pipeline, new technology, urbanisation and quick commerce are all opening new opportunities in high-value goods, bulky shipments and reverse logistics.",
        ],
        "stats": [("~₹3.3 lakh cr", "Estimated market size, 2025"), ("~₹4.7 lakh cr", "Projected market size by 2031 (Mordor Intelligence)"), ("5.8–8.2%", "Range of projected annual growth rates in published forecasts")],
        "stats_note": "Sources: Mordor Intelligence (2026–2031 forecast), Credence Research and Expert Market Research (2025–2035 forecasts). Published in US dollars (US$36 bn and US$50.6 bn); converted at about ₹92 per US$, the RBI reference rate in December 2026.",
        "challenges": [
            ("Inadequate infrastructure", "Poor roads and high logistics costs hold the sector back."),
            ("Cost and efficiency", "Logistics costs are high and operations often inefficient."),
            ("Warehousing shortage", "Too few standardised warehouses limit capacity and efficiency."),
        ],
        "help": [
            ("Strategic planning", "Plans based on industry expertise, including demand forecasting and resource optimisation."),
            ("Operational efficiency", "Identify inefficiencies, implement best practice and streamline processes to improve service."),
            ("Technology", "Advice on technologies that improve visibility and efficiency."),
            ("Organic growth", "Identify new market opportunities and expand service offerings."),
            ("Compliance and safety", "Robust compliance frameworks and safety protocols."),
            ("Inorganic growth", "Identify and evaluate acquisitions, mergers and partnerships."),
        ],
    },
]

# Retired URLs from the previous site, redirected to the closest current page.
REDIRECTS = {
    "tailored-supply-chain-logistics-services": "supply-chain-design",
    "site-selection": "supply-chain-design",
    "logistics-procurement": "efficiency-and-productivity-enhancement",
    "optimize-profitably-logistics-consulting": "efficiency-and-productivity-enhancement",
    "chemical-industry-enhancing-safety": "oil-and-gas-supply-chain-management",
    # 2026-12-19: the safety approach is now a section of the Road and transport safety service page
    "road-transport-safety-approach": "safety-supply-chain-management#approach",
}

# ---------------------------------------------------------------- FAQ
FAQ_TOPICS = [("all", "All"), ("general", "Working with us"), ("services", "Services"), ("4pl", "3PL and 4PL"), ("ma", "M&A"), ("industries", "Industries")]
FAQ = [
    ("general", "What does JJKM Ventures do?",
     "JJKM Ventures LLP is an India-based supply chain consulting and 4PL services firm. We partner with businesses to design, transform and manage end-to-end supply chains, improve operational performance, strengthen transport safety and enable sustainable growth."),
    ("general", "Where do you work?",
     "We work with clients across India and the wider Indian Subcontinent, the Middle East and South East Asia, and support new entrants who want to establish, scale or develop operations in these regions."),
    ("general", "How can we get started?",
     "Contact us through the website or call us to book an initial discussion. We'll understand your priorities and challenges, and outline how we can help."),
    ("services", "What services do you offer?",
     "Supply chain consulting, 4PL services, 3PL services, renewable energy supply chain, road and transport safety, control tower and transport management, sustainability and ESG risk mitigation, productivity and efficiency improvement, M&A and due diligence, and market entry and business setup."),
    ("services", "How do you deliver advisory engagements?",
     "In four stages: discovery and target operating model; process mapping and validation; implementation and governance; and optimisation and continuous improvement. We work closely with your teams from diagnosis through implementation."),
    ("services", "Will you help us implement what you recommend?",
     "Yes. We translate recommendations into an actionable implementation plan, with clear ownership, milestones, governance and performance measures, and then track agreed KPIs to sustain the improvements."),
    ("services", "What does your road and transport safety work cover?",
     "Transport safety strategy, safety management systems, risk assessment, driver engagement, training, audits and implementation support."),
    ("4pl", "What is the difference between your 3PL and 4PL services?",
     "3PL services are logistics execution: transportation, warehousing, distribution and associated operational support, delivered through our network of partner transporters and warehouses. Under our 4PL model, we take end-to-end operational responsibility for managing and coordinating defined supply chain activities, bringing people, processes, technology, transporters and other service providers under a common operating framework."),
    ("4pl", "What does your 4PL model include?",
     "Operations management and manning; order management and execution; fleet and vendor management; tracking and control tower; documentation, POD validation and ePOD transfer; inventory and stock reconciliation; and performance and continuous improvement."),
    ("4pl", "Do you invoice our customers under the 4PL model?",
     "No. JJKM does not undertake client invoicing under the 4PL model. We validate proof of delivery and transmit validated POD/ePOD records electronically to your system, to support your own invoicing."),
    ("ma", "What M&A support do you provide?",
     "Commercial and operational evaluation, transaction support, business due diligence and post-acquisition integration support."),
    ("ma", "What post-acquisition integration support do you provide?",
     "Integration planning, operational alignment and performance monitoring, so you realise the value of the acquisition."),
    ("industries", "Which industries do you focus on?",
     "Industrial gases and cryogenic logistics; oil, gas and chemicals; renewable energy, including bioenergy, biofuels, LNG and green hydrogen; automobile and automotive supply chains; iron, steel and metals; manufacturing and industrial goods; and third-party logistics (3PL) and logistics service providers."),
    ("industries", "Do you work on renewable energy supply chains?",
     "Yes. We provide supply chain and logistics solutions for emerging energy businesses, including bioenergy, biofuels, LNG and green hydrogen. Members of our team were among the pioneers who designed, implemented and ran India's first LNG logistics network."),
]
