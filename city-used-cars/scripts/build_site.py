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
    "image": f"{SITE}/assets/images/workshop-bay.jpg",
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
      <caption class="fine">Hours from the garage’s previous website. Today is highlighted.</caption>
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
    drawer.append('<a href="book.html">Request a visit</a>')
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
        <img src="assets/images/favicon.svg" alt="" width="42" height="42">
        <span>
          <span class="brand-name">City Used Cars</span>
          <span class="brand-tag">MOT centre · Park Royal</span>
        </span>
      </a>
      <nav class="desktop-nav" aria-label="Primary">{''.join(desktop)}</nav>
      <div class="header-actions">
        <a class="header-phone" href="{TEL}"><span>Call the garage</span><strong>{PHONE}</strong></a>
        <a class="btn btn-primary" href="book.html">Request a visit</a>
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
        <h2>City Used Cars Ltd</h2>
        <p>Motor maintenance and repair at 13A Johnsons Way, Park Royal, London NW10 7PF. Company 06170292, incorporated 19 March 2007.</p>
      </div>
      <div>
        <h2>Visit</h2>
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
        <h2>Customers</h2>
        <ul>
          <li><a href="book.html">Request a visit</a></li>
          <li><a href="faq.html">FAQs</a></li>
          <li><a href="blog.html">Advice</a></li>
          <li><a href="{MAP}">Google reviews and map</a></li>
          <li><a href="{FB}">Facebook page</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer-base">
      <p>© 2026 City Used Cars Ltd (company 06170292). Director: Mohamad Zarroud.</p>
      <p>Workshop photographs are stock images, not pictures of this premises. Sources are listed with the image notes.</p>
    </div>
  </footer>
  <div class="sticky-cta">
    <a class="btn btn-secondary" href="{TEL}">Call</a>
    <a class="btn btn-primary" href="book.html">Book</a>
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
  <meta property="og:image" content="{SITE}/assets/images/workshop-bay.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/images/favicon.svg" type="image/svg+xml">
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


def aside(service, text):
    return f'''<aside class="aside">
      <p class="eyebrow">Request</p>
      <h2>Ask for a visit</h2>
      <p>{text}</p>
      <a class="btn btn-primary" href="{book_href(service)}">Continue to the form</a>
      <a class="btn btn-secondary" href="{TEL}">Call {PHONE}</a>
      <p class="fine">Monday to Saturday, 9:00–17:30. Sunday closed. A form is a request until the garage confirms it.</p>
    </aside>'''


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
        "Where is the garage, and when is it open?",
        "<p>The workshop address published by the garage is 13A Johnsons Way, Park Royal, London NW10 7PF. On its previous website the hours were Monday to Saturday, 9:00 to 17:30, and closed on Sunday. Other directories print different hours. These pages follow the garage’s own site.</p>",
    ),
    (
        "Does the form book the car in?",
        f"<p>No. It asks for a visit. Nothing is confirmed until the garage replies. Call <a href=\"{TEL}\">{PHONE}</a> if the car needs to be seen today, or if you are asking for the 24-hour recovery service advertised on the old site.</p>",
    ),
    (
        "Can you carry out an MOT?",
        f"<p>The old website invited drivers to book an MOT, and described the test as a legal requirement for vehicles over three years old. Public directories have listed the workshop as a test centre, and one directory says the centre may be inactive. The station number is not printed here. Call <a href=\"{TEL}\">{PHONE}</a> before you travel, and you can check an expiry date on <a href=\"{GOV_MOT}\">GOV.UK</a>.</p>",
    ),
    (
        "Do you have used cars for sale?",
        "<p>Some directories describe City Used Cars as a used-car dealer. No stock list, prices, finance, part-exchange or warranty terms were found on the old website or in current sales listings. Ask what is available. There is nothing to browse on this site.</p>",
    ),
    (
        "Which jobs can I ask about?",
        "<p>The old website listed tyres, batteries, oils, brakes, timing belts, clutches, exhausts, wheel alignment, air conditioning, diagnostics, a computer check, servicing and accident repairs. Accident repairs covered a full re-spray, paintwork, stone chips, restoration and dent repairs. It also advertised 24-hour recovery as fast response and fully insured. A job log on the old site also named gearboxes.</p>",
    ),
    (
        "Will an email to info@cityusedcars.co.uk get through?",
        f"<p>That address was on the old website. The domain cityusedcars.co.uk no longer resolves, so the inbox may not receive mail. A business listing also gives <a href=\"mailto:{HOTMAIL}\">{HOTMAIL}</a>. If you need an answer, call <a href=\"{TEL}\">{PHONE}</a>.</p>",
    ),
    (
        "Who runs the company?",
        "<p>City Used Cars Ltd, company number 06170292, was incorporated on 19 March 2007. Mohamad Zarroud has been a director since that date and is the person with significant control, holding 75% or more of the shares. Companies House classifies the company as maintenance and repair of motor vehicles. The registered office on file is not the Park Royal workshop.</p>",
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
    return f'''<form data-booking-form action="mailto:{EMAIL}" method="post" enctype="text/plain" novalidate>
      <div class="error-summary" data-error-summary hidden tabindex="-1"></div>
      <div class="form-grid two">
        {field("bk-service", "service", "Service", f'<select id="bk-service" name="service" required>{options(SERVICES, "Choose a service")}</select>')}
        <div>
          <label for="bk-reg">Vehicle registration</label>
          <div class="plate"><span aria-hidden="true">GB</span>
            <input id="bk-reg" name="registration" autocomplete="off" autocapitalize="characters" spellcheck="false" required aria-describedby="err-bk-reg">
          </div>
          <p class="field-error" id="err-bk-reg" data-error-for="registration"></p>
        </div>
        {field("bk-make", "makeModel", "Make and model", '<input id="bk-make" name="makeModel" autocomplete="off" required placeholder="For example, Ford Focus">')}
        {field("bk-date", "date", "Preferred date", '<input id="bk-date" name="date" type="date" required data-visit-date>')}
        {field("bk-time", "time", "Preferred time", f'<select id="bk-time" name="time" required>{time_options()}</select>')}
        {field("bk-name", "name", "Your name", '<input id="bk-name" name="name" autocomplete="name" required>')}
        {field("bk-phone", "phone", "Phone", '<input id="bk-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required placeholder="07… or 020…">')}
        {field("bk-email", "email", "Email", '<input id="bk-email" name="email" type="email" autocomplete="email" required>')}
      </div>
      <fieldset>
        <legend>Tyre size, if you already know it</legend>
        <div class="form-grid two">
          {field("bk-width", "width", "Width", f'<select id="bk-width" name="width">{options(widths, "Width")}</select>')}
          {field("bk-profile", "profile", "Profile", f'<select id="bk-profile" name="profile">{options(profiles, "Profile")}</select>')}
          {field("bk-rim", "rim", "Rim", f'<select id="bk-rim" name="rim">{options(rims, "Rim")}</select>')}
          {field("bk-qty", "qty", "How many", f'<select id="bk-qty" name="qty">{options(["1", "2", "3", "4"], "Optional")}</select>')}
        </div>
        <p class="fine">Leave this blank if you only have the registration. A size such as 205/55 R16 is width, profile, then R and the rim.</p>
      </fieldset>
      {field("bk-notes", "notes", "Notes", '<textarea id="bk-notes" name="notes" maxlength="800" placeholder="What the car is doing, or a vehicle you want to ask about."></textarea>')}
      <div class="hp"><label for="bk-company">Company website</label><input id="bk-company" name="company" tabindex="-1" autocomplete="off"></div>
      <button class="btn btn-primary" type="submit">Send request</button>
      <p class="fine">Sending this asks the garage to contact you. It does not reserve a time.</p>
    </form>'''


def index_body():
    cards = [
        ("mot.html", "assets/images/mot-lift.jpg", "A car raised on a workshop lift", 1400, 1052, "MOT testing", "The old site invited drivers to book an MOT. Call first: one directory says the test centre may be inactive."),
        ("servicing.html", "assets/images/servicing.jpg", "A technician checking engine oil", 1400, 933, "Servicing", "Servicing, oils and timing belts were on the garage’s own list of work."),
        ("tyres.html", "assets/images/tyre-changer.jpg", "A tyre being mounted on a wheel machine", 1400, 933, "Tyres", "Avon, Continental, Cooper, Pirelli and Uniroyal have been offered. Ask what can be fitted now."),
        ("tyres.html", "assets/images/wheel-alignment.jpg", "A technician fitting wheel-alignment equipment", 1200, 968, "Wheel alignment", "Wheel alignment was listed with the other workshop jobs on the previous website."),
        ("accident-repair.html", "assets/images/bodywork.jpg", "A technician working on a raised car with panel damage", 1400, 933, "Accident repairs", "Full re-spray, paintwork, stone chips, restoration and dent repairs."),
        ("repairs.html", "assets/images/under-car.jpg", "A technician inspecting brakes under a raised car", 1400, 933, "Brakes and clutches", "Brakes, clutches, exhausts, timing belts and gearboxes."),
        ("diagnostics.html", "assets/images/electrics.jpg", "A technician holding a relay beside a fuse box", 1400, 933, "Diagnostics", "Vehicle diagnostics, a computer check, air conditioning and batteries."),
        ("recovery.html", "assets/images/workshop-bay.jpg", "A workshop with vehicle lifts and service ramps", 1400, 706, "24-hour recovery", "Advertised as 24-hour recovery, fast response and fully insured. Call the garage."),
    ]
    card_html = []
    for href, src, alt, w, h, title, text in cards:
        card_html.append(f'''<article class="card">{img(src, alt, w, h)}<div>
            <h3>{title}</h3><p>{text}</p>
            <a href="{href}">Read about {e(title.lower())} <span aria-hidden="true">→</span></a>
          </div></article>''')
    return f'''<section class="hero">
      <div class="hero-copy"><div class="hero-copy-inner">
        <p class="eyebrow">Park Royal · Johnsons Way</p>
        <h1>Motor repairs in Park Royal.</h1>
        <p class="lede">City Used Cars Ltd is a repair garage at 13A Johnsons Way, London NW10 7PF. MOT, servicing, tyres and repairs. Open Monday to Saturday, 9:00–17:30.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="book.html">Request a visit</a>
          <a class="btn btn-secondary" href="{TEL}">Call {PHONE}</a>
        </div>
        <ul class="chips">
          <li>MOT, servicing and tyres</li>
          <li>Accident repairs</li>
          <li>24-hour recovery advertised</li>
          <li>Incorporated in 2007</li>
        </ul>
      </div></div>
      <div class="hero-photo">
        {img("assets/images/workshop-bay.jpg", "A bright vehicle workshop with cars on ramps and a two-post lift", 1400, 706, eager=True)}
        <p class="photo-caption">Workshop photograph, not the Johnsons Way premises</p>
      </div>
    </section>
    <div class="wrap">
      <form class="quick-book" action="book.html" method="get">
        <h2>Start a request</h2>
        <p class="fine">Choose the job and add the registration. You will add your name and a time on the next page. The garage confirms by phone or email.</p>
        <div class="quick-grid">
          <label>Service<select name="service">{options(SERVICES, "Choose a service")}</select></label>
          <div>
            <label for="quick-reg">Registration</label>
            <div class="plate"><span aria-hidden="true">GB</span>
              <input id="quick-reg" name="reg" autocapitalize="characters" autocomplete="off" placeholder="AB12 CDE">
            </div>
          </div>
          <label>Preferred date<input name="date" type="date" data-visit-date></label>
          <button class="btn btn-primary" type="submit">Continue</button>
        </div>
      </form>
    </div>
    <section class="section"><div class="wrap"><div class="trust">
      <article><strong>2007</strong><span>Incorporated 19 March</span></article>
      <article><strong>NW10</strong><span>13A Johnsons Way, Park Royal</span></article>
      <article><strong>9:00–17:30</strong><span>Monday to Saturday. Sunday closed</span></article>
      <article><strong>24hr</strong><span>Recovery, as advertised on the old site</span></article>
    </div></div></section>
    <section class="section" style="padding-top:0"><div class="wrap">
      <div class="section-head">
        <p class="eyebrow">The work</p>
        <h2>What the garage has advertised</h2>
        <p>The previous website was a workshop site: MOT, tyres, servicing and repairs. Despite the company name, it did not publish a used-car stock list. Ask if you want to know whether a vehicle is available.</p>
      </div>
      <div class="cards">{''.join(card_html)}</div>
    </div></section>
    <section class="section band"><div class="wrap band-grid">
      <div>
        <p class="eyebrow">Tyres</p>
        <h2>Ask by registration or by size</h2>
        <p>The old shop named Avon, Continental, Cooper, Pirelli and Uniroyal. This site cannot show live stock or prices. Send the registration or the sidewall size and the garage can say what it can fit.</p>
        <ul class="check-list">
          <li>Width, profile and rim, such as 205/55 R16</li>
          <li>Wheel alignment was on the same service list</li>
          <li>Availability is confirmed when the garage replies</li>
        </ul>
        <div class="btn-row" style="margin-top:1rem"><a class="btn btn-light" href="tyres.html">Open the tyre section</a></div>
      </div>
      <div class="tyre-photos">
        {img("assets/images/tyre-fitting.jpg", "A technician fitting a wheel and tyre", 1200, 800)}
        {img("assets/images/tyre-wheel.jpg", "A car tyre fitted to an alloy wheel", 1400, 788)}
        {img("assets/images/tyre-pressure.jpg", "A technician inflating a car tyre", 1400, 874)}
      </div>
    </div></section>
    <section class="section"><div class="wrap split">
      <div class="frame">{img("assets/images/workshop-bay.jpg", "Interior of a vehicle workshop with lifts and ramps", 1400, 706)}</div>
      <div class="prose">
        <p class="eyebrow">The company</p>
        <h2>City Used Cars Ltd</h2>
        <p>The company was incorporated on 19 March 2007, number 06170292. Mohamad Zarroud has been a director since that day. Companies House records the business as maintenance and repair of motor vehicles, not as a sales-only dealer.</p>
        <p>Customers should come to 13A Johnsons Way, Park Royal, NW10 7PF. The registered office filed at Companies House is a different address, and it is not the workshop.</p>
        <p>There is no company-written “about us” text beyond the old website. These pages repeat only what that site and the public record say.</p>
        <a class="btn btn-secondary" href="about.html">Company details</a>
      </div>
    </div></section>
    <section class="section" style="background:var(--paper)"><div class="wrap split">
      <div class="prose">
        <p class="eyebrow">Google</p>
        <h2>Read the reviews on Google</h2>
        <p>This site does not repeat review text or a star rating. Customers’ comments are on Google, and they are the place to read them.</p>
        <a class="btn btn-primary" href="{MAP}">Open Google reviews</a>
      </div>
      <div class="aside">
        <h2>13A Johnsons Way</h2>
        <p>Park Royal, London NW10 7PF.</p>
        {hours_table()}
        <a class="btn btn-secondary" href="contact.html">Map and contact</a>
      </div>
    </div></section>
    <section class="section"><div class="wrap">
      <div class="section-head">
        <p class="eyebrow">How a request works</p>
        <h2>Ask, then wait for a reply</h2>
        <p>There is no automatic diary. The form sends a request. The visit is agreed when the garage confirms it.</p>
      </div>
      <div class="steps">
        <article><span>01</span><h3>Name the job</h3><p>Choose MOT, servicing, tyres, repairs, recovery, or ask about a vehicle.</p></article>
        <article><span>02</span><h3>Add the registration</h3><p>Include the make and model, and a Monday-to-Saturday time between 9:00 and 17:00.</p></article>
        <article><span>03</span><h3>We try to deliver it</h3><p>The page emails info@cityusedcars.co.uk, and also offers WhatsApp, Hotmail and a phone call.</p></article>
        <article><span>04</span><h3>Wait for confirmation</h3><p>Do not set off until the garage has agreed the time. Call if the matter is urgent.</p></article>
      </div>
    </div></section>
    <section class="section" style="background:var(--paper)"><div class="wrap">
      <div class="section-head"><p class="eyebrow">Questions</p><h2>Before you send a request</h2></div>
      {faq_items(FAQ[:4], open_first=True)}
      <p style="margin-top:1rem"><a href="faq.html">All questions</a></p>
    </div></section>'''


def about_body():
    return page_hero(
        crumbs([("about.html", "About")]),
        "Company 06170292",
        "City Used Cars Ltd",
        "A Park Royal workshop incorporated on 19 March 2007. The public record describes motor repair, not a published used-car stock list.",
        "assets/images/workshop-bay.jpg",
        "A vehicle workshop with lifts, used here as a stock photograph",
        1400, 706,
        f'<div class="btn-row"><a class="btn btn-primary" href="book.html">Request a visit</a><a class="btn btn-secondary" href="contact.html">Contact</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What the records say</h2>
      <p>City Used Cars Ltd is an active private limited company, number 06170292, incorporated on 19 March 2007. Mohamad Zarroud was appointed director that day and remains a director. He is also the person with significant control, with 75% or more of the shares. A Companies House filing uses the spelling Mohamed as well; the officer record uses Mohamad Zarroud.</p>
      <p>The nature of the business on Companies House is SIC 45200, maintenance and repair of motor vehicles. That matches the old website, which was about MOT tests, tyres, servicing, repairs and recovery. It did not list cars for sale, finance, part-exchange or a warranty scheme.</p>
      <h2>Where to go</h2>
      <p>The address for the workshop, on the old site and in the garage’s listings, is 13A Johnsons Way, Park Royal, London NW10 7PF. Some MOT directories write Johnson Way and mention Coronation Road. The registered office has since moved and is no longer the workshop. Do not use the registered office as a place to bring a car. It is filed at Companies House.</p>
      <h2>Used cars</h2>
      <p>Directories still categorise the business as a used-car dealer, which is how the company is named. No current stock, makes or prices were found, including on the archived website. If you want to know whether a vehicle is available, call or choose “Ask about a vehicle” on the form. There is no list to browse, and no prices are published here.</p>
      <h2>Hours</h2>
      <p>The garage’s own website said Monday to Saturday, 9:00–17:30, Sunday closed. Other listings disagree, including weekday evenings or a shorter Saturday. Until the garage says otherwise, this site uses the hours they published themselves.</p>
    </div>
    {aside("Repairs", "Tell us the registration and the job. If you are asking about a vehicle for sale, say so in the notes.")}
    </div></section>'''


def services_body():
    blocks = [
        ("mot.html", "MOT", "Booked from the old homepage. Call to confirm a test can be done. One directory says the centre may be inactive."),
        ("servicing.html", "Servicing", "Servicing, car oils and timing belts, from the garage’s own service list."),
        ("tyres.html", "Tyres and alignment", "Tyre brands they have offered, plus wheel alignment. No live prices."),
        ("repairs.html", "Mechanical repairs", "Brakes, clutches, gearboxes, exhausts and timing belts."),
        ("accident-repair.html", "Accident repairs", "Full re-spray, paintwork, stone chips, restoration and dent repairs."),
        ("diagnostics.html", "Diagnostics", "Diagnostics, a computer check, air conditioning and batteries."),
        ("recovery.html", "24-hour recovery", "Advertised as fast response and fully insured. Telephone only."),
    ]
    items = "".join(
        f'<article class="card"><div><h3>{title}</h3><p>{text}</p><a href="{href}">More on {e(title.lower())}</a></div></article>'
        for href, title, text in blocks
    )
    return page_hero(
        crumbs([("services.html", "Services")]),
        "From the old website",
        "Garage services in Park Royal",
        "Every job below is one the garage or a public record has named. Nothing here is a price, and nothing is added because a typical garage might offer it.",
        "assets/images/engine-bay.jpg",
        "An open car engine bay",
        857, 1200,
    ) + f'<section class="section"><div class="wrap"><div class="cards">{items}</div></div></section>'


def mot_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("mot.html", "MOT")]),
        "Call before you travel",
        "MOT testing",
        "The previous homepage said: book your MOT today. The test was described as a legal requirement for vehicles over three years old, to check minimum safety requirements.",
        "assets/images/mot-lift.jpg",
        "A car raised on a scissor lift in a workshop",
        1400, 1052,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("MOT")}">Request an MOT</a><a class="btn btn-secondary" href="{TEL}">Call {PHONE}</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What the garage published</h2>
      <p>The old site led with MOT booking, and linked drivers to the GOV.UK vehicle enquiry to check an expiry date. You can still do that yourself on <a href="{GOV_MOT}">GOV.UK</a>. An MOT checks that a vehicle meets the minimum legal standard on the day of the test. It is not a service.</p>
      <h2>Confirm the test centre first</h2>
      <p>MOT directories have listed City Used Cars as a testing station. One of those directories says the test centre appears to be inactive. Because of that, this site does not print a station number and does not promise that a test can be carried out on a given day. Call {PHONE} and ask before you bring the car.</p>
      <p>If a test is available, use the form to ask for a Monday-to-Saturday time. The request is not a booking until the garage confirms it.</p>
    </div>
    {aside("MOT", "Add the registration. Say in the notes if you have already checked the expiry date.")}
    </div></section>'''


def servicing_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("servicing.html", "Servicing")]),
        "Servicing, oils and belts",
        "Servicing",
        "Servicing was on the garage’s own list, together with car oils and timing belts. The old service cards did not describe what a service includes.",
        "assets/images/servicing.jpg",
        "A technician checking oil with the bonnet open",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Servicing")}">Request a service</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What we can say</h2>
      <p>The previous website named servicing, car oils and timing belts. A staff job log on that site also used the words servicing, oil and cambelts. Directories add general repair and car maintenance. None of those sources sets out an interim, full or major menu, so this site does not invent one.</p>
      <p>Tell the garage the registration, the approximate mileage, and when the car was last looked at. Mention a timing belt if you have been told one is due. The work should be agreed before it starts.</p>
      <p>Oils are listed as their own line. Ask which oil the car needs rather than assuming a brand. No oil brands were published.</p>
    </div>
    {aside("Servicing", "Mileage and any timing-belt advice you have already been given are useful in the notes.")}
    </div></section>'''


def tyres_body():
    widths = [str(n) for n in range(145, 326, 10)]
    profiles = [str(n) for n in range(25, 86, 5)]
    rims = [str(n) for n in range(13, 23)]
    return page_hero(
        crumbs([("services.html", "Services"), ("tyres.html", "Tyres")]),
        "Avon, Continental, Cooper, Pirelli, Uniroyal",
        "Tyres and wheel alignment",
        "The old website had a tyre shop and a wheel-alignment service. This page asks the garage what it can fit. It does not sell tyres online.",
        "assets/images/tyre-changer.jpg",
        "A car tyre on a tyre-changing machine",
        1400, 933,
    ) + f'''<section class="section"><div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Tyre search</p>
        <h2>Registration or sidewall size</h2>
        <p>There is no live lookup and no price. Send the registration or the size and the garage replies with what it can do.</p>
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
          <button class="btn btn-primary" type="submit" style="margin-top:0.8rem">Request a tyre quote</button>
        </form>
        <form id="find-size" role="tabpanel" aria-labelledby="tab-size" action="book.html" method="get" hidden>
          <input type="hidden" name="service" value="Tyres">
          <div class="form-grid two">
            <label>Width<select name="width" required>{options(widths, "Width (mm)")}</select></label>
            <label>Profile<select name="profile" required>{options(profiles, "Profile")}</select></label>
            <label>Rim<select name="rim" required>{options(rims, "Rim (inches)")}</select></label>
            <label>How many<select name="qty">{options(["1", "2", "3", "4"], "Optional")}</select></label>
          </div>
          <button class="btn btn-primary" type="submit" style="margin-top:0.8rem">Request these tyres</button>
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
        <h2>Brands the old shop named</h2>
        <p>The pages that were archived named Avon, Continental, Cooper, Pirelli and Uniroyal, and showed product ranges such as Cooper Discoverer and Pirelli P Zero. One archived product page, for a Cooper Discoverer ATT, was marked out of stock at the time it was saved. Treat every size as something to confirm, not as an item you can buy from this website.</p>
        <p>The homepage of that site also displayed other tyre-brand logos, including Bridgestone, Firestone, Goodyear, Hankook, Marshal, Michelin and Yokohama. Logos on a page are not the same as stock in the rack today.</p>
        <h2>Alignment</h2>
        <p>Wheel alignment was a separate line in the service list. Add it in the notes if you want it asked about with the tyres.</p>
      </div>
    </div></section>'''


def repairs_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("repairs.html", "Repairs")]),
        "Brakes, clutches, exhausts",
        "Mechanical repairs",
        "The garage listed brakes, clutches, exhausts and timing belts. Its own job log also named gearboxes.",
        "assets/images/gearbox.jpg",
        "A technician working on a gearbox on a stand",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Repairs")}">Request a repair</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Named on the old site</h2>
      <ul class="check-list">
        <li>Brakes</li>
        <li>Clutches</li>
        <li>Exhausts</li>
        <li>Timing belts, also written as cambelts on the staff log</li>
        <li>Gearboxes, from that same job log</li>
      </ul>
      <p>No labour times or parts prices were published. Describe the symptom: a pull, a slipping clutch, a blowing exhaust, a noise, or a belt you have been advised to change. Say whether the car can still be driven. If it cannot, call {PHONE} rather than driving it in.</p>
      <p>The form has separate choices for brakes, clutch, gearbox, exhaust and timing belt if you already know which one you are asking about.</p>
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
        "The old site said the team would take on individual repair needs, and listed the bodywork it advertised.",
        "assets/images/bodywork.jpg",
        "A technician working beneath a raised car with damaged front bodywork",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Accident repairs")}">Request an estimate</a><a class="btn btn-secondary" href="{TEL}">Call {PHONE}</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>The list they published</h2>
      <ul class="check-list">
        <li>Full re-spray</li>
        <li>Paintwork repair</li>
        <li>Stone chip repairs</li>
        <li>Restoration</li>
        <li>Dent repairs</li>
      </ul>
      <p>The page also said the garage could offer a high standard of workmanship, and described the team as friendly, professional and trustworthy. It did not publish prices, and it did not describe an insurance-approved repair scheme. Ask for an estimate and wait until the work is agreed.</p>
      <p>You can note the damage on the form. Photographs are not uploaded here. If you need to show the car, call and ask how to send pictures, or bring it to Johnsons Way during opening hours.</p>
    </div>
    {aside("Accident repairs", "Describe the panels in the notes. The estimate is agreed with you, not taken from this website.")}
    </div></section>'''


def diagnostics_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("diagnostics.html", "Diagnostics")]),
        "Diagnostics and air conditioning",
        "Diagnostics, batteries and air conditioning",
        "The service list named vehicle diagnostics, a computer check, air conditioning, car batteries and oils.",
        "assets/images/electrics.jpg",
        "A car fuse box with a relay being held beside it",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Diagnostics")}">Request a check</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What was listed</h2>
      <p>Two lines sat next to each other on the old site: vehicle diagnostic, and computer check. Air conditioning, car battery and car oils were separate lines. No equipment brands or menu prices were given, so none are repeated here.</p>
      <p>If a warning lamp is on, say which one and whether the car still drives normally. A red lamp, or brakes that feel wrong, is a reason to call {PHONE} before you continue driving. The form is for arranging a look at the car, not for remote diagnosis.</p>
      <p>Air conditioning was named but not described. Ask whether a regas or a leak check is what you need, and let the garage say which applies.</p>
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
        "Those are the words on the old website, next to a call button. Recovery is arranged by telephone.",
        "assets/images/workshop-bay.jpg",
        "A workshop interior. The garage’s old site showed a recovery truck; this is a stock workshop photograph",
        1400, 706,
        f'<div class="btn-row"><a class="btn btn-primary" href="{TEL}">Call {PHONE}</a><a class="btn btn-secondary" href="{book_href("Recovery")}">Send a request as well</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Call if the car is stuck</h2>
      <p>The previous site advertised 24-hour recovery, and described it as fast response and fully insured. It did not publish a second phone number, a coverage area, or a price. The number to call is {PHONE}.</p>
      <p>The form can record a recovery request, including where the car is, but it is not a dispatch system. If you are at the roadside, phone. Do not wait on an email. The address info@cityusedcars.co.uk may not receive mail, because cityusedcars.co.uk no longer resolves.</p>
      <p>The old page showed a picture of a recovery truck. That picture is not reused here. The photograph on this page is a stock workshop scene, so it is not their truck and not their building.</p>
    </div>
    {aside("Recovery", "Put the location and what happened in the notes, and call as well if you need someone now.")}
    </div></section>'''


def faq_body():
    return page_hero(
        crumbs([("faq.html", "FAQs")]),
        "From the public record",
        "Questions",
        "Hours, MOTs, used cars, and how a request is sent. If you need a person, call the garage.",
        "assets/images/mot-lift.jpg",
        "A car on a workshop lift",
        1400, 1052,
    ) + f'''<section class="section"><div class="wrap" style="max-width:48rem">
      {faq_items(FAQ, open_first=True)}
      <p style="margin-top:1.5rem"><a class="btn btn-primary" href="book.html">Request a visit</a></p>
    </div></section>'''


def blog_body():
    return page_hero(
        crumbs([("blog.html", "Advice")]),
        "Only what is already public",
        "Before you contact the garage",
        "Three notes based on the old website and the way a request is sent. They are not a new set of garage policies.",
        "assets/images/tyre-wheel.jpg",
        "Close view of a car tyre and wheel",
        1400, 788,
    ) + f'''<section class="section"><div class="wrap prose" style="max-width:46rem">
      <article class="article" id="mot">
        <p class="eyebrow">MOT</p>
        <h2>The MOT, as the old site described it</h2>
        <p>The homepage said MOT testing is a legal requirement for vehicles over three years old, so that a car meets minimum safety requirements. You can check a date on <a href="{GOV_MOT}">GOV.UK</a>. Because one directory says this test centre may be inactive, call {PHONE} before you travel.</p>
        <p><a href="mot.html">MOT page</a></p>
      </article>
      <article class="article" id="tyres">
        <p class="eyebrow">Tyres</p>
        <h2>Reading a tyre size</h2>
        <p>The sidewall carries the size as three marks. 205 is the width in millimetres, 55 is the profile as a percentage of that width, and R16 is a 16-inch rim. The old shop sold named brands, but an archived product page was already out of stock when it was saved. Send the size or the registration and wait for a reply. Do not assume a tyre is on the shelf.</p>
        <p><a href="tyres.html">Tyre search</a></p>
      </article>
      <article class="article" id="recovery">
        <p class="eyebrow">Recovery</p>
        <h2>If you need the recovery service</h2>
        <p>The site advertised 24-hour recovery, fast response, fully insured, and asked people to call. Use {PHONE}. The web form is a message, not a truck on the way. Email to info@cityusedcars.co.uk may fail because the domain no longer resolves.</p>
        <p><a href="recovery.html">Recovery page</a></p>
      </article>
    </div></section>'''


def contact_body():
    return page_hero(
        crumbs([("contact.html", "Contact")]),
        "NW10 7PF",
        "Call or visit",
        "13A Johnsons Way, Park Royal. Monday to Saturday, 9:00–17:30. Sunday closed.",
        "assets/images/workshop-bay.jpg",
        "Stock photograph of a workshop interior, not the Johnsons Way building",
        1400, 706,
    ) + f'''<section class="section"><div class="wrap visit-grid">
      <div class="prose">
        <h2>Telephone</h2>
        <p><a href="{TEL}">{PHONE}</a></p>
        <h2>Email</h2>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a> was the address on the old website. The domain cityusedcars.co.uk does not resolve now, so messages to that address may never arrive. A business listing also publishes <a href="mailto:{HOTMAIL}">{HOTMAIL}</a>. Call if you need to be sure someone has the message.</p>
        <h2>Hours</h2>
        {hours_table()}
        <p>These hours are the ones on the garage’s own former website. Other directories print different times.</p>
        <a class="btn btn-primary" href="book.html">Request a visit</a>
        <h2>Map</h2>
        <p>The pin is a search for 13A Johnsons Way, Park Royal, London NW10 7PF. The registered office is not shown, because it is not where cars are brought.</p>
        <p><a href="{MAP}">Open the same search on Google</a>, where reviews are posted. This site does not copy those reviews.</p>
        <p><a href="{FB}">The Facebook page listed for the business</a></p>
      </div>
      <iframe class="map" title="Map search for City Used Cars Ltd, 13A Johnsons Way, Park Royal, London NW10 7PF" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=13A%20Johnsons%20Way%2C%20Park%20Royal%2C%20London%20NW10%207PF&amp;z=16&amp;output=embed"></iframe>
    </div></section>'''


def book_body():
    return f'''<section class="page-hero"><div class="wrap">
      {crumbs([("book.html", "Request")])}
      <p class="eyebrow">Not a confirmed booking</p>
      <h1>Request MOT, servicing, tyres or repairs</h1>
      <p class="lede">Send the details and wait for the garage to agree a time. Preferred times run from 9:00 to 17:00, Monday to Saturday. The garage’s published close is 17:30.</p>
    </div></section>
    <section class="section"><div class="wrap split">
      <div class="booking-shell">
        {booking_form()}
        <div class="booking-status" data-booking-status hidden tabindex="-1"></div>
        <noscript><p class="note">This form needs JavaScript to check the details. Call <a href="{TEL}">{PHONE}</a> or email <a href="mailto:{HOTMAIL}">{HOTMAIL}</a>.</p></noscript>
      </div>
      <div class="prose">
        <div class="note">
          <h2>What happens when you send it</h2>
          <p>After the checks in your browser, the page tries to email {EMAIL} through FormSubmit. No password is stored here. The first time that address is used, FormSubmit sends a one-time activation email. Until someone opens it, automatic delivery will not start.</p>
          <p>There is a second problem. cityusedcars.co.uk no longer resolves, so even an activated form may not reach a working inbox. The page therefore always offers WhatsApp, an email to {EMAIL}, an email to {HOTMAIL}, and a call to {PHONE}. You still press send on WhatsApp or in your email app.</p>
          <p>A request is not a booking. Do not bring the car until the garage has confirmed.</p>
        </div>
        <h2>Recovery and same-day work</h2>
        <p>Call {PHONE}. The old site advertised 24-hour recovery. The form is the slower route.</p>
      </div>
    </div></section>'''


PAGES = [
    ("index.html", "City Used Cars Ltd | MOT, tyres and repairs in Park Royal", "City Used Cars Ltd, 13A Johnsons Way, Park Royal, London NW10 7PF. MOT, servicing, tyres and repairs. Mon–Sat 9:00–17:30. Call 020 8965 1190.", "home", index_body),
    ("about.html", "About City Used Cars Ltd | Park Royal", "City Used Cars Ltd, company 06170292, incorporated 19 March 2007. Director Mohamad Zarroud. Workshop at 13A Johnsons Way, NW10 7PF.", "about", about_body),
    ("services.html", "Garage services in Park Royal | City Used Cars", "MOT, servicing, tyres, brakes, clutches, accident repairs, diagnostics and recovery at City Used Cars, Park Royal.", "services", services_body),
    ("mot.html", "MOT testing in Park Royal | City Used Cars", "Request an MOT at City Used Cars, 13A Johnsons Way. Call first: a directory says the test centre may be inactive.", "services", mot_body),
    ("servicing.html", "Servicing in Park Royal | City Used Cars", "Servicing, oils and timing belts at City Used Cars Ltd, Park Royal. The work is agreed before it starts.", "services", servicing_body),
    ("tyres.html", "Tyres and wheel alignment in Park Royal | City Used Cars", "Ask City Used Cars about Avon, Continental, Cooper, Pirelli and Uniroyal tyres, by registration or by size. Wheel alignment too.", "services", tyres_body),
    ("repairs.html", "Brakes, clutches and exhausts | City Used Cars", "Brakes, clutches, gearboxes, exhausts and timing belts at City Used Cars, 13A Johnsons Way, Park Royal.", "services", repairs_body),
    ("accident-repair.html", "Accident repairs in Park Royal | City Used Cars", "Full re-spray, paintwork, stone chips, restoration and dent repairs at City Used Cars, Park Royal.", "services", accident_body),
    ("diagnostics.html", "Diagnostics and air conditioning | City Used Cars", "Diagnostics, computer checks, air conditioning and batteries at City Used Cars, Park Royal.", "services", diagnostics_body),
    ("recovery.html", "24-hour recovery | City Used Cars Park Royal", "City Used Cars advertised 24-hour recovery, fast response and fully insured. Call 020 8965 1190.", "services", recovery_body),
    ("faq.html", "FAQs | City Used Cars Ltd", "Hours, MOT, used cars and email for City Used Cars Ltd at 13A Johnsons Way, Park Royal.", "faq", faq_body),
    ("blog.html", "Advice | City Used Cars Ltd", "Notes on MOTs, tyre sizes and recovery for City Used Cars in Park Royal, taken from the garage’s published information.", "blog", blog_body),
    ("contact.html", "Contact City Used Cars | 13A Johnsons Way, NW10 7PF", "Call City Used Cars on 020 8965 1190. 13A Johnsons Way, Park Royal, London NW10 7PF. Mon–Sat 9:00–17:30.", "contact", contact_body),
    ("book.html", "Request a visit | City Used Cars Ltd", "Request an MOT, service, tyres or repair at City Used Cars. The form does not confirm the appointment.", "book", book_body),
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
