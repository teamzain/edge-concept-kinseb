# build.py: writes the six inner pages of the Edge Contracting concept from one template, and keeps the home page's
# footer and scripts in step with them. Run from edge-site/:  python -I build.py
# Inner pages use the light design after the "Vertex" concept (css/inner.css); the home page keeps its dark design.
# The logo sprite is read from index.html, so the logo is defined in one place. Page copy is concept placeholder text.
import io, re, math

def rd(p): return io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)

home = rd('index.html')
SPRITE = re.search(r'<svg width="0" height="0".*?</symbol></svg>', home, re.S).group(0)
AR = '<span class="ar"></span>'
LOGO = '<svg viewBox="0 0 540.92 151.6"><use href="#edge-logo"/></svg>'
ARROW = '<svg viewBox="0 0 12 12"><path d="M2 10 10 2M4 2h6v6"/></svg>'

FOOT = f'''<footer class="foot">
  <div class="foot-top">
    <div class="foot-brand">{LOGO}<p>General contractor for homes and small commercial spaces in Metro Detroit, Michigan.</p></div>
    <nav class="foot-col" aria-label="Residential"><h4>Residential</h4><a href="residential.html#new">New Home Construction</a><a href="residential.html#remodel">Remodeling and Renovations</a><a href="residential.html#additions">Additions and Outdoor Spaces</a><a href="residential.html#repairs">Structural Repairs</a></nav>
    <nav class="foot-col" aria-label="Commercial"><h4>Commercial</h4><a href="commercial.html#ground-up">Ground-Up Builds</a><a href="commercial.html#build-outs">Tenant Build-Outs</a><a href="commercial.html#retrofits">Renovations and Retrofits</a><a href="commercial.html#maintenance">Maintenance and Repairs</a></nav>
    <nav class="foot-col" aria-label="Company"><h4>Company</h4><a href="about.html">About</a><a href="process.html">Process</a><a href="projects.html">Projects</a><a href="index.html#area">Service Area</a><a href="contact.html">Contact</a></nav>
  </div>
  <div class="foot-word" id="footWord" aria-hidden="true"><svg viewBox="0 0 540.92 83.48"><use href="#edge-word"/></svg></div>
  <div class="foot-base"><span>© 2026 Edge Contracting</span><span>Website concept by Kinseb</span></div>
</footer>'''

def head(title, desc, css=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Edge Contracting, Metro Detroit</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/pages.css">
<link rel="stylesheet" href="css/inner.css">{css}
<noscript><style>.rv{{opacity:1;transform:none}}.ln>span,.rv-ln .ln>span{{transform:none}}.top,.lh-lead,.lh-img,.lh-card,.lh-k{{opacity:1;transform:none}}</style></noscript>
<script>
/* Safety net: if the script never runs, show the page anyway. */
setTimeout(function(){{if(!window.edgeReady)document.body.className+=' is-in is-live no-js'}},4000);
</script>
</head>'''

img = lambda src, alt='': f'<img src="assets/img/{src}" alt="{alt}" loading="lazy">'
def vid(src, poster):   # lazy films: they load and play only while on screen
    return f'<video class="auto" muted loop playsinline preload="none" poster="assets/img/{poster}" data-src="assets/video/{src}"></video>'
lines = lambda ls: ''.join(f'<span class="ln"><span>{l}</span></span>' for l in ls)

# ---------- small line icons (24px grid, one stroke) and dotted feature marks ----------
ICO = {
  'house': '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 9.8V20h13V9.8"/><path d="M10 20v-5.5h4V20"/>',
  'hammer': '<g transform="rotate(40 12 12)"><path d="M6 4h9.5c2.1 0 3.6 1.3 4 3.6h-4V9H6z"/><path d="M10.2 9h3.4v12.5h-3.4z"/></g>',
  'roller': '<rect x="3.5" y="3.5" width="14" height="5.5" rx="1.2"/><path d="M17.5 6.2h3v5.3H12v3"/><rect x="10.5" y="14.5" width="3" height="6.5" rx="1"/>',
  'shield': '<path d="M12 2.5 20 5.5v6c0 4.8-3.3 8.3-8 10-4.7-1.7-8-5.2-8-10v-6z"/><path d="m8.6 11.8 2.4 2.4 4.4-4.7"/>',
  'hat': '<path d="M4 16.5a8 8 0 0 1 16 0"/><path d="M2.5 16.5h19V19h-19z"/><path d="M10 8.8V5.5h4v3.3M10 8.8v3.7M14 8.8v3.7"/>',
  'leaf': '<path d="M20 4C11 4.2 5 8.5 5 15.5c0 1.5.4 2.9 1.2 4C14 20 20 15 20 4z"/><path d="M3.5 21.5Q7 14 14.5 10"/>',
  'hall': '<path d="M3 9.5 12 4l9 5.5z"/><path d="M5.5 9.5V17M9.8 9.5V17M14.2 9.5V17M18.5 9.5V17M3.5 17h17M2.5 20.5h19"/>',
  'store': '<path d="M3.5 9 5 4h14l1.5 5"/><path d="M3.5 9h17v1.5a3 3 0 0 1-5.7 0 3 3 0 0 1-5.6 0 3 3 0 0 1-5.7 0z"/><path d="M5 12.5V20h14v-7.5M10 20v-4.5h4V20"/>',
  'wrench': '<path d="M14.5 3.5a5 5 0 0 0-4.6 6.9L3.5 16.8a1.9 1.9 0 0 0 2.7 2.7l6.4-6.4a5 5 0 0 0 6.9-4.6l-3 3-2.6-.6-.6-2.6z"/>',
  'person': '<circle cx="12" cy="7.5" r="3.5"/><path d="M5 20.5c.6-4 3.4-6.5 7-6.5s6.4 2.5 7 6.5"/>',
  'receipt': '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
  'broom': '<path d="M14 3 10 12"/><path d="M6.5 12h8l2 9h-12z"/><path d="M9 16v5M12 16v5"/>',
}
ico = lambda k: f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICO[k]}</svg>'
def dots(kind):
    P = {0: [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (0, 2), (1, 2)], 1: [(1, 1)] + [(1 + round(math.cos(a), 2), 1 + round(math.sin(a), 2)) for a in [i * math.pi / 4 for i in range(8)]],
         2: [(x, y) for y in (0, 1, 2) for x in (0, 1, 2, 3) if (x + y) % 3 != 2], 3: [(1, 0), (0.5, .5), (1.5, .5), (0, 1), (1, 1), (2, 1), (.5, 1.5), (1.5, 1.5), (1, 2)]}[kind]
    s, o = 18, 8
    pts = [(o + x * s, o + y * s) for x, y in P]
    segs = ''.join(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}' for i, a in enumerate(pts) for b in pts[i + 1:] if 0 < math.dist(a, b) <= s * 1.05)
    if kind == 1: segs = ''.join(f'M{pts[0][0]:.1f} {pts[0][1]:.1f}L{p[0]:.1f} {p[1]:.1f}' for p in pts[1:])
    return f'<svg class="dots" viewBox="0 0 64 64" aria-hidden="true"><path d="{segs}"/>' + ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3"/>' for x, y in pts) + '</svg>'

# ---------- page parts ----------
def hero(nav, k, ls, lead, media, card=None, quote='contact.html'):
    m = re.search(r'assets/img/([\w-]+)\.jpg', media)   # the photo's pencil sketch, made by sketch.py from the same file
    sk = f'<img class="lh-sk" src="assets/img/{m.group(1)}-sketch.jpg" alt="" aria-hidden="true"><canvas class="lh-cv" aria-hidden="true"></canvas><span class="lh-hint" aria-hidden="true">Move over the drawing</span>' if m else ''
    rv = ' data-reveal' if m else ''
    media = media.replace(' loading="lazy"', '')
    c = f'<div class="lh-card"><b>{card[0]}</b><p>{card[1]}</p><a class="pillx" href="{card[2]}">View more <i>{ARROW}</i></a></div>' if card else ''
    return f'''<section class="lh" id="top" data-nav="{nav}">
  <header class="top">
    <span></span>
    <a class="top-logo" href="index.html" aria-label="Edge Contracting, home">{LOGO}</a>
    <a class="btn btn-g btn-s" href="{quote}">Get a Quote {AR}</a>
  </header>
  <div class="lh-head"><p class="label lh-k">{k}</p><h1 class="up">{lines(ls)}</h1><p class="lh-lead">{lead}</p></div>
  <div class="lh-img" data-notch="hero"{rv}>{media}{sk}{c}</div>
</section>'''

def pcard(color, icon, title, text, extra=''):
    return f'<div class="pc2 c-{color} rv">{icon}<div><b>{title}</b><p>{text}</p></div>{extra}</div>'
def ptile(media, cls=''): return f'<div class="ph2 rv {cls}">{media}</div>'

def stack(cards):
    out = []
    for i, c in enumerate(cards):
        incl = ''.join(f'<li>{x}</li>' for x in c.get('incl', []))
        btn = f'<a class="btn btn-d" href="{c["href"]}">{c["btn"]} {AR}</a>' if c.get('btn') else ''
        out.append(f'''  <article class="sc2 c-{c['color']}" id="{c['id']}" style="--i:{i}">
    <div class="sc2-h rv-ln"><h3 class="up">{lines(c['name'])}</h3><p class="sc2-meta rv">{c['meta']}</p></div>
    <div class="sc2-md">{c['media']}</div>
    <div class="sc2-r rv">
      <div class="chips2">{''.join(f'<span>{t}</span>' for t in c['chips'])}</div>
      <div class="dc"><b>{c['title']}</b><p>{c['text']}</p>{f'<ul>{incl}</ul>' if incl else ''}
        <div class="dc-row"><div class="dc-pill"><small>{c['pill'][0]}</small><span>{c['pill'][1]}</span></div><div class="dc-box"><small>{c['box'][0]}</small><span>{c['box'][1]}</span></div></div>
        {btn}</div>
    </div>
  </article>''')
    return '<div class="stack2">\n' + '\n'.join(out) + '\n</div>'

def hwc(icon, title, text, href, on=False):   # About > How we work: one card is dark (the first to start with, then whichever is hovered)
    return f'<article class="hwc rv{" on" if on else ""}">{ico(icon)}<h3>{title}</h3><p>{text}</p><a class="btn hwc-b" href="{href}">Learn More {AR}</a></article>'

def tabsec(cards, names, k):
    # charcoal panel: a fanned stack of photos on the left; service tabs, the open service and a timer line on the right
    n = len(cards)
    media = ''.join(f'<div class="tb-m" style="--k:{i}">{c["media"]}</div>' for i, c in enumerate(cards))
    tabs = ''.join(f'<button class="tb-t{" on" if i == 0 else ""}" type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-id="{c["id"]}">{nm}</button>' for i, (c, nm) in enumerate(zip(cards, names)))
    panes = ''
    for i, c in enumerate(cards):
        incl = ''.join(f'<li>{x}</li>' for x in c.get('incl', []))
        panes += f'''<div class="tb-p{" on" if i == 0 else ""}" role="tabpanel">
        <h3>{c['title']}</h3><p>{c['text']}</p>{f'<ul>{incl}</ul>' if incl else ''}
        <div class="tb-meta"><span><small>{c['pill'][0]}</small>{c['pill'][1]}</span><span><small>{c['box'][0]}</small>{c['box'][1]}</span></div>
        <a class="btn btn-g" href="{c['href']}">{c['btn']} {AR}</a>
      </div>'''
    ids = ''.join(f'<span class="tb-anchor" id="{c["id"]}"></span>' for c in cards)
    return f'''<div class="tbx rv" id="tbx">{ids}
    <div class="tb-stack">{media}</div>
    <div class="tb-r">
      <p class="tb-k">{k}</p>
      <div class="tb-tabs" role="tablist">{tabs}</div>
      <div class="tb-ps">{panes}</div>
      <div class="tb-bar"><i></i><span class="tb-n"><b>01</b> / {n:02d}</span></div>
    </div>
  </div>'''

FW = [('corner-after.jpg', 'Woodward Corner Building', 'Commercial renovation', 'Detroit', 'A derelict corner block, brought back as shopfronts and offices.'),
      ('res-after.jpg', 'Hillside Residence', 'New home', 'Bloomfield Hills', 'A custom home taken from bare slab to move-in.'),
      ('kitchen-after.jpg', 'Maple Street Kitchen', 'Kitchen remodel', 'Royal Oak', 'Stripped to the studs and rebuilt around one long island.'),
      ('mill.jpg', 'Mill Street Offices', 'Ground-up build', 'Ann Arbor', 'A two-storey office building in brick and steel, built from a bare lot.'),
      ('hall.jpg', 'Grand Hall Restoration', 'Commercial renovation', 'Detroit', 'Plasterwork, stair and stained glass restored in a 1920s hall.'),
      ('pool.jpg', 'Lakeside Pool Terrace', 'Outdoor space', 'Novi', 'A stone terrace and pool, with lighting for summer evenings.'),
      ('roof-after.jpg', 'Colonial Re-Roof', 'Roof replacement', 'Livonia', 'Storm damage cleared, decking repaired, new roof on.'),
      ('garage.jpg', 'Two-Car Garage Addition', 'Addition', 'Troy', 'A two-car garage with a finished loft above.'),
      ('media.jpg', 'Living Room Media Wall', 'Remodel', 'Dearborn', 'A built-in media wall with fireplace and shelving.'),
      ('yard.jpg', 'Front Yard and Porch', 'Outdoor space', 'Northville', 'A new porch, path, lighting and planting.')]
def finest():   # cards slide sideways; the centre one is larger, its name and details show underneath
    cards = ''.join(f'<button class="fw-c{" on" if i == len(FW) // 2 else ""}" type="button" data-i="{i}" aria-label="{nm}" data-meta="{kd} &nbsp;·&nbsp; {wh}" data-desc="{d}"><img src="assets/img/{im}" alt="" loading="lazy"><span class="fw-b" aria-hidden="true">{ARROW}</span></button>' for i, (im, nm, kd, wh, d) in enumerate(FW))
    im, nm, kd, wh, d = FW[len(FW) // 2]
    return f'''<section class="blk fw-sec" id="finest" data-nav="Finest Work">
  <div class="fw-top"><div><p class="label rv">Featured</p><h2 class="rv">Our finest work.</h2><p class="rv">Ten recent homes and commercial spaces across Metro Detroit. Use the arrows, or swipe.</p></div>
    <div class="fw-nav rv"><button type="button" class="fw-prev" aria-label="Previous project"><svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg></button><button type="button" class="fw-next" aria-label="Next project"><svg viewBox="0 0 16 16"><path d="m6 3 5 5-5 5"/></svg></button></div></div>
  <div class="fw rv" id="fw" aria-roledescription="carousel"><div class="fw-track">{cards}</div></div>
  <div class="fw-cap" aria-live="polite"><span class="fw-m">{kd} &nbsp;·&nbsp; {wh}</span><h3>{nm}</h3><p>{d}</p><span class="fw-n"><b>{len(FW) // 2 + 1:02d}</b> / {len(FW):02d}</span></div>
</section>'''

def heading(k, h, lead='', nav=None):
    return f'<div class="blk-c"><p class="label rv">{k}</p><h2 class="rv">{h}</h2>{f"<p class=\"sec-lead rv\">{lead}</p>" if lead else ""}</div>'

def faq(title, lead, qs):
    items = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}<i></i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(qs))   # the first answer is open to start with
    return f'''<section class="blk" id="faq" data-nav="Questions">
  <div class="faq">
    <div class="faq-l"><p class="label rv">Questions</p><h2 class="rv">{title}</h2><p class="sec-lead rv">{lead}</p></div>
    <div class="faq-q rv">{items}</div>
  </div>
</section>'''

def inv(h, p, btn, href='contact.html', alt=('See Our Projects', 'projects.html'), photo='yard.jpg'):
    # call to action: the photo fills the panel and fades to soft white on the left, where the words sit (after a reference the user sent)
    spark = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 0c.4 3.2 2.8 5.6 6 6-3.2.4-5.6 2.8-6 6-.4-3.2-2.8-5.6-6-6 3.2-.4 5.6-2.8 6-6z"/></svg>'
    return f'''<section class="cta3" data-nav="Get a Quote">
  <div class="cta3-md">{img(photo)}</div>
  <div class="cta3-in">
    <p class="cta3-k rv">{spark}Free walkthrough, no obligation</p>
    <div class="rv-ln"><h2>{lines(h)}</h2></div>
    <p class="cta3-p rv">{p}</p>
    <div class="cta3-b rv"><a class="btn cta3-btn" href="{href}">{btn} {AR}</a><a class="cta3-l" href="{alt[1]}">{alt[0]}</a></div>
  </div>
  <div class="cta3-cards rv"><p><span>Homes and small commercial</span><span>within 50 miles of Metro Detroit</span></p><p><span>(313) 555-0100</span><span>Mon to Fri, 7am to 5pm</span></p></div>
</section>'''

def closing(photo='res-after.jpg'):
    return f'''<section class="close2" data-nav="Contact">
  <div class="cl-md rv" data-notch="slot">{img(photo, 'A finished Edge Contracting home')}</div>
  <div class="cl-tx rv">
    <h2>We build and remodel the homes and businesses of Metro Detroit</h2>
    <form class="cl" id="clForm" novalidate><label class="cl-f"><input type="text" name="reach" placeholder="Your phone or email" autocomplete="email" aria-label="Your phone or email"><button type="submit" aria-label="Continue to the quote form">{ARROW}</button></label><p class="cl-out" id="clOut" role="status">A project lead replies within one working day.</p></form>
  </div>
</section>'''

STAR = '<svg viewBox="0 0 20 20"><path d="M10 1.5l2.6 5.5 6 .7-4.4 4.1 1.1 6-5.3-3-5.3 3 1.1-6L1.4 7.7l6-.7z"/></svg>'
STARO = STAR.replace('<svg ', '<svg class="o" ')
REVS = [  # placeholder reviews (initials, no photos), to be replaced with the client's real ones
  (5, 'They priced the kitchen once and that was the price. The same project lead was there from the first visit to the last day.', 'Rachel M.', 'Homeowner, Royal Oak', 'butter'),
  (5, 'Our café fit-out was done around our opening date, with the noisy work early in the morning. We opened on time.', 'Daniel K.', 'Café owner, Ferndale', 'sky'),
  (5, 'Storm damage on a Friday, tarped the same day and a new roof the week after. Clear photos and updates every evening.', 'Linda P.', 'Homeowner, Livonia', 'peach'),
  (4, 'Good crew and a tidy site. One delivery slipped a week, but we were told straight away and the end date held.', 'Marcus T.', 'Property manager, Troy', 'lilac'),
  (5, 'We added a bedroom and finished the basement. Dust walls up every day, and they kept a path clear for the kids.', 'Priya S.', 'Homeowner, Novi', 'sky'),
  (5, 'They handled the landlord’s paperwork and the permits for our office suite. We just picked the finishes.', 'Omar H.', 'Agency founder, Detroit', 'peach'),
  (5, 'Our old corner building looks like it did in the 1920s again. The before and after photos say it all.', 'Grace L.', 'Building owner, Detroit', 'butter'),
  (5, 'Planned maintenance on our two retail units means problems get fixed before tenants notice them.', 'Steven W.', 'Landlord, Dearborn', 'lilac')]
def revs(h='Trusted by homeowners<br>and businesses', k='Reviews'):
    card = lambda n, t, nm, role, c, hide: f'<article class="rq"{' aria-hidden="true"' if hide else ''}><div class="stars" aria-label="{n} out of 5">{STAR * n}{STARO * (5 - n)}</div><p>{t}</p><div class="who2"><i class="c-{c}">{"".join(w[0] for w in nm.replace(".", "").split())}</i><span><b>{nm}</b><small>{role}</small></span></div></article>'
    row = lambda rs, cls: f'<div class="rq-row{cls}"><div class="rq-track">' + ''.join(card(*r, False) for r in rs) + ''.join(card(*r, True) for r in rs) + '</div></div>'
    return f'''<section class="blk rq-sec" id="reviews" data-nav="Reviews">
  {heading(k, h)}
  <div class="rq-wrap rv">{row(REVS[:4], '')}{row(REVS[4:], ' back')}</div>
</section>'''

def ba(tabs):
    t = ''.join(f'<button class="wt{" on" if i == 0 else ""}" type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-k="{k}"><small>{i + 1:02d}</small><b>{n}</b><span>{s}</span><span class="wt-d">{d}</span></button>' for i, (k, n, s, d) in enumerate(tabs))
    k0, n0 = tabs[0][0], tabs[0][1]
    return f'''<div class="baw"><div class="ba rv ba-wrap" id="ba" style="--x:50%">
    <img class="ba-img" id="baAfter" src="assets/img/{k0}-after.jpg" alt="{n0} after the work" loading="lazy" draggable="false">
    <div class="ba-clip"><img class="ba-img" id="baBefore" src="assets/img/{k0}-before.jpg" alt="{n0} before the work" loading="lazy" draggable="false"></div>
    <span class="ba-tag ba-tb">Before</span><span class="ba-tag ba-ta">After</span>
    <div class="ba-handle" id="baHandle" role="slider" tabindex="0" aria-label="Drag to compare before and after" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"><span><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M7 1 2 6l5 5M17 1l5 5-5 5"/></svg></span></div>
  </div>
  <div class="work-tabs" id="workTabs" role="tablist" aria-label="Projects" style="--n:{len(tabs)}">{t}</div></div>'''

def ba_sec(k, h, tabs, nav='Before &amp; After', btn=True, sid='work'):
    b = f'<a class="btn btn-d rv" href="projects.html">All Projects {AR}</a>' if btn else ''
    return f'''<section class="blk" id="{sid}" data-nav="{nav}">
  <div class="sec-top"><div class="sec-head"><p class="label rv">{k}</p><h2 class="rv">{h}</h2></div>{b}</div>
  {ba(tabs)}
</section>'''

PROJ = {'corner': ('Woodward Corner Building', 'Commercial renovation', 'A derelict corner block, brought back as shopfronts and offices.'),
        'res': ('Hillside Residence', 'New home construction', 'A custom home taken from bare slab to move-in.'),
        'kitchen': ('Maple Street Kitchen', 'Kitchen remodel', 'Stripped to the studs and rebuilt around one long island.'),
        'roof': ('Colonial Re-Roof', 'Roof replacement', 'Storm damage cleared, decking repaired, new roof on.')}
tab = lambda k: (k, *PROJ[k])

def page(slug, title, desc, body, css=''):
    return f'''{head(title, desc, css)}
<body class="pg lt" data-page="{slug}">
{SPRITE}

<main>
{body}
</main>

{FOOT}

<script src="js/site.js"></script>
</body>
</html>
'''

pages = {}

# ---------------- About ----------------
# Laid out after faronix.webflow.io (the user's reference): full-bleed header, place strip, uneven photo grid, divided facts,
# full-width statement photo, three tall cards, steps beside a photo, dark card, tabs, photo reviews, boxed questions, closing photo in the footer.
PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21.500s-7-6.200-7-11.500a7 7 0 0 1 14 0c0 5.300-7 11.500-7 11.500z"/><circle cx="12" cy="10" r="2.600"/></svg>'
PREV, NEXT = '<svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg>', '<svg viewBox="0 0 16 16"><path d="m6 3 5 5-5 5"/></svg>'
TOWNS = ['Detroit', 'Royal Oak', 'Ann Arbor', 'Bloomfield Hills', 'Novi', 'Livonia', 'Troy', 'Dearborn', 'Northville', 'Ferndale', 'Mount Clemens']
_t = lambda hide: f'<ul{" aria-hidden=true" if hide else ""}>' + ''.join(f'<li>{PIN}{t}</li>' for t in TOWNS) + '</ul>'

def fx_case(photo, icon, kind, text, cls):
    return f'<a class="fx-case {cls} rv" href="projects.html">{img(photo)}<span class="fx-tag">{ico(icon)}{kind}</span><b>{text}</b></a>'
def fx_fact(n, unit, title, text):
    return f'<div class="fx-fact rv"><span class="fx-n"><span data-count="{n}">{n}</span>{f"<small>{unit}</small>" if unit else ""}</span><b>{title}</b><p>{text}</p></div>'
def fx_tall(photo, title, btn, href, pos='50% 50%'):
    return f'<article class="fx-tall rv">{img(photo).replace("<img ", f"<img style={chr(34)}object-position:{pos}{chr(34)} ", 1)}<h3>{title}</h3><a class="btn fx-w" href="{href}">{btn} {AR}</a></article>'
def fx_steps(items):
    li = ''.join(f'<li class="fx-st{" on" if i == 0 else ""}"><h3>{h}</h3><p>{p}</p><a href="{href}" aria-label="Learn more: {h}">Learn more</a></li>' for i, (h, p, href, _) in enumerate(items))
    md = ''.join(img(ph).replace('<img ', f'<img{" class=on" if i == 0 else ""} ', 1) for i, (*_, ph) in enumerate(items))
    return f'<div class="fx-steps rv" id="fxSteps"><ol>{li}</ol><div class="fx-steps-md">{md}</div></div>'
def fx_tabs(items):
    t = ''.join(f'<button type="button" role="tab" id="fxt{i}" aria-controls="fxp{i}" aria-selected="{"true" if i == 0 else "false"}" class="{"on" if i == 0 else ""}">{n}<i>{NEXT}</i></button>' for i, (n, *_) in enumerate(items))
    p = ''.join(f'<div class="fx-pane{" on" if i == 0 else ""}" role="tabpanel" id="fxp{i}" aria-labelledby="fxt{i}"><div class="fx-pane-md">{m}</div><div class="fx-pane-tx"><span class="fx-pk">{ico(ic)}{k}</span><h3>{h}</h3><p>{tx}</p><div class="fx-num"><b>{num}</b><span>{cap}</span></div></div></div>'
                for i, (n, m, ic, k, h, tx, num, cap) in enumerate(items))
    return f'<div class="fx-tabs rv" id="fxTabs"><div class="fx-tl" role="tablist" aria-label="What to expect">{t}</div><div class="fx-panes">{p}</div></div>'
REV_PH = ['kitchen-after.jpg', 'shopfront.jpg', 'roof-after.jpg', 'garage.jpg', 'media.jpg', 'living.jpg', 'corner-day.jpg', 'mill.jpg']
def fx_revs():   # the same eight placeholder reviews, each over a photo; the row drifts by itself and the arrows step it
    card = lambda r, ph, hide: f'<article class="fx-rv"{" aria-hidden=true" if hide else ""}>{img(ph)}<div><div class="stars" role="img" aria-label="{r[0]} out of 5">{STAR * r[0]}{STARO * (5 - r[0])}</div><p>“{r[1]}”</p><span><b>{r[2]}</b>, {r[3]}</span></div></article>'
    cs = lambda hide: ''.join(card(r, ph, hide) for r, ph in zip(REVS, REV_PH))
    return f"""<section class="fx-sec fx-revs" id="reviews" data-nav="Reviews">
  <div class="fx-h"><h2 class="rv">Trusted by homeowners <br>and businesses</h2></div>
  <div class="fx-rvs rv" id="fxRevs" role="group" aria-label="Customer reviews"><div class="fx-rtrack">{cs(False)}{cs(True)}</div></div>
  <div class="fx-arrows rv"><button type="button" aria-label="Previous review">{PREV}</button><button type="button" aria-label="Next review">{NEXT}</button></div>
</section>"""

ABOUT_FAQ = faq('Got questions?', 'Still have questions? Call us at <a href="tel:+13135550100">(313) 555-0100</a> or <a href="contact.html#quote">send us a message</a>.', [
  ('What kind of work do you take on?', 'New homes, remodels, additions and repairs, and the same for small commercial spaces: ground-up builds, build-outs, retrofits and planned upkeep.'),
  ('Which areas do you cover?', 'Homes and small commercial spaces within 50 miles of Metro Detroit. You can check your ZIP code on the contact page.'),
  ('Can we live or trade there while you work?', 'Usually, yes. Floors are protected, dust walls go up and the site is swept at the end of every day, so you can live or trade around the work.'),
  ('What does a walkthrough cost?', 'Nothing. It’s free, it’s usually booked within a week, and there’s no obligation to go ahead.')]).replace('class="blk"', 'class="fx-sec fx-faq"').replace('<p class="label rv">Questions</p>', '')

pages['about'] = page('about', 'About', 'Edge Contracting is a Metro Detroit general contractor: one accountable team for homes and small commercial spaces.', f"""
<section class="fx-hero" id="top" data-nav="About">
  <img class="fx-ph" src="assets/img/corner-after.jpg" alt="A restored brick corner building at night, its shopfronts lit" fetchpriority="high">
  <header class="top">
    <span></span>
    <a class="top-logo" href="index.html" aria-label="Edge Contracting, home">{LOGO}</a>
    <a class="btn btn-g btn-s" href="contact.html">Get a Quote {AR}</a>
  </header>
  <div class="fx-hero-in">
    <div class="fx-hero-t"><p class="label fx-in">About Edge Contracting</p><h1 class="fx-in">One team, from first walkthrough to handover.</h1>
      <p class="fx-in">We build, remodel and repair homes and small commercial spaces within 50 miles of Metro Detroit.</p><a class="btn fx-w fx-in" href="projects.html">See Our Projects {AR}</a></div>
    <div class="fx-hero-b">
      <dl class="fx-in"><div><dd>1 day</dd><dt>To hear back from a project lead</dt></div><div><dd>Free</dd><dt>Walkthrough and written price</dt></div></dl>
      <a class="fx-cap fx-in" href="projects.html"><span><b>Woodward Corner Building</b>A derelict corner block, brought back as shopfronts and offices.</span><i>{ARROW}</i></a>
    </div>
  </div>
</section>
<div class="fx-strip"><p>Working across Metro Detroit</p><div class="fx-towns"><div>{_t(False)}{_t(True)}</div></div></div>
<section class="fx-sec" id="work" data-nav="Our Work">
  <h2 class="fx-c rv">Where we’ve been building</h2>
  <div class="fx-cases">
    {fx_case('hall.jpg', 'hall', 'Grand Hall, Detroit', 'Plasterwork, stair and stained glass restored in a 1920s hall', 'w')}
    {fx_case('garage.jpg', 'house', 'Garage addition, Troy', 'A two-car garage with a finished loft above', '')}
    {fx_case('media.jpg', 'hammer', 'Living room, Dearborn', 'A built-in media wall with fireplace and shelving', '')}
    {fx_case('roof-after.jpg', 'shield', 'Colonial re-roof, Livonia', 'Storm damage cleared, decking repaired, new roof on', 'w')}
  </div>
  <div class="fx-facts">
    {fx_fact(50, 'mi', 'Service radius', 'Around Metro Detroit, from Ann Arbor to Mount Clemens.')}
    {fx_fact(8, '', 'Core services', 'From new builds to ongoing upkeep.')}
    {fx_fact(2, '', 'Sectors served', 'Residential and small commercial.')}
    {fx_fact(1, '', 'Accountable team', 'Responsible from estimate to handover.')}
  </div>
</section>
<section class="fx-band" id="story" data-nav="Our Story">
  {img('home-interior.jpg')}
  <div><p class="label rv">How we started</p><h2 class="statement" id="statement">Edge Contracting started with one crew and one rule: the person who prices your job is the person who runs it. We still work that way, and we keep our jobs close enough to visit every day.</h2><a class="btn fx-w rv" href="contact.html">Book a Walkthrough {AR}</a></div>
</section>
<section class="fx-sec" id="build" data-nav="What We Build">
  <div class="fx-h"><h2 class="rv">Built for homes, <br>shops and backyards</h2></div>
  <div class="fx-talls">
    {fx_tall('bath.jpg', 'Homes, new<br>and remodeled', 'See Residential', 'residential.html', '42% 50%')}
    {fx_tall('mill.jpg', 'Offices, shops<br>and storefronts', 'See Commercial', 'commercial.html', '60% 50%')}
    {fx_tall('pool.jpg', 'Additions and<br>outdoor spaces', 'See Outdoor Work', 'residential.html#additions', '30% 50%')}
  </div>
</section>
<section class="fx-sec" id="values" data-nav="How We Work">
  <h2 class="fx-c rv">Three things we don’t <br>compromise on</h2>
  {fx_steps([
    ('One project lead, start to finish', 'The person who walks your space and prices the job is the person you call until the last punch-list item is signed off. No hand-offs, no repeating yourself.', 'process.html#steps', 'proc-1.jpg'),
    ('A clear price before we start', 'You get a written scope and a fixed price after the walkthrough. If something changes on site, you see the cost in writing before any work on it begins.', 'process.html#faq', 'proc-2.jpg'),
    ('A clean, safe site every day', 'Floors protected, dust walls up, tools away and the site swept at the end of every day, so you can live or trade around the work.', 'process.html#promise', 'proc-3.jpg')])}
  <div class="fx-dark rv">
    <div class="fx-dark-tx"><h2>One accountable team</h2><p>From the first walkthrough to the final punch list, you deal with the person who can decide things.</p><a class="btn fx-w" href="process.html">See the Process {AR}</a>
      <dl><div><dd>1</dd><dt>Project lead, start to finish</dt></div><div><dd>1</dd><dt>Fixed price, in writing</dt></div></dl></div>
    <div class="fx-dark-md">{img('kitchen-after.jpg', 'A finished kitchen remodel')}</div>
  </div>
</section>
<section class="fx-sec" id="expect" data-nav="What to Expect">
  <div class="fx-h"><h2 class="rv">What to expect, <br>start to finish</h2><p class="rv">Every job gets the same care before, during and after the work.</p></div>
  {fx_tabs([
    ('Before we start', img('film-first.jpg', 'A wall marked out with blue tape before work starts'), 'receipt', 'Planning', 'Permits and dates sorted', 'We pull the permits, book the inspections and meet the inspector on site. You get a start date with your price.', '1 week', 'is the usual wait for a walkthrough'),
    ('While we build', vid('remodel.mp4', 'bath.jpg'), 'hat', 'On site', 'An update every working day', 'A short message with photos from your project lead at the end of each working day, so you always know where things stand.', 'Daily', 'photo updates from the person running your job'),
    ('After handover', img('proc-4.jpg', 'A finished kitchen on handover day'), 'shield', 'Aftercare', 'Guaranteed in writing', 'We walk it with you and fix every item on the punch list. If anything we built isn’t right, we come back.', '100%', 'of the punch list fixed before we call it done')])}
</section>
{fx_revs()}
{ABOUT_FAQ}
<section class="fx-end" data-nav="Get a Quote">
  <div class="fx-end-c rv">{img('hero-last.jpg', 'A finished hillside home at dusk')}
    <div class="fx-end-tx"><h2>Tell us what <br>you’re building.</h2><p>We’ll walk your space, measure up and come back with a clear scope and price.</p></div>
    <div class="fx-end-r"><a class="btn fx-w" href="contact.html">Request a Quote {AR}</a><p><a href="tel:+13135550100">(313) 555-0100</a><span>Mon to Fri, 7am to 5pm</span></p></div>
  </div>
</section>
""", css='\n<link rel="stylesheet" href="css/about.css">')

# ---------------- Residential ----------------
pages['residential'] = page('residential', 'Residential', 'New homes, remodels, additions and structural repairs across Metro Detroit, run by one crew and one project lead.', f'''
{hero('Residential', 'Residential', ['New homes, remodels,', 'additions and repairs.'], 'Every job is run by the same crew, with one project lead you can call from the first visit to the final walkthrough.',
      img('home-interior.jpg', 'A finished living room opening onto a terrace at dusk'), ('Hillside Residence', 'A custom home taken from bare slab to move-in.', 'projects.html'))}
<section class="blk" id="services" data-nav="Services">
  <div class="bento">
    <div class="bt-tx"><p class="label rv">Four residential services</p><h2 class="rv">What we build for homeowners.</h2><p class="rv">Pick the one closest to your project. If it spans more than one, that’s normal: one team handles all of it.</p></div>
    {pcard('butter', ico('house'), 'New homes', 'Single-family, custom and multi-family.')}
    {ptile(img('bath.jpg', 'A remodeled bathroom'))}
    {ptile(img('yard.jpg', 'A front yard and porch'))}
    {pcard('sky', ico('roller'), 'Remodels', 'Kitchens, baths, floors, roofs and windows.')}
    {pcard('peach', ico('hammer'), 'Additions', 'Rooms, basements, decks and porches.')}
    {pcard('lilac', ico('shield'), 'Repairs', 'Foundations, waterproofing and remediation.')}
  </div>
  {tabsec([
    dict(id='new', color='butter', name=['New home', 'construction'], meta='Residential &nbsp;/&nbsp; Custom homes &nbsp;/&nbsp; Multi-family', media=img('res-after.jpg', 'A finished custom home'), chips=['Residential', '01 / 04'],
         title='New Home Construction', text='Site evaluation, design consultation and ground-up building for single-family homes, custom houses and multi-family housing.',
         incl=['Site evaluation', 'Design consultation', 'Foundations and framing', 'Finishes and handover'], pill=('Typical timeline', '6 to 12 months'), box=('Starts with', 'Site walkthrough'),
         btn='Ask About a New Home', href='contact.html?type=Residential&svc=0'),
    dict(id='remodel', color='sky', name=['Remodeling &amp;', 'renovations'], meta='Kitchens &nbsp;/&nbsp; Bathrooms &nbsp;/&nbsp; Exteriors', media=vid('remodel.mp4', 'bath.jpg'), chips=['Residential', '02 / 04'],
         title='Home Remodeling &amp; Renovations', text='Kitchens, bathrooms, flooring, roofing, siding, windows and doors, updated without the runaround.',
         incl=['Kitchens and bathrooms', 'Flooring', 'Roofing and siding', 'Windows and doors'], pill=('Typical timeline', '2 to 8 weeks'), box=('Starts with', 'Measure and price'),
         btn='Ask About a Remodel', href='contact.html?type=Residential&svc=1'),
    dict(id='additions', color='peach', name=['Additions &amp;', 'outdoor spaces'], meta='Rooms &nbsp;/&nbsp; Basements &nbsp;/&nbsp; Decks', media=vid('outdoor.mp4', 'yard.jpg'), chips=['Residential', '03 / 04'],
         title='Additions &amp; Outdoor Spaces', text='Room additions, finished basements and attics, plus decks, patios, porches and landscaping.',
         incl=['Room additions', 'Basements and attics', 'Decks and patios', 'Porches and landscaping'], pill=('Typical timeline', '6 to 12 weeks'), box=('Starts with', 'Plans and permits'),
         btn='Ask About an Addition', href='contact.html?type=Residential&svc=2'),
    dict(id='repairs', color='lilac', name=['Structural', 'repairs'], meta='Foundations &nbsp;/&nbsp; Waterproofing &nbsp;/&nbsp; Remediation', media=vid('repair.mp4', 'roof-after.jpg'), chips=['Residential', '04 / 04'],
         title='Structural Repairs &amp; Remediation', text='Foundation reinforcement, waterproofing, and mold or structural remediation, handled properly the first time.',
         incl=['Foundation reinforcement', 'Waterproofing', 'Mold remediation', 'Storm damage'], pill=('Typical timeline', '1 to 4 weeks'), box=('Starts with', 'Inspection'),
         btn='Ask About a Repair', href='contact.html?type=Residential&svc=3')], ['New homes', 'Remodels', 'Additions', 'Repairs'], 'How we handle each job')}
</section>
{ba_sec('Recent homes', 'Before and after.', [tab('res'), tab('kitchen'), tab('roof')])}
{faq('Common questions about home projects.', 'Anything else, call us. The project lead who picks up is the one who would run your job.', [
  ('Do you handle permits and inspections?', 'Yes. We pull the permits your project needs, book the inspections and are on site for them, so you don’t have to deal with the city.'),
  ('Can we stay in the house during a remodel?', 'Usually, yes. We seal off the work area with dust walls, protect floors and keep a clear path through the house. For a full kitchen we can set up a temporary one.'),
  ('How long does a kitchen remodel take?', 'Most kitchens take four to six weeks on site once materials are in. You get a week-by-week schedule before we start.'),
  ('How is the price set?', 'After the walkthrough you get a written scope and a fixed price. Anything that changes on site is priced in writing before work on it begins.')])}
{inv(['Planning work', 'on your home?'], 'Book a walkthrough. We’ll measure up and come back with a clear scope and price.', 'Request a Quote', photo='res-after.jpg')}
''')

# ---------------- Commercial ----------------
pages['commercial'] = page('commercial', 'Commercial', 'Ground-up builds, tenant build-outs, renovations and facilities maintenance for small commercial spaces in Metro Detroit.', f'''
{hero('Commercial', 'Commercial', ['Builds, fit-outs,', 'retrofits and upkeep.'], 'Offices, shops, restaurants and light industrial spaces, built and kept running around your business.',
      img('corner-after.jpg', 'A restored brick corner building with shopfronts and offices'), ('Woodward Corner Building', 'A derelict corner block, brought back as shopfronts and offices.', 'projects.html'))}
<section class="blk" id="services" data-nav="Services">
  <div class="bento">
    <div class="bt-tx"><p class="label rv">Four commercial services</p><h2 class="rv">Space that works for your business.</h2><p class="rv">We plan the work around your opening date, your lease and your customers, not the other way round.</p></div>
    {pcard('butter', ico('hall'), 'New builds', 'Offices, retail, restaurants and warehouses.')}
    {ptile(img('mill.jpg', 'A brick commercial building'))}
    {ptile(img('corner-day.jpg', 'Restored shopfronts'))}
    {pcard('sky', ico('store'), 'Build-outs', 'Layouts, kitchens, storefronts and suites.')}
    {pcard('peach', ico('hat'), 'Retrofits', 'New uses, updated interiors, upgrades.')}
    {pcard('lilac', ico('wrench'), 'Upkeep', 'Maintenance, painting and repairs.')}
  </div>
  {tabsec([
    dict(id='ground-up', color='butter', name=['Ground-up', 'builds'], meta='Offices &nbsp;/&nbsp; Retail &nbsp;/&nbsp; Industrial', media=img('mill.jpg', 'A brick commercial building in evening light'), chips=['Commercial', '01 / 04'],
         title='Ground-Up Commercial Builds', text='Offices, retail stores, restaurants, warehouses, industrial facilities and healthcare spaces, built from the ground up.',
         incl=['Site work and foundations', 'Steel and framing', 'Building envelope', 'Fit-out and handover'], pill=('Planned around', 'Your opening date'), box=('Starts with', 'Site and plans'),
         btn='Ask About a New Build', href='contact.html?type=Commercial&svc=0'),
    dict(id='build-outs', color='sky', name=['Tenant', 'build-outs'], meta='Interiors &nbsp;/&nbsp; Kitchens &nbsp;/&nbsp; Storefronts', media=vid('fitout.mp4', 'corner-day.jpg'), chips=['Commercial', '02 / 04'],
         title='Tenant Build-Outs &amp; Fit-Ups', text='Interior layouts, commercial kitchens, storefronts and office suites, fitted to how your business runs and what your lease allows.',
         incl=['Interior layouts', 'Commercial kitchens', 'Storefronts', 'Office suites'], pill=('Planned around', 'Your lease'), box=('Starts with', 'Landlord’s fit-out guide'),
         btn='Ask About a Build-Out', href='contact.html?type=Commercial&svc=1'),
    dict(id='retrofits', color='peach', name=['Renovations &amp;', 'retrofits'], meta='Change of use &nbsp;/&nbsp; Upgrades', media=vid('reno.mp4', 'corner-after.jpg'), chips=['Commercial', '03 / 04'],
         title='Commercial Renovations &amp; Retrofits', text='Modernizing existing buildings, updating interiors, and adapting spaces for new uses.',
         incl=['Change of use', 'Interior updates', 'Accessibility upgrades', 'Energy retrofits'], pill=('Planned around', 'Your trading hours'), box=('Starts with', 'Building survey'),
         btn='Ask About a Renovation', href='contact.html?type=Commercial&svc=2'),
    dict(id='maintenance', color='lilac', name=['Maintenance', '&amp; repairs'], meta='Planned visits &nbsp;/&nbsp; Call-outs', media=img('hall.jpg', 'A restored hall with a green staircase'), chips=['Commercial', '04 / 04'],
         title='Facilities Maintenance &amp; Repairs', text='Ongoing upkeep, commercial painting and building repairs that keep your doors open.',
         incl=['Planned maintenance', 'Commercial painting', 'Building repairs', 'Call-outs'], pill=('Schedule', 'To suit the building'), box=('Starts with', 'Walk-round'),
         btn='Ask About Maintenance', href='contact.html?type=Commercial&svc=3')], ['New builds', 'Build-outs', 'Retrofits', 'Upkeep'], 'How we handle each job')}
</section>
<section class="blk" id="sectors" data-nav="Sectors">
  {heading('Who we build for', 'Sectors we know.')}
  <ul class="chips3 rv"><li>Offices</li><li>Retail stores</li><li>Restaurants and cafés</li><li>Warehouses</li><li>Light industrial</li><li>Healthcare suites</li><li>Salons and studios</li><li>Mixed-use buildings</li></ul>
</section>
{ba_sec('Recent commercial work', 'Woodward Corner,<br>before and after.', [tab('corner')])}
{faq('Common questions about commercial work.', 'Tell us your opening date first. We plan everything back from it.', [
  ('Can you work after hours or around trading?', 'Yes. Noisy work can be scheduled early, late or over weekends so your shop, office or restaurant stays open.'),
  ('Will you work to our landlord’s requirements?', 'We work from your lease and the landlord’s fit-out guide, and handle their approvals and insurance paperwork alongside the city’s permits.'),
  ('Do you offer ongoing maintenance?', 'Yes. Planned maintenance visits, commercial painting and repair call-outs, on a schedule that suits the building.'),
  ('Are you insured for commercial work?', 'Yes: general liability and workers’ comp, with certificates sent to you or your landlord before we start.')])}
{inv(['Opening something', 'new?'], 'Send us the space and the date. We’ll come back with a scope, a price and a schedule.', 'Request a Quote', photo='corner-day.jpg')}
''')

# ---------------- Projects ----------------
def pc(img_a, name, kind, where, t, bf=None, wide=False):
    return f'''    <article class="pc rv{' wide' if wide else ''}{' has-bf' if bf else ''}" data-t="{t}">
      <img src="assets/img/{img_a}" alt="{name}" loading="lazy">{f'<img class="bf" src="assets/img/{bf}" alt="{name} before the work" loading="lazy"><span class="tag">Before</span>' if bf else ''}
      <div class="pc-tx"><b>{name}</b><span>{kind} · {where}</span><small>{'Residential' if t == 'res' else 'Commercial'}</small></div>
    </article>'''
pages['projects'] = page('projects', 'Projects', 'Recent residential and commercial projects by Edge Contracting across Metro Detroit, with before and after photos.', f'''
{hero('Projects', 'Projects', ['Recent work across', 'Metro Detroit.'], 'New homes, remodels and commercial spaces. Where we have them, hover or hold a project to see it before we started.',
      img('hero-last.jpg', 'A finished hillside home with a pool at dusk'), ('Hillside Residence', 'A custom home taken from bare slab to move-in.', '#grid'))}
{finest()}
{ba_sec('Before and after', 'Drag to compare.', [tab('corner'), tab('res'), tab('kitchen'), tab('roof')], btn=False, sid='featured')}
<section class="blk" id="grid" data-nav="All Projects">
  <div class="sec-top"><div class="sec-head"><p class="label rv">All projects</p><h2 class="rv">Ten recent jobs.</h2></div>
  <div class="pfilter rv" id="pfilter" role="group" aria-label="Filter projects"><button type="button" class="on" data-f="all" aria-pressed="true">All</button><button type="button" data-f="res" aria-pressed="false">Residential</button><button type="button" data-f="com" aria-pressed="false">Commercial</button></div></div>
  <div class="pgrid">
{pc('corner-after.jpg', 'Woodward Corner Building', 'Commercial renovation', 'Detroit', 'com', 'corner-before.jpg', True)}
{pc('res-after.jpg', 'Hillside Residence', 'New home', 'Bloomfield Hills', 'res', 'res-before.jpg')}
{pc('kitchen-after.jpg', 'Maple Street Kitchen', 'Kitchen remodel', 'Royal Oak', 'res', 'kitchen-before.jpg')}
{pc('roof-after.jpg', 'Colonial Re-Roof', 'Roof replacement', 'Livonia', 'res', 'roof-before.jpg')}
{pc('mill.jpg', 'Mill Street Offices', 'Ground-up build', 'Ann Arbor', 'com')}
{pc('hall.jpg', 'Grand Hall Restoration', 'Commercial renovation', 'Detroit', 'com', None, True)}
{pc('pool.jpg', 'Lakeside Pool Terrace', 'Outdoor space', 'Novi', 'res')}
{pc('garage.jpg', 'Two-Car Garage Addition', 'Addition', 'Troy', 'res')}
{pc('media.jpg', 'Living Room Media Wall', 'Remodel', 'Dearborn', 'res')}
{pc('yard.jpg', 'Front Yard and Porch', 'Outdoor space', 'Northville', 'res')}
  </div>
</section>
{revs('What our clients say')}
{inv(['Want yours', 'on this page?'], 'Tell us what you’re building. We’ll set up a walkthrough and come back with a clear scope and price.', 'Start Your Project', alt=('How We Work', 'process.html'), photo='hero-last.jpg')}
''')

# ---------------- Process ----------------
STEPS = [(1, 'proc-1.jpg', 'Walk and plan', 'We start in your space. We measure, listen, and come back with a written scope and a fixed price, usually within a week.', 'Week 1'),
         (2, 'proc-2.jpg', 'Strip and frame', 'Out with what’s failing, back to the structure. We fix anything hidden behind the walls and show you before we close it up.', 'Weeks 2 to 3'),
         (3, 'proc-3.jpg', 'Build', 'One crew, one project lead, and an update from them at the end of every working day, with photos.', 'Weeks 3 to 5'),
         (4, 'proc-4.jpg', 'Finish and hand over', 'We walk it with you, fix every item on the punch list, and leave the place cleaner than we found it.', 'Week 6')]
jps = ''.join(f'''<div class="jp{' on' if i == 0 else ''}" role="button" tabindex="0" aria-label="Step {n:02d}: {h}">
      <div class="jp-v" aria-hidden="true"><b>{n:02d}</b><span>{h}</span></div>
      <div class="jp-in"><div class="jp-tx"><span class="when">{w}</span><h3>{h}</h3><p>{p}</p></div><div class="jp-md">{img(im)}</div></div>
    </div>''' for i, (n, im, h, p, w) in enumerate(STEPS))
pages['process'] = page('process', 'Process', 'How an Edge Contracting project runs: walkthrough and price, strip and frame, build, then finish and hand over.', f'''
{hero('Process', 'How a project runs', ['Four steps, from first', 'walkthrough to handover.'], 'The same four steps on every job, whether it’s one bathroom or a new storefront.',
      img('proc-4.jpg', 'A finished kitchen'), ('Maple Street Kitchen', 'Stripped to the studs and rebuilt around one long island.', 'projects.html'))}
<section class="blk" id="steps" data-nav="Four Steps">
  {heading('The four steps', 'What happens, and when.', 'Timings are for a typical kitchen. You get your own schedule, week by week, before we start.')}
  <div class="jour rv" id="jour">{jps}</div>
</section>
<section class="blk" id="promise" data-nav="On Site">
  {heading('While we’re on site', 'What you can count on.')}
  <div class="feat n3">
    {pcard('butter', dots(0), 'An update every day', 'A short message with photos from your project lead at the end of each working day.')}
    {pcard('sky', dots(1), 'Permits handled', 'We pull the permits, book the inspections and meet the inspector on site.')}
    {pcard('peach', dots(2), 'A clean site', 'Floors protected, dust walls up and everything swept before we leave each day.')}
  </div>
</section>
{faq('Questions about how we work.', 'If your project doesn’t fit the usual four steps, we’ll tell you how it will run before you sign.', [
  ('How soon can you start?', 'Walkthroughs are usually booked within a week. Start dates depend on the size of the job and material lead times; you get a date with your price.'),
  ('Do you take a deposit?', 'A deposit secures your start date, then payments follow the four steps, so you only pay for work that’s done.'),
  ('What if something unexpected comes up?', 'We stop, show you, and price it in writing. Nothing extra goes ahead without your sign-off.'),
  ('Is the work guaranteed?', 'Yes. Our workmanship is guaranteed in writing, and we come back if anything we built isn’t right.')])}
{inv(['Ready for', 'step one?'], 'Book a walkthrough. It’s free, and there’s no obligation to go ahead.', 'Book a Walkthrough', alt=('See Our Projects', 'projects.html'), photo='proc-4.jpg')}
''')

# ---------------- Contact ----------------
home_contact = re.search(r'<section class="contact" id="contact".*?</section>', home, re.S).group(0)
home_area = re.search(r'<div class="area-in">.*?</svg>\n    </div>\n  </div>', home, re.S).group(0)
contact_sec = home_contact.replace('data-nav="Contact"', 'data-nav="Quote Form"').replace('<h2 class="rv">Tell us what<br>you\'re building.</h2>', '<h2 class="rv">Request<br>a quote.</h2>')
contact_sec = contact_sec.replace('<div><dt>Area</dt>', '<div><dt>Hours</dt><dd>Mon to Fri, 7am to 5pm</dd></div>\n      <div><dt>Area</dt>')
home_form = re.search(r'<form class="form rv" id="quote".*?</form>', home_contact, re.S).group(0).replace('class="form rv"', 'class="form vf"')
home_reach = re.search(r'<dl class="reach rv">.*?</dl>', home_contact, re.S).group(0).replace('class="reach rv"', 'class="reach vr"')
home_reach = home_reach.replace('<div><dt>Area</dt>', '<div><dt>Hours</dt><dd>Mon to Fri, 7am to 5pm</dd></div>\n      <div><dt>Area</dt>')
visit_sec = f'''<section class="visit" id="contact" data-nav="Site Visit">
  <div class="visit-md">{img('res-after.jpg', 'A finished home at dusk')}</div>
  <div class="visit-l rv"><p class="label">Site visits</p><h2>Planning to build?<br>Let us visit your site.</h2><p>We’ll set up a walkthrough and come back with a clear scope and price.</p>{home_reach}</div>
  <div class="visit-card rv"><h3>Book a site visit</h3><p>Tell us a little about the job. A project lead replies within one working day.</p>{home_form}</div>
</section>'''
pages['contact'] = page('contact', 'Contact', 'Request a quote from Edge Contracting, check your ZIP code is in our 50-mile service area, or call (313) 555-0100.', f'''
{hero('Contact', 'Contact', ['Tell us what', 'you’re building.'], 'Send the form, call, or check your ZIP code first. A project lead gets back to you within one working day.',
      img('yard.jpg', 'A finished home and front yard'), ('Reply within one working day', 'Call (313) 555-0100, Mon to Fri, 7am to 5pm.', '#quote'), quote='#quote')}
{visit_sec}
<div class="areaw" data-notch="slot"><section class="area s-char" id="area" data-nav="Service Area">
  {home_area}
</section></div>
<div style="height:clamp(80px,9vw,130px)"></div>''')

for slug, html in pages.items():
    assert html.count('id="statement"') <= 1
    wr(f'{slug}.html', html)

# ---------------- Home page: new footer, shared script, no old menu, links to the new pages ----------------
h = home
h = re.sub(r'<footer class="foot">.*?</footer>', FOOT, h, flags=re.S)
h = re.sub(r'\n<!-- Floating navigation -->.*?\n</div>\n(?=\n<main>)', '\n', h, flags=re.S)   # the old pill and full-screen menu (site.js builds the new one)
if 'css/pages.css' not in h: h = h.replace('<link rel="stylesheet" href="css/style.css">', '<link rel="stylesheet" href="css/style.css">\n<link rel="stylesheet" href="css/pages.css">')
if 'js/site.js' not in h: h = h.replace('<script src="js/main.js"></script>', '<script src="js/site.js"></script>\n<script src="js/main.js"></script>')
h = h.replace('<body class="is-loading">', '<body class="is-loading" data-page="home">')
for a, b in [('<a class="btn btn-d rv" href="#process">How We Work', '<a class="btn btn-d rv" href="about.html">About Us'),
             ('<a class="who-c rv" href="#residential">', '<a class="who-c rv" href="residential.html">'),
             ('<a class="who-c rv" href="#commercial">', '<a class="who-c rv" href="commercial.html">'),
             ('<a class="who-c rv" href="#contact">', '<a class="who-c rv" href="commercial.html#maintenance">'),
             ('<a class="btn btn-o rv" href="#contact">Start Yours', '<a class="btn btn-o rv" href="projects.html">All Projects'),
             ('href="#contact" aria-label="Ask about new home construction"', 'href="residential.html#new" aria-label="More about new home construction"'),
             ('href="#contact" aria-label="Ask about remodeling"', 'href="residential.html#remodel" aria-label="More about remodeling"'),
             ('href="#contact" aria-label="Ask about additions and outdoor spaces"', 'href="residential.html#additions" aria-label="More about additions and outdoor spaces"'),
             ('href="#contact" aria-label="Ask about structural repairs"', 'href="residential.html#repairs" aria-label="More about structural repairs"')]:
    if a in h: h = h.replace(a, b)
assert 'class="menu' not in h and 'id="pill"' not in h, 'old menu still in index.html'
wr('index.html', h)
print('wrote', ', '.join(f'{k}.html' for k in pages), '+ index.html')
