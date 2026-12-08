#!/usr/bin/env python3
"""Generate the City Used Cars site. Facts come from the December 2026 research notes."""

import html
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = os.environ.get("CITY_SITE", "https://mowleed2000.github.io/autolawn/city-used-cars").rstrip("/")
PHONE = "020 8965 1190"
TEL = "tel:+442089651190"
EMAIL = "info@cityusedcars.co.uk"
HOTMAIL = "cityusedcarsltd@hotmail.com"
WA = "https://wa.me/442089651190"
MAP = "https://www.google.com/maps/search/?api=1&query=City+Used+Cars+Ltd+13A+Johnsons+Way+Park+Royal+London+NW10+7PF"
FB = "https://facebook.com/103151321427343"
GOV_MOT = "https://www.gov.uk/check-mot-history"

NAV = [
    ("index.html", "Home", "home"),
    ("about.html", "About", "about"),
    ("services.html", "Services", "services"),
    ("faq.html", "FAQs", "faq"),
    ("blog.html", "Advice", "blog"),
    ("contact.html", "Contact", "contact"),
]

SERVICE_LINKS = [
    ("services.html", "All services"),
    ("mot.html", "MOT testing"),
    ("servicing.html", "Servicing"),
    ("tyres.html", "Tyres and alignment"),
    ("repairs.html", "Brakes, clutches and exhausts"),
    ("accident-repair.html", "Accident repairs"),
    ("diagnostics.html", "Diagnostics and air conditioning"),
    ("recovery.html", "24-hour recovery"),
]

SERVICES = [
    "MOT",
    "Servicing",
    "Tyres",
    "Brakes",
    "Clutch",
    "Gearbox",
    "Exhaust",
    "Timing belt",
    "Wheel alignment",
    "Air conditioning",
    "Diagnostics",
    "Battery",
    "Oils",
    "Accident repairs",
    "Recovery",
    "Repairs",
    "Ask about a vehicle",
]

SCHEMA = {
    "@context": "https://schema.org",
    "@type": ["AutoRepair", "LocalBusiness"],
    "name": "City Used Cars Ltd",
    "image": f"{SITE}/assets/images/shopfront.webp",
    "@id": f"{SITE}/#garage",
    "url": f"{SITE}/",
    "telephone": "+442089651190",
    "email": EMAIL,
    "foundingDate": "2007-03-19",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "13A Johnsons Way",
        "addressLocality": "Park Royal",
        "addressRegion": "London",
        "postalCode": "NW10 7PF",
        "addressCountry": "GB",
    },
    "hasMap": MAP,
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "09:00",
            "closes": "17:30",
        }
    ],
    "areaServed": {"@type": "Place", "name": "Park Royal, London"},
    "identifier": "Companies House 06170292",
}


def e(value):
    return html.escape(str(value), quote=True)


def img(src, alt, width, height, eager=False):
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{src}" alt="{e(alt)}" width="{width}" height="{height}" {loading} decoding="async">'


def options(items, placeholder):
    rows = [f'<option value="">{e(placeholder)}</option>']
    rows.extend(f'<option value="{e(item)}">{e(item)}</option>' for item in items)
    return "\n".join(rows)


def time_options():
    times = [f"{mins // 60:02d}:{mins % 60:02d}" for mins in range(9 * 60, 17 * 60 + 1, 30)]
    return options(times, "Choose a time")


def book_href(service):
    return "book.html?service=" + service.replace(" ", "+")


def hours_table():
    rows = [
        (1, "Monday"), (2, "Tuesday"), (3, "Wednesday"), (4, "Thursday"),
        (5, "Friday"), (6, "Saturday"), (0, "Sunday"),
    ]
    body = []
    for day, label in rows:
        hours = "Closed" if day == 0 else "9:00–17:30"
        body.append(f'<tr data-day="{day}"><th scope="row">{label}</th><td>{hours}</td></tr>')
    return f'''<table class="hours" data-hours>
      <caption class="fine">Opening hours. Today is highlighted.</caption>
      <tbody>{''.join(body)}</tbody>
    </table>'''


def chrome(active):
    desktop = []
    for href, label, key in NAV:
        if key == "services":
            current = ' class="menu is-current"' if active == "services" else ' class="menu"'
            links = "\n".join(f'<a href="{h}">{e(text)}</a>' for h, text in SERVICE_LINKS)
            desktop.append(f'''<div{current}>
            <button class="menu-button" type="button" aria-expanded="false" aria-controls="services-menu">Services</button>
            <div id="services-menu" class="menu-panel" hidden>
              <nav aria-label="Services">{links}</nav>
            </div>
          </div>''')
        else:
            current = ' aria-current="page"' if active == key else ""
            desktop.append(f'<a href="{href}"{current}>{e(label)}</a>')
    drawer = []
    for href, label, key in NAV:
        if key == "services":
            drawer.append('<p class="drawer-label">Services</p>')
            drawer.extend(f'<a class="drawer-sub" href="{h}">{e(text)}</a>' for h, text in SERVICE_LINKS)
        else:
            drawer.append(f'<a href="{href}">{e(label)}</a>')
    drawer.append(f'<a href="{TEL}">Call {PHONE}</a>')
    drawer.append('<a href="book.html">Book now</a>')
    return f'''<a class="skip" href="#main">Skip to content</a>
  <div class="topbar">
    <div class="wrap topbar-inner">
      <p>13A Johnsons Way, Park Royal, London NW10 7PF</p>
      <p>Mon–Sat 9:00–17:30 · Sunday closed</p>
      <p class="topbar-links">
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="{TEL}">{PHONE}</a>
      </p>
    </div>
  </div>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="index.html">
        <img class="brand-logo" src="assets/images/logo.png" alt="City Used Cars" width="180" height="60">
      </a>
      <nav class="desktop-nav" aria-label="Primary">{''.join(desktop)}</nav>
      <div class="header-actions">
        <a class="header-phone" href="{TEL}"><span>Call us</span><strong>{PHONE}</strong></a>
        <a class="btn btn-primary" href="book.html">Book now</a>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu"><i></i></button>
      </div>
    </div>
  </header>
  <div id="mobile-nav" class="drawer" hidden>
    <nav aria-label="Mobile">{''.join(drawer)}</nav>
  </div>'''


def footer():
    links = "\n".join(f'<li><a href="{h}">{e(text)}</a></li>' for h, text in SERVICE_LINKS)
    return f'''<footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <img class="footer-logo" src="assets/images/logo.png" alt="City Used Cars" width="180" height="60">
        <h2>City Used Cars Ltd</h2>
        <p>Motor maintenance and repair at 13A Johnsons Way, Park Royal, London NW10 7PF. Company 06170292, incorporated 19 March 2007.</p>
      </div>
      <div>
        <h2>Find us</h2>
        <ul>
          <li>13A Johnsons Way, Park Royal, London NW10 7PF</li>
          <li><a href="{TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="mailto:{HOTMAIL}">{HOTMAIL}</a></li>
          <li>Mon–Sat 9:00–17:30</li>
          <li>Sunday closed</li>
        </ul>
      </div>
      <div>
        <h2>Services</h2>
        <ul>{links}</ul>
      </div>
      <div>
        <h2>Book</h2>
        <ul>
          <li><a href="book.html">Book now</a></li>
          <li><a href="faq.html">FAQs</a></li>
          <li><a href="blog.html">Advice</a></li>
          <li><a href="{MAP}">Google reviews and map</a></li>
          <li><a href="{FB}">Facebook page</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer-base">
      <p>© 2026 City Used Cars Ltd (company 06170292). Director: Mohamad Zarroud.</p>
    </div>
  </footer>
  <div class="sticky-cta">
    <a class="btn btn-secondary" href="{TEL}">Call</a>
    <a class="btn btn-primary" href="book.html">Book now</a>
  </div>'''


def layout(page):
    path = page["file"]
    canonical = f"{SITE}/" if path == "index.html" else f"{SITE}/{path}"
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(page["title"])}</title>
  <meta name="description" content="{e(page["description"])}">
  <link rel="canonical" href="{canonical}">
  <meta name="theme-color" content="#005438">
  <meta name="geo.placename" content="Park Royal, London">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap">
  <meta property="og:title" content="{e(page["title"])}">
  <meta property="og:description" content="{e(page["description"])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_GB">
  <meta property="og:site_name" content="City Used Cars Ltd">
  <meta property="og:image" content="{SITE}/assets/images/shopfront.webp">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/images/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="assets/images/apple-touch-icon.png">
  <link rel="stylesheet" href="css/site.css">
  <script type="application/ld+json">
  {json.dumps(SCHEMA, indent=2)}
  </script>
</head>
<body>
  {chrome(page["active"])}
  <main id="main">{page["body"]}</main>
  {footer()}
  <script src="js/validate.js"></script>
  <script src="js/site.js"></script>
</body>
</html>
'''


def crumbs(items):
    parts = ['<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a>']
    for i, (href, label) in enumerate(items):
        parts.append('<span aria-hidden="true">/</span>')
        if i == len(items) - 1:
            parts.append(f'<span aria-current="page">{e(label)}</span>')
        else:
            parts.append(f'<a href="{href}">{e(label)}</a>')
    parts.append("</nav>")
    return "".join(parts)


def page_hero(crumb, eyebrow, title, lede, image, alt, width, height, actions=""):
    return f'''<section class="page-hero"><div class="wrap page-hero-grid">
      <div>
        {crumb}
        <p class="eyebrow">{e(eyebrow)}</p>
        <h1>{title}</h1>
        <p class="lede">{lede}</p>
        {actions}
      </div>
      {img(image, alt, width, height, eager=True)}
    </div></section>'''


def aside(service, text, cta="Book now"):
    return f"""<aside class="aside">
      <p class="eyebrow">Booking</p>
      <h2>Book now</h2>
      <p>{text}</p>
      <a class="btn btn-primary" href="{book_href(service)}">{e(cta)}</a>
      <a class="btn btn-secondary" href="{TEL}">Call us</a>
      <p class="fine">Opening hours: Monday to Saturday, 9:00–17:30. Sunday closed. We confirm the time before you bring the car in.</p>
    </aside>"""


def faq_items(pairs, open_first=False):
    items = []
    for index, (question, answer) in enumerate(pairs):
        expanded = "true" if open_first and index == 0 else "false"
        hidden = "" if open_first and index == 0 else " hidden"
        items.append(f'''<div class="faq-item">
          <h3><button type="button" aria-expanded="{expanded}" id="faq-q{index}">{e(question)}</button></h3>
          <div class="faq-panel" role="region" aria-labelledby="faq-q{index}"{hidden}>{answer}</div>
        </div>''')
    return f'<div data-accordion>{"".join(items)}</div>'


FAQ = [
    (
        "Where are you, and when are you open?",
        "<p>We are at 13A Johnsons Way, Park Royal, London NW10 7PF. We are open Monday to Saturday, 9:00 to 17:30, and closed on Sunday.</p>",
    ),
    (
        "Does the form book the car in?",
        f"<p>Book now asks us to confirm a time by phone or email. Call <a href=\"{TEL}\">{PHONE}</a> if you need the car seen today, or if you need 24-hour recovery.</p>",
    ),
    (
        "How do I book an MOT?",
        f"<p>Call <a href=\"{TEL}\">{PHONE}</a> to book your MOT, or book online on this site. An MOT is required once a vehicle is over three years old. You can check the expiry date on <a href=\"{GOV_MOT}\">GOV.UK</a>.</p>",
    ),
    (
        "Do you have used cars?",
        "<p>Ask us about vehicles we have available. We do not list stock or prices on this website.</p>",
    ),
    (
        "What work do you do?",
        "<p>MOT tests, servicing, tyres, batteries, oils, brakes, timing belts, clutches, gearboxes, exhausts, wheel alignment, air conditioning, diagnostics and accident repairs. Accident repairs include a full re-spray, paintwork, stone chips, restoration and dent repairs. We also offer 24-hour recovery: fast response, fully insured.</p>",
    ),
    (
        "How else can I reach you?",
        f"<p>Call <a href=\"{TEL}\">{PHONE}</a>, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>, or email <a href=\"mailto:{HOTMAIL}\">{HOTMAIL}</a>. You can also WhatsApp us from the booking page.</p>",
    ),
    (
        "Who runs the garage?",
        "<p>City Used Cars Ltd, company number 06170292, was established on 19 March 2007. Mohamad Zarroud is the director.</p>",
    ),
]


def field(fid, name, label, control):
    if "aria-describedby" not in control:
        control = control.replace(">", f' aria-describedby="err-{fid}">', 1)
    return f'''<div>
      <label for="{fid}">{label}</label>
      {control}
      <p class="field-error" id="err-{fid}" data-error-for="{name}"></p>
    </div>'''



def booking_form():
    widths = [str(n) for n in range(145, 326, 10)]
    profiles = [str(n) for n in range(25, 86, 5)]
    rims = [str(n) for n in range(13, 23)]
    return f"""<form data-booking-form action="mailto:{EMAIL}" method="post" enctype="text/plain" novalidate>
      <ol class="book-steps" aria-label="Booking steps">
        <li><button type="button" data-step-tab="1" aria-current="step">1. Vehicle</button></li>
        <li><button type="button" data-step-tab="2">2. Service</button></li>
        <li><button type="button" data-step-tab="3">3. Details</button></li>
      </ol>
      <div class="error-summary" data-error-summary hidden tabindex="-1"></div>
      <div data-step="1">
        <div class="form-grid">
          <div>
            <label for="bk-reg">Enter your reg</label>
            <div class="plate">
              <span aria-hidden="true">GB</span>
              <input id="bk-reg" name="registration" autocomplete="off" autocapitalize="characters" spellcheck="false" required placeholder="AB12 CDE" aria-describedby="err-bk-reg">
            </div>
            <p class="field-error" id="err-bk-reg" data-error-for="registration"></p>
          </div>
          {field("bk-make", "makeModel", "Make and model", '<input id="bk-make" name="makeModel" autocomplete="off" required placeholder="e.g. Ford Focus">')}
        </div>
        <div class="step-actions"><button class="btn btn-primary" type="button" data-next>Continue</button></div>
      </div>
      <div data-step="2" hidden>
        <div class="form-grid two">
          {field("bk-service", "service", "Service", f'<select id="bk-service" name="service" required>{options(SERVICES, "Choose a service")}</select>')}
          {field("bk-date", "date", "Date", '<input id="bk-date" name="date" inputmode="numeric" autocomplete="off" required placeholder="DD/MM/YYYY" data-visit-date>')}
          {field("bk-time", "time", "Time", f'<select id="bk-time" name="time" required>{time_options()}</select>')}
        </div>
        <p class="fine">Pick a Monday to Saturday date. We are closed on Sunday.</p>
        <fieldset>
          <legend>Tyre size (optional)</legend>
          <div class="form-grid two">
            {field("bk-width", "width", "Width", f'<select id="bk-width" name="width">{options(widths, "Width")}</select>')}
            {field("bk-profile", "profile", "Profile", f'<select id="bk-profile" name="profile">{options(profiles, "Profile")}</select>')}
            {field("bk-rim", "rim", "Rim", f'<select id="bk-rim" name="rim">{options(rims, "Rim")}</select>')}
            {field("bk-qty", "qty", "How many", f'<select id="bk-qty" name="qty">{options(["1", "2", "3", "4"], "Optional")}</select>')}
          </div>
          <p class="fine">Leave this blank unless you are booking tyres. A size such as 205/55 R16 is width, profile, then R and the rim.</p>
        </fieldset>
        <div class="step-actions">
          <button class="btn btn-secondary" type="button" data-back>Back</button>
          <button class="btn btn-primary" type="button" data-next>Continue</button>
        </div>
      </div>
      <div data-step="3" hidden>
        <div class="form-grid two">
          {field("bk-name", "name", "Full name", '<input id="bk-name" name="name" autocomplete="name" required>')}
          {field("bk-phone", "phone", "Phone number", '<input id="bk-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required placeholder="07… or 020…">')}
          {field("bk-email", "email", "Email address", '<input id="bk-email" name="email" type="email" autocomplete="email" required>')}
        </div>
        {field("bk-notes", "notes", "Anything else we should know?", '<textarea id="bk-notes" name="notes" maxlength="800" placeholder="Warning lights, mileage, or what the car is doing."></textarea>')}
        <div class="hp">
          <label for="bk-company">Company website</label>
          <input id="bk-company" name="company" tabindex="-1" autocomplete="off">
        </div>
        <div class="step-actions">
          <button class="btn btn-secondary" type="button" data-back>Back</button>
          <button class="btn btn-primary" type="submit">Book now</button>
        </div>
        <p class="fine">Book now asks us to contact you. We confirm the time by phone or email before you bring the car in. The form emails {EMAIL}. You can also email {HOTMAIL}. We use these details only to reply about this booking.</p>
      </div>
    </form>"""


def index_body():
    cards = [
        ("mot.html", "assets/images/mot-lift.jpg", "A car raised on a workshop lift", 1400, 1052, "MOT testing", "Call to book your MOT. We test vehicles over three years old for the minimum safety standard."),
        ("servicing.html", "assets/images/servicing.jpg", "A technician checking engine oil", 1400, 933, "Servicing", "Servicing, oils and timing belts, agreed with you before we start."),
        ("tyres.html", "assets/images/tyre-changer.jpg", "A tyre being mounted on a wheel machine", 1400, 933, "Tyres", "Avon, Continental, Cooper, Pirelli and Uniroyal. Tell us the size or the registration."),
        ("tyres.html", "assets/images/wheel-alignment.jpg", "A technician fitting wheel-alignment equipment", 1200, 968, "Wheel alignment", "Computerised wheel alignment while the car is here."),
        ("accident-repair.html", "assets/images/bodywork.jpg", "A technician working on a raised car with panel damage", 1400, 933, "Accident repairs", "Full re-spray, paintwork, stone chips, restoration and dent repairs."),
        ("repairs.html", "assets/images/under-car.jpg", "A technician inspecting brakes under a raised car", 1400, 933, "Brakes and clutches", "Brakes, clutches, exhausts, timing belts and gearboxes."),
        ("diagnostics.html", "assets/images/electrics.jpg", "A technician holding a relay beside a fuse box", 1400, 933, "Diagnostics", "Diagnostics, a computer check, air conditioning and batteries."),
        ("recovery.html", "assets/images/workshop-bay.jpg", "A workshop with vehicle lifts and service ramps", 1400, 706, "24-hour recovery", "Fast response, fully insured. Call us any time."),
    ]
    card_html = []
    for href, src, alt, w, h, title, text in cards:
        card_html.append(f'''<article class="card">{img(src, alt, w, h)}<div>
            <h3>{title}</h3><p>{text}</p>
            <a href="{href}">Find out more <span aria-hidden="true">→</span></a>
          </div></article>''')
    return f'''<section class="hero">
      <div class="hero-copy"><div class="hero-copy-inner">
        <p class="eyebrow">Park Royal · Johnsons Way</p>
        <h1>Motor repairs in Park Royal.</h1>
        <p class="lede">City Used Cars Ltd is a repair garage at 13A Johnsons Way, London NW10 7PF. MOT, servicing, tyres and repairs. Open Monday to Saturday, 9:00–17:30.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="book.html">Book now</a>
          <a class="btn btn-secondary" href="{TEL}">Call us</a>
        </div>
        <ul class="chips">
          <li>MOT, servicing and tyres</li>
          <li>Accident repairs</li>
          <li>24-hour recovery</li>
          <li>Established in 2007</li>
        </ul>
      </div></div>
      <div class="hero-photo">
        {img("assets/images/shopfront.webp", "City Used Cars at 13A Johnsons Way, with the servicing and repairs sign above the workshop door", 1600, 1040, eager=True)}
      </div>
    </section>
    <div class="wrap">
      <form class="quick-book" action="book.html" method="get">
        <h2>Book online</h2>
        <p class="fine">Enter your reg, choose a service, then pick a date. You will add your details on the next page. We confirm by phone or email.</p>
        <div class="quick-grid">
          <div>
            <label for="quick-reg">Enter your reg</label>
            <div class="plate"><span aria-hidden="true">GB</span>
              <input id="quick-reg" name="reg" autocapitalize="characters" autocomplete="off" placeholder="AB12 CDE" required>
            </div>
          </div>
          <label>Service<select name="service" required>{options(SERVICES, "Choose a service")}</select></label>
          <label>Date<input name="date" inputmode="numeric" placeholder="DD/MM/YYYY" autocomplete="off"></label>
          <button class="btn btn-primary" type="submit">Book now</button>
        </div>
      </form>
    </div>
    <section class="section"><div class="wrap"><div class="trust">
      <article><strong>2007</strong><span>Established</span></article>
      <article><strong>NW10</strong><span>13A Johnsons Way, Park Royal</span></article>
      <article><strong>9:00–17:30</strong><span>Monday to Saturday. Sunday closed</span></article>
      <article><strong>24hr</strong><span>Fast response, fully insured</span></article>
    </div></div></section>
    <section class="section" style="padding-top:0"><div class="wrap">
      <div class="section-head">
        <p class="eyebrow">The work</p>
        <h2>Work we do in Park Royal</h2>
        <p>MOT tests, tyres, servicing and repairs, all from 13A Johnsons Way. Ask us about vehicles we have available.</p>
      </div>
      <div class="cards">{''.join(card_html)}</div>
    </div></section>
    <section class="section band"><div class="wrap band-grid">
      <div>
        <p class="eyebrow">Tyres</p>
        <h2>Ask by registration or by size</h2>
        <p>We fit Avon, Continental, Cooper, Pirelli and Uniroyal. Send the registration or the size on the sidewall and we will confirm what we can fit.</p>
        <ul class="check-list">
          <li>Width, profile and rim, such as 205/55 R16</li>
          <li>Wheel alignment was on the same service list</li>
          <li>Availability is confirmed when the garage replies</li>
        </ul>
        <div class="btn-row" style="margin-top:1rem"><a class="btn btn-light" href="tyres.html">Tyres and alignment</a></div>
      </div>
      <div class="tyre-photos">
        {img("assets/images/tyre-fitting.jpg", "A technician fitting a wheel and tyre", 1200, 800)}
        {img("assets/images/tyre-wheel.jpg", "A car tyre fitted to an alloy wheel", 1400, 788)}
        {img("assets/images/tyre-pressure.jpg", "A technician inflating a car tyre", 1400, 874)}
      </div>
    </div></section>
    <section class="section"><div class="wrap split">
      <div class="frame">{img("assets/images/shopfront.webp", "The City Used Cars workshop entrance on Johnsons Way, Park Royal", 1600, 1040)}</div>
      <div class="prose">
        <p class="eyebrow">The company</p>
        <h2>City Used Cars Ltd</h2>
        <p>City Used Cars Ltd was established on 19 March 2007. The company number is 06170292, and Mohamad Zarroud is the director. We carry out MOTs, servicing, tyres and repairs at 13A Johnsons Way, Park Royal.</p>
        <p>Bring the car to the workshop on Johnsons Way. If you want to know whether we have a vehicle available, ask us when you call or use the form.</p>
        <a class="btn btn-secondary" href="about.html">Company details</a>
      </div>
    </div></section>
    <section class="section" style="background:var(--paper)"><div class="wrap split">
      <div class="prose">
        <p class="eyebrow">Google</p>
        <h2>See our Google reviews</h2>
        <p>Read what drivers have said about the garage, and get directions to Johnsons Way.</p>
        <a class="btn btn-primary" href="{MAP}">Read our Google reviews</a>
      </div>
      <div class="aside">
        <h2>13A Johnsons Way</h2>
        <p>Park Royal, London NW10 7PF.</p>
        {hours_table()}
        <a class="btn btn-secondary" href="contact.html">Find us</a>
      </div>
    </div></section>
    <section class="section"><div class="wrap">
      <div class="section-head">
        <p class="eyebrow">How booking works</p>
        <h2>Book online, then we confirm</h2>
        <p>Enter your reg, choose a service and a time, then add your details. We confirm the booking by phone or email.</p>
      </div>
      <div class="steps">
        <article><span>01</span><h3>Enter your reg</h3><p>Add the registration and the make and model.</p></article>
        <article><span>02</span><h3>Choose a service and a time</h3><p>MOT, servicing, tyres, repairs or recovery, Monday to Saturday, 9:00–17:00.</p></article>
        <article><span>03</span><h3>Add your details</h3><p>Your name, phone number and email. You can also WhatsApp us or call.</p></article>
        <article><span>04</span><h3>We confirm</h3><p>We phone or email to agree the time. Please wait for that reply before you set off. Call us if it is urgent.</p></article>
      </div>
    </div></section>
    <section class="section" style="background:var(--paper)"><div class="wrap">
      <div class="section-head"><p class="eyebrow">Questions</p><h2>Before you book</h2></div>
      {faq_items(FAQ[:4], open_first=True)}
      <p style="margin-top:1rem"><a href="faq.html">All FAQs</a></p>
    </div></section>'''


def about_body():
    return page_hero(
        crumbs([("about.html", "About")]),
        "Company 06170292",
        "City Used Cars Ltd",
        "A Park Royal garage, established on 19 March 2007. MOT tests, servicing, tyres and repairs at 13A Johnsons Way.",
        "assets/images/shopfront.webp",
        "City Used Cars shopfront at 13A Johnsons Way, Park Royal",
        1600, 1040,
        f'<div class="btn-row"><a class="btn btn-primary" href="book.html">Book now</a><a class="btn btn-secondary" href="contact.html">Find us</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>The garage</h2>
      <p>City Used Cars Ltd was established on 19 March 2007. The company number is 06170292. Mohamad Zarroud is the director. We maintain and repair cars at 13A Johnsons Way, Park Royal: MOTs, servicing, tyres, diagnostics and accident repairs, plus 24-hour recovery.</p>
      <h2>Find us</h2>
      <p>The workshop is at 13A Johnsons Way, Park Royal, London NW10 7PF. We are open Monday to Saturday, 9:00–17:30, and closed on Sunday.</p>
      <h2>Vehicles</h2>
      <p>Ask us about vehicles we have available. Call {PHONE}, or choose “Ask about a vehicle” on the form. We do not publish a stock list or prices here.</p>
    </div>
    {aside("Repairs", "Tell us the registration and the job. If you are asking about a vehicle for sale, say so in the notes.")}
    </div></section>'''


def services_body():
    blocks = [
        ("mot.html", "MOT", "Call to book your MOT."),
        ("servicing.html", "Servicing", "Servicing, oils and timing belts."),
        ("tyres.html", "Tyres and alignment", "Avon, Continental, Cooper, Pirelli and Uniroyal, plus wheel alignment."),
        ("repairs.html", "Mechanical repairs", "Brakes, clutches, gearboxes, exhausts and timing belts."),
        ("accident-repair.html", "Accident repairs", "Full re-spray, paintwork, stone chips, restoration and dent repairs."),
        ("diagnostics.html", "Diagnostics", "Diagnostics, a computer check, air conditioning and batteries."),
        ("recovery.html", "24-hour recovery", "Fast response, fully insured."),
    ]
    items = "".join(
        f'<article class="card"><div><h3>{title}</h3><p>{text}</p><a href="{href}">Find out more</a></div></article>'
        for href, title, text in blocks
    )
    return page_hero(
        crumbs([("services.html", "Services")]),
        "Johnsons Way",
        "Garage services in Park Royal",
        "MOT tests, servicing, tyres and repairs from one workshop. Ask us for a time and we will confirm it with you.",
        "assets/images/engine-bay.jpg",
        "An open car engine bay",
        857, 1200,
    ) + f'<section class="section"><div class="wrap"><div class="cards">{items}</div></div></section>'


def mot_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("mot.html", "MOT")]),
        "Book your MOT",
        "MOT testing",
        "Call to book your MOT. The test checks that a vehicle over three years old meets the minimum safety requirements.",
        "assets/images/mot-lift.jpg",
        "A car raised on a scissor lift in a workshop",
        1400, 1052,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("MOT")}">Book an MOT</a><a class="btn btn-secondary" href="{TEL}">Call us</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Call to book your MOT</h2>
      <p>Phone {PHONE}, or send a request for a Monday-to-Saturday time. We will confirm the slot with you before you need to arrive. You can check the expiry date yourself on <a href="{GOV_MOT}">GOV.UK</a>.</p>
      <p>An MOT checks that the vehicle meets the minimum legal standard on the day of the test. It is separate from a service. Many people book both together.</p>
    </div>
    {aside("MOT", "Enter your reg and choose a date. Say in the notes if you have already checked the expiry date.", "Book an MOT")}
    </div></section>'''


def servicing_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("servicing.html", "Servicing")]),
        "Servicing, oils and belts",
        "Servicing",
        "Regular servicing, oil changes and timing belts. Tell us the mileage and we will agree the work before we start.",
        "assets/images/servicing.jpg",
        "A technician checking oil with the bonnet open",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Servicing")}">Book a service</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What to tell us</h2>
      <p>We carry out servicing, oil changes and timing-belt replacement. Give us the registration, the approximate mileage, and when the car was last serviced. Mention a timing belt if you already know one is due.</p>
      <p>We agree the work with you before we start. If you also need an MOT, choose “MOT” as well, or say so in the notes.</p>
    </div>
    {aside("Servicing", "Mileage and any timing-belt advice you have already been given are useful in the notes.", "Book a service")}
    </div></section>'''


def tyres_body():
    widths = [str(n) for n in range(145, 326, 10)]
    profiles = [str(n) for n in range(25, 86, 5)]
    rims = [str(n) for n in range(13, 23)]
    return page_hero(
        crumbs([("services.html", "Services"), ("tyres.html", "Tyres")]),
        "Avon, Continental, Cooper, Pirelli, Uniroyal",
        "Tyres and wheel alignment",
        "Avon, Continental, Cooper, Pirelli and Uniroyal, fitted at the workshop. Wheel alignment is available at the same time.",
        "assets/images/tyre-changer.jpg",
        "A car tyre on a tyre-changing machine",
        1400, 933,
    ) + f'''<section class="section"><div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Tyre search</p>
        <h2>Registration or sidewall size</h2>
        <p>Send the registration or the size on the sidewall. We will tell you what we can fit.</p>
      </div>
      <div class="finder" data-finder>
        <div class="tabs" role="tablist" aria-label="Tyre search">
          <button type="button" role="tab" id="tab-reg" aria-selected="true" aria-controls="find-reg">By registration</button>
          <button type="button" role="tab" id="tab-size" aria-selected="false" aria-controls="find-size">By tyre size</button>
        </div>
        <form id="find-reg" role="tabpanel" aria-labelledby="tab-reg" action="book.html" method="get">
          <input type="hidden" name="service" value="Tyres">
          <div class="form-grid two">
            <div>
              <label for="tyre-reg">Registration</label>
              <div class="plate"><span aria-hidden="true">GB</span><input id="tyre-reg" name="reg" required autocapitalize="characters" autocomplete="off"></div>
            </div>
            <label>How many<select name="qty">{options(["1", "2", "3", "4"], "Optional")}</select></label>
          </div>
          <button class="btn btn-primary" type="submit" style="margin-top:0.8rem">Get a quote</button>
        </form>
        <form id="find-size" role="tabpanel" aria-labelledby="tab-size" action="book.html" method="get" hidden>
          <input type="hidden" name="service" value="Tyres">
          <div class="form-grid two">
            <label>Width<select name="width" required>{options(widths, "Width (mm)")}</select></label>
            <label>Profile<select name="profile" required>{options(profiles, "Profile")}</select></label>
            <label>Rim<select name="rim" required>{options(rims, "Rim (inches)")}</select></label>
            <label>How many<select name="qty">{options(["1", "2", "3", "4"], "Optional")}</select></label>
          </div>
          <button class="btn btn-primary" type="submit" style="margin-top:0.8rem">Get a quote</button>
        </form>
      </div>
      <div class="size-key" aria-hidden="true">
        <div><b>205</b><span>Width in millimetres</span></div>
        <div><b>55</b><span>Profile, as a percentage of the width</span></div>
        <div><b>R16</b><span>Rim diameter in inches</span></div>
      </div>
    </div></section>
    <section class="section" style="background:var(--paper)"><div class="wrap split">
      <div class="tyre-photos">
        {img("assets/images/tyre-fitting.jpg", "A technician positioning a tyre on a car", 1200, 800)}
        {img("assets/images/tyre-wheel.jpg", "Tread and sidewall of a car tyre", 1400, 788)}
        {img("assets/images/wheel-alignment.jpg", "Wheel-alignment targets fitted to a car", 1200, 968)}
      </div>
      <div class="prose">
        <h2>Brands we fit</h2>
        <p>Avon, Continental, Cooper, Pirelli and Uniroyal. Tell us the registration or the size and how many tyres you need. We confirm what we can fit when we reply.</p>
        <h2>Alignment</h2>
        <p>We also do wheel alignment. Add it in the notes if you want it with the tyres.</p>
      </div>
    </div></section>'''


def repairs_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("repairs.html", "Repairs")]),
        "Brakes, clutches, exhausts",
        "Mechanical repairs",
        "Brakes, clutches, gearboxes, exhausts and timing belts, carried out at Johnsons Way.",
        "assets/images/gearbox.jpg",
        "A technician working on a gearbox on a stand",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Repairs")}">Book a repair</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What we repair</h2>
      <ul class="check-list">
        <li>Brakes</li>
        <li>Clutches</li>
        <li>Gearboxes</li>
        <li>Exhausts</li>
        <li>Timing belts</li>
      </ul>
      <p>Describe the symptom: a pull, a slipping clutch, a blowing exhaust, a noise, or a belt that is due. Say whether the car can still be driven. If the car is not safe to drive, call us.</p>
      <p>The form lets you choose brakes, clutch, gearbox, exhaust or timing belt if you already know which one you need.</p>
    </div>
    <div>
      {img("assets/images/under-car.jpg", "Brakes and suspension being inspected under a car on a ramp", 1400, 933)}
      <div style="height:1rem"></div>
      {aside("Brakes", "A short description of the noise or the warning light is enough to start.")}
    </div>
    </div></section>'''


def accident_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("accident-repair.html", "Accident repairs")]),
        "Paint and dents",
        "Accident repairs",
        "Full re-spray, paintwork, stone chips, restoration and dent repairs.",
        "assets/images/bodywork.jpg",
        "A technician working beneath a raised car with damaged front bodywork",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Accident repairs")}">Get a quote</a><a class="btn btn-secondary" href="{TEL}">Call us</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Bodywork we take on</h2>
      <ul class="check-list">
        <li>Full re-spray</li>
        <li>Paintwork repair</li>
        <li>Stone chip repairs</li>
        <li>Restoration</li>
        <li>Dent repairs</li>
      </ul>
      <p>Tell us which panels are damaged and we will agree the work with you. Bring the car to Johnsons Way in opening hours, or describe it on the form. Call {PHONE} if you want to talk it through first.</p>
    </div>
    {aside("Accident repairs", "Describe the panels in the notes. The quote is agreed with you when we see the car.", "Get a quote")}
    </div></section>'''


def diagnostics_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("diagnostics.html", "Diagnostics")]),
        "Diagnostics and air conditioning",
        "Diagnostics, batteries and air conditioning",
        "Warning lights, a computer check, air conditioning, batteries and oils.",
        "assets/images/electrics.jpg",
        "A car fuse box with a relay being held beside it",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Diagnostics")}">Book now</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Book a check</h2>
      <p>We carry out vehicle diagnostics and computer checks, and we look after air conditioning, batteries and oils. If a warning lamp is on, tell us which one and whether the car still drives normally.</p>
      <p>A red lamp, or brakes that feel wrong, is a reason to call {PHONE} before you continue driving. For air conditioning, say whether you need it regassed or checked for a leak and we will confirm the job.</p>
    </div>
    <div>
      {img("assets/images/engine-bay.jpg", "An open engine bay", 857, 1200)}
      <div style="height:1rem"></div>
      {aside("Air conditioning", "Choose air conditioning, diagnostics or battery on the form so the request is specific.")}
    </div>
    </div></section>'''


def recovery_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("recovery.html", "Recovery")]),
        "Fast response, fully insured",
        "24-hour recovery",
        "Fast response, fully insured. Call us and we will arrange recovery.",
        "assets/images/workshop-bay.jpg",
        "A workshop with vehicle lifts and service ramps",
        1400, 706,
        f'<div class="btn-row"><a class="btn btn-primary" href="{TEL}">Call {PHONE}</a><a class="btn btn-secondary" href="{book_href("Recovery")}">Book a recovery</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Call if the car is stuck</h2>
      <p>Our recovery service is 24 hours, with a fast response, and it is fully insured. Call {PHONE}. Tell us where the car is and what has happened.</p>
      <p>If you are at the roadside, phone rather than waiting on the form. You can still send a request so we have the registration and the location in writing.</p>
    </div>
    {aside("Recovery", "Put the location and what happened in the notes, and call us if you need someone now.", "Book a recovery")}
    </div></section>'''


def faq_body():
    return page_hero(
        crumbs([("faq.html", "FAQs")]),
        "Park Royal",
        "Questions",
        "Hours, MOTs, vehicles and how to reach us. Call if you would rather speak to someone.",
        "assets/images/mot-lift.jpg",
        "A car on a workshop lift",
        1400, 1052,
    ) + f'''<section class="section"><div class="wrap" style="max-width:48rem">
      {faq_items(FAQ, open_first=True)}
      <p style="margin-top:1.5rem"><a class="btn btn-primary" href="book.html">Book now</a></p>
    </div></section>'''


def blog_body():
    return page_hero(
        crumbs([("blog.html", "Advice")]),
        "From the workshop",
        "Before you book",
        "A short note on MOTs, tyre sizes and recovery.",
        "assets/images/tyre-wheel.jpg",
        "Close view of a car tyre and wheel",
        1400, 788,
    ) + f'''<section class="section"><div class="wrap prose" style="max-width:46rem">
      <article class="article" id="mot">
        <p class="eyebrow">MOT</p>
        <h2>Booking an MOT</h2>
        <p>Call {PHONE} to book your MOT. The test is a legal requirement once a vehicle is over three years old, and it checks the minimum safety standard. You can look up the expiry date on <a href="{GOV_MOT}">GOV.UK</a>.</p>
        <p><a href="mot.html">MOT page</a></p>
      </article>
      <article class="article" id="tyres">
        <p class="eyebrow">Tyres</p>
        <h2>Reading a tyre size</h2>
        <p>The sidewall carries the size as three marks. 205 is the width in millimetres, 55 is the profile as a percentage of that width, and R16 is a 16-inch rim. Send that size, or the registration, and we will confirm what we can fit.</p>
        <p><a href="tyres.html">Tyre search</a></p>
      </article>
      <article class="article" id="recovery">
        <p class="eyebrow">Recovery</p>
        <h2>If you need the recovery service</h2>
        <p>Recovery is 24 hours, with a fast response, and it is fully insured. Call {PHONE} and tell us where the car is. Phone if you are at the roadside.</p>
        <p><a href="recovery.html">Recovery page</a></p>
      </article>
    </div></section>'''


def contact_body():
    return page_hero(
        crumbs([("contact.html", "Contact")]),
        "NW10 7PF",
        "Call or visit",
        "13A Johnsons Way, Park Royal. Monday to Saturday, 9:00–17:30. Sunday closed.",
        "assets/images/shopfront.webp",
        "City Used Cars at 13A Johnsons Way, Park Royal, with the servicing and repairs sign over the door",
        1600, 1040,
    ) + f'''<section class="section"><div class="wrap visit-grid">
      <div class="prose">
        <h2>Call us</h2>
        <p><a href="{TEL}">{PHONE}</a></p>
        <h2>Email</h2>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:{HOTMAIL}">{HOTMAIL}</a></p>
        <h2>Opening hours</h2>
        {hours_table()}
        <p>Monday to Saturday, 9:00–17:30. Sunday closed.</p>
        <a class="btn btn-primary" href="book.html">Book now</a>
        <h2>Find us</h2>
        <p><a href="{MAP}">Open Google for directions and reviews</a>.</p>
        <p><a href="{FB}">The Facebook page listed for the business</a></p>
      </div>
      <iframe class="map" title="Map search for City Used Cars Ltd, 13A Johnsons Way, Park Royal, London NW10 7PF" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=13A%20Johnsons%20Way%2C%20Park%20Royal%2C%20London%20NW10%207PF&amp;z=16&amp;output=embed"></iframe>
    </div></section>'''


def book_body():
    return f'''<section class="page-hero"><div class="wrap">
      {crumbs([("book.html", "Book")])}
      <p class="eyebrow">Book online</p>
      <h1>Book an MOT, service or repair</h1>
      <p class="lede">Enter your reg, choose a service and a time, then add your details. We confirm by phone or email. Times run from 9:00 to 17:00, Monday to Saturday. The garage closes at 17:30.</p>
    </div></section>
    <section class="section"><div class="wrap split">
      <div class="booking-shell">
        {booking_form()}
        <div class="booking-status" data-booking-status hidden tabindex="-1"></div>
        <noscript><p class="note">This form needs JavaScript to check the details. Call <a href="{TEL}">{PHONE}</a> or email <a href="mailto:{HOTMAIL}">{HOTMAIL}</a>.</p></noscript>
      </div>
      <div class="prose">
        <div class="note">
          <h2>What happens next</h2>
          <p>We check the details, then email the booking to {EMAIL} through FormSubmit. You can also email {HOTMAIL}, WhatsApp us, or call {PHONE}. We confirm the time before you bring the car in. The first time {EMAIL} is used, FormSubmit sends a one-time activation email. Until that link is opened, use WhatsApp, {HOTMAIL}, or call us.</p>
        </div>
        <h2>Recovery and same-day work</h2>
        <p>For 24-hour recovery, call {PHONE}. Fast response, fully insured.</p>
      </div>
    </div></section>'''


PAGES = [
    ("index.html", "City Used Cars Ltd | MOT, tyres and repairs in Park Royal", "City Used Cars Ltd, 13A Johnsons Way, Park Royal, London NW10 7PF. MOT, servicing, tyres and repairs. Mon–Sat 9:00–17:30. Call 020 8965 1190.", "home", index_body),
    ("about.html", "About City Used Cars Ltd | Park Royal", "City Used Cars Ltd, company 06170292, incorporated 19 March 2007. Director Mohamad Zarroud. Workshop at 13A Johnsons Way, NW10 7PF.", "about", about_body),
    ("services.html", "Garage services in Park Royal | City Used Cars", "MOT, servicing, tyres, brakes, clutches, accident repairs, diagnostics and recovery at City Used Cars, Park Royal.", "services", services_body),
    ("mot.html", "MOT testing in Park Royal | City Used Cars", "Call to book your MOT at City Used Cars, 13A Johnsons Way, Park Royal. Monday to Saturday, 9:00–17:30.", "services", mot_body),
    ("servicing.html", "Servicing in Park Royal | City Used Cars", "Servicing, oils and timing belts at City Used Cars Ltd, Park Royal. The work is agreed before it starts.", "services", servicing_body),
    ("tyres.html", "Tyres and wheel alignment in Park Royal | City Used Cars", "Ask City Used Cars about Avon, Continental, Cooper, Pirelli and Uniroyal tyres, by registration or by size. Wheel alignment too.", "services", tyres_body),
    ("repairs.html", "Brakes, clutches and exhausts | City Used Cars", "Brakes, clutches, gearboxes, exhausts and timing belts at City Used Cars, 13A Johnsons Way, Park Royal.", "services", repairs_body),
    ("accident-repair.html", "Accident repairs in Park Royal | City Used Cars", "Full re-spray, paintwork, stone chips, restoration and dent repairs at City Used Cars, Park Royal.", "services", accident_body),
    ("diagnostics.html", "Diagnostics and air conditioning | City Used Cars", "Diagnostics, computer checks, air conditioning and batteries at City Used Cars, Park Royal.", "services", diagnostics_body),
    ("recovery.html", "24-hour recovery | City Used Cars Park Royal", "24-hour recovery from City Used Cars in Park Royal. Fast response, fully insured. Call 020 8965 1190.", "services", recovery_body),
    ("faq.html", "FAQs | City Used Cars Ltd", "Hours, MOT, used cars and email for City Used Cars Ltd at 13A Johnsons Way, Park Royal.", "faq", faq_body),
    ("blog.html", "Advice | City Used Cars Ltd", "MOT booking, tyre sizes and 24-hour recovery from City Used Cars in Park Royal.", "blog", blog_body),
    ("contact.html", "Contact City Used Cars | 13A Johnsons Way, NW10 7PF", "Call City Used Cars on 020 8965 1190. 13A Johnsons Way, Park Royal, London NW10 7PF. Mon–Sat 9:00–17:30.", "contact", contact_body),
    ("book.html", "Book an MOT, service or repair | City Used Cars Ltd", "Book an MOT, service, tyres or repair at City Used Cars. We confirm the time by phone or email. The form does not reserve the slot until we confirm.", "book", book_body),
]


def main():
    for file, title, description, active, body in PAGES:
        html_page = layout({"file": file, "title": title, "description": description, "active": active, "body": body()})
        (ROOT / file).write_text(html_page, encoding="utf-8")
        print(file)
    urls = []
    for file, *_ in PAGES:
        loc = f"{SITE}/" if file == "index.html" else f"{SITE}/{file}"
        urls.append(f"  <url><loc>{loc}</loc></url>")
    (ROOT / "sitemap.xml").write_text(
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
        + "\n".join(urls) + "\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print("sitemap", SITE)


if __name__ == "__main__":
    main()
