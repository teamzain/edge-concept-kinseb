# build.py: writes the six inner pages of the Edge Contracting concept from one template. Run from this folder:  python -I build.py
# The inner pages follow the "Westio" reference (css/west.css, js/west.js): cream page, white and charcoal cards, capital headings.
# The home page keeps its own dark design. It is only READ here (for the logo sprite, the quote form and the service-area map,
# so each of those is defined in one place) and is never written. Page copy is concept placeholder text.
# Photos: every page has its own (assets/img/stock, free Unsplash photos listed in CREDITS.txt there); only Projects shows the project photos.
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
def head(title, desc, hero_img):
    return f'''<!doctype html>
<html lang="en">
<head>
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
    <div class="rv"><p class="label">Free walkthrough, no obligation</p><h2>Book a walkthrough<br>or ask a question.</h2><a class="btn btn-wh" href="{quote}">Get a Quote {AR}</a></div>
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
REVS = [  # placeholder reviews (no faces), to be replaced with the client's real ones; each is shown beside a project photo
  (5, 'They priced the kitchen once and that was the price. The same project lead was there from the first visit to the last day.', 'Rachel M.', 'Homeowner, Royal Oak', 'kitchen-after.jpg'),
  (5, 'Our café fit-out was done around our opening date, with the noisy work early in the morning. We opened on time.', 'Daniel K.', 'Café owner, Ferndale', 'shopfront.jpg'),
  (5, 'Storm damage on a Friday, tarped the same day and a new roof the week after. Clear photos and updates every evening.', 'Linda P.', 'Homeowner, Livonia', 'roof-after.jpg'),
  (4, 'Good crew and a tidy site. One delivery slipped a week, but we were told straight away and the end date held.', 'Marcus T.', 'Property manager, Troy', 'garage.jpg'),
  (5, 'We added a bedroom and finished the basement. Dust walls up every day, and they kept a path clear for the kids.', 'Priya S.', 'Homeowner, Novi', 'living.jpg'),
  (5, 'They handled the landlord’s paperwork and the permits for our office suite. We just picked the finishes.', 'Omar H.', 'Agency founder, Detroit', 'mill.jpg'),
  (5, 'Our old corner building looks like it did in the 1920s again. The before and after photos say it all.', 'Grace L.', 'Building owner, Detroit', 'corner-day.jpg'),
  (5, 'Planned maintenance on our two retail units means problems get fixed before tenants notice them.', 'Steven W.', 'Landlord, Dearborn', 'media.jpg')]
def reviews(photo, h='Words from homeowners and businesses.'):
    panes = ''.join(f'<div class="dk-p{" on" if i == 0 else ""}"><div class="stars" role="img" aria-label="{n} out of 5">{STAR * n}{STARO * (5 - n)}</div><p>“{t}”</p><div class="w-who"><b>{nm}</b><small>{role}</small></div></div>'
                    for i, (n, t, nm, role, _) in enumerate(REVS))
    media = f'<img class="still" src="assets/img/{photo}" alt="" loading="lazy">'
    return f'''<section class="w-sec wide" id="reviews" data-nav="Reviews">
  {head_('Reviews', h, cls='c')}
  <div class="w-sl rev rv" data-deck data-auto="7000" role="group" aria-roledescription="carousel" aria-label="Customer reviews">
    <div class="w-sl-card"><div class="w-sl-ps" aria-live="off">{panes}</div></div>
    <div class="w-sl-md">{media}{arrows('review')}</div>
  </div>
</section>'''

def faq(title, lead, qs):
    items = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}<i></i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(qs))   # the first answer is open to start with
    return f'''<section class="w-sec" id="faq" data-nav="Questions">
  <div class="faq">
    <div class="faq-l"><p class="label rv">Questions</p><h2 class="rv">{title}</h2><p class="sec-lead rv">{lead}</p></div>
    <div class="faq-q rv">{items}</div>
  </div>
</section>'''

PROJ = {'corner': ('Woodward Corner Building', 'Commercial renovation', 'A derelict corner block, brought back as shopfronts and offices.'),
        'res': ('Hillside Residence', 'New home construction', 'A custom home taken from bare slab to move-in.'),
        'kitchen': ('Maple Street Kitchen', 'Kitchen remodel', 'Stripped to the studs and rebuilt around one long island.'),
        'roof': ('Colonial Re-Roof', 'Roof replacement', 'Storm damage cleared, decking repaired, new roof on.')}
def ba_sec(k, h, lead, keys, nav='Before &amp; After', sid='work'):   # the ids are the ones site.js drives
    tabs = [(key, *PROJ[key]) for key in keys]
    t = ''.join(f'<button class="wt{" on" if i == 0 else ""}" type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-k="{key}"><small>{i + 1:02d}</small><b>{n}</b><span>{s}</span><span class="wt-d">{d}</span></button>' for i, (key, n, s, d) in enumerate(tabs))
    k0, n0 = tabs[0][0], tabs[0][1]
    return f'''<section class="w-sec wide flush" id="{sid}" data-nav="{nav}">
  <div class="w-dark">
    {head_(k, h, lead)}
    <div class="ba rv" id="ba" style="--x:50%">
      <img class="ba-img" id="baAfter" src="assets/img/{k0}-after.jpg" alt="{n0} after the work" loading="lazy" draggable="false">
      <div class="ba-clip"><img class="ba-img" id="baBefore" src="assets/img/{k0}-before.jpg" alt="{n0} before the work" loading="lazy" draggable="false"></div>
      <span class="ba-tag ba-tb">Before</span><span class="ba-tag ba-ta">After</span>
      <div class="ba-handle" id="baHandle" role="slider" tabindex="0" aria-label="Drag to compare before and after" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"><span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M7 1 2 6l5 5M17 1l5 5-5 5"/></svg></span></div>
    </div>
    <div class="work-tabs" id="workTabs" role="tablist" aria-label="Projects" style="--n:{len(tabs)}">{t}</div>
  </div>
</section>'''

pages = {}

# ---------------- About ----------------
num = lambda n, u, t: f'<div><b><span data-count="{n}">{n}</span>{f"<small>{u}</small>" if u else ""}</b><span>{t}</span></div>'
row = lambda ic, t, p: f'<li>{ico(ic)}<b>{t}</b><p>{p}</p></li>'
tile = lambda ph, t, p, href='projects.html': f'<a class="w-tile rv" href="{href}">{img(ph)}<b>{t}</b><span>{p}</span></a>'
pages['about'] = page('about', 'About', 'Edge Contracting is a Metro Detroit general contractor: one accountable team for homes and small commercial spaces.', f'''
{hero('about', 'About', 'About Edge Contracting', ['One team, from', 'first walkthrough', 'to handover.'], 'We build, remodel and repair homes and small commercial spaces within 50 miles of Metro Detroit.',
      'stock/about-hero.jpg', 'Roof trusses going up on a new timber-framed house')}
<section class="w-sec" id="overview" data-nav="Overview">
  {head_('Company overview', 'A general contractor for homes and small businesses.', 'New homes, remodels, additions and repairs, and the same for small commercial spaces. One accountable team runs every job, from estimate to handover.')}
  <div class="w-over">
    <div class="w-ph rv">{img('stock/about-overview.jpg', 'A carpenter cutting timber on site')}</div>
    <div>
      <div class="w-nums rv">{num(50, 'mi', 'Service radius')}{num(8, '', 'Core services')}{num(2, '', 'Sectors served')}{num(1, '', 'Accountable team')}</div>
      <div class="w-say rv"><div><p>“The person who prices your job is the person who runs it. We still work that way, and we keep our jobs close enough to visit every day.”</p><small>Our one rule <i>/ since the first crew</i></small></div><div class="w-ph">{img('stock/about-quote.jpg')}</div></div>
    </div>
  </div>
</section>
{grow('What we build', 'Built for homes, shops and backyards.', 'From one bathroom to a new storefront, the same crew and the same project lead see it through.', 'See Our Projects', 'projects.html', 'stock/about-grow.jpg', 'What We Build')}
<section class="w-sec wide" id="values" data-nav="How We Work">
  <div class="w-split">
    <div class="w-ph rv">{img('stock/about-split.jpg', 'The timber frame of a new house against a blue sky')}</div>
    <div class="w-card rv">
      <p class="label">How we work</p><h2>Three things we don’t compromise on.</h2>
      <p>Every job gets the same care before, during and after the work.</p>
      <ul class="w-rows">
        {row('person', 'One project lead, start to finish', 'The person who walks your space and prices the job is the person you call until the last punch-list item is signed off.')}
        {row('receipt', 'A clear price before we start', 'A written scope and a fixed price after the walkthrough. If something changes on site, you see the cost in writing first.')}
        {row('broom', 'A clean, safe site every day', 'Floors protected, dust walls up, tools away and the site swept, so you can live or trade around the work.')}
      </ul>
    </div>
  </div>
</section>
<section class="w-sec wide flush" id="work" data-nav="Our Work">
  {head_('What we take on', 'Four kinds of work, one team.', 'Homes and commercial spaces across Metro Detroit, from Ann Arbor to Mount Clemens.')}
  <div class="w-tiles">
    {tile('stock/about-tile-homes.jpg', 'Homes, new and remodeled', 'New builds, kitchens, baths and whole-house remodels.', 'residential.html')}
    {tile('stock/about-tile-commercial.jpg', 'Offices, shops and storefronts', 'Ground-up builds, build-outs and retrofits.', 'commercial.html')}
    {tile('stock/about-tile-outdoor.jpg', 'Additions and outdoor spaces', 'Rooms, basements, decks, patios and porches.', 'residential.html#additions')}
    {tile('stock/about-tile-repairs.jpg', 'Repairs and upkeep', 'Roofs, foundations, waterproofing and planned maintenance.', 'residential.html#repairs')}
  </div>
</section>
{reviews('stock/about-reviews.jpg')}
{faq('Got questions?', f'Still wondering about something? Call us at {TEL} or <a href="contact.html#quote">send us a message</a>.', [
  ('What kind of work do you take on?', 'New homes, remodels, additions and repairs, and the same for small commercial spaces: ground-up builds, build-outs, retrofits and planned upkeep.'),
  ('Which areas do you cover?', 'Homes and small commercial spaces within 50 miles of Metro Detroit. You can check your ZIP code on the contact page.'),
  ('Can we live or trade there while you work?', 'Usually, yes. Floors are protected, dust walls go up and the site is swept at the end of every day, so you can live or trade around the work.'),
  ('What does a walkthrough cost?', 'Nothing. It’s free, it’s usually booked within a week, and there’s no obligation to go ahead.')])}
''', 'stock/about-hero.jpg', 'stock/about-cta.jpg')

# ---------------- Residential ----------------
pages['residential'] = page('residential', 'Residential', 'New homes, remodels, additions and structural repairs across Metro Detroit, run by one crew and one project lead.', f'''
{hero('residential', 'Residential', 'Residential', ['New homes,', 'remodels, additions', 'and repairs.'], 'Every job is run by the same crew, with one project lead you can call from the first visit to the final walkthrough.',
      'stock/res-hero.jpg', 'The front entrance of a newly built white house',
      [(4, '', 'Residential services', 'house'), (6, 'wk', 'Typical kitchen remodel', 'calendar'), (1, '', 'Project lead, start to finish', 'person'), (50, 'mi', 'Service radius', 'pin')])}
<section class="w-sec wide" id="services" data-nav="Services">
  {head_('Four residential services', 'What we build for homeowners.', 'Pick the one closest to your project. If it spans more than one, that’s normal: one team handles all of it.')}
  {svc([
    dict(id='new', icon='house', media=img('stock/res-new-home.jpg', 'A two-storey house frame under construction'), title='New home construction',
         text='Site evaluation, design consultation and ground-up building for single-family homes, custom houses and multi-family housing.',
         incl=['Site evaluation', 'Design consultation', 'Foundations and framing', 'Finishes and handover'], pill=('Typical timeline', '6 to 12 months'), box=('Starts with', 'Site walkthrough'),
         btn='Ask About a New Home', href='contact.html?type=Residential&svc=0'),
    dict(id='remodel', icon='roller', media=vid('remodel.mp4', 'stock/poster-remodel.jpg'), title='Remodeling and renovations',
         text='Kitchens, bathrooms, flooring, roofing, siding, windows and doors, updated without the runaround.',
         incl=['Kitchens and bathrooms', 'Flooring', 'Roofing and siding', 'Windows and doors'], pill=('Typical timeline', '2 to 8 weeks'), box=('Starts with', 'Measure and price'),
         btn='Ask About a Remodel', href='contact.html?type=Residential&svc=1'),
    dict(id='additions', icon='hammer', media=vid('outdoor.mp4', 'stock/poster-outdoor.jpg'), title='Additions and outdoor spaces',
         text='Room additions, finished basements and attics, plus decks, patios, porches and landscaping.',
         incl=['Room additions', 'Basements and attics', 'Decks and patios', 'Porches and landscaping'], pill=('Typical timeline', '6 to 12 weeks'), box=('Starts with', 'Plans and permits'),
         btn='Ask About an Addition', href='contact.html?type=Residential&svc=2'),
    dict(id='repairs', icon='shield', media=vid('repair.mp4', 'stock/poster-repair.jpg'), title='Structural repairs',
         text='Foundation reinforcement, waterproofing, and mold or structural remediation, handled properly the first time.',
         incl=['Foundation reinforcement', 'Waterproofing', 'Mold remediation', 'Storm damage'], pill=('Typical timeline', '1 to 4 weeks'), box=('Starts with', 'Inspection'),
         btn='Ask About a Repair', href='contact.html?type=Residential&svc=3')], 'Residential')}
</section>
{floats('On every home project', 'What’s always included.', 'stock/res-float.jpg', [
  ('doc', 'Permits and inspections handled', 'We pull the permits, book the inspections and meet the inspector on site.'),
  ('layers', 'Floors and rooms protected', 'Dust walls seal off the work area and a clear path is kept through the house.'),
  ('camera', 'A photo update every day', 'A short message from your project lead at the end of each working day.'),
  ('receipt', 'One fixed price, in writing', 'Anything that changes on site is priced in writing before work on it begins.'),
  ('person', 'One project lead', 'The person who prices your job runs it, from first visit to final walkthrough.'),
  ('shield', 'Workmanship guaranteed', 'Guaranteed in writing. If anything we built isn’t right, we come back.')], 'Always Included', 'included')}
<section class="w-sec wide" id="work" data-nav="Recent Homes">
  {head_('Recent homes', 'The rooms we’re asked for most.', 'Kitchens, bathrooms and decks make up most of our home projects. The finished jobs, with before and after photos, are on the projects page.')}
  <div class="w-tiles t3">
    {tile('stock/res-tile-kitchen.jpg', 'Kitchens', 'New layouts, cabinets, counters and lighting.')}
    {tile('stock/res-tile-bath.jpg', 'Bathrooms', 'Showers, tubs, tile and vanities.')}
    {tile('stock/res-tile-deck.jpg', 'Decks and patios', 'Decks, patios, porches and landscaping.')}
  </div>
</section>
{faq('Questions about home projects.', 'Anything else, call us. The project lead who picks up is the one who would run your job.', [
  ('Do you handle permits and inspections?', 'Yes. We pull the permits your project needs, book the inspections and are on site for them, so you don’t have to deal with the city.'),
  ('Can we stay in the house during a remodel?', 'Usually, yes. We seal off the work area with dust walls, protect floors and keep a clear path through the house. For a full kitchen we can set up a temporary one.'),
  ('How long does a kitchen remodel take?', 'Most kitchens take four to six weeks on site once materials are in. You get a week-by-week schedule before we start.'),
  ('How is the price set?', 'After the walkthrough you get a written scope and a fixed price. Anything that changes on site is priced in writing before work on it begins.')]).replace('class="w-sec"', 'class="w-sec flush"')}
''', 'stock/res-hero.jpg', 'stock/res-cta.jpg')

# ---------------- Commercial ----------------
SECTORS = ['Offices', 'Retail stores', 'Restaurants and cafés', 'Warehouses', 'Light industrial', 'Healthcare suites', 'Salons and studios', 'Mixed-use buildings']
pages['commercial'] = page('commercial', 'Commercial', 'Ground-up builds, tenant build-outs, renovations and facilities maintenance for small commercial spaces in Metro Detroit.', f'''
{hero('commercial', 'Commercial', 'Commercial', ['Builds, fit-outs,', 'retrofits', 'and upkeep.'], 'Offices, shops, restaurants and light industrial spaces, built and kept running around your business.',
      'stock/com-hero.jpg', 'A large brick commercial building on a city corner',
      [(4, '', 'Commercial services', 'hall'), (8, '', 'Sectors we know', 'store'), (1, '', 'Project lead, start to finish', 'person'), (50, 'mi', 'Service radius', 'pin')])}
<section class="w-sec wide" id="services" data-nav="Services">
  {head_('Four commercial services', 'Space that works for your business.', 'We plan the work around your opening date, your lease and your customers, not the other way round.')}
  {svc([
    dict(id='ground-up', icon='hall', media=img('stock/com-ground-up.jpg', 'A steel-framed commercial building under construction'), title='Ground-up builds',
         text='Offices, retail stores, restaurants, warehouses, industrial facilities and healthcare spaces, built from the ground up.',
         incl=['Site work and foundations', 'Steel and framing', 'Building envelope', 'Fit-out and handover'], pill=('Planned around', 'Your opening date'), box=('Starts with', 'Site and plans'),
         btn='Ask About a New Build', href='contact.html?type=Commercial&svc=0'),
    dict(id='build-outs', icon='store', media=vid('fitout.mp4', 'stock/poster-fitout.jpg'), title='Tenant build-outs',
         text='Interior layouts, commercial kitchens, storefronts and office suites, fitted to how your business runs and what your lease allows.',
         incl=['Interior layouts', 'Commercial kitchens', 'Storefronts', 'Office suites'], pill=('Planned around', 'Your lease'), box=('Starts with', 'Landlord’s fit-out guide'),
         btn='Ask About a Build-Out', href='contact.html?type=Commercial&svc=1'),
    dict(id='retrofits', icon='hat', media=vid('reno.mp4', 'stock/poster-reno.jpg'), title='Renovations and retrofits',
         text='Modernizing existing buildings, updating interiors, and adapting spaces for new uses.',
         incl=['Change of use', 'Interior updates', 'Accessibility upgrades', 'Energy retrofits'], pill=('Planned around', 'Your trading hours'), box=('Starts with', 'Building survey'),
         btn='Ask About a Renovation', href='contact.html?type=Commercial&svc=2'),
    dict(id='maintenance', icon='wrench', media=img('stock/com-maintenance.jpg', 'Two workers checking the floor of an empty warehouse'), title='Maintenance and repairs',
         text='Ongoing upkeep, commercial painting and building repairs that keep your doors open.',
         incl=['Planned maintenance', 'Commercial painting', 'Building repairs', 'Call-outs'], pill=('Schedule', 'To suit the building'), box=('Starts with', 'Walk-round'),
         btn='Ask About Maintenance', href='contact.html?type=Commercial&svc=3')], 'Commercial')}
</section>
<section class="w-sec wide flush" id="sectors" data-nav="Sectors">
  {head_('Who we build for', 'Sectors we know.', 'Eight kinds of space we have priced, built and handed over.')}
  <ul class="w-cells">{''.join(f'<li class="rv"><small>{i + 1:02d}.</small><b>{s}</b></li>' for i, s in enumerate(SECTORS))}</ul>
</section>
{grow('Open on time', 'Planned around your opening date.', 'Noisy work can be scheduled early, late or over weekends, so your shop, office or restaurant stays open.', 'Request a Quote', 'contact.html?type=Commercial', 'stock/com-grow.jpg', 'Open On Time')}
<section class="w-sec wide" id="work" data-nav="Recent Work">
  {head_('Recent commercial work', 'Spaces we build and fit out.', 'Offices, shops and warehouses make up most of our commercial work. The finished jobs, with before and after photos, are on the projects page.')}
  <div class="w-tiles t3">
    {tile('stock/com-tile-office.jpg', 'Offices', 'Open floors, meeting rooms and office suites.')}
    {tile('stock/com-tile-shop.jpg', 'Shops and storefronts', 'Storefronts and retail interiors.')}
    {tile('stock/com-tile-warehouse.jpg', 'Warehouses', 'Warehouses and light industrial units.')}
  </div>
</section>
{faq('Questions about commercial work.', 'Tell us your opening date first. We plan everything back from it.', [
  ('Can you work after hours or around trading?', 'Yes. Noisy work can be scheduled early, late or over weekends so your shop, office or restaurant stays open.'),
  ('Will you work to our landlord’s requirements?', 'We work from your lease and the landlord’s fit-out guide, and handle their approvals and insurance paperwork alongside the city’s permits.'),
  ('Do you offer ongoing maintenance?', 'Yes. Planned maintenance visits, commercial painting and repair call-outs, on a schedule that suits the building.'),
  ('Are you insured for commercial work?', 'Yes: general liability and workers’ comp, with certificates sent to you or your landlord before we start.')]).replace('class="w-sec"', 'class="w-sec flush"')}
''', 'stock/com-hero.jpg', 'stock/com-cta.jpg')

# ---------------- Projects ----------------
ALL = [  # photo, name, kind, town, type, description, "before" photo
  ('corner-after.jpg', 'Woodward Corner Building', 'Commercial renovation', 'Detroit', 'com', 'A derelict corner block, brought back as shopfronts and offices.', 'corner-before.jpg'),
  ('res-after.jpg', 'Hillside Residence', 'New home', 'Bloomfield Hills', 'res', 'A custom home taken from bare slab to move-in.', 'res-before.jpg'),
  ('kitchen-after.jpg', 'Maple Street Kitchen', 'Kitchen remodel', 'Royal Oak', 'res', 'Stripped to the studs and rebuilt around one long island.', 'kitchen-before.jpg'),
  ('roof-after.jpg', 'Colonial Re-Roof', 'Roof replacement', 'Livonia', 'res', 'Storm damage cleared, decking repaired, new roof on.', 'roof-before.jpg'),
  ('mill.jpg', 'Mill Street Offices', 'Ground-up build', 'Ann Arbor', 'com', 'A two-storey office building in brick and steel, built from a bare lot.', None),
  ('hall.jpg', 'Grand Hall Restoration', 'Commercial renovation', 'Detroit', 'com', 'Plasterwork, stair and stained glass restored in a 1920s hall.', None),
  ('pool.jpg', 'Lakeside Pool Terrace', 'Outdoor space', 'Novi', 'res', 'A stone terrace and pool, with lighting for summer evenings.', None),
  ('garage.jpg', 'Two-Car Garage Addition', 'Addition', 'Troy', 'res', 'A two-car garage with a finished loft above.', None),
  ('media.jpg', 'Living Room Media Wall', 'Remodel', 'Dearborn', 'res', 'A built-in media wall with fireplace and shelving.', None),
  ('yard.jpg', 'Front Yard and Porch', 'Outdoor space', 'Northville', 'res', 'A new porch, path, lighting and planting.', None)]
FEAT = [ALL[i] for i in (6, 4, 7, 5, 8, 9)]   # the six jobs that are not in the before-and-after slider, homes and commercial in turn
def post(ph, name, kind, where, t, _d, bf):
    b = f'<img class="bf" src="assets/img/{bf}" alt="{name} before the work" loading="lazy"><span class="w-tag b">Before</span>' if bf else ''
    return f'    <article class="w-post rv{" has-bf" if bf else ""}" data-t="{t}"><div class="w-post-md"><img src="assets/img/{ph}" alt="{name}" loading="lazy">{b}<span class="w-tag">{"Residential" if t == "res" else "Commercial"}</span></div><h3>{name}</h3><p>{kind} · {where}</p></article>'
FILTER = '<div class="w-filter rv" id="wFilter" role="group" aria-label="Filter projects"><button type="button" class="on" data-f="all" aria-pressed="true">All</button><button type="button" data-f="res" aria-pressed="false">Residential</button><button type="button" data-f="com" aria-pressed="false">Commercial</button></div>'
pages['projects'] = page('projects', 'Projects', 'Recent residential and commercial projects by Edge Contracting across Metro Detroit, with before and after photos.', f'''
{hero('projects', 'Projects', 'Projects', ['Recent work across', 'Metro Detroit.'], 'New homes, remodels and commercial spaces. Where we have them, hover or hold a project to see it before we started.',
      'stock/proj-hero.jpg', 'A white two-storey house with a pool and lawn')}
<section class="w-sec wide" id="finest" data-nav="Finest Work">
  {head_('Featured', 'Our finest work.', 'Six recent homes and commercial spaces. Use the arrows, or swipe.')}
  {deck([(n, d, f'{k} &nbsp;·&nbsp; {w}', ph, n) for ph, n, k, w, _t, d, _b in FEAT], 'project')}
</section>
{ba_sec('Before and after', 'Drag to compare.', 'Four jobs, each photographed from the same spot before we started and after we finished.', ['corner', 'res', 'kitchen', 'roof'], sid='featured')}
<section class="w-sec wide" id="grid" data-nav="All Projects">
  {head_('All projects', 'Ten recent jobs.', cls='bar', extra=FILTER)}
  <div class="w-posts">
{chr(10).join(post(*p) for p in ALL)}
  </div>
</section>
{reviews('stock/proj-reviews.jpg', 'What our clients say.').replace('class="w-sec wide"', 'class="w-sec wide flush"')}
''', 'stock/proj-hero.jpg', 'stock/proj-cta.jpg')

# ---------------- Process ----------------
STEPS = [('Walk and plan', 'We start in your space. We measure, listen, and come back with a written scope and a fixed price, usually within a week.', 'Week 1', 'stock/proc-step-1.jpg', 'Floor plans laid out on a desk'),
         ('Strip and frame', 'Out with what’s failing, back to the structure. We fix anything hidden behind the walls and show you before we close it up.', 'Weeks 2 to 3', 'stock/proc-step-2.jpg', 'A room stripped back to bare walls, with a ladder'),
         ('Build', 'One crew, one project lead, and an update from them at the end of every working day, with photos.', 'Weeks 3 to 5', 'stock/proc-step-3.jpg', 'A carpenter clamping a length of timber'),
         ('Finish and hand over', 'We walk it with you, fix every item on the punch list, and leave the place cleaner than we found it.', 'Week 6', 'stock/proc-step-4.jpg', 'A bright finished kitchen')]
pages['process'] = page('process', 'Process', 'How an Edge Contracting project runs: walkthrough and price, strip and frame, build, then finish and hand over.', f'''
{hero('process', 'Process', 'How a project runs', ['Four steps, from', 'first walkthrough', 'to handover.'], 'The same four steps on every job, whether it’s one bathroom or a new storefront.',
      'stock/proc-hero.jpg', 'Hands marking up building plans with a ruler')}
<section class="w-sec wide" id="steps" data-nav="Four Steps">
  {head_('The four steps', 'What happens, and when.', 'Timings are for a typical kitchen. You get your own schedule, week by week, before we start.')}
  {deck(STEPS, 'step')}
</section>
{floats('While we’re on site', 'What you can count on.', 'stock/proc-float.jpg', [
  ('camera', 'An update every day', 'A short message with photos from your project lead at the end of each working day.'),
  ('doc', 'Permits handled', 'We pull the permits, book the inspections and meet the inspector on site.'),
  ('broom', 'A clean site', 'Floors protected, dust walls up and everything swept before we leave each day.'),
  ('receipt', 'No surprise costs', 'If something unexpected comes up we stop, show you, and price it in writing first.'),
  ('calendar', 'Payments follow the steps', 'A deposit holds your start date, then you only pay for work that’s done.'),
  ('shield', 'Guaranteed in writing', 'We come back if anything we built isn’t right.')], 'On Site', 'promise')}
<section class="w-sec wide" id="who" data-nav="Where It Starts">
  <div class="w-split">
    <div class="w-ph rv">{img('stock/proc-split.jpg', 'Floor plans spread out on a table')}</div>
    <div class="w-card rv">
      <p class="label">Step one</p><h2>It starts with a free walkthrough.</h2>
      <p>Usually booked within a week, with no obligation to go ahead.</p>
      <ul class="w-rows">
        {row('person', 'We come to you', 'A project lead walks the space, measures up and listens to what you want from it.')}
        {row('receipt', 'You get a written scope', 'A clear list of what is and isn’t included, with one fixed price.')}
        {row('calendar', 'You get a start date', 'Based on the size of the job and how long materials take to arrive.')}
      </ul>
    </div>
  </div>
</section>
{faq('Questions about how we work.', 'If your project doesn’t fit the usual four steps, we’ll tell you how it will run before you sign.', [
  ('How soon can you start?', 'Walkthroughs are usually booked within a week. Start dates depend on the size of the job and material lead times; you get a date with your price.'),
  ('Do you take a deposit?', 'A deposit secures your start date, then payments follow the four steps, so you only pay for work that’s done.'),
  ('What if something unexpected comes up?', 'We stop, show you, and price it in writing. Nothing extra goes ahead without your sign-off.'),
  ('Is the work guaranteed?', 'Yes. Our workmanship is guaranteed in writing, and we come back if anything we built isn’t right.')]).replace('class="w-sec"', 'class="w-sec flush"')}
''', 'stock/proc-hero.jpg', 'stock/proc-cta.jpg')

# ---------------- Contact ----------------
home_contact = re.search(r'<section class="contact" id="contact".*?</section>', home, re.S).group(0)
home_area = re.search(r'<div class="area-in">.*?</svg>\n    </div>\n  </div>', home, re.S).group(0)
form = re.search(r'<form class="form rv" id="quote".*?</form>', home_contact, re.S).group(0)
form = form.replace('novalidate>', 'novalidate>\n    <p>Tell us a little about the job. A project lead replies within one working day.</p>', 1)
RUN = [f'stock/contact-run-{i}.jpg' for i in range(1, 9)]
run = ''.join(f'<div class="w-ph">{img(p)}</div>' for p in RUN)
pages['contact'] = page('contact', 'Contact', 'Request a quote from Edge Contracting, check your ZIP code is in our 50-mile service area, or call (313) 555-0100.', f'''
{hero('contact', 'Contact', 'Contact', ['Tell us what', 'you’re building.'], 'Send the form, call, or check your ZIP code first. A project lead gets back to you within one working day.',
      'stock/contact-hero.jpg', 'A hand holding the keys to a finished home', short=True, quote='#quote')}
<section class="w-sec" id="contact" data-nav="Quote Form">
  <div class="w-contact">
    <div>
      <p class="label rv">Plan your project</p><h2 class="rv">We’re here to help you build it.</h2>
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
''', 'stock/contact-hero.jpg')

for slug, html in pages.items():
    assert 'index.html' in html and html.count('id="ba"') <= 1 and html.count('<h1') == 1, slug
    wr(f'{slug}.html', html)
print('wrote', ', '.join(f'{k}.html' for k in pages), '(index.html is not touched)')
