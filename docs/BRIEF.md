# Brief: Fernhollow Spa (demo)

**Purpose.** A portfolio demo to show US day-spa owners what a fast, modern spa website looks like. The business is fictional.

**Reference.** berelax.com, used only for structure: big heading hero over a row of photographs, treatment categories, booking prompt, card rows, a link-rich footer. No brand, copy, colours or images were taken from it.

**Business (fictional).** Fernhollow Spa, a day spa with a cedar sauna on the second floor of a brick mill in downtown Asheville, NC. Audience: locals and visitors in their late 20s to 60s booking a massage, facial or half day.

**Primary action.** Book a treatment (same wording in header, hero, close band and phone action bar). Secondary: call.

**Stack.** Static one-page site: plain HTML, CSS and a few small scripts, no framework, no build step needed to view. `scripts/build_index.py` regenerates `index.html` if you want to change treatments or images in one place.

**Brand.** Palette `clay-pine` (pale clay ground, green-black ink, pine-green action colour). Type `instrument-serif`: Instrument Serif for display, Instrument Sans for text, self-hosted. Muted text was darkened from #5f6158 to #5c5e55 for 4.5:1 contrast.

**Motion tier.** Expressive (portfolio piece, one step up from the spa default of balanced).
- Hero entrance: heading, line and button rise in once; the first photo settles; the other three photos follow in sequence (CSS only).
- Moment 1, word-highlight: the "how a visit begins" statement lights up word by word as you scroll.
- Moment 2, photo-chapters: "Your visit, start to finish", three full-screen photos uncovering one another with a panel of copy each.
- Quiet reveals on one block per section; a slow parallax drift on the "house" photo.
- Micro layer: buttons, links with drawn underlines, nav, tabs, cards, photo zoom on the gallery, form fields, header shadow on scroll.

**Assumptions (all fictional, labelled as such in the footer).** Address 214 Millbank Street, Asheville, NC 28801; phone (828) 555-0142 (a reserved fictional 555 number); hours 9 a.m. to 8 p.m. weekdays, 9 a.m. to 6 p.m. weekends; US prices typical for a mid-market day spa.

**Left out on purpose.** Reviews and testimonials (none are real; add a client's real Google reviews word for word). Team photos (stand-ins must not pose as staff).

## Possible additions
- Real booking integration (Vagaro, Boulevard, Mindbody or Square Appointments link or embed).
- Gift card checkout (Square or Stripe payment link).
- Separate treatment pages for local SEO ("deep tissue massage Asheville").
- Real Google reviews section.
- A journal/blog, as on the reference site.
