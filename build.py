# build.py: writes the six inner pages of the Edge Contracting concept from one template. Run from this folder:  python -I build.py
# The inner pages follow the "Westio" reference (css/west.css, js/west.js): cream page, white and charcoal cards, capital headings.
# The home page keeps its own dark design. It is only READ here (for the logo sprite, the quote form and the service-area map,
# so each of those is defined in one place) and is never written. Page copy is concept placeholder text.
# Services are the client's eight real ones, in two groups of four: Excavation & Utilities and Concrete & Demolition.
# Photos and films: the client's own job photos and clips are in assets/img/work and assets/video/work-*.mp4 (cut by photos.py).
# Slots with no fitting client photo still use free stock (Unsplash photos, Pexels clips, listed in assets/img/stock/CREDITS.txt).
import io, re

def rd(p): return io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)

home = rd('index.html')
SPRITE = re.search(r'<svg width="0" height="0".*?</symbol></svg>', home, re.S).group(0)
AR = '<span class="ar"></span>'
LOGO = '<svg viewBox="0 0 540.92 151.6"><use href="#edge-logo"/></svg>'
PREV, NEXT = '<svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg>', '<svg viewBox="0 0 16 16"><path d="m6 3 5 5-5 5"/></svg>'
TEL, MAIL = '<a href="tel:+13135550100">(313) 555-0100</a>', '<a href="mailto:hello@edgecontracting.com">hello@edgecontracting.com</a>'

# ---------- small line icons (24px grid, one stroke) ----------
ICO = {
  'house': '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 9.8V20h13V9.8"/><path d="M10 20v-5.5h4V20"/>',
  'hammer': '<g transform="rotate(40 12 12)"><path d="M6 4h9.5c2.1 0 3.6 1.3 4 3.6h-4V9H6z"/><path d="M10.2 9h3.4v12.5h-3.4z"/></g>',
  'roller': '<rect x="3.5" y="3.5" width="14" height="5.5" rx="1.2"/><path d="M17.5 6.2h3v5.3H12v3"/><rect x="10.5" y="14.5" width="3" height="6.5" rx="1"/>',
  'shield': '<path d="M12 2.5 20 5.5v6c0 4.8-3.3 8.3-8 10-4.7-1.700-8-5.200-8-10v-6z"/><path d="m8.600 11.800 2.400 2.400 4.400-4.700"/>',
  'hat': '<path d="M4 16.5a8 8 0 0 1 16 0"/><path d="M2.5 16.5h19V19h-19z"/><path d="M10 8.800V5.500h4v3.300M10 8.800v3.700M14 8.800v3.700"/>',
  'hall': '<path d="M3 9.5 12 4l9 5.5z"/><path d="M5.5 9.5V17M9.800 9.500V17M14.200 9.500V17M18.500 9.500V17M3.500 17h17M2.500 20.500h19"/>',
  'store': '<path d="M3.5 9 5 4h14l1.500 5"/><path d="M3.500 9h17v1.500a3 3 0 0 1-5.700 0 3 3 0 0 1-5.600 0 3 3 0 0 1-5.700 0z"/><path d="M5 12.500V20h14v-7.500M10 20v-4.500h4V20"/>',
  'wrench': '<path d="M14.500 3.500a5 5 0 0 0-4.600 6.900L3.500 16.800a1.900 1.900 0 0 0 2.700 2.700l6.400-6.400a5 5 0 0 0 6.900-4.600l-3 3-2.600-.600-.600-2.600z"/>',
  'person': '<circle cx="12" cy="7.500" r="3.500"/><path d="M5 20.500c.600-4 3.400-6.500 7-6.500s6.400 2.500 7 6.500"/>',
  'receipt': '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
  'broom': '<path d="M14 3 10 12"/><path d="M6.500 12h8l2 9h-12z"/><path d="M9 16v5M12 16v5"/>',
  'camera': '<path d="M4 8h3l1.500-2.500h7L17 8h3v11H4z"/><circle cx="12" cy="13.200" r="3.400"/>',
  'doc': '<path d="M6.500 3h8L18 6.500V21H6.500z"/><path d="M14.500 3v3.500H18M9.500 11h5.500M9.500 14.500h5.500M9.500 18h3"/>',
  'calendar': '<rect x="3.500" y="5" width="17" height="15.500" rx="1.500"/><path d="M3.500 9.500h17M8 3v4M16 3v4M8.500 14.700l2.300 2.300 4.400-4.600"/>',
  'layers': '<path d="M12 3.500 3.500 8 12 12.500 20.500 8z"/><path d="M3.500 12 12 16.500 20.500 12M3.500 16 12 20.500 20.500 16"/>',
  'pin': '<path d="M12 21.500s-7-6.200-7-11.500a7 7 0 0 1 14 0c0 5.300-7 11.500-7 11.500z"/><circle cx="12" cy="10" r="2.600"/>',
  'phone': '<path d="M5 4h4l1.600 4.400-2.200 1.500a11 11 0 0 0 5.700 5.700l1.500-2.200L20 15v4a1.500 1.500 0 0 1-1.600 1.500C10.600 20 4 13.400 3.500 5.600A1.500 1.500 0 0 1 5 4z"/>',
  'mail': '<rect x="3" y="5.500" width="18" height="13" rx="1.500"/><path d="m3.500 7 8.500 6.500L20.500 7"/>',
  'clock': '<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/>',
}
ico = lambda k: f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICO[k]}</svg>'
img = lambda src, alt='': f'<img src="assets/img/{src}" alt="{alt}" loading="lazy">'
def vid(src, poster):   # lazy films: they load and play only while on screen (site.js)
    return f'<video class="auto" muted loop playsinline preload="none" poster="assets/img/{poster}" data-src="assets/video/{src}"></video>'
lines = lambda ls: ' '.join(f'<span class="ln"><span>{l}</span></span>' for l in ls)   # the space keeps the words apart for screen readers

# ---------- page shell ----------
# The Google tag Kinseb set up for this site. It goes first in <head> on every page;
# index.html carries its own copy, so change both together.
GTAG = '''<!-- Google tag (Tag Manager container GTM-KWNKD9VT) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-KWNKD9VT"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());</script>'''

def head(title, desc, hero_img):
    return f'''<!doctype html>
<html lang="en">
<head>
{GTAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Edge Contracting, Metro Detroit</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/img/{hero_img}" as="image">
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/pages.css">
<link rel="stylesheet" href="css/west.css">
<noscript><style>.rv{{opacity:1;transform:none}}.ln>span,.wx .rv-ln .ln>span{{transform:none}}.top,.w-hero .label,.w-hero-lead,.w-strip{{opacity:1;transform:none}}</style></noscript>
<script>
/* Safety net: if the script never runs, show the page anyway. */
setTimeout(function(){{if(!window.edgeReady)document.body.className+=' is-in is-live no-js'}},4000);
</script>
</head>'''

def top(quote):   # the home page's header (styled in style.css): logo in the middle, the quote button on the right
    return f'''<header class="top">
    <span></span>
    <a class="top-logo" href="index.html" aria-label="Edge Contracting, home">{LOGO}</a>
    <a class="btn btn-g btn-s" href="{quote}">Get a Quote {AR}</a>
  </header>'''

def hero(slug, nav, k, ls, lead, photo, alt, stats=None, short=False, quote='contact.html'):
    strip = ''
    if stats:
        strip = '\n  <div class="w-strip">' + ''.join(
            f'<div>{ico(ic)}<b><span data-count="{n}">{n}</span>{f"<small>{u}</small>" if u else ""}</b><span>{t}</span></div>' for n, u, t, ic in stats) + '</div>'
    return f'''<section class="w-hero{' short' if short else ''}" id="top" data-nav="{nav}">
  <div class="w-hero-md"><img src="assets/img/{photo}" alt="{alt}" fetchpriority="high"></div>
  {top(quote)}
  <div class="w-hero-in"><p class="label">{k}</p><h1>{lines(ls)}</h1><p class="w-hero-lead">{lead}</p></div>{strip}
</section>'''

def head_(k, h, lead='', cls='', extra=''):
    return f'<div class="w-head{" " + cls if cls else ""}"><p class="label rv">{k}</p><h2 class="rv">{h}</h2>{f"<p class=\"rv\">{lead}</p>" if lead else ""}{extra}</div>'

FOOT = re.search(r'<footer class="foot">.*?</footer>', home, re.S).group(0)   # the home page's footer, word for word

def cta(photo, quote='contact.html'):   # the closing call on every page but Contact
    return f'''<section class="w-cta" data-nav="Get a Quote">
  <div class="w-cta-bg">{img(photo)}</div>
  <div class="w-cta-in">
    <div class="rv"><p class="label">Free site visit, no obligation</p><h2>Book a site visit<br>or ask a question.</h2><a class="btn btn-wh" href="{quote}">Get a Quote {AR}</a></div>
    <div class="w-agent rv"><small>Contact</small><b>Talk to a<br>project lead</b>
      <ul><li>{TEL}{ico('phone')}</li><li>{MAIL}{ico('mail')}</li><li><span>Mon to Fri, 7am to 5pm</span>{ico('clock')}</li><li><span>Metro Detroit, 50 miles</span>{ico('pin')}</li></ul></div>
  </div>
</section>'''

def page(slug, title, desc, body, hero_img, cta_img=None):
    return f'''{head(title, desc, hero_img)}
<body class="wx" data-page="{slug}">
{SPRITE}

<main>
{body}{cta(cta_img) if cta_img else ""}
</main>

{FOOT}

<script src="js/site.js"></script>
<script src="js/west.js"></script>
</body>
</html>
'''

# ---------- page parts ----------
def grow(k, h, text, btn, href, photo, nav):
    return f'''<section class="w-grow" data-nav="{nav}">
  <div class="w-grow-pin">
    <div class="w-grow-md">{img(photo)}</div>
    <div class="w-grow-tx"><p class="label">{k}</p><h2>{h}</h2><p>{text}</p><a class="btn btn-wh" href="{href}">{btn} {AR}</a></div>
  </div>
</section>'''

def svc(cards, group):
    out = []
    for i, c in enumerate(cards):
        incl = ''.join(f'<li>{x}</li>' for x in c['incl'])
        out.append(f'''  <article class="w-svc" id="{c['id']}" style="--i:{i}">
    <div class="w-svc-md">{c['media']}</div>
    <div class="w-svc-tx">
      <div class="w-svc-top"><span class="label">{group}</span><i>[{i + 1:02d}]</i></div>
      {ico(c['icon'])}
      <h3>{c['title']}</h3>
      <p>{c['text']}</p>
      <ul>{incl}</ul>
      <div class="w-meta"><span><small>{c['pill'][0]}</small>{c['pill'][1]}</span><span><small>{c['box'][0]}</small>{c['box'][1]}</span></div>
      <a class="btn btn-g" href="{c['href']}">{c['btn']} {AR}</a>
    </div>
  </article>''')
    return '<div class="w-stack">\n' + '\n'.join(out) + '\n</div>'

def floats(k, h, photo, cards, nav, sid):
    cs = ''.join(f'<article class="w-fc">{ico(ic)}<small>{i + 1:02d}.</small><b>{t}</b><p>{p}</p></article>' for i, (ic, t, p) in enumerate(cards))
    return f'''<section class="w-float" id="{sid}" data-nav="{nav}">
  <div class="w-float-bg">{img(photo)}<div><p class="label">{k}</p><h2>{h}</h2></div></div>
  <div class="w-float-cards">{cs}</div>
</section>'''

def arrows(what):
    return f'<div class="w-arrows"><button type="button" class="dk-prev" aria-label="Previous {what}">{PREV}</button><button type="button" class="dk-next" aria-label="Next {what}">{NEXT}</button></div>'

def deck(items, what):   # items: (heading, text, small line above, photo, alt)
    n = len(items)
    panes = ''.join(f'<div class="dk-p{" on" if i == 0 else ""}"><span class="meta">{m}</span><h3>{h}</h3><p>{p}</p></div>' for i, (h, p, m, _, _) in enumerate(items))
    media = ''.join(f'<img class="dk-m{" on" if i == 0 else ""}" src="assets/img/{ph}" alt="{alt}" loading="lazy">' for i, (*_, ph, alt) in enumerate(items))
    dots = ''.join(f'<button type="button" aria-label="{what.capitalize()} {i + 1}"></button>' for i in range(n))
    return f'''<div class="w-sl rv" data-deck role="group" aria-roledescription="carousel" aria-label="{what.capitalize()}s">
    <div class="w-sl-card"><div class="w-sl-n"><span class="dk-n">01</span><small>/ {n:02d}</small></div><div class="w-sl-ps" aria-live="polite">{panes}</div><div class="w-dots">{dots}</div></div>
    <div class="w-sl-md">{media}{arrows(what)}</div>
  </div>'''

STAR = '<svg viewBox="0 0 20 20"><path d="M10 1.5l2.6 5.5 6 .7-4.4 4.1 1.1 6-5.3-3-5.3 3 1.1-6L1.4 7.7l6-.7z"/></svg>'
STARO = STAR.replace('<svg ', '<svg class="o" ')
REVS = [  # placeholder reviews (no faces), to be replaced with the client's real ones
  (5, 'They priced the septic field once and that was the price. The same project lead was there from the first visit to the final grade.', 'Rachel M.', 'Homeowner, Milford'),
  (5, 'Water and sewer taps for our new build were in and inspected before the framers showed up. No waiting on anyone.', 'Daniel K.', 'Home builder, Canton'),
  (5, 'Old driveway out on Monday, new one poured on Wednesday. Clear photos and updates every evening.', 'Linda P.', 'Homeowner, Livonia'),
  (4, 'Good crew and a tidy site. Rain pushed the pour back two days, but we were told straight away and the end date held.', 'Marcus T.', 'Property manager, Troy'),
  (5, 'Our basement wall was bowing in. They braced the house, dug it out and poured a new one. Dry ever since.', 'Priya S.', 'Homeowner, Novi'),
  (5, 'They handled the permits and the utility locates for our shop pad. We just told them where the building was going.', 'Omar H.', 'Business owner, Romulus'),
  (5, 'The old garage was gone in a day and the lot was graded flat. You would not know it had been there.', 'Grace L.', 'Homeowner, Dearborn'),
  (5, 'Pad, foundation and approach for our new unit, all from one crew on one schedule.', 'Steven W.', 'Developer, Ann Arbor')]
def reviews(photo, h='Words from homeowners and builders.'):
    panes = ''.join(f'<div class="dk-p{" on" if i == 0 else ""}"><div class="stars" role="img" aria-label="{n} out of 5">{STAR * n}{STARO * (5 - n)}</div><p>“{t}”</p><div class="w-who"><b>{nm}</b><small>{role}</small></div></div>'
                    for i, (n, t, nm, role) in enumerate(REVS))
    media = f'<img class="still" src="assets/img/{photo}" alt="" loading="lazy">'
    return f"""<section class="w-sec wide" id="reviews" data-nav="Reviews">
  {head_('Reviews', h, cls='c')}
  <div class="w-sl rev rv" data-deck data-auto="7000" role="group" aria-roledescription="carousel" aria-label="Customer reviews">
    <div class="w-sl-card"><div class="w-sl-ps" aria-live="off">{panes}</div></div>
    <div class="w-sl-md">{media}{arrows('review')}</div>
  </div>
</section>"""

def faq(title, lead, qs):
    items = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}<i></i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(qs))   # the first answer is open to start with
    return f"""<section class="w-sec" id="faq" data-nav="Questions">
  <div class="faq">
    <div class="faq-l"><p class="label rv">Questions</p><h2 class="rv">{title}</h2><p class="sec-lead rv">{lead}</p></div>
    <div class="faq-q rv">{items}</div>
  </div>
</section>"""

ICO.update({  # two more, on the same 24px grid: a drain pipe run and a cube of concrete
  'pipe': '<path d="M3 8h6a3 3 0 0 1 3 3v2a3 3 0 0 0 3 3h6"/><path d="M3 5.500v5M21 13.500v5"/>',
  'block': '<path d="M12 3.500 20 8v8l-8 4.500L4 16V8z"/><path d="M4 8l8 4.500L20 8M12 12.500v8"/>',
})
LOCATE = 'Buried lines are located and marked through MISS DIG 811 before any digging starts.'
S = 'stock/'   # free stock
W = 'work/'    # the client's own job photos
pages = {}
num = lambda n, u, t: f'<div><b><span data-count="{n}">{n}</span>{f"<small>{u}</small>" if u else ""}</b><span>{t}</span></div>'
row = lambda ic, t, p: f'<li>{ico(ic)}<b>{t}</b><p>{p}</p></li>'
tile = lambda ph, t, p, href='projects.html': f'<a class="w-tile rv" href="{href}">{img(ph)}<b>{t}</b><span>{p}</span></a>'
flush = lambda s: s.replace('class="w-sec"', 'class="w-sec flush"')

# ---------------- About ----------------
pages['about'] = page('about', 'About', 'Edge Contracting is a Metro Detroit excavation and concrete contractor: septic fields, water and sewer taps, building pads, foundations, basement walls, driveways and demolition.', f"""
{hero('about', 'About', 'About Edge Contracting', ['One team, from', 'first site visit', 'to final grade.'], 'Excavation, underground utilities, concrete and demolition for homes and small commercial sites within 50 miles of Metro Detroit.',
      W + 'about-hero.jpg', 'A compact excavator on a newly laid stone base at dusk')}
<section class="w-sec" id="overview" data-nav="Overview">
  {head_('Company overview', 'An excavation and concrete contractor for homes and small businesses.', 'Septic fields, water and sewer taps, building pads, foundations, basement walls, concrete driveways and demolition. One accountable team runs every job, from estimate to final grade.')}
  <div class="w-over">
    <div class="w-ph rv">{img(W + 'about-overview.jpg', 'A compact excavator and a track loader beside a pile of stone')}</div>
    <div>
      <div class="w-nums rv">{num(50, 'mi', 'Service radius')}{num(8, '', 'Core services')}{num(2, '', 'Sectors served')}{num(1, '', 'Accountable team')}</div>
      <div class="w-say rv"><div><p>“The person who prices your job is the person who runs it. We still work that way, and we keep our jobs close enough to visit every day.”</p><small>Our one rule <i>/ since the first crew</i></small></div><div class="w-ph">{img(S + 'about-quote.jpg')}</div></div>
    </div>
  </div>
</section>
{grow('What we do', 'The groundwork everything else is built on.', 'From a septic field behind one house to the pad and foundation for a new shop, the same crew and the same project lead see it through.', 'See Our Projects', 'projects.html', W + 'about-grow.jpg', 'What We Do')}
<section class="w-sec wide" id="values" data-nav="How We Work">
  <div class="w-split">
    <div class="w-ph rv">{img(W + 'about-split.jpg', 'A small excavator parked at the edge of a field')}</div>
    <div class="w-card rv">
      <p class="label">How we work</p><h2>Three things we don’t compromise on.</h2>
      <p>Every job gets the same care before, during and after the work.</p>
      <ul class="w-rows">
        {row('person', 'One project lead, start to finish', 'The person who walks your site and prices the job is the person you call until the final grade is signed off.')}
        {row('receipt', 'A clear price before we start', 'A written scope and a fixed price after the site visit. If we hit something unexpected underground, you see the cost in writing first.')}
        {row('broom', 'A clean, safe site every day', 'Open trenches fenced or plated, mud kept off the road and the site tidied before we leave.')}
      </ul>
    </div>
  </div>
</section>
<section class="w-sec wide flush" id="work" data-nav="Our Work">
  {head_('What we take on', 'Four kinds of work, one team.', 'Homes and small commercial sites across Metro Detroit, from Ann Arbor to Mount Clemens.')}
  <div class="w-tiles">
    {tile(W + 'about-tile-utilities.jpg', 'Septic, water and sewer', 'Septic fields and service taps.', 'excavation.html')}
    {tile(W + 'about-tile-pads.jpg', 'Building pads', 'Cleared, graded and compacted.', 'excavation.html#pads')}
    {tile(W + 'about-tile-foundations.jpg', 'Foundations and basement walls', 'Footings, walls and slabs.', 'concrete.html')}
    {tile(W + 'about-tile-demolition.jpg', 'Driveways and demolition', 'New concrete in, old structures out.', 'concrete.html#driveways')}
  </div>
</section>
{reviews(S + 'about-reviews.jpg')}
{faq('Got questions?', f'Still wondering about something? Call us at {TEL} or <a href="contact.html#quote">send us a message</a>.', [
  ('What kind of work do you take on?', 'Septic fields, water and sewer taps, building pads, new building foundations, basement walls, concrete driveways and demolition, for homes and small commercial sites.'),
  ('Which areas do you cover?', 'Homes and small commercial sites within 50 miles of Metro Detroit. You can check your ZIP code on the contact page.'),
  ('Do I need to be there while you work?', 'Only for the first visit and the final walk-round. In between, your project lead sends a photo update at the end of every working day.'),
  ('What does a site visit cost?', 'Nothing. It’s free, it’s usually booked within a week, and there’s no obligation to go ahead.')])}
""", W + 'about-hero.jpg', S + 'about-cta.jpg')

# ---------------- Excavation & Utilities ----------------
ask = lambda t, i: f'contact.html?type={t}&svc={i}'
pages['excavation'] = page('excavation', 'Excavation &amp; Utilities', 'Septic fields, water taps, sewer taps and building pads across Metro Detroit, run by one crew and one project lead.', f"""
{hero('excavation', 'Excavation', 'Excavation &amp; utilities', ['Septic fields,', 'water and sewer taps,', 'building pads.'], 'The digging and underground work that has to be right before anything gets built on top of it.',
      W + 'exc-hero.jpg', 'An excavator on a graded site with the sun behind it',
      [(4, '', 'Excavation and utility services', 'layers'), (2, '', 'Sectors: homes and small commercial', 'hall'), (1, '', 'Project lead, start to finish', 'person'), (50, 'mi', 'Service radius', 'pin')])}
<section class="w-sec wide" id="services" data-nav="Services">
  {head_('Four excavation services', 'What we dig, lay and grade.', 'Pick the one closest to your project. If it spans more than one, that’s normal: one team handles all of it.')}
  {svc([
    dict(id='septic', icon='layers', media=vid('work-septic.mp4', W + 'poster-work-septic.jpg'), title='Septic fields',
         text='New septic fields and replacements for homes and small commercial sites: tank, drain field, backfill and final grade.',
         incl=['New systems', 'Field replacements', 'Tank and line installs', 'Backfill and grading'], pill=('Typical time on site', '3 to 5 days'), box=('Starts with', 'Site and soil review'),
         btn='Ask About a Septic Field', href=ask('Excavation', 0)),
    dict(id='water', icon='pipe', media=img(W + 'exc-water.jpg', 'A new service line laid in an open trench, with the excavator behind it'), title='Water taps',
         text='A new water service from the main to your building: the tap, the service line, and the trench put back as we found it.',
         incl=['Tap at the main', 'Service line to the building', 'Trenching and bedding', 'Surface restored'], pill=('Typical time on site', '1 to 2 days'), box=('Starts with', 'Utility locate'),
         btn='Ask About a Water Tap', href=ask('Excavation', 1)),
    dict(id='sewer', icon='pipe', media=img(W + 'exc-sewer.jpg', 'Looking down into a shored trench at an exposed pipe'), title='Sewer taps',
         text='A new connection to the municipal sewer: the tap, the lateral to the building, and the inspection before we backfill.',
         incl=['Tap at the main', 'Lateral to the building', 'Cleanouts', 'Inspection before backfill'], pill=('Typical time on site', '1 to 3 days'), box=('Starts with', 'Utility locate'),
         btn='Ask About a Sewer Tap', href=ask('Excavation', 2)),
    dict(id='pads', icon='block', media=vid('work-pads.mp4', W + 'poster-work-pads.jpg'), title='Building pads',
         text='A cleared, graded and compacted pad, ready for a house, garage, pole barn or slab.',
         incl=['Clearing and stripping', 'Cut and fill', 'Compaction', 'Drainage away from the pad'], pill=('Typical time on site', '2 to 5 days'), box=('Starts with', 'Site walk and stakes'),
         btn='Ask About a Building Pad', href=ask('Excavation', 3))], 'Excavation')}
</section>
{floats('On every dig', 'What’s always included.', W + 'exc-float.jpg', [
  ('pin', 'Utilities located first', LOCATE),
  ('doc', 'Permits and inspections handled', 'We pull the permits, book the inspections and meet the inspector on site.'),
  ('camera', 'A photo update every day', 'A short message from your project lead at the end of each working day.'),
  ('receipt', 'One fixed price, in writing', 'Anything that changes on site is priced in writing before work on it begins.'),
  ('layers', 'Backfilled and graded', 'Trenches are backfilled, compacted and graded so water runs away from the building.'),
  ('shield', 'Workmanship guaranteed', 'Guaranteed in writing. If anything we built isn’t right, we come back.')], 'Always Included', 'included')}
<section class="w-sec wide" id="work" data-nav="Recent Digs">
  {head_('Recent digs', 'The jobs we’re asked for most.', 'Septic replacements, service taps for new builds and building pads make up most of our excavation work. Finished jobs are on the projects page.')}
  <div class="w-tiles t3">
    {tile(W + 'exc-tile-1.jpg', 'Septic fields', 'New fields and replacements.')}
    {tile(W + 'exc-tile-2.jpg', 'Water and sewer taps', 'Service connections for new builds and upgrades.')}
    {tile(W + 'exc-tile-3.jpg', 'Building pads', 'Cleared, graded and compacted.')}
  </div>
</section>
{flush(faq('Questions about excavation.', 'Anything else, call us. The project lead who picks up is the one who would run your job.', [
  ('Do you handle permits and inspections?', 'Yes. We pull the permits the job needs, book the inspections and are on site for them, so you don’t have to chase the county or the city.'),
  ('Do you locate buried utilities first?', 'Always. Lines are located and marked through MISS DIG 811 before we dig, and we dig by hand close to anything that is marked.'),
  ('How long does a septic field take?', 'Most replacements take three to five days on site once the permit is in hand. You get a schedule before we start.'),
  ('What happens to my yard afterwards?', 'Trenches are backfilled, compacted and graded. We leave the site clean and ready for seed, sod or paving.')]))}
""", W + 'exc-hero.jpg', W + 'exc-cta.jpg')

# ---------------- Concrete & Demolition ----------------
POURS = ['Footings', 'Foundation walls', 'Basement walls', 'Garage and shop slabs', 'Driveways and approaches', 'Sidewalks and pads', 'Garage and shed removal', 'House demolition']
pages['concrete'] = page('concrete', 'Concrete &amp; Demolition', 'New building foundations, basement walls, concrete driveways and demolition for homes and small commercial sites in Metro Detroit.', f"""
{hero('concrete', 'Concrete', 'Concrete &amp; demolition', ['Foundations,', 'walls, driveways', 'and demolition.'], 'Formed and poured by the same crew that dug the hole, or cleared so you can start again.',
      W + 'con-hero.jpg', 'New footings with reinforcing steel set out beside a brick building',
      [(4, '', 'Concrete and demolition services', 'block'), (2, '', 'Sectors: homes and small commercial', 'hall'), (1, '', 'Project lead, start to finish', 'person'), (50, 'mi', 'Service radius', 'pin')])}
<section class="w-sec wide" id="services" data-nav="Services">
  {head_('Four concrete and demolition services', 'What we pour and what we clear.', 'We plan the work around your builder, your inspections and the weather, not the other way round.')}
  {svc([
    dict(id='foundations', icon='block', media=vid('work-pour.mp4', W + 'poster-work-pour.jpg'), title='New building foundations',
         text='Footings, foundation walls and slabs for new homes, additions, garages and small commercial buildings.',
         incl=['Footings', 'Foundation walls', 'Slabs on grade', 'Drain tile and waterproofing'], pill=('Typical time on site', '1 to 2 weeks'), box=('Starts with', 'Plans and stakeout'),
         btn='Ask About a Foundation', href=ask('Concrete', 0)),
    dict(id='basement-walls', icon='layers', media=img(W + 'con-walls.jpg', 'Newly poured foundation walls beside a house'), title='New basement walls',
         text='Poured concrete basement walls for new builds, and replacement of walls that are bowing, cracked or leaking.',
         incl=['New poured walls', 'Wall replacement', 'Waterproofing', 'Backfill and grading'], pill=('Typical time on site', '1 to 2 weeks'), box=('Starts with', 'Inspection and measure'),
         btn='Ask About Basement Walls', href=ask('Concrete', 1)),
    dict(id='driveways', icon='house', media=img(W + 'con-driveways.jpg', 'A new concrete drive beside a newly built home'), title='Concrete driveways',
         text='New driveways and replacements: the old surface out, a compacted base in, then poured, finished and jointed.',
         incl=['Tear-out and haul-off', 'Compacted base', 'Pour and finish', 'Approaches and aprons'], pill=('Typical time on site', '2 to 4 days'), box=('Starts with', 'Measure and price'),
         btn='Ask About a Driveway', href=ask('Concrete', 2)),
    dict(id='demolition', icon='hammer', media=vid('work-demo.mp4', W + 'poster-work-demo.jpg'), title='Demolition',
         text='Houses, garages, sheds, slabs and old foundations taken down and hauled away, with the site left graded.',
         incl=['Houses and garages', 'Slabs and foundations', 'Haul-off and disposal', 'Site graded'], pill=('Typical time on site', '1 to 5 days'), box=('Starts with', 'Utility disconnects'),
         btn='Ask About Demolition', href=ask('Concrete', 3))], 'Concrete')}
</section>
<section class="w-sec wide flush" id="sectors" data-nav="What We Pour">
  {head_('What we pour and remove', 'Eight things we’re asked for.', 'For homeowners, builders and small commercial sites.')}
  <ul class="w-cells">{''.join(f'<li class="rv"><small>{i + 1:02d}.</small><b>{s}</b></li>' for i, s in enumerate(POURS))}</ul>
</section>
{grow('Ready for the builder', 'Poured on the day your builder needs it.', 'We schedule the pour around the inspection, the weather and the trades coming in behind us.', 'Request a Quote', 'contact.html?type=Concrete', W + 'con-grow.jpg', 'On Schedule')}
<section class="w-sec wide" id="work" data-nav="Recent Work">
  {head_('Recent concrete work', 'What we pour and clear.', 'Foundations, driveways and tear-downs make up most of this side of our work. Finished jobs are on the projects page.')}
  <div class="w-tiles t3">
    {tile(W + 'con-tile-1.jpg', 'Foundations', 'Footings, walls and slabs.')}
    {tile(W + 'con-tile-2.jpg', 'Driveways and flatwork', 'Driveways, approaches and pads.')}
    {tile(W + 'con-tile-3.jpg', 'Demolition', 'Houses, garages and old concrete.')}
  </div>
</section>
{flush(faq('Questions about concrete and demolition.', 'Tell us what’s going on the site next. We plan the work back from it.', [
  ('Do you dig and pour, or only pour?', 'Both. The same crew excavates, forms, pours and backfills, so there’s one schedule and one price.'),
  ('Can you pour in cold weather?', 'Often, yes. We plan pours around the forecast and protect fresh concrete from frost. If the weather won’t allow it, we tell you before the truck is ordered.'),
  ('What happens to the debris?', 'Concrete, brick and clean fill are hauled away, and recycled where we can. The site is left graded, not as a hole.'),
  ('Are you insured?', 'Yes: general liability and workers’ comp, with certificates sent to you or your builder before we start.')]))}
""", W + 'con-hero.jpg', S + 'con-cta.jpg')

# ---------------- Projects ----------------
ALL = [  # photo, name, kind, sector, group, description. The photos are the client's own; names and captions describe what each photo shows, for the client to confirm.
  ('proj-1.jpg', 'Septic Tank Install', 'Septic system', 'Residential', 'exc', 'A new tank set in the ground and piped, ready for inspection and backfill.'),
  ('proj-2.jpg', 'Service Line Trench', 'Water and sewer taps', 'Commercial', 'exc', 'A new service line laid in an open trench and bedded before backfill.'),
  ('proj-3.jpg', 'New Home Building Pad', 'Building pad', 'Residential', 'exc', 'A lot stripped and cut, with a stone base laid for a new house.'),
  ('proj-4.jpg', 'Addition Footings', 'New foundation', 'Commercial', 'con', 'Footings and reinforcing steel set out for an addition to an existing building.'),
  ('proj-5.jpg', 'Foundation Walls', 'Basement walls', 'Residential', 'con', 'New foundation walls formed and poured for a home addition.'),
  ('proj-6.jpg', 'Driveway and Approach', 'Concrete driveway', 'Residential', 'con', 'A new concrete drive poured beside a row of new homes.'),
  ('proj-7.jpg', 'Shop Floor Slab', 'Foundation and slab', 'Commercial', 'con', 'The base graded, the vapour barrier down and the mesh set, ready for the pour.'),
  ('proj-8.jpg', 'House Demolition', 'Demolition', 'Residential', 'con', 'A house taken down and hauled away, with the lot left clear.'),
  ('proj-9.jpg', 'Commercial Building Pad', 'Building pad', 'Commercial', 'exc', 'A raised pad built up, graded and compacted beside an existing lot.'),
  ('proj-10.jpg', 'Park Site Grading', 'Site grading', 'Commercial', 'exc', 'A park site graded and shaped around new play equipment.')]
FEAT = [ALL[i] for i in (0, 3, 5, 7, 2, 9)]
GROUP = {'exc': 'Excavation', 'con': 'Concrete'}
def post(ph, name, kind, where, t, _d):
    return f'    <article class="w-post rv" data-t="{t}"><div class="w-post-md"><img src="assets/img/{W}{ph}" alt="{name}" loading="lazy"><span class="w-tag">{GROUP[t]}</span></div><h3>{name}</h3><p>{kind} · {where}</p></article>'
FILTER = '<div class="w-filter rv" id="wFilter" role="group" aria-label="Filter projects"><button type="button" class="on" data-f="all" aria-pressed="true">All</button><button type="button" data-f="exc" aria-pressed="false">Excavation &amp; Utilities</button><button type="button" data-f="con" aria-pressed="false">Concrete &amp; Demolition</button></div>'
pages['projects'] = page('projects', 'Projects', 'Recent excavation, utility, concrete and demolition projects by Edge Contracting across Metro Detroit.', f"""
{hero('projects', 'Projects', 'Projects', ['Recent work across', 'Metro Detroit.'], 'Septic fields, service taps, building pads, foundations, driveways and demolition, for homes and small commercial sites.',
      W + 'proj-hero.jpg', 'A wide graded dirt site beside a park')}
<section class="w-sec wide" id="finest" data-nav="Finest Work">
  {head_('Featured', 'Our finest work.', 'Six recent jobs. Use the arrows, or swipe.')}
  {deck([(n, d, f'{k} &nbsp;·&nbsp; {w}', W + ph, n) for ph, n, k, w, _t, d in FEAT], 'project')}
</section>
<section class="w-sec wide" id="grid" data-nav="All Projects">
  {head_('All projects', 'Ten recent jobs.', cls='bar', extra=FILTER)}
  <div class="w-posts">
{chr(10).join(post(*p) for p in ALL)}
  </div>
</section>
{reviews(S + 'proj-reviews.jpg', 'What our clients say.').replace('class="w-sec wide"', 'class="w-sec wide flush"')}
""", W + 'proj-hero.jpg', S + 'proj-cta.jpg')

# ---------------- Process ----------------
STEPS = [('Walk and price', 'We start on your site. We measure, check access and what’s underground, and come back with a written scope and a fixed price, usually within a week.', 'Week 1', S + 'proc-step-1.jpg', 'A ruler lying across a set of site plans'),
         ('Permits and locates', 'We pull the permits and have buried utilities located and marked through MISS DIG 811 before a machine moves.', 'Weeks 1 to 2', S + 'proc-step-2.jpg', 'A surveying instrument set up on a site'),
         ('Dig, connect and pour', 'One crew, one project lead, and an update from them at the end of every working day, with photos.', 'Week 3', W + 'proc-step-3.jpg', 'An excavator digging beside a house under construction'),
         ('Inspect, backfill and grade', 'Inspections are passed before anything is covered. Then we backfill, compact and grade, and walk it with you.', 'Week 4', W + 'proc-step-4.jpg', 'The ground backfilled and graded along the side of a house')]
pages['process'] = page('process', 'Process', 'How an Edge Contracting project runs: site visit and price, permits and utility locates, the dig or pour, then inspection, backfill and grade.', f"""
{hero('process', 'Process', 'How a project runs', ['Four steps, from', 'first site visit', 'to final grade.'], 'The same four steps on every job, whether it’s one water tap or the pad and foundation for a new building.',
      W + 'proc-hero.jpg', 'Excavators and loaders lined up in the yard')}
<section class="w-sec wide" id="steps" data-nav="Four Steps">
  {head_('The four steps', 'What happens, and when.', 'Timings are for a typical septic field. You get your own schedule before we start.')}
  {deck(STEPS, 'step')}
</section>
{floats('While we’re on site', 'What you can count on.', S + 'proc-float.jpg', [
  ('camera', 'An update every day', 'A short message with photos from your project lead at the end of each working day.'),
  ('doc', 'Permits handled', 'We pull the permits, book the inspections and meet the inspector on site.'),
  ('pin', 'Utilities located', LOCATE),
  ('receipt', 'No surprise costs', 'If we hit something unexpected underground we stop, show you, and price it in writing first.'),
  ('calendar', 'Payments follow the steps', 'A deposit holds your start date, then you only pay for work that’s done.'),
  ('shield', 'Guaranteed in writing', 'We come back if anything we built isn’t right.')], 'On Site', 'promise')}
<section class="w-sec wide" id="who" data-nav="Where It Starts">
  <div class="w-split">
    <div class="w-ph rv">{img(S + 'proc-split.jpg', 'A set of building plans')}</div>
    <div class="w-card rv">
      <p class="label">Step one</p><h2>It starts with a free site visit.</h2>
      <p>Usually booked within a week, with no obligation to go ahead.</p>
      <ul class="w-rows">
        {row('person', 'We come to you', 'A project lead walks the site, measures up and checks access for machines and trucks.')}
        {row('receipt', 'You get a written scope', 'A clear list of what is and isn’t included, with one fixed price.')}
        {row('calendar', 'You get a start date', 'Based on the permit, the weather and how long materials take to arrive.')}
      </ul>
    </div>
  </div>
</section>
{flush(faq('Questions about how we work.', 'If your project doesn’t fit the usual four steps, we’ll tell you how it will run before you sign.', [
  ('How soon can you start?', 'Site visits are usually booked within a week. Start dates depend on permits and the weather; you get a date with your price.'),
  ('Do you take a deposit?', 'A deposit secures your start date, then payments follow the four steps, so you only pay for work that’s done.'),
  ('What if something unexpected comes up?', 'We stop, show you, and price it in writing. Nothing extra goes ahead without your sign-off.'),
  ('Is the work guaranteed?', 'Yes. Our workmanship is guaranteed in writing, and we come back if anything we built isn’t right.')]))}
""", W + 'proc-hero.jpg', S + 'proc-cta.jpg')

# ---------------- Contact ----------------
home_contact = re.search(r'<section class="contact" id="contact".*?</section>', home, re.S).group(0)
home_area = re.search(r'<div class="area-in">.*?</svg>\n    </div>\n  </div>', home, re.S).group(0)
form = re.search(r'<form class="form rv" id="quote".*?</form>', home_contact, re.S).group(0)
form = form.replace('novalidate>', 'novalidate>\n    <p>Tell us a little about the job. A project lead replies within one working day.</p>', 1)
run = ''.join(f'<div class="w-ph">{img(f"{W}contact-run-{i}.jpg")}</div>' for i in range(1, 9))
pages['contact'] = page('contact', 'Contact', 'Request a quote from Edge Contracting, check your ZIP code is in our 50-mile service area, or call (313) 555-0100.', f"""
{hero('contact', 'Contact', 'Contact', ['Tell us about', 'your site.'], 'Send the form, call, or check your ZIP code first. A project lead gets back to you within one working day.',
      W + 'contact-hero.jpg', 'A row of newly built homes on a freshly graded site', short=True, quote='#quote')}
<section class="w-sec" id="contact" data-nav="Quote Form">
  <div class="w-contact">
    <div>
      <p class="label rv">Plan your project</p><h2 class="rv">We’re here to help you break ground.</h2>
      <dl class="w-info rv">
        <div><dt>Call</dt><dd>{TEL}</dd></div>
        <div><dt>Email</dt><dd>{MAIL}</dd></div>
        <div><dt>Hours</dt><dd>Mon to Fri, 7am to 5pm</dd></div>
        <div><dt>Service area</dt><dd>Metro Detroit, Michigan, 50-mile radius</dd></div>
      </dl>
    </div>
    {form}
  </div>
</section>
<section class="w-sec wide flush" id="area" data-nav="Service Area">
  <div class="w-dark">
  {home_area}
  </div>
</section>
<div class="w-run" aria-hidden="true"><div class="w-run-in">{run}{run}</div></div>
""", W + 'contact-hero.jpg')

for slug, html in pages.items():
    assert 'index.html' in html and html.count('<h1') == 1, slug
    wr(f'{slug}.html', html)
print('wrote', ', '.join(f'{k}.html' for k in pages), '(index.html is not touched)')
