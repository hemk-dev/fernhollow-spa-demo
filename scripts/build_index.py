#!/usr/bin/env python3
"""Generates index.html for the Fernhollow demo. Image helper keeps Unsplash URLs consistent."""
import sys, html

OUT = sys.argv[1]
U = "https://images.pexels.com/photos/{id}/pexels-photo-{id}.jpeg?auto=compress&cs=tinysrgb&fit=crop&w={w}&h={h}"

def src(pid, w, ratio):
    return U.format(id=pid, w=w, h=round(w * ratio))

def img(pid, alt, widths, ratio, sizes, lazy=True, extra=""):
    srcset = ", ".join(f"{src(pid, w, ratio)} {w}w" for w in widths)
    big = widths[-2] if len(widths) > 1 else widths[-1]
    w, h = big, round(big * ratio)
    load = {True: 'loading="lazy" decoding="async"', False: 'fetchpriority="high" decoding="async"', "eager": 'decoding="async"'}[lazy]
    return (f'<img src="{html.escape(src(pid, big, ratio))}" srcset="{html.escape(srcset)}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{html.escape(alt)}" {load}{extra}>')

P = {
    "massage":  "19641818",
    "facial":   "37229301",
    "body":     "9898724",
    "nails":    "4677846",
    "arrive":   "29962514",
    "treat":    "6628649",
    "after":    "7598363",
    "house":    "9564681",
    "g1":       "29887330",
    "g2":       "1123256",
    "g3":       "4057069",
    "g4":       "13095140",
    "g5":       "36420270",
}

# Hero video (Pexels, free licence): head massage, plus a short candle-oil clip for the pill in the heading
VID = "https://videos.pexels.com/video-files/{n}/{n}-{v}_25fps.mp4"
HERO_V = {"desk": VID.format(n=6629856, v="sd_960_506"), "mob": VID.format(n=6629856, v="sd_640_338")}
HERO_POSTER = "https://images.pexels.com/videos/6629856/body-massage-massage-massage-oil-massage-room-6629856.jpeg?auto=compress&cs=tinysrgb&fit=crop&w={w}&h={h}"
PILL_V = VID.format(n=6629846, v="sd_426_226")
PILL_POSTER = "https://images.pexels.com/videos/6629846/body-massage-massage-massage-oil-massage-room-6629846.jpeg?auto=compress&cs=tinysrgb&fit=crop&w=240&h=120"

def poster(w, ratio):
    return HERO_POSTER.format(w=w, h=round(w * ratio))

PHONE_DISPLAY = "(828) 555-0142"
PHONE = "+18285550142"
STREET = "214 Millbank Street"
CITY = "Asheville, NC 28801"
BOOK = "#book"
ACTION = "Book a treatment"

menu = [("Treatments", "#treatments"), ("Your visit", "#visit"), ("Memberships", "#memberships"), ("Questions", "#questions"), ("Find us", "#book")]

def nav_items(cls=""):
    return "\n".join(f'          <li><a class="{cls}" href="{h}">{t}</a></li>' if cls else f'        <li><a href="{h}">{t}</a></li>' for t, h in menu)

TREAT = [
    ("massage", "Massage", "massage", "A therapist's hands massaging a guest's shoulder blade",
     "Every massage starts with five minutes on what hurts and how much pressure you like.",
     [("Swedish massage", "60 / 90 min", "$125 / $175"), ("Deep tissue massage", "60 / 90 min", "$140 / $195"),
      ("Hot stone massage", "75 min", "$165"), ("Prenatal massage", "60 min", "$130"), ("Couples massage", "60 min, two guests", "$260")]),
    ("facials", "Facials", "facial", "A guest having a cream mask brushed onto her face",
     "Facials use plant-based products and start with a skin check under a daylight lamp.",
     [("Signature facial", "60 min", "$135"), ("Hydrating facial", "50 min", "$115"),
      ("Brightening peel", "45 min", "$120"), ("Express facial", "30 min", "$75")]),
    ("body", "Body and sauna", "body", "Smooth hot stones laid along a guest's back",
     "Scrubs and wraps finish with a rinse in the rain shower. Sauna time is included with any 60-minute treatment.",
     [("Salt scrub and wrap", "75 min", "$150"), ("Cedar and sage body polish", "45 min", "$95"),
      ("Sauna and soak pass", "90 min", "$45")]),
    ("nails", "Hands and feet", "nails", "A manicurist shaping a client's nails",
     "Tools are sterilized in a medical autoclave after every guest.",
     [("Classic manicure", "30 min", "$40"), ("Gel manicure", "45 min", "$55"), ("Spa pedicure", "50 min", "$65")]),
]

def tabs():
    btns, panels = [], []
    for i, (key, name, ph, alt, line, rows) in enumerate(TREAT):
        sel = "true" if i == 0 else "false"
        btns.append(f'<button class="tabs__tab" role="tab" type="button" id="tab-{key}" aria-controls="panel-{key}" aria-selected="{sel}"{"" if i == 0 else " tabindex=\"-1\""}>{name}</button>')
        dl = "\n".join(f'                <div><dt>{n}<span class="rows__sub">{d}</span></dt><dd class="price">{p}</dd></div>' for n, d, p in rows)
        panels.append(f'''          <div class="tabs__panel" id="panel-{key}" role="tabpanel" aria-labelledby="tab-{key}" tabindex="0">
            <div class="tabs__media frame ratio-4x5">
              {img(P[ph], alt, [480, 800, 1200], 1.25, "(min-width: 64em) 30vw, (min-width: 48em) 40vw, 100vw")}
            </div>
            <div class="tabs__body">
              <h3 class="tabs__name">{name}</h3>
              <p class="muted">{line}</p>
              <dl class="rows">
{dl}
              </dl>
            </div>
          </div>''')
    return "\n".join(btns), "\n".join(panels)

TAB_BTNS, TAB_PANELS = tabs()

STATEMENT = "Every visit starts with a conversation about what hurts, what helps and how much pressure feels right. Then the room goes dark and the phone stays in the locker."
words = STATEMENT.split()
STATEMENT_SPANS = " ".join(f'<span style="--i:{i}">{w}</span>' for i, w in enumerate(words))



GALLERY = "\n".join(
    f'          <li class="frame ratio-4x5 m-zoom">{img(P[k], a, [400, 640, 960], 1.25, "(min-width: 64em) 22rem, 78vw")}</li>'
    for k, a in [("g1", "A white soaking tub by tall windows in a sunlit wood-panelled room"),
                 ("g5", "A cedar-lined sauna with a stone heater"),
                 ("g2", "Three lit candles in glass holders"),
                 ("g3", "A teacher guiding a guest through a stretch on a mat"),
                 ("g4", "Bottles of skin care and a candle on a white shelf")])

page = f'''<!doctype html>
<html lang="en-US">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Fernhollow Spa | Day Spa and Cedar Sauna in Asheville, NC</title>
  <meta name="description" content="Massage from $125, facials from $75 and a cedar sauna in downtown Asheville. Open daily from 9 a.m. Book online or call {PHONE_DISPLAY}.">
  <link rel="canonical" href="https://fernhollow-spa.example/">
  <meta name="theme-color" content="#efe9e0">
  <meta name="site-kind" content="place">
  <meta name="robots" content="noindex">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Fernhollow Spa">
  <meta property="og:title" content="Fernhollow Spa | Day Spa and Cedar Sauna in Asheville, NC">
  <meta property="og:description" content="Massage from $125, facials from $75 and a cedar sauna in downtown Asheville. Open daily from 9 a.m.">
  <meta property="og:url" content="https://fernhollow-spa.example/">
  <meta property="og:image" content="{html.escape(poster(1200, 0.525))}">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="manifest" href="site.webmanifest">

  <link rel="preconnect" href="https://images.pexels.com">
  <link rel="preload" as="image" href="{html.escape(poster(960, 0.75))}"
        imagesrcset="{html.escape(poster(640, 0.75))} 640w, {html.escape(poster(960, 0.75))} 960w, {html.escape(poster(1600, 0.5625))} 1600w, {html.escape(poster(2200, 0.5625))} 2200w"
        imagesizes="100vw" fetchpriority="high">
  <link rel="preload" as="font" type="font/woff2" href="fonts/instrument-serif-latin-400-normal.woff2" crossorigin>

  <link rel="stylesheet" href="css/tokens.css">
  <link rel="stylesheet" href="css/base.css">
  <link rel="stylesheet" href="css/motion.css">
  <link rel="stylesheet" href="css/scrollcraft.css">
  <link rel="stylesheet" href="css/site.css">

  <script>document.documentElement.classList.add('js');setTimeout(function(){{var d=document.documentElement;if(!d.classList.contains('ls-ready')&&!d.classList.contains('sc-ready'))d.classList.remove('js')}},3000)</script>

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "DaySpa",
    "name": "Fernhollow Spa",
    "url": "https://fernhollow-spa.example/",
    "image": "{poster(1200, 0.525)}",
    "telephone": "{PHONE}",
    "priceRange": "$$",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "{STREET}",
      "addressLocality": "Asheville",
      "addressRegion": "NC",
      "postalCode": "28801",
      "addressCountry": "US"
    }},
    "openingHoursSpecification": [
      {{ "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "09:00", "closes": "20:00" }},
      {{ "@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday","Sunday"], "opens": "09:00", "closes": "18:00" }}
    ]
  }}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  <header class="site-header" data-header>
    <div class="container site-header__inner">
      <a class="brand" href="#top"><svg class="brand__mark" viewBox="0 0 32 32" aria-hidden="true"><path d="M16 29V12M16 18c-5 0-9-3.5-9-9 5 0 9 3.5 9 9Zm0-3c4.5 0 8-3 8-7.5-4.5 0-8 3-8 7.5Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Fernhollow<span class="visually-hidden"> Spa, home</span></a>
      <nav class="nav" aria-label="Main">
        <ul class="nav__list">
{nav_items("nav__link")}
        </ul>
      </nav>
      <a class="btn btn--primary header-cta" href="{BOOK}">{ACTION}</a>
      <button class="menu-button" type="button" data-menu-open aria-expanded="false" aria-controls="menu">Menu</button>
    </div>
  </header>

  <dialog class="menu-sheet" id="menu" aria-label="Menu">
    <div class="menu-sheet__inner">
      <div class="menu-sheet__top">
        <span class="brand">Fernhollow</span>
        <button class="menu-button" type="button" data-menu-close>Close</button>
      </div>
      <ul class="menu-sheet__list">
{nav_items()}
      </ul>
      <a class="btn btn--primary btn--lg" href="{BOOK}">{ACTION}</a>
      <p class="muted"><a href="tel:{PHONE}">{PHONE_DISPLAY}</a></p>
    </div>
  </dialog>

  <main id="main">
    <span id="top"></span>
    <!-- HERO: the heading (with a small looping clip set into it), then a wide video card that opens on load
         and grows to the full width as you scroll. The poster photo is the LCP element and is never hidden;
         the clips load after the page, never under reduced motion or Data Saver, and a pause button is always there. -->
    <section class="vhero" aria-labelledby="hero-title" data-vhero>
      <div class="container vhero__head">
        <h1 id="hero-title" class="vhero__title"><span class="w" style="--d:0">Day</span> <span class="w" style="--d:1">spa</span> <span class="w" style="--d:2">and</span> <span class="pill" aria-hidden="true"><img src="{html.escape(PILL_POSTER)}" width="240" height="120" alt="" decoding="async"><video muted loop playsinline preload="none" data-src="{PILL_V}"></video></span> <em class="w" style="--d:3">cedar</em> <em class="w" style="--d:4">sauna</em> <span class="w" style="--d:5">in</span> <span class="w" style="--d:6">Asheville</span></h1>
        <div class="vhero__side" data-enter>
          <p class="lead">Massage from $125, facials from $75. Open daily from 9 a.m. on Millbank Street.</p>
          <div class="hero__actions">
            <a class="btn btn--primary btn--lg" href="{BOOK}" data-hero-cta>{ACTION}</a>
            <a class="link" href="#treatments">See treatments and prices<span class="link__arrow" aria-hidden="true">&rarr;</span></a>
          </div>
        </div>
      </div>
      <div class="vhero__stage">
        <div class="vhero__frame" data-sc-tone="dark">
          <img class="vhero__poster" src="{html.escape(poster(960, 0.75))}"
               srcset="{html.escape(poster(640, 0.75))} 640w, {html.escape(poster(960, 0.75))} 960w, {html.escape(poster(1600, 0.5625))} 1600w, {html.escape(poster(2200, 0.5625))} 2200w"
               sizes="100vw" width="1600" height="900" alt="A therapist's hands resting on a guest's forehead during a head massage" fetchpriority="high" decoding="async">
          <video class="vhero__video" muted loop playsinline preload="none" aria-hidden="true"
                 data-src="{HERO_V["desk"]}" data-src-mobile="{HERO_V["mob"]}"></video>
          <div class="vhero__scrim" aria-hidden="true"></div>
          <p class="vhero__caption"><span class="vhero__dot" aria-hidden="true"></span>Head, neck and scalp massage: add 30 minutes to any treatment for $45</p>
          <button class="vhero__toggle" type="button" aria-pressed="false" hidden>
            <svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M8 5v14M16 5v14" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" fill="none"/><path class="i-play" d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>
            <span class="vhero__toggle-label">Pause video</span>
          </button>
        </div>
      </div>
    </section>

    <!-- TREATMENTS: category tabs with a price list; without JS every list shows, one after another -->
    <section class="section" id="treatments" aria-labelledby="treatments-title">
      <div class="container">
        <div class="section__head" data-sc-in>
          <h2 id="treatments-title">Treatments and prices</h2>
          <p class="muted">Prices include sauna time with any treatment of 60 minutes or more. Robes, slippers and tea are on us.</p>
        </div>
        <div class="tabs" data-tabs>
          <div class="tabs__list" role="tablist" aria-label="Treatment types">
            {TAB_BTNS}
          </div>
{TAB_PANELS}
        </div>
      </div>
    </section>

    <!-- MOMENT 1 (word-highlight): one statement, words light up as you scroll -->
    <section class="statement section--surface" aria-labelledby="belief-h">
      <h2 id="belief-h" class="visually-hidden">How a visit begins</h2>
      <div data-sc-act="pin" data-sc-span="1.8" data-sc-still>
        <div class="statement__stage" data-sc-stage>
          <p class="statement__text" style="--n:{len(words)}">{STATEMENT_SPANS}</p>
        </div>
      </div>
    </section>

    <!-- MOMENT 2 (photo-chapters): a visit in three photographs -->
    <section class="chapters section" id="visit" aria-labelledby="visit-title">
      <div class="container section__head" data-sc-in>
        <h2 id="visit-title">Your visit, start to finish</h2>
        <p class="muted">Plan on about two hours for a 60-minute treatment, with time before and after.</p>
      </div>
      <div data-sc-act="pin" data-sc-span="3" data-sc-still>
        <div class="chapters__stage" data-sc-stage>
          <article class="chapters__item">
            {img(P["arrive"], "Rolled towels, candles and plants on wooden shelves", [640, 960, 1440, 1920], 0.625, "100vw")}
            <div class="chapters__panel" data-sc-cue="0 0.36 0"><h3>Arrive fifteen minutes early</h3><p>Change into a robe, pick up a warm towel and fill in a short health form.</p></div>
          </article>
          <article class="chapters__item" data-sc-reveal="down" data-sc-reveal-at="0.3 0.44">
            {img(P["treat"], "A therapist massaging a guest's back beside a bright window", [640, 960, 1440, 1920], 0.625, "100vw")}
            <div class="chapters__panel" data-sc-cue="0.32 0.68"><h3>Your treatment</h3><p>Rooms are warm, lit low and soundproofed. Your therapist checks pressure twice, then lets you rest.</p></div>
          </article>
          <article class="chapters__item" data-sc-reveal="down" data-sc-reveal-at="0.64 0.78">
            {img(P["after"], "A wood-lined relaxation room with a low bench and soft lamps", [640, 960, 1440, 1920], 0.625, "100vw")}
            <div class="chapters__panel" data-sc-cue="0.66 1 0.3 0"><h3>Stay as long as you like</h3><p>The cedar sauna, rain shower and garden lounge are yours for the rest of the afternoon.</p></div>
          </article>
        </div>
      </div>
    </section>

    <!-- THE HOUSE: split text and photograph, the photograph drifts gently against the scroll -->
    <section class="section section--surface" id="house" aria-labelledby="house-title">
      <div class="container split">
        <div class="stack" data-sc-in data-sc-stagger="70">
          <h2 id="house-title">Six rooms in an old textile mill</h2>
          <p>Fernhollow sits on the second floor of a brick mill two blocks from Pack Square. There are six treatment rooms, one of them for couples, a cedar sauna for eight and a lounge that opens onto a planted roof garden.</p>
          <p>Our therapists are licensed in North Carolina and choose their own oils and music. Ask for the same therapist each time and we will book you together.</p>
          <p><a class="link" href="{BOOK}">Book with a therapist<span class="link__arrow" aria-hidden="true">&rarr;</span></a></p>
        </div>
        <div class="frame ratio-4x5 house__media">
          {img(P["house"], "Morning fog and sun rays in a forest", [480, 800, 1200], 1.25, "(min-width: 64em) 40vw, 100vw", extra=' data-sc-parallax="-0.12"')}
        </div>
      </div>
    </section>

    <!-- PACKAGES AND MEMBERSHIP -->
    <section class="section" id="memberships" aria-labelledby="memberships-title">
      <div class="container">
        <div class="section__head" data-sc-in>
          <h2 id="memberships-title">Half days, memberships and gifts</h2>
          <p class="muted">For a longer visit, a monthly habit or someone else's birthday.</p>
        </div>
        <ul class="offers list-plain" role="list">
          <li class="offer">
            <h3 class="offer__name">The half-day reset</h3>
            <p class="offer__price"><span class="price">$345</span> <span class="muted">about 3 hours</span></p>
            <p class="muted">A 90-minute massage, the signature facial, lunch in the lounge and the sauna for the afternoon.</p>
            <a class="link" href="{BOOK}">Book the half day<span class="link__arrow" aria-hidden="true">&rarr;</span></a>
          </li>
          <li class="offer offer--feature">
            <h3 class="offer__name">Monthly membership</h3>
            <p class="offer__price"><span class="price">$99</span> <span class="muted">a month</span></p>
            <p>One 60-minute massage or facial each month, 15% off everything else and free sauna passes on weekdays. Cancel with 30 days' notice.</p>
            <a class="btn btn--primary" href="{BOOK}">Ask about membership</a>
          </li>
          <li class="offer">
            <h3 class="offer__name">Gift cards</h3>
            <p class="offer__price"><span class="price">From $50</span> <span class="muted">any amount</span></p>
            <p class="muted">Sent by email the same day or printed on card at the front desk. Valid for every treatment and never expire.</p>
            <a class="link" href="tel:{PHONE}">Call to order a gift card<span class="link__arrow" aria-hidden="true">&rarr;</span></a>
          </li>
        </ul>
      </div>
    </section>

    <!-- GALLERY: swipe rail, never auto-advancing -->
    <section class="section section--tight" aria-labelledby="gallery-title">
      <div class="container">
        <div class="section__head" data-sc-in>
          <h2 id="gallery-title">Around the house</h2>
        </div>
        <ul class="rail list-plain gallery" role="list" tabindex="0" aria-label="Photographs of the spa, scroll sideways">
{GALLERY}
        </ul>
      </div>
    </section>

    <!-- FAQ -->
    <section class="section section--surface" id="questions" aria-labelledby="questions-title">
      <div class="container split">
        <div class="section__head" data-sc-in>
          <h2 id="questions-title">Questions</h2>
          <p class="muted">Anything else, call the front desk at <a href="tel:{PHONE}">{PHONE_DISPLAY}</a>.</p>
        </div>
        <div class="faq">
          <details><summary>When should I arrive?</summary><p>Fifteen minutes before your booking, so you have time to change and fill in the health form. Late arrivals may get a shorter treatment so the next guest is not kept waiting.</p></details>
          <details><summary>What is your cancellation policy?</summary><p>Cancel or move a booking up to 24 hours ahead at no charge. Inside 24 hours we charge half the treatment price; a missed booking is charged in full.</p></details>
          <details><summary>Is gratuity included?</summary><p>No. Tips go straight to your therapist and can be added to your card at checkout or left in cash.</p></details>
          <details><summary>Where do I park?</summary><p>There is free parking for guests in the lot behind the mill, entered from Carver Lane. Bring your ticket to the desk.</p></details>
          <details><summary>Can I book a massage while pregnant?</summary><p>Yes, after your first trimester. Book the prenatal massage so we set up the side-lying cushions before you arrive.</p></details>
        </div>
      </div>
    </section>

    <!-- BOOK / FIND US -->
    <section class="section" id="book" aria-labelledby="book-title">
      <div class="container split">
        <div class="stack">
          <h2 id="book-title">Book or find us</h2>
          <address class="stack">
            <p>{STREET}, second floor<br>{CITY}</p>
            <p><a href="tel:{PHONE}">{PHONE_DISPLAY}</a></p>
          </address>
          <dl class="rows" aria-label="Opening hours">
            <div><dt>Monday to Friday</dt><dd>9 a.m. to 8 p.m.</dd></div>
            <div><dt>Saturday and Sunday</dt><dd>9 a.m. to 6 p.m.</dd></div>
          </dl>
          <p><a class="link" href="https://www.openstreetmap.org/search?query=Asheville%2C%20NC" rel="noopener noreferrer" target="_blank">Get directions<span class="link__arrow" aria-hidden="true">&rarr;</span></a></p>
        </div>

        <form class="form booking" action="#" method="post" data-demo-form novalidate>
          <h3 class="booking__title">Request a booking</h3>
          <div class="field">
            <label for="f-name">Name</label>
            <input id="f-name" name="name" autocomplete="name" required aria-describedby="f-name-error" data-error="Please enter your name.">
            <p class="field__error" id="f-name-error" aria-live="polite"></p>
          </div>
          <div class="field">
            <label for="f-contact">Email or phone</label>
            <input id="f-contact" name="contact" autocomplete="email" required aria-describedby="f-contact-error" data-error="Please add an email or phone number so we can confirm.">
            <p class="field__error" id="f-contact-error" aria-live="polite"></p>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="f-service">Treatment</label>
              <select id="f-service" name="service">
                <option>Swedish massage</option>
                <option>Deep tissue massage</option>
                <option>Hot stone massage</option>
                <option>Signature facial</option>
                <option>Salt scrub and wrap</option>
                <option>Spa pedicure</option>
                <option>The half-day reset</option>
              </select>
            </div>
            <div class="field">
              <label for="f-date">Preferred date</label>
              <input id="f-date" name="date" type="date">
            </div>
          </div>
          <div class="hp" aria-hidden="true"><label for="f-website">Website</label><input id="f-website" name="website" tabindex="-1" autocomplete="off"></div>
          <button class="btn btn--primary btn--lg" type="submit">Send booking request</button>
          <p class="form__status" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>

    <!-- CLOSE -->
    <section class="section section--brand close" aria-labelledby="close-title">
      <div class="container close__inner" data-sc-in>
        <h2 id="close-title">Your first visit includes the sauna</h2>
        <p>Book any 60-minute treatment and stay as long as you like afterward.</p>
        <p><a class="btn btn--primary btn--lg" href="{BOOK}">{ACTION}</a></p>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="site-footer__grid">
        <div class="stack">
          <p class="brand">Fernhollow Spa</p>
          <p class="muted">{STREET}, second floor<br>{CITY}</p>
          <p><a href="tel:{PHONE}">{PHONE_DISPLAY}</a></p>
        </div>
        <nav aria-label="Footer">
          <h2>Pages</h2>
          <ul>
{nav_items()}
          </ul>
        </nav>
        <div>
          <h2>Hours</h2>
          <ul>
            <li>Monday to Friday: 9 a.m. to 8 p.m.</li>
            <li>Saturday and Sunday: 9 a.m. to 6 p.m.</li>
          </ul>
        </div>
      </div>
      <p class="demo-note">Fernhollow Spa is a fictional business. This is a design demo: the address, phone number and prices are examples.</p>
      <div class="legal">
        <span>&copy; 2026 Fernhollow Spa</span>
        <a href="privacy/">Privacy</a>
        <a href="https://www.pexels.com/license/" rel="noopener noreferrer" target="_blank">Photographs and video via Pexels</a>
      </div>
    </div>
  </footer>

  <nav class="action-bar" aria-label="Quick actions">
    <a class="btn btn--primary" href="{BOOK}">{ACTION}</a>
    <a class="btn btn--secondary" href="tel:{PHONE}">Call us</a>
  </nav>

  <script src="js/scrollcraft.min.js" defer></script>
  <script src="js/site.js" defer></script>
  <script src="js/page.js" defer></script>
</body>
</html>
'''
open(OUT, "w").write(page)

