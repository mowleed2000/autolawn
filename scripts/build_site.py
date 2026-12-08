#!/usr/bin/env python3
"""Generate the static Woodlawn Auto Centre site for GitHub Pages."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://mowleed2000.github.io/autolawn"
PHONE = "020 8894 1951"
PHONE_B = "020 8894 1953"
TEL = "tel:+442088941951"
TEL_B = "tel:+442088941953"
EMAIL = "info@woodlawnautocentre.com"
WA = "https://wa.me/442088941951"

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
    ("accident-repair.html", "Bodywork and spraying"),
    ("clutch.html", "Clutches and gearboxes"),
    ("engine.html", "Brakes and diagnostics"),
]

SERVICES = [
    "MOT",
    "Servicing",
    "Tyres",
    "Repairs",
    "MOT and service",
    "Bodywork and spraying",
    "Clutch and gearbox",
    "Brakes and diagnostics",
]

REVIEWS = [
    (
        "These brothers at Woodlawn Auto Centre are amazing. I've been using their services for MOT and basic servicing for my VW Golf 1.4 TSI for the last couple of years and I must say they do great honest work and they don't rip you off. I hope to continue using their centre in future and would recommend it to anyone. Many thanks to all at WAC.",
        "M Ali",
        "Google Local Guide (66 reviews) · VW Golf MOT and servicing",
    ),
    (
        "I found them very supportive and willing to help even though my car issue wasn't related to them, as my car was located faraway from their garage and needed to be towed at the moment I had messed with the Toyota Aygo oil filter. The young guy politely listened to my issues and talked to the boss who knew I needed someone's help, and soon someone (Arash) who was a mobile mechanic attended and perfectly finished the job with a very good cost.",
        "Farman O.F",
        "Google Local Guide (173 reviews) · Emergency mechanical support",
    ),
    (
        "I use them all the time. Good quality work for good prices. You'll not find a place locally that can beat them on tyres too, plus have them in stock ready to replace while you wait.",
        "Andrew Wolsoncroft",
        "Local Guide (21 reviews) · Regular customer and tyres",
    ),
    (
        "Reasonable price. Going to them for many years. Polite helpful professional service. Mr. Shah and his Team are doing wonderful caring community service.",
        "Muhammed Rahman",
        "Local Guide (26 reviews) · Long-term customer",
    ),
    (
        "Recommend 100%. I had a great experience at this repair shop! The service was quick, professional, and of high quality. The staff were friendly, and the prices were very reasonable. Highly recommended!",
        "Bahram Rasti",
        "Google review · Vehicle repair",
    ),
    (
        "Excellent service, extremely kind people very helpful and top mechanics.",
        "Hafiz Fazli",
        "Google review",
    ),
]


def e(value):
    return html.escape(str(value), quote=True)


def img(src, alt, width, height, eager=False):
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<img src="{src}" alt="{e(alt)}" width="{width}" height="{height}" {loading} decoding="async">'
    )


def options(items, placeholder):
    html_options = [f'<option value="">{e(placeholder)}</option>']
    for item in items:
        html_options.append(f'<option value="{e(item)}">{e(item)}</option>')
    return "\n".join(html_options)


def service_options():
    return options(SERVICES, "Choose a service")


def time_options():
    times = []
    for mins in range(9 * 60, 17 * 60 + 31, 30):
        times.append(f"{mins // 60:02d}:{mins % 60:02d}")
    return options(times, "Choose a time")


def book_href(service):
    return "book.html?service=" + service.replace(" ", "+")


SCHEMA = {
    "@context": "https://schema.org",
    "@type": ["AutoRepair", "LocalBusiness"],
    "name": "Woodlawn Auto Centre",
    "image": f"{SITE}/assets/images/workshop-exterior.webp",
    "@id": f"{SITE}/#garage",
    "url": f"{SITE}/",
    "telephone": "+442088941951",
    "email": EMAIL,
    "foundingDate": "2015",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "644 Hanworth Rd",
        "addressLocality": "Hounslow",
        "addressRegion": "Greater London",
        "postalCode": "TW4 5NP",
        "addressCountry": "GB",
    },
    "geo": {
        "@type": "GeoCoordinates",
        "latitude": 51.450685,
        "longitude": -0.378448,
    },
    "hasMap": "https://www.google.com/maps/search/?api=1&query=Woodlawn+Auto+Centre+644+Hanworth+Road+Hounslow+TW4+5NP",
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "09:00",
            "closes": "18:00",
        }
    ],
    "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": "4.4",
        "reviewCount": 213,
        "bestRating": "5",
        "worstRating": "1",
    },
    "areaServed": [
        {"@type": "Place", "name": "Hounslow"},
        {"@type": "Place", "name": "Whitton"},
        {"@type": "Place", "name": "Feltham"},
    ],
    "identifier": "DVSA MOT testing station 18611",
    "contactPoint": [
        {"@type": "ContactPoint", "telephone": "+442088941951", "contactType": "customer service", "areaServed": "GB", "availableLanguage": "English"},
        {"@type": "ContactPoint", "telephone": "+442088941953", "contactType": "customer service", "areaServed": "GB", "availableLanguage": "English"},
    ],
}


def chrome(active):
    desktop = []
    for href, label, key in NAV:
        if key == "services":
            current = ' class="menu is-current"' if active == "services" else ' class="menu"'
            links = "\n".join(
                f'<a href="{href_}">{e(text)}</a>' for href_, text in SERVICE_LINKS
            )
            desktop.append(
                f'''<div{current}>
            <button class="menu-button" type="button" aria-expanded="false" aria-controls="services-menu">Services</button>
            <div id="services-menu" class="menu-panel" hidden>
              <nav aria-label="Services">{links}</nav>
            </div>
          </div>'''
            )
        else:
            current = ' aria-current="page"' if active == key else ""
            desktop.append(f'<a href="{href}"{current}>{e(label)}</a>')

    drawer_links = []
    for href, label, key in NAV:
        if key == "services":
            drawer_links.append('<p class="drawer-label">Services</p>')
            for href_, text in SERVICE_LINKS:
                drawer_links.append(f'<a class="drawer-sub" href="{href_}">{e(text)}</a>')
        else:
            drawer_links.append(f'<a href="{href}">{e(label)}</a>')
    drawer_links.append(f'<a href="{TEL}">Call {PHONE}</a>')
    drawer_links.append(f'<a href="book.html">Book now</a>')

    return f'''<a class="skip" href="#main">Skip to content</a>
  <div class="topbar">
    <div class="wrap topbar-inner">
      <p>644 Hanworth Rd, Hounslow TW4 5NP</p>
      <p>Mon–Sat 09:00–18:00 · Sunday closed</p>
      <p class="topbar-links">
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="{TEL}">{PHONE}</a>
        <a href="{TEL_B}">{PHONE_B}</a>
      </p>
    </div>
  </div>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="index.html">
        <img src="assets/images/favicon.svg" alt="" width="42" height="42">
        <span>
          <span class="brand-name">Woodlawn</span>
          <span class="brand-tag">Auto Centre · Hounslow</span>
        </span>
      </a>
      <nav class="desktop-nav" aria-label="Primary">
        {''.join(desktop)}
      </nav>
      <div class="header-actions">
        <a class="header-phone" href="{TEL}">
          <span>Call us</span>
          <strong>{PHONE}</strong>
        </a>
        <a class="btn btn-primary" href="book.html">Book now</a>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu"><i></i></button>
      </div>
    </div>
  </header>
  <div id="mobile-nav" class="drawer" hidden>
    <nav aria-label="Mobile">
      {''.join(drawer_links)}
    </nav>
  </div>'''


def footer():
    service_items = "\n".join(f'<li><a href="{href}">{e(label)}</a></li>' for href, label in SERVICE_LINKS)
    return f'''<footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <h2>Woodlawn Auto Centre</h2>
        <p>Family-run MOT station and repair garage at 644 Hanworth Road, Hounslow. DVSA testing station 18611. Rated 4.4 from 213+ Google reviews.</p>
      </div>
      <div>
        <h2>Find us</h2>
        <ul>
          <li>644 Hanworth Rd, Hounslow TW4 5NP</li>
          <li><a href="{TEL}">{PHONE}</a></li>
          <li><a href="{TEL_B}">{PHONE_B}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Mon–Sat 09:00–18:00</li>
          <li>Sunday closed</li>
        </ul>
      </div>
      <div>
        <h2>Services</h2>
        <ul>{service_items}</ul>
      </div>
      <div>
        <h2>Book</h2>
        <ul>
          <li><a href="book.html">Book now</a></li>
          <li><a href="faq.html">FAQs</a></li>
          <li><a href="blog.html">Workshop advice</a></li>
          <li><a href="contact.html">Find us</a></li>
          <li><a href="{WA}">WhatsApp {PHONE}</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer-base">
      <p>© 2026 Woodlawn Auto Centre Ltd (company 09543403). DVSA MOT testing station 18611.</p>
      <p>Photographs of the workshop are our own. Other photographs are freely licensed and credited in the image notes.</p>
    </div>
  </footer>
  <div class="sticky-cta">
    <a class="btn btn-secondary" href="{TEL}">Call</a>
    <a class="btn btn-primary" href="book.html">Book now</a>
  </div>'''


def layout(page):
    path = page["file"]
    canonical = f"{SITE}/" if path == "index.html" else f"{SITE}/{path}"
    body = page["body"]
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(page["title"])}</title>
  <meta name="description" content="{e(page["description"])}">
  <link rel="canonical" href="{canonical}">
  <meta name="theme-color" content="#0E5BB8">
  <meta name="geo.placename" content="Hounslow">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap">
  <meta property="og:title" content="{e(page["title"])}">
  <meta property="og:description" content="{e(page["description"])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_GB">
  <meta property="og:site_name" content="Woodlawn Auto Centre">
  <meta property="og:image" content="{SITE}/assets/images/workshop-exterior.webp">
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
  <main id="main">
    {body}
  </main>
  {footer()}
  <script src="js/validate.js"></script>
  <script src="js/site.js"></script>
</body>
</html>
'''


def crumbs(items):
    parts = ['<nav class="crumbs" aria-label="Breadcrumb">', '<a href="index.html">Home</a>']
    for i, (href, label) in enumerate(items):
        parts.append("<span aria-hidden=\"true\">/</span>")
        if i == len(items) - 1:
            parts.append(f'<span aria-current="page">{e(label)}</span>')
        else:
            parts.append(f'<a href="{href}">{e(label)}</a>')
    parts.append("</nav>")
    return "".join(parts)


def page_hero(crumb_html, eyebrow, title, lede, image, alt, width, height, actions=""):
    return f'''<section class="page-hero">
    <div class="wrap page-hero-grid">
      <div>
        {crumb_html}
        <p class="eyebrow">{e(eyebrow)}</p>
        <h1>{title}</h1>
        <p class="lede">{lede}</p>
        {actions}
      </div>
      {img(image, alt, width, height, eager=True)}
    </div>
  </section>'''


def aside(service, text, cta="Book now"):
    return f"""<aside class="aside">
      <p class="eyebrow">Booking</p>
      <h2>Book now</h2>
      <p>{text}</p>
      <a class="btn btn-primary" href="{book_href(service)}">{e(cta)}</a>
      <a class="btn btn-secondary" href="{TEL}">Call us</a>
      <p class="fine">Opening hours: Monday to Saturday, 09:00–18:00. Sunday closed. We confirm the time before you bring the car in.</p>
    </aside>"""


def reviews_html():
    cards = []
    for quote, name, meta in REVIEWS:
        cards.append(
            f'''<figure class="review">
        <p class="stars" aria-label="5 out of 5 stars">★★★★★</p>
        <blockquote><p>{e(quote)}</p></blockquote>
        <figcaption><strong>{e(name)}</strong><br>{e(meta)}</figcaption>
      </figure>'''
        )
    return "\n".join(cards)


def faq_items(pairs, open_first=False):
    items = []
    for index, (question, answer) in enumerate(pairs):
        expanded = "true" if open_first and index == 0 else "false"
        hidden = "" if open_first and index == 0 else " hidden"
        items.append(
            f'''<div class="faq-item">
          <h3>
            <button type="button" aria-expanded="{expanded}" id="faq-q{index}">{e(question)}</button>
          </h3>
          <div class="faq-panel" role="region" aria-labelledby="faq-q{index}"{hidden}>
            {answer}
          </div>
        </div>'''
        )
    return f'<div data-accordion>{"".join(items)}</div>'


FAQ = [
    (
        "Which MOT classes can you test?",
        "<p>Woodlawn Auto Centre is DVSA MOT testing station 18611. We test Class 4 vehicles — passenger cars, taxis and light vans up to 3,000kg design gross weight — and Class 3 three-wheelers over 450kg unladen. We do not carry out Class 7 tests for larger vans. You can check a station on the GOV.UK MOT service.</p>",
    ),
    (
        "Does sending the form book the car in?",
        "<p>No. The form asks for a visit. We phone or email you to agree a time, and the slot is only booked once we have confirmed it. If you need the car seen today, call <a href=\"tel:+442088941951\">020 8894 1951</a> and we will tell you whether we can fit it in.</p>",
    ),
    (
        "What are the opening hours?",
        "<p>Monday to Saturday, 09:00 to 18:00. The garage is closed on Sunday. Preferred times on the form run from 09:00 to 17:30 so there is time to take the vehicle in before we shut.</p>",
    ),
    (
        "Do you fit new and part-worn tyres?",
        "<p>Yes. Both are advertised on the workshop fascia, and customers mention tyres being in stock to fit while they wait. Part-worn tyres are checked for tread, age and damage before they are fitted. The UK legal minimum is 1.6mm across the central three-quarters of the tread. We tell you what is going on the car before we fit it. If the size is not on the rack, we say so.</p>",
    ),
    (
        "Will servicing here affect a manufacturer warranty?",
        "<p>You can have a car serviced outside the supplying dealer without that, by itself, ending a manufacturer warranty. The work needs to follow the maintenance schedule and the parts need to be of appropriate quality. That is the effect of the UK motor vehicle block exemption rules. If your car uses a digital service record, ask us what we are able to update before you book.</p>",
    ),
    (
        "What happens if the car fails its MOT?",
        "<p>We talk through the failure items before any repair. DVSA retest rules are specific. If the vehicle stays at the station and is retested before the end of the next working day, there is no retest fee. If you take it away, some items can be rechecked without a fee within 10 working days, and others need a partial retest fee. We will tell you which applies to your car. The detail is on GOV.UK: getting an MOT.</p>",
    ),
    (
        "How early can I have the MOT?",
        "<p>You can have the test up to a month minus a day before the current certificate runs out and keep the same renewal date. If you are not sure of the expiry, you can check it on GOV.UK with the registration.</p>",
    ),
    (
        "What should I bring?",
        "<p>Bring the vehicle, and the locking wheel-nut key if it has locking nuts. The V5C registration certificate is not required for the MOT itself. If you are booking bodywork, photographs of the damage help us prepare an estimate.</p>",
    ),
    (
        "Can you quote for bodywork from photographs?",
        "<p>Yes. You can bring the car to 644 Hanworth Road, or send clear photographs on WhatsApp to 020 8894 1951. The estimate is for the repair we can see. It is not an insurance-approved claim service, and the final work is agreed with you before we start.</p>",
    ),
    (
        "Who will I be dealing with?",
        "<p>The garage is family-run and led by Mr Shah. It has been on Hanworth Road since 2015. Customers also mention the team by name, including Arash. You will speak to the workshop, not a call centre.</p>",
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
          {field("bk-service", "service", "Service", f'<select id="bk-service" name="service" required>{service_options()}</select>')}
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
        <p class="fine">Book now asks us to contact you. We confirm the time by phone or email before you bring the car in. We use these details only to reply about this booking.</p>
      </div>
    </form>"""


def index_body():
    cards = [
        ("mot.html", "assets/images/mot-lift.jpg", "A grey car raised on a workshop lift", 1400, 1052, "MOT testing", "Class 4 cars and Class 3 three-wheelers at DVSA station 18611. We explain any failure before repair work is suggested."),
        ("servicing.html", "assets/images/servicing.jpg", "A technician checking a car engine with the bonnet open", 1400, 933, "Servicing", "Interim, full and major services following the schedule for your car, agreed before we start."),
        ("tyres.html", "assets/images/tyre-changer.jpg", "A technician mounting a tyre on a wheel with a tyre machine", 1400, 933, "Tyres", "New and part-worn tyres, balancing and valves. Search by registration or by the size on the sidewall."),
        ("tyres.html", "assets/images/wheel-alignment.jpg", "A technician fitting alignment targets to a car wheel", 1200, 968, "Wheel alignment", "Computerised wheel alignment, as advertised on the fascia, to help stop the car pulling and wearing tyres unevenly."),
        ("accident-repair.html", "assets/images/bodywork.jpg", "A technician working on a raised car with front-end panel damage", 1400, 933, "Bodywork", "Dents, panels and spraying. Bring the car in, or send photographs for an estimate."),
        ("engine.html", "assets/images/under-car.jpg", "A technician inspecting brakes and suspension under a car on a ramp", 1400, 933, "Brakes and diagnostics", "Pads, discs and warning lights. We read the fault and check the car before recommending parts."),
    ]
    card_html = []
    for href, src, alt, w, h, title, text in cards:
        card_html.append(
            f'''<article class="card">
          {img(src, alt, w, h)}
          <div>
            <h3>{title}</h3>
            <p>{text}</p>
            <a href="{href}">Find out more <span aria-hidden="true">→</span></a>
          </div>
        </article>'''
        )
    actions = f'''<div class="btn-row">
          <a class="btn btn-primary" href="book.html">Book now</a>
          <a class="btn btn-secondary" href="{TEL}">Call us</a>
        </div>'''
    return f'''<section class="hero">
      <div class="hero-copy">
        <div class="hero-copy-inner">
          <p class="eyebrow">Hanworth Road · DVSA station 18611</p>
          <h1>Honest work from a Hounslow garage.</h1>
          <p class="lede">Woodlawn Auto Centre is a family-run workshop for MOT tests, servicing, tyres and repairs. Rated 4.4 from 213+ Google reviews. Open Monday to Saturday, 09:00–18:00.</p>
          {actions}
          <ul class="chips">
            <li>Class 3 and Class 4 MOTs</li>
            <li>New and part-worn tyres</li>
            <li>Computerised alignment</li>
            <li>Led by Mr Shah since 2015</li>
          </ul>
        </div>
      </div>
      <div class="hero-photo">
        {img("assets/images/workshop-exterior.webp", "The Woodlawn Auto Centre shopfront at 644 Hanworth Road, with the MOT bay and tyre racks open", 870, 934, eager=True)}
        <p class="photo-caption">644 Hanworth Road, TW4 5NP</p>
      </div>
    </section>
    <div class="wrap">
      <form class="quick-book" action="book.html" method="get">
        <h2>Book online</h2>
        <p class="fine">Enter your reg, choose a service, then pick a date. You will add your details on the next page. We confirm by phone or email.</p>
        <div class="quick-grid">
          <div>
            <label for="quick-reg">Enter your reg</label>
            <div class="plate">
              <span aria-hidden="true">GB</span>
              <input id="quick-reg" name="reg" autocapitalize="characters" autocomplete="off" placeholder="AB12 CDE" required>
            </div>
          </div>
          <label>Service
            <select name="service" required>{service_options()}</select>
          </label>
          <label>Date
            <input name="date" inputmode="numeric" placeholder="DD/MM/YYYY" autocomplete="off">
          </label>
          <button class="btn btn-primary" type="submit">Book now</button>
        </div>
      </form>
    </div>
    <section class="section">
      <div class="wrap">
        <div class="trust">
          <article><strong>4.4</strong><span>from 213+ Google reviews</span></article>
          <article><strong>18611</strong><span>DVSA MOT station number</span></article>
          <article><strong>2015</strong><span>Family-run on this road</span></article>
          <article><strong>Mon–Sat</strong><span>09:00–18:00. Sunday closed</span></article>
        </div>
      </div>
    </section>
    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">The work</p>
          <h2>What we do on Hanworth Road</h2>
          <p>One workshop for the jobs on our fascia: MOT testing, tyres, wheel alignment, servicing, clutches, gearboxes, brake pads, bodywork and spraying. We look after cars for people in Hounslow, Whitton and Feltham.</p>
        </div>
        <div class="cards">{''.join(card_html)}</div>
      </div>
    </section>
    <section class="section band">
      <div class="wrap band-grid">
        <div>
          <p class="eyebrow">Tyres</p>
          <h2>Find a tyre by registration or by size</h2>
          <p>The sidewall is marked with three numbers. A common UK size is 205/55 R16: 205mm wide, a profile of 55, made for a 16-inch rim. If you would rather not crawl around the arch, send the registration and we will confirm the size when we call.</p>
          <ul class="check-list">
            <li>New tyres and inspected part-worn tyres</li>
            <li>Balancing, a new valve, and disposal of the old tyre</li>
            <li>Computerised wheel alignment while the car is here</li>
          </ul>
          <div class="btn-row" style="margin-top:1rem">
            <a class="btn btn-light" href="tyres.html">Tyres and alignment</a>
          </div>
        </div>
        <div class="tyre-photos">
          {img("assets/images/tyre-fitting.jpg", "A technician fitting a wheel and tyre in a workshop", 1200, 800)}
          {img("assets/images/tyre-wheel.jpg", "A close view of a car tyre and alloy wheel", 1400, 788)}
          {img("assets/images/tyre-pressure.jpg", "A technician inflating a car tyre in a garage", 1400, 874)}
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div class="frame">
          {img("assets/images/workshop-exterior.webp", "Woodlawn Auto Centre on Hanworth Road, Hounslow", 870, 934)}
        </div>
        <div class="prose">
          <p class="eyebrow">The garage</p>
          <h2>Mr Shah’s family workshop</h2>
          <p>Woodlawn Auto Centre has been at 644 Hanworth Road since 2015. It is Woodlawn Auto Centre Ltd, company 09543403, and it is still run as a local garage rather than a national chain.</p>
          <p>Mr Shah leads the workshop. Customers who have been coming for years mention the same things: the work is explained, the price is agreed, and the people are straightforward. Drivers come from Hounslow, Whitton and Feltham, and from nearby Twickenham and Isleworth.</p>
          <p>The bay you can see from the pavement holds the tyre stock, the lifts and the MOT work. If you are passing, you are welcome to call in during opening hours.</p>
          <a class="btn btn-secondary" href="about.html">About the garage</a>
        </div>
      </div>
    </section>
    <section class="section" style="background:var(--paper)">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Google reviews</p>
          <h2>Rated 4.4 from 213+ Google reviews</h2>
          <p>These six comments are real reviews customers left on Google. They are five-star comments. The garage’s overall rating across 213+ reviews is 4.4 out of 5, which is the figure to trust.</p>
        </div>
        <div class="reviews">{reviews_html()}</div>
        <p style="margin-top:1rem"><a href="https://www.google.com/maps/search/?api=1&amp;query=Woodlawn+Auto+Centre+644+Hanworth+Road+Hounslow+TW4+5NP">Read the reviews on Google</a></p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">How booking works</p>
          <h2>Book online, then we confirm</h2>
          <p>Enter your reg, choose a service and a time, then add your details. We confirm the booking by phone or email.</p>
        </div>
        <div class="steps">
          <article><span>01</span><h3>Enter your reg</h3><p>Add the registration and the make and model.</p></article>
          <article><span>02</span><h3>Choose a service and a time</h3><p>MOT, servicing, tyres or repairs, on a Monday to Saturday between 09:00 and 17:30.</p></article>
          <article><span>03</span><h3>Add your details</h3><p>Your name, phone number and email address, so we can confirm.</p></article>
          <article><span>04</span><h3>We confirm</h3><p>We phone or email to agree the time. Please wait for that reply before you set off. At the garage we agree any extra work before we start.</p></article>
        </div>
      </div>
    </section>
    <section class="section" style="background:var(--paper)">
      <div class="wrap split">
        <div>
          <p class="eyebrow">Questions</p>
          <h2>Before you book</h2>
          <p class="lede">A short version of the questions we are asked most often. The full list is on the FAQ page.</p>
          {faq_items(FAQ[:4], open_first=True)}
          <p style="margin-top:1rem"><a href="faq.html">All frequently asked questions</a></p>
        </div>
        <div class="visit-grid">
          <div class="aside">
            <h2>644 Hanworth Road</h2>
            <p>Hounslow, TW4 5NP. Forecourt drop-off in front of the workshop.</p>
            <table class="hours" data-hours>
              <caption class="fine">Opening hours. Today is highlighted.</caption>
              <tbody>
                <tr data-day="1"><th scope="row">Monday</th><td>09:00–18:00</td></tr>
                <tr data-day="2"><th scope="row">Tuesday</th><td>09:00–18:00</td></tr>
                <tr data-day="3"><th scope="row">Wednesday</th><td>09:00–18:00</td></tr>
                <tr data-day="4"><th scope="row">Thursday</th><td>09:00–18:00</td></tr>
                <tr data-day="5"><th scope="row">Friday</th><td>09:00–18:00</td></tr>
                <tr data-day="6"><th scope="row">Saturday</th><td>09:00–18:00</td></tr>
                <tr data-day="0"><th scope="row">Sunday</th><td>Closed</td></tr>
              </tbody>
            </table>
            <a class="btn btn-primary" href="contact.html">Map and directions</a>
          </div>
        </div>
      </div>
    </section>'''


def about_body():
    return page_hero(
        crumbs([("about.html", "About")]),
        "Since 2015",
        "A family garage on Hanworth Road",
        "Woodlawn Auto Centre is led by Mr Shah. The workshop has been at this address since 2015, looking after cars for Hounslow, Whitton and Feltham.",
        "assets/images/workshop-exterior.webp",
        "Woodlawn Auto Centre shopfront on Hanworth Road",
        870, 934,
        f'<div class="btn-row"><a class="btn btn-primary" href="book.html">Book now</a><a class="btn btn-secondary" href="contact.html">Find us</a></div>',
    ) + f'''<section class="section">
      <div class="wrap split">
        <div class="prose">
          <h2>Who we are</h2>
          <p>The garage is Woodlawn Auto Centre Ltd, company number 09543403, registered at 644 Hanworth Road, Hounslow TW4 5NP. It is an independent business. The people you speak to are the people at the workshop.</p>
          <p>Mr Shah runs it. Long-standing customers describe the same approach: polite, practical, and clear about what the car needs. One review names Arash, who helped a driver whose car had broken down away from the garage. That is the sort of place this is — local, and willing to talk a problem through.</p>
          <p>National chains are useful when you want a branch in every town and a live stock system. We are the other kind of garage. You can see the tyre racks from the pavement, the phone numbers are on the fascia, and the MOT station number is 18611.</p>
          <h2>What the workshop is set up to do</h2>
          <p>The sign across the front is the honest list: MOT testing and repairs, tyres new and part-worn, computerised wheel alignment, servicing, clutches, gearboxes, brake pads, bodywork and spraying.</p>
          <p>The MOT bay is authorised for Class 4 and Class 3 tests. Tyre work includes fitting and balancing. Alignment is done with computerised equipment. Bodywork covers dents, panels and paint. We do not publish a menu of fixed prices, because the right job depends on the car in front of us. We agree it with you first.</p>
          <h2>Who we look after</h2>
          <p>Most of our work is for drivers in Hounslow, Whitton and Feltham. People also come from Twickenham and Isleworth. Petrol, diesel and hybrid cars are all welcome, along with the light vans that fall inside Class 4.</p>
        </div>
        {aside("Repairs", "Tell us the registration and what the car is doing. We will call you back to agree a time.")}
      </div>
    </section>
    <section class="section" style="background:var(--paper)">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">The premises</p>
          <h2>The garage on Hanworth Road</h2>
        </div>
        <div class="photo-gallery">
          {img("assets/images/workshop-exterior.webp", "Woodlawn Auto Centre shopfront at 644 Hanworth Road, with the MOT and tyre signs above the bay", 870, 934)}
          {img("assets/images/workshop-interior.webp", "Tyre racks and a car on the lift inside Woodlawn Auto Centre", 1200, 1600)}
          {img("assets/images/recovery-van.webp", "The Woodlawn Recovery van, lettered with the garage name and phone numbers", 480, 576)}
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">In their words</p>
          <h2>Rated 4.4 from 213+ Google reviews</h2>
        </div>
        <div class="reviews">{reviews_html()}</div>
      </div>
    </section>'''


def services_body():
    blocks = [
        ("mot.html", "MOT", "A legal test of safety and emissions at station 18611. Class 4 and Class 3. We explain failures and the retest rules before any repair."),
        ("servicing.html", "Servicing", "Interim, full and major services to the schedule for your car. Oil, filters and an inspection, with the list agreed up front."),
        ("tyres.html", "Tyres and alignment", "New and part-worn tyres, balancing, valves, and computerised wheel alignment. Ask by registration or by size."),
        ("accident-repair.html", "Bodywork and spraying", "Scuffs, dents, panels and paint. Visit, or send photographs on WhatsApp for an estimate."),
        ("clutch.html", "Clutches and gearboxes", "Slipping clutches, poor gear selection and gearbox noise. We diagnose before we order parts."),
        ("engine.html", "Brakes and diagnostics", "Pads, discs, fluid, and engine warning lights. Fault codes are a starting point, not the whole answer."),
    ]
    items = []
    for href, title, text in blocks:
        items.append(f'''<article class="card"><div><h3>{title}</h3><p>{text}</p><a href="{href}">Find out more</a></div></article>''')
    return page_hero(
        crumbs([("services.html", "Services")]),
        "All under one roof",
        "Garage services in Hounslow",
        "From a straightforward MOT to tyres, servicing and repairs. Every job starts with a conversation about what the car actually needs.",
        "assets/images/workshop-interior.webp",
        "The workshop at Woodlawn Auto Centre, with tyre racks along the wall and a car raised on the lift",
        1200, 1600,
    ) + f'''<section class="section"><div class="wrap"><div class="cards">{''.join(items)}</div></div></section>'''


def mot_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("mot.html", "MOT testing")]),
        "DVSA station 18611",
        "MOT testing in Hounslow",
        "Class 4 cars and Class 3 three-wheelers, tested at 644 Hanworth Road. Book a preferred time and we will confirm it with you.",
        "assets/images/mot-lift.jpg",
        "A car raised on a scissor lift in a workshop",
        1400, 1052,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("MOT")}">Book an MOT</a><a class="btn btn-secondary" href="{TEL}">Call us</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What the test covers</h2>
      <p>An MOT checks that a vehicle meets the minimum legal standard to be used on the road that day. It is not a service, and a pass does not promise the car will stay fault-free for the year ahead. Woodlawn is authorised as testing station 18611.</p>
      <h3>Class 4</h3>
      <p>Passenger cars with up to eight seats, taxis, ambulances, motor caravans, and light goods vehicles up to 3,000kg design gross weight. Larger vans that need a Class 7 test are outside what this station is set up for.</p>
      <h3>Class 3</h3>
      <p>Three-wheeled vehicles with an unladen weight over 450kg.</p>
      <h2>Areas the tester looks at</h2>
      <ul class="check-list">
        <li>Lamps, indicators, reflectors and headlamp aim</li>
        <li>Steering and suspension, including joints, springs and dampers</li>
        <li>Brakes: performance, balance, condition and the parking brake</li>
        <li>Tyres and wheels, including the 1.6mm tread minimum</li>
        <li>Seatbelts, seats and other restraint items</li>
        <li>Body, structure, and sharp edges from damage or corrosion</li>
        <li>Exhaust, noise and emissions, including the catalytic converter where fitted</li>
        <li>The driver’s view: glass, wipers, washers and mirrors</li>
        <li>Registration plates, horn, VIN and fuel system</li>
      </ul>
      <h2>If it fails</h2>
      <p>You get a refusal document listing the defects. Dangerous items mean the car should not be driven until they are repaired. We will talk through what failed and what we can put right here — bulbs, wipers, tyres and brakes are common — before you decide.</p>
      <p>Retests follow DVSA rules. Leave the car with us and have it retested before the end of the next working day, and there is no retest fee. Take it away, and you have 10 working days: some items are rechecked free, and others need a partial fee. We will say which group your failure falls into. GOV.UK publishes the current rule if you want to read it yourself.</p>
      <h2>Booking the test early</h2>
      <p>You can present the car up to one calendar month minus a day before the certificate expires and keep the same anniversary. Bring the locking wheel-nut key if you have one. You do not need the V5C for the test.</p>
      <p>Same-day tests depend on the diary. Call us if the certificate runs out today and we will tell you honestly whether there is room.</p>
    </div>
    {aside("MOT", "Enter your reg and choose a date. We confirm the MOT before you need to arrive.", "Book an MOT")}
    </div></section>'''


def servicing_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("servicing.html", "Servicing")]),
        "Interim, full and major",
        "Car servicing in Hounslow",
        "A service is the maintenance that keeps a car reliable. We follow the schedule for the vehicle in front of us, and we agree the list before we start.",
        "assets/images/servicing.jpg",
        "A technician checking the engine oil with the dipstick",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Servicing")}">Book a service</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Which service to ask for</h2>
      <p>Manufacturers set the intervals, often every year or every 10,000 to 20,000 miles, whichever comes first. If you are not sure, tell us the registration, the approximate mileage and when it was last serviced. We will suggest a level and explain why.</p>
      <h3>Interim</h3>
      <p>Usually for higher mileage between full services. Typically an oil and oil-filter change, a check of the safety items you can see and feel — brakes, tyres, lights, steering — and a look at fluid levels. We top up where it is needed and tell you if something wants attention soon.</p>
      <h3>Full</h3>
      <p>The annual once-over for most cars. The interim work, plus the air filter where the schedule calls for it, and a closer inspection of brakes, suspension, exhaust, belts and hoses. Cabin filters and spark plugs are included when they are due, not as a blanket extra.</p>
      <h3>Major</h3>
      <p>The larger interval, often around every two years or the mileage the manufacturer sets. It includes the full-service items and the parts that are due at that point, such as fuel filters or plugs on many petrol engines. Brake fluid is often due by age rather than miles. We check the schedule rather than guessing.</p>
      <h2>Warranty and service records</h2>
      <p>Having the car serviced at an independent garage does not, by itself, end a manufacturer warranty. The service needs to match the schedule and the parts need to be suitable. We stamp a paper book where you have one. Digital service records vary by marque — ask us before you book if that matters for your car.</p>
      <p>An MOT and a service are different jobs. Many people book them together so the car is off the road once. Choose “MOT and service” on the form if that is what you want.</p>
      <p>M Ali, a Google reviewer, has used the garage for MOT and basic servicing on a VW Golf and described the work as honest. That is the standard we are aiming at: do what is due, and do not invent the rest.</p>
    </div>
    {aside("Servicing", "Tell us the mileage in the notes if you know it. We will confirm which service suits the car.", "Book a service")}
    </div></section>
    <section class="section" style="background:var(--paper)"><div class="wrap split">
      {img("assets/images/engine-bay.jpg", "An open engine bay in a workshop setting", 857, 1200)}
      <div class="prose">
        <h2>What we need from you</h2>
        <p>The registration, the make and model, and a preferred time. Mention any warning lights, noises, or a recent oil leak so we allow enough time. If a previous garage has told you a cambelt is due, say so — that is planned work, not something we surprise you with on the day.</p>
      </div>
    </div></section>'''


def tyres_body():
    widths = [str(n) for n in range(145, 326, 10)]
    profiles = [str(n) for n in range(25, 86, 5)]
    rims = [str(n) for n in range(13, 23)]
    return page_hero(
        crumbs([("services.html", "Services"), ("tyres.html", "Tyres")]),
        "New and part-worn",
        "Tyres and wheel alignment",
        "Fitted at 644 Hanworth Road. Tell us the registration or the size on the sidewall and we will confirm what we can fit.",
        "assets/images/tyre-changer.jpg",
        "A car tyre being mounted on a wheel with a tyre changing machine",
        1400, 933,
    ) + f'''<section class="section"><div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Tyre search</p>
        <h2>Search by registration or by size</h2>
        <p>Chain websites look the registration up in a database and show live prices. This is a static site, so we do not pretend to do that. Send the registration or the size, and the garage confirms the tyre and the cost when we reply. Nothing is charged from this page.</p>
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
            <label>How many
              <select name="qty">{options(["1", "2", "3", "4"], "Optional")}</select>
            </label>
          </div>
          <button class="btn btn-primary" type="submit" style="margin-top:0.8rem">Get a quote</button>
          <p class="fine">We match the registration to the right size when we speak to you. Add the make in the notes on the next page if you have a preference.</p>
        </form>
        <form id="find-size" role="tabpanel" aria-labelledby="tab-size" action="book.html" method="get" hidden>
          <input type="hidden" name="service" value="Tyres">
          <div class="form-grid two">
            <label>Width
              <select name="width" required>{options(widths, "Width (mm)")}</select>
            </label>
            <label>Profile
              <select name="profile" required>{options(profiles, "Profile")}</select>
            </label>
            <label>Rim
              <select name="rim" required>{options(rims, "Rim (inches)")}</select>
            </label>
            <label>How many
              <select name="qty">{options(["1", "2", "3", "4"], "Optional")}</select>
            </label>
          </div>
          <button class="btn btn-primary" type="submit" style="margin-top:0.8rem">Get a quote</button>
        </form>
      </div>
      <div class="size-key" aria-hidden="true">
        <div><b>205</b><span>Width in millimetres</span></div>
        <div><b>55</b><span>Profile, as a percentage of the width</span></div>
        <div><b>R16</b><span>Rim diameter in inches</span></div>
      </div>
      <p class="fine">On the sidewall those three marks sit together, often followed by a load index and a speed letter, such as 91V. Photograph the sidewall if the numbers are awkward to read and mention that in the notes. We can also read them when the car is here.</p>
    </div></section>
    <section class="section" style="background:var(--paper)"><div class="wrap split">
      <div class="tyre-photos">
        {img("assets/images/tyre-fitting.jpg", "A technician positioning a tyre on a car in a workshop", 1200, 800)}
        {img("assets/images/tyre-wheel.jpg", "Tread and sidewall of a car tyre on an alloy wheel", 1400, 788)}
        {img("assets/images/tyre-pressure.jpg", "A technician setting tyre pressure", 1400, 874)}
      </div>
      <div class="prose">
        <h2>What is included when we fit a tyre</h2>
        <ul class="check-list">
          <li>The tyre removed and the new or part-worn tyre fitted</li>
          <li>The wheel balanced</li>
          <li>A new valve</li>
          <li>The old tyre taken away for disposal</li>
          <li>The wheel nuts tightened and the pressure set</li>
        </ul>
        <p>Puncture repairs are sometimes possible when the damage is in the tread and within repair limits. If a tyre should not be repaired, we say so.</p>
        <h2>New or part-worn</h2>
        <p>New tyres are unused, with a current date code. Part-worn tyres are a used option for drivers who need a legal tyre without buying new. We inspect them for tread depth, age and visible damage, and we tell you the condition before fitting. The legal minimum remains 1.6mm. Many people choose to replace earlier, especially for wet roads, but that is your decision and we will not dress it up as a legal rule.</p>
        <p>Andrew Wolsoncroft, writing on Google, said he had not found a local garage that could match Woodlawn on tyres, with stock ready to fit while he waited. Stock changes every day. If we do not have the size, we will tell you rather than guess.</p>
        <h2>Alignment</h2>
        <p>Computerised wheel alignment is on the fascia for a reason. A car that pulls, or a tyre that wears on one shoulder, often wants the toe and camber checked. You can add alignment to a tyre booking in the notes, or choose it as the job.</p>
      </div>
    </div></section>'''


def accident_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("accident-repair.html", "Bodywork")]),
        "Panels and paint",
        "Bodywork and spraying",
        "Scuffs, dents and accident damage, repaired at the Hanworth Road workshop. Ask for an estimate before any work is agreed.",
        "assets/images/bodywork.jpg",
        "A technician working beneath a raised car with damaged front bodywork",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Bodywork and spraying")}">Get a quote</a><a class="btn btn-secondary" href="{WA}">WhatsApp us</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>What we can look at</h2>
      <p>The fascia lists bodywork and spraying alongside the mechanical work. That covers minor scuffs, parking dents, panel replacement and paint. Larger structural accident damage is a different job: we will tell you if it is beyond what we should take on, rather than stretching a repair that the car does not want.</p>
      <h3>Asking for an estimate</h3>
      <p>Come in during opening hours, or WhatsApp us clear photographs to {PHONE}. Include the registration and a note of what happened. An estimate from photographs is a guide. We confirm it when we see the car, because filler, clips and colour matching are easier to judge in the metal.</p>
      <p>We do not advertise an insurance-approved repair network, and we will not invent a courtesy-car promise. If you are going through an insurer, ask them whether they will accept an independent estimate. We can still talk you through the damage.</p>
      <h3>Paint</h3>
      <p>Colour matching depends on the age of the paint and the panel. We aim for a finish that sits with the rest of the car. If a blend onto the next panel would be the honest way to do it, we say that before you commit.</p>
      <p>Bahram Rasti’s Google review describes the repair work as quick, professional and reasonably priced. Estimates are still individual. There is no fixed price list on this site.</p>
    </div>
    {aside("Bodywork and spraying", "Describe the damage in the notes, or say that photographs are on the way by WhatsApp.", "Get a quote")}
    </div></section>'''


def clutch_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("clutch.html", "Clutches")]),
        "Transmission",
        "Clutches and gearboxes",
        "Slipping, a high biting point, or a gearbox that will not select a gear. We find the fault before we price the parts.",
        "assets/images/gearbox.jpg",
        "A technician working on a car gearbox on a stand",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Clutch and gearbox")}">Book now</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Signs that want a look</h2>
      <ul class="check-list">
        <li>The engine revs rise in gear without the car picking up speed</li>
        <li>The biting point is suddenly at the top of the pedal</li>
        <li>A burning smell after hill starts</li>
        <li>Gears crunch, jump out, or will not select when the clutch is down</li>
        <li>A whine or knock that changes with road speed</li>
      </ul>
      <p>Some of those are a clutch. Some are a hydraulic fault, a linkage, or the gearbox itself. A dual-mass flywheel can wear alongside the clutch on many cars, and it is worth knowing that before the gearbox comes off, because it changes the job. We will tell you what we find rather than selling a kit on the phone.</p>
      <h2>How a clutch visit usually goes</h2>
      <p>Book the car in and describe the symptom in the notes: when it happens, and whether it is worse when hot. We road-test where it is safe, or reproduce the fault in the workshop. If the clutch needs replacing we explain the parts — cover, plate, release bearing, and the flywheel if it is due — and we wait for your go-ahead.</p>
      <p>Gearbox work is quoted the same way. A noise is not automatically a full rebuild. Sometimes it is an oil leak or a mount. You get the simpler explanation first when that is the true one.</p>
    </div>
    {aside("Clutch and gearbox", "Tell us the symptom and whether the car is still drivable. If it is not, call us. Do not drive the car in if it is not safe.")}
    </div></section>'''


def engine_body():
    return page_hero(
        crumbs([("services.html", "Services"), ("engine.html", "Brakes and diagnostics")]),
        "Brakes and warning lights",
        "Diagnostics and brake repairs",
        "A light on the dash, a pull to one side, or a pedal that feels wrong. We check the car and explain the fault before parts are ordered.",
        "assets/images/electrics.jpg",
        "A technician holding a relay beside a car fuse box",
        1400, 933,
        f'<div class="btn-row"><a class="btn btn-primary" href="{book_href("Brakes and diagnostics")}">Book now</a></div>',
    ) + f'''<section class="section"><div class="wrap split"><div class="prose">
      <h2>Warning lights</h2>
      <p>A red lamp, or a brake pedal that goes long, is a reason to stop driving and call. An amber engine lamp is usually a reason to book a check without treating it as a puzzle to clear at home. We read the stored fault codes and then test the parts those codes point at. A code is a clue. Replacing a sensor because a code mentioned it, without a check, is how money gets wasted.</p>
      <p>Bring the car if it is safe to drive. In the notes, say when the light came on and whether the car feels different. If you have already had a code read elsewhere, tell us what it was.</p>
      <h2>Brakes</h2>
      <p>Pads, discs, shoes and brake fluid are everyday work, and brake pads are listed on the workshop front. We measure what is left rather than selling a set because the car is in. A grind, a pull, a vibration through the pedal, or a warning lamp are all worth describing when you book.</p>
      <p>Fluid absorbs moisture over time. Many manufacturers want it changed by age, often around every two years. If you do not know when it was last done, say so and we can test it.</p>
      <h2>The underneath of the car</h2>
      <p>Suspension knocks, exhaust blows and steering play often show up properly with the car raised. The same visit can cover an MOT advisory you were given elsewhere, if you want it looked at before the next test.</p>
    </div>
    <div>
      {img("assets/images/under-car.jpg", "Inspection of brakes and suspension under a car raised on a ramp", 1400, 933)}
      <div style="height:1rem"></div>
      {aside("Brakes and diagnostics", "A warning light and a short description are enough to start. We will say if we need the car for longer than a simple check.")}
    </div>
    </div></section>'''


def faq_body():
    return page_hero(
        crumbs([("faq.html", "FAQs")]),
        "Straight answers",
        "Frequently asked questions",
        "MOTs, tyres, servicing and how the booking form works. If your question is not here, call the garage.",
        "assets/images/workshop-interior.webp",
        "Inside Woodlawn Auto Centre at 644 Hanworth Road, looking towards the tyre racks and the vehicle lift",
        1200, 1600,
    ) + f'''<section class="section"><div class="wrap" style="max-width:48rem">{faq_items(FAQ, open_first=True)}
      <p style="margin-top:1.5rem"><a class="btn btn-primary" href="book.html">Book now</a></p>
    </div></section>'''


def blog_body():
    return page_hero(
        crumbs([("blog.html", "Advice")]),
        "From the workshop",
        "Practical advice before you book",
        "Three short guides from the sort of questions we are asked at the counter. They are general. Your car’s handbook still comes first.",
        "assets/images/engine-bay.jpg",
        "A car engine bay with the bonnet open",
        857, 1200,
    ) + '''<section class="section"><div class="wrap prose" style="max-width:46rem">
      <article class="article" id="pre-mot">
        <p class="eyebrow">MOT</p>
        <h2>Checks worth doing before an MOT</h2>
        <p>A lot of failures are small. Ten minutes on the drive will not guarantee a pass, and it is not a substitute for the test, but it does catch the easy ones.</p>
        <h3>Lights</h3>
        <p>With the ignition on, walk around the car. Side lights, dipped beam, main beam, indicators left and right, brake lights (you may need a helper or a window), rear fog lamp, and the number-plate lamps. A blown bulb is a common fail and a cheap one.</p>
        <h3>Tyres</h3>
        <p>The legal minimum is 1.6mm across the central three-quarters of the tread, around the whole tyre. Look for cuts, bulges and anything stuck in the tread. The spare is not part of a normal MOT. Check the pressures as well — a flat tyre wastes a visit.</p>
        <h3>The driver’s view</h3>
        <p>Wipers should clear the screen rather than smear it. The washers need fluid. The horn should work. The registration plate should be clean, secure and in the correct typeface. A crack in the swept area of the windscreen can fail, depending on its size and position.</p>
        <h3>Seatbelts and the dash</h3>
        <p>Buckle each belt and tug it. A lamp that stays on — airbag, ABS, engine — is information the tester will see too. Sort a red warning lamp before you drive to the test.</p>
        <p><a href="mot.html">Read how our MOT works</a> or <a href="book.html?service=MOT">request a test</a>.</p>
      </article>
      <article class="article" id="tyre-tread">
        <p class="eyebrow">Tyres</p>
        <h2>When a tyre is due for replacement</h2>
        <p>The legal limit in the UK is 1.6mm of tread across the central three-quarters of the width, all the way round. Tyres have wear indicators in the main grooves. When the tread is level with those bars, you are at the limit and the tyre is due.</p>
        <p>Wet grip falls away before you reach that point. Many drivers replace closer to 3mm, especially on the steer axle. That is a choice about wet roads, not a second legal limit, and we will not pretend otherwise. Age matters too. A tyre with deep tread can still be cracked on the sidewall or old enough that we would rather not fit it. Look for the four-digit date code on the sidewall: the first two digits are the week, the last two the year.</p>
        <p>Pressures, alignment and a mix of worn and new tyres across an axle all change how the car feels. If one tyre is illegal, do not keep driving on it. Call us with the size or the registration.</p>
        <p><a href="tyres.html">Use the tyre search</a>.</p>
      </article>
      <article class="article" id="warning-lights">
        <p class="eyebrow">Diagnostics</p>
        <h2>Amber lights, red lights, and what to do</h2>
        <p>Red means stop and get advice before you carry on. That includes oil pressure, coolant temperature, and the brake warning lamp. An amber engine lamp usually means book a diagnosis. A flashing engine lamp often means the engine is misfiring badly enough to damage the catalyst — ease off and get it looked at, rather than finishing a long motorway run.</p>
        <p>ABS and airbag lamps do not always change how the car drives that minute. They still matter, and an airbag lamp will interest an MOT tester. Clearing a lamp with a cheap reader without finding the cause just invites it back.</p>
        <p>If the brakes feel soft, the wheel shakes, or you can smell fuel, do not wait for a convenient slot. Call <a href="tel:+442088941951">020 8894 1951</a>.</p>
        <p><a href="engine.html">Brakes and diagnostics at the garage</a>.</p>
      </article>
    </div></section>'''


def contact_body():
    return page_hero(
        crumbs([("contact.html", "Contact")]),
        "TW4 5NP",
        "Visit, call, or send a request",
        "644 Hanworth Road, Hounslow. The workshop is on the road itself, with a forecourt in front of the tyre bay.",
        "assets/images/workshop-exterior.webp",
        "Woodlawn Auto Centre at 644 Hanworth Road",
        870, 934,
    ) + f'''<section class="section"><div class="wrap visit-grid">
      <div class="prose">
        <h2>Call us</h2>
        <p><a href="{TEL}">{PHONE}</a><br><a href="{TEL_B}">{PHONE_B}</a></p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p><a href="{WA}">WhatsApp {PHONE}</a></p>
        <table class="hours" data-hours>
          <caption class="fine">Opening hours</caption>
          <tbody>
            <tr data-day="1"><th scope="row">Monday</th><td>09:00–18:00</td></tr>
            <tr data-day="2"><th scope="row">Tuesday</th><td>09:00–18:00</td></tr>
            <tr data-day="3"><th scope="row">Wednesday</th><td>09:00–18:00</td></tr>
            <tr data-day="4"><th scope="row">Thursday</th><td>09:00–18:00</td></tr>
            <tr data-day="5"><th scope="row">Friday</th><td>09:00–18:00</td></tr>
            <tr data-day="6"><th scope="row">Saturday</th><td>09:00–18:00</td></tr>
            <tr data-day="0"><th scope="row">Sunday</th><td>Closed</td></tr>
          </tbody>
        </table>
        <p>For an MOT, service, tyres or a repair, the booking form is the simplest way to send the registration and a preferred time. Calling is faster if the car is off the road today.</p>
        <a class="btn btn-primary" href="book.html">Book now</a>
        <h2>Find us</h2>
        <p>We are on Hanworth Road in Hounslow, TW4 5NP, between Hounslow and Whitton, and a short drive from Feltham. The blue and white fascia reads Woodlawn Auto Centre. There is space on the forecourt to pull in. If you are in a tall van, call first so we can confirm it is a Class 4 vehicle we can test.</p>
      </div>
      <iframe class="map" title="Map showing Woodlawn Auto Centre, 644 Hanworth Road, Hounslow TW4 5NP" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=644%20Hanworth%20Road%20Hounslow%20TW4%205NP&amp;z=16&amp;output=embed"></iframe>
    </div></section>'''


def book_body():
    return f'''<section class="page-hero">
      <div class="wrap">
        {crumbs([("book.html", "Book")])}
        <p class="eyebrow">Book online</p>
        <h1>Book an MOT, service or repair</h1>
        <p class="lede">Enter your reg, choose a service and a time, then add your details. We confirm by phone or email. This form does not reserve the slot until we confirm.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div class="booking-shell">
          {booking_form()}
          <div class="booking-status" data-booking-status hidden tabindex="-1"></div>
          <noscript>
            <p class="note">This form needs JavaScript to validate and send. You can still email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="{TEL}">{PHONE}</a>.</p>
          </noscript>
        </div>
        <div class="prose">
          <div class="note">
            <h2>What happens when you send it</h2>
            <p>The site is static and has no booking database. After the details pass the checks in your browser, the page tries to email them to {EMAIL} through FormSubmit, a free form service. No password is stored on the website.</p>
            <p>The first time that address is used, FormSubmit sends the garage a one-time activation email. Until someone at the garage opens that link, the automatic email will not arrive. The page will then offer WhatsApp and your own email app, with the message already written, so you can still send it. You can also call.</p>
            <p>Once the activation link has been used, later requests arrive in the garage inbox on their own. Either way, we phone or email you to confirm. Please do not bring the car in until we have agreed the time.</p>
          </div>
          <h2>If you would rather talk</h2>
          <p><a href="{TEL}">{PHONE}</a> · <a href="{TEL_B}">{PHONE_B}</a></p>
          <p>Monday to Saturday, 09:00–18:00. Sunday closed.</p>
          <p>Same-day work depends on what is already in. If the MOT runs out today or a tyre is illegal, call rather than waiting on a form.</p>
        </div>
      </div>
    </section>'''


PAGES = [
    {
        "file": "index.html",
        "title": "Woodlawn Auto Centre | MOT, tyres and repairs in Hounslow",
        "description": "Family-run garage at 644 Hanworth Road, Hounslow TW4 5NP. DVSA MOT station 18611. Servicing, tyres and repairs. Rated 4.4 from 213+ Google reviews. Mon–Sat 09:00–18:00.",
        "active": "home",
        "body": index_body(),
    },
    {
        "file": "about.html",
        "title": "About Woodlawn Auto Centre | Family garage in Hounslow",
        "description": "Woodlawn Auto Centre is led by Mr Shah and has been at 644 Hanworth Road since 2015. DVSA MOT station 18611. Rated 4.4 from 213+ Google reviews.",
        "active": "about",
        "body": about_body(),
    },
    {
        "file": "services.html",
        "title": "Garage services in Hounslow | Woodlawn Auto Centre",
        "description": "MOT testing, servicing, tyres, wheel alignment, brakes, clutches and bodywork at Woodlawn Auto Centre on Hanworth Road, Hounslow.",
        "active": "services",
        "body": services_body(),
    },
    {
        "file": "mot.html",
        "title": "MOT testing in Hounslow | DVSA station 18611",
        "description": "Book a Class 4 or Class 3 MOT at Woodlawn Auto Centre, DVSA station 18611, 644 Hanworth Road, Hounslow. We confirm your time by phone or email.",
        "active": "services",
        "body": mot_body(),
    },
    {
        "file": "servicing.html",
        "title": "Car servicing in Hounslow | Woodlawn Auto Centre",
        "description": "Interim, full and major servicing at a family garage on Hanworth Road, Hounslow. The work is agreed before we start.",
        "active": "services",
        "body": servicing_body(),
    },
    {
        "file": "tyres.html",
        "title": "Tyres and wheel alignment in Hounslow | Woodlawn Auto Centre",
        "description": "New and part-worn tyres fitted in Hounslow. Search by registration or tyre size, then get a quote. Computerised wheel alignment.",
        "active": "services",
        "body": tyres_body(),
    },
    {
        "file": "accident-repair.html",
        "title": "Bodywork and spraying in Hounslow | Woodlawn Auto Centre",
        "description": "Dent, panel and paint estimates at Woodlawn Auto Centre, 644 Hanworth Road, Hounslow. Visit or send photographs.",
        "active": "services",
        "body": accident_body(),
    },
    {
        "file": "clutch.html",
        "title": "Clutch and gearbox repairs in Hounslow | Woodlawn Auto Centre",
        "description": "Clutch and gearbox faults diagnosed and repaired at Woodlawn Auto Centre on Hanworth Road, Hounslow.",
        "active": "services",
        "body": clutch_body(),
    },
    {
        "file": "engine.html",
        "title": "Brakes and diagnostics in Hounslow | Woodlawn Auto Centre",
        "description": "Brake repairs and engine warning-light diagnostics at Woodlawn Auto Centre, Hanworth Road, Hounslow.",
        "active": "services",
        "body": engine_body(),
    },
    {
        "file": "faq.html",
        "title": "FAQs | Woodlawn Auto Centre Hounslow",
        "description": "Answers on MOTs, retests, tyres, warranty servicing and how online booking works at Woodlawn Auto Centre.",
        "active": "faq",
        "body": faq_body(),
    },
    {
        "file": "blog.html",
        "title": "MOT, tyre and warning-light advice | Woodlawn Auto Centre",
        "description": "Plain-English guides to pre-MOT checks, tyre tread and dashboard warning lights from Woodlawn Auto Centre in Hounslow.",
        "active": "blog",
        "body": blog_body(),
    },
    {
        "file": "contact.html",
        "title": "Contact Woodlawn Auto Centre | 644 Hanworth Road, Hounslow",
        "description": "Call 020 8894 1951 or 020 8894 1953, email info@woodlawnautocentre.com, or visit 644 Hanworth Rd, Hounslow TW4 5NP. Mon–Sat 09:00–18:00.",
        "active": "contact",
        "body": contact_body(),
    },
    {
        "file": "book.html",
        "title": "Book an MOT, service or repair | Woodlawn Auto Centre",
        "description": "Book an MOT, service, tyres or repair at Woodlawn Auto Centre. We confirm the time by phone or email. The form does not reserve the slot until we confirm.",
        "active": "book",
        "body": book_body(),
    },
]


def write_sitemap():
    urls = []
    for page in PAGES:
        loc = f"{SITE}/" if page["file"] == "index.html" else f"{SITE}/{page['file']}"
        urls.append(f"  <url><loc>{loc}</loc></url>")
    xml = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n" + "\n".join(urls) + "\n</urlset>\n"
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /research/\nSitemap: https://mowleed2000.github.io/autolawn/sitemap.xml\n",
        encoding="utf-8",
    )
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


def main():
    for page in PAGES:
        (ROOT / page["file"]).write_text(layout(page), encoding="utf-8")
        print(page["file"])
    write_sitemap()
    print("sitemap and robots written")


if __name__ == "__main__":
    main()
