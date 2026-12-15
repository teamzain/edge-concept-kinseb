// Edge Contracting concept site. Plain JavaScript, no libraries.
(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const wide = () => innerWidth > 1100;   // same line as the tablet block in style.css
  const body = document.body;
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  scrollTo(0, 0);

  /* ---------- Button icon (as on fluid.glass): a corner arrow whose line retracts while the head closes into a diamond ---------- */
  const IC = '<svg class="ic" viewBox="0 0 14 11" aria-hidden="true"><path d="M0.6 0V6H13.1"/><rect x="9.189" y="2.225" width="5.56" height="5.56" transform="matrix(.7071 .7071 -.7071 .7071 4.26 -5.85)"/></svg>';
  $$('.ar').forEach(el => el.outerHTML = IC);

  /* ---------- Button labels roll on hover (as on fluid.glass): the text slides up and a copy follows it in ---------- */
  const setLabel = (el, txt) => $$('.roll > span', el).forEach(sp => sp.textContent = txt);
  $$('.btn, .who-c div > span').forEach(el => {
    const t = [...el.childNodes].find(n => n.nodeType === 3 && n.textContent.trim()); if (!t) return;
    const txt = t.textContent.trim(), roll = document.createElement('span'); roll.className = 'roll';
    roll.innerHTML = '<span></span><span aria-hidden="true"></span>'; t.replaceWith(roll); setLabel(el, txt);
  });

  /* ---------- Loader: logo draws, counter runs, then the hero frame opens ---------- */
  const heroV = $('#heroVideo');
  // Each kind of screen gets its own cut of the film: portrait phones 1.1 MB, portrait tablets 1.6 MB, landscape phones and
  // tablets 1.6 MB, computers the 7.3 MB full-HD file. It starts playing muted behind the loader, because phone browsers
  // only buffer a video that is playing.
  const is = q => matchMedia(q).matches, portrait = is('(orientation:portrait)'), touch = is('(hover:none) and (pointer:coarse)');
  const cut = portrait && is('(max-width:600px)') ? '-m' : portrait && is('(max-width:1100px)') ? '-t' : touch || !wide() ? '-l' : '';
  heroV.muted = true; heroV.poster = `assets/img/hero-first${cut}.jpg`; heroV.src = `assets/video/hero${cut}.mp4`;
  const tryPlay = () => { const p = heroV.play(); if (p) p.catch(() => {}); };
  tryPlay();
  // iPhones in Low Power Mode refuse to start any video by themselves; the first touch is allowed to.
  if (touch) addEventListener('touchend', () => { if (heroV.paused && !heroV.ended) tryPlay(); }, { once: true, passive: true });
  $$('.ld-logo .lg-l, .ld-logo .lg-m, .ld-logo .lg-b').forEach(p => p.setAttribute('pathLength', 1));
  // The loader is there for the logo to draw, not to hold the page back. It opens as soon as the fonts are in and the browser
  // says the film can play (readyState, polled: Safari never fills in `buffered` here), and never later than MAX.
  // If the film is late, its first frame is already on screen as the poster, and it starts by itself when it arrives.
  let ready = false, fontsOk = false, shown = 0; const t0 = performance.now(), MIN = RM ? 300 : cut ? 2100 : 2500, MAX = cut ? 3400 : 6500;
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => fontsOk = true);
  (function tick() {
    const el = performance.now() - t0, cap = ready && el > MIN ? 100 : Math.min(92, el / MIN * 92);
    if (el > MAX || (fontsOk && (heroV.readyState >= 4 || heroV.error))) ready = true;
    shown = Math.min(100, shown + Math.max(.6, (cap - shown) * .09)); if (shown > cap) shown = cap;
    if (shown >= 100) return setTimeout(enter, cut ? 80 : 260);
    requestAnimationFrame(tick);
  })();
  function enter() {
    body.classList.add('ld-out');
    setTimeout(() => { body.classList.remove('is-loading'); body.classList.add('is-in'); playHero(); }, 420);
    setTimeout(() => { const l = $('#loader'); if (l) l.remove(); body.classList.add('is-live'); lazyMedia(); }, 2300);
  }

  /* ---------- Hero video: the house builds once, then holds on the finished frame ---------- */
  function playHero() { heroV.playbackRate = 1.35; if (heroV.currentTime > 0) heroV.currentTime = 0; tryPlay(); }

  /* ---------- Menu and floating nav ---------- */
  const menuBtn = $('#menuBtn'), menu = $('#menu');
  // The open and close sequences are staged (panels, then links), so a second click waits for the first to finish.
  let menuBusy = 0, menuWant = null;
  const setMenu = on => {
    if (on === body.classList.contains('menu-open')) { menuWant = null; return; }
    const now = performance.now();
    if (now < menuBusy) { menuWant = on; return; }
    const ms = RM ? 0 : on ? 1500 : 1650; menuBusy = now + ms;
    body.classList.toggle('menu-open', on); menuBtn.setAttribute('aria-expanded', on); menu.setAttribute('aria-hidden', !on); menuBtn.setAttribute('aria-label', on ? 'Close menu' : 'Open menu');
    setTimeout(() => { if (menuWant !== null) { const w = menuWant; menuWant = null; setMenu(w); } }, ms + 30);
  };
  menuBtn.addEventListener('click', () => setMenu(!body.classList.contains('menu-open')));
  $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
  const navSecs = $$('[data-nav]'), pillNow = $('#pillNow');

  /* ---------- Reveal on enter, and videos that only run while visible ---------- */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  $$('.rv, #map').forEach(el => io.observe(el));
  const vio = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) { if (!v.src) v.src = v.dataset.src; v.play().catch(() => {}); } else v.pause();
  }), { threshold: .25 });
  function lazyMedia() { $$('video.auto').forEach(v => vio.observe(v)); }

  /* ---------- Count-up facts ---------- */
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, to = +el.dataset.count, s = performance.now();
    if (RM || to < 5) return; (function run(n) { const u = clamp((n - s) / 1400), k = 1 - Math.pow(1 - u, 4); el.textContent = Math.round(to * k); if (u < 1) requestAnimationFrame(run); })(s);
  }), { threshold: .6 });
  $$('[data-count]').forEach(el => cio.observe(el));

  /* ---------- Statement: words light up as you scroll ---------- */
  const st = $('#statement');
  st.innerHTML = st.textContent.trim().split(/\s+/).map(w => `<span class="w">${w}</span>`).join(' ');
  const words = $$('.w', st);

  /* ---------- Sections that move on by themselves: Process panels and the Commercial list ----------
     The green line on the open item is the timer; hovering holds it, hovering or clicking another item opens that one. */
  function autoCycle(section, holdEl, items, show) {
    let idx = 0;
    const set = i => { idx = i; items.forEach((el, k) => el.classList.toggle('on', k === i)); if (show) show(i);
      const el = items[i]; el.classList.remove('run'); void el.offsetWidth; el.classList.add('run'); };
    items.forEach((el, i) => {
      el.addEventListener('animationend', e => { if (e.animationName === 'comfill' && i === idx) set((i + 1) % items.length); });
      el.addEventListener('click', () => set(i));
      el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && i !== idx) set(i); });
    });
    holdEl.addEventListener('pointerenter', () => section.classList.add('hold'));
    holdEl.addEventListener('pointerleave', () => section.classList.remove('hold'));
    new IntersectionObserver(es => es.forEach(e => section.classList.toggle('away', !e.isIntersecting)), { threshold: .35 }).observe(section);
    items[0].classList.add('run');
  }
  autoCycle($('#process'), $('#procPanels'), $$('#procPanels .pp'));

  /* ---------- Commercial list, work slides ---------- */
  const panes = $$('#comPanel .pane');
  autoCycle($('#commercial'), $('#comList'), $$('#comList li'), i => panes.forEach((p, k) => p.classList.toggle('on', k === i)));

  /* Affiliations marquee: each row is filled twice so the loop has no seam */
  // One line icon per tile, all drawn on the same 24px grid with the same stroke:
  // 0 licence medal, 1 insured shield, 2 columned hall, 3 house, 4 hammer, 5 paint roller, 6 hard hat, 7 leaf
  const SHAPES = ['<circle cx="12" cy="9" r="6"/><path d="m9.400 9.200 1.800 1.800 3.400-3.600"/><path d="M8.400 13.800 7 21.500l5-2.800 5 2.800-1.400-7.700"/>',
    '<path d="M12 2.500 20 5.500v6c0 4.800-3.300 8.300-8 10-4.700-1.700-8-5.200-8-10v-6z"/><path d="m8.600 11.800 2.400 2.400 4.400-4.700"/>',
    '<path d="M3 9.500 12 4l9 5.500z"/><path d="M5.500 9.500V17M9.800 9.500V17M14.200 9.500V17M18.500 9.500V17M3.500 17h17M2.500 20.500h19"/>',
    '<path d="M3 11.500 12 4l9 7.500"/><path d="M5.500 9.800V20h13V9.800"/><path d="M10 20v-5.500h4V20"/>',
    '<g transform="rotate(40 12 12)"><path d="M6 4h9.500c2.100 0 3.600 1.300 4 3.600h-4V9H6z"/><path d="M10.200 9h3.400v12.500h-3.400z"/></g>',
    '<rect x="3.500" y="3.500" width="14" height="5.500" rx="1.200"/><path d="M17.500 6.200h3v5.300H12v3"/><rect x="10.500" y="14.500" width="3" height="6.500" rx="1"/>',
    '<path d="M4 16.500a8 8 0 0 1 16 0"/><path d="M2.500 16.500h19V19h-19z"/><path d="M10 8.800V5.500h4v3.300M10 8.800v3.700M14 8.800v3.700"/>',
    '<path d="M20 4C11 4.200 5 8.500 5 15.500c0 1.500.400 2.900 1.200 4C14 20 20 15 20 4z"/><path d="M3.500 21.500Q7 14 14.500 10"/>'];
  const AFF = [['Licensed Builder', 'State of Michigan', 0, 'a'], ['Builders Association', 'Member', 3, 'b'], ['Contractors Association', 'Member', 4, 'c'], ['Fully Insured', 'Liability and workers comp', 1, 'a'],
    ['Remodelers Council', 'Member', 5, 'd'], ['Chamber of Commerce', 'Metro Detroit', 2, 'b'], ['Safety Council', 'Certified crew', 6, 'c'], ['Green Building', 'Trained installers', 7, 'd']];   // [name, line, icon, type style]
  const tile = ([n, s, k, v]) => `<div class="aff-i v-${v}"><svg viewBox="0 0 24 24" aria-hidden="true">${SHAPES[k]}</svg><span><b>${n}</b><small>${s}</small></span></div>`;
  [['#affA', AFF], ['#affB', [...AFF.slice(4), ...AFF.slice(0, 4)]]].forEach(([id, list]) => { const one = list.map(tile).join(''); $(id).innerHTML = `<div class="aff-track">${one}${one}</div>`; });

  /* ---------- Recent work: drag the handle to compare before and after; tabs switch the project ---------- */
  const ba = $('#ba'), baA = $('#baAfter'), baB = $('#baBefore'), baH = $('#baHandle'), wTabs = $$('#workTabs .wt');
  let bx = 50, baRaf = 0, baDrag = false;
  const setX = v => { bx = clamp(v, 0, 100); ba.style.setProperty('--x', bx.toFixed(2) + '%'); baH.setAttribute('aria-valuenow', Math.round(bx)); };
  const glide = (to, ms = 1100) => { cancelAnimationFrame(baRaf); const from = bx, t0 = performance.now();
    if (RM) return setX(to);
    (function step(n) { const u = clamp((n - t0) / ms), k = 1 - Math.pow(1 - u, 4); setX(from + (to - from) * k); if (u < 1) baRaf = requestAnimationFrame(step); })(t0); };
  const baMove = e => { const r = ba.getBoundingClientRect(); cancelAnimationFrame(baRaf); setX((e.clientX - r.left) / r.width * 100); };
  ba.addEventListener('pointerdown', e => { baDrag = true; ba.classList.add('drag'); ba.setPointerCapture(e.pointerId); baMove(e); });
  ba.addEventListener('pointermove', e => { if (baDrag) baMove(e); });
  ['pointerup', 'pointercancel'].forEach(ev => ba.addEventListener(ev, () => { baDrag = false; ba.classList.remove('drag'); }));
  baH.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') setX(bx - 4); if (e.key === 'ArrowRight') setX(bx + 4); });
  const loaded = (img, src) => new Promise(r => { img.onload = img.onerror = r; img.src = src; });
  wTabs.forEach(tab => tab.addEventListener('click', async () => {
    if (tab.classList.contains('on')) return;
    wTabs.forEach(t => { t.classList.toggle('on', t === tab); t.setAttribute('aria-selected', t === tab); });
    const k = tab.dataset.k, name = $('b', tab).textContent;
    ba.classList.add('swap'); await new Promise(r => setTimeout(r, RM ? 0 : 320));
    await Promise.all([loaded(baA, `assets/img/${k}-after.jpg`), loaded(baB, `assets/img/${k}-before.jpg`)]);
    baA.alt = name + ' after the work'; baB.alt = name + ' before the work';
    setX(88); ba.classList.remove('swap'); glide(50);
  }));
  new IntersectionObserver((es, o) => es.forEach(e => { if (e.isIntersecting) { o.disconnect(); setX(90); glide(50, 1500);
    wTabs.slice(1).forEach(t => { new Image().src = `assets/img/${t.dataset.k}-after.jpg`; });   // warm the other projects, only once this section is on screen
  } }), { threshold: .45 }).observe(ba);

  /* ---------- Service-area map ---------- */
  const CITIES = [['Dearborn', 252, 9], ['Royal Oak', 336, 12], ['Troy', 354, 20], ['Livonia', 286, 19], ['Novi', 303, 27], ['Pontiac', 338, 28], ['Mt Clemens', 40, 23], ['Ann Arbor', 262, 37], ['Monroe', 214, 35], ['Brighton', 294, 42], ['Wyandotte', 200, 12]];
  $('#cities').innerHTML = CITIES.map(([n, deg, mi], i) => {
    const a = deg * Math.PI / 180, x = 300 + Math.sin(a) * mi * 5, y = 300 - Math.cos(a) * mi * 5, left = x < 300;
    return `<g style="transition-delay:${.3 + i * .07}s"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3"/><text x="${(x + (left ? -8 : 8)).toFixed(1)}" y="${(y + 3.5).toFixed(1)}" text-anchor="${left ? 'end' : 'start'}">${n}</text></g>`;
  }).join('');
  const zipOut = $('#zipOut'), zipBtn = $('#zipForm button');
  const say = (el, cls, txt) => { el.className = el.dataset.base; void el.offsetWidth; el.className = el.dataset.base + ' ' + cls; el.textContent = txt; };
  zipOut.dataset.base = 'zip-out';
  $('#zipForm').addEventListener('submit', e => {
    e.preventDefault(); const z = $('#zip').value.trim();
    if (!/^\d{5}$/.test(z)) return say(zipOut, 'no', 'Enter a 5-digit ZIP code.');
    zipBtn.classList.add('is-busy'); zipOut.className = 'zip-out'; zipOut.textContent = 'Checking…';
    setTimeout(() => {
      zipBtn.classList.remove('is-busy');
      const ok = /^48[0-3]/.test(z);   // concept only: 480 to 483 are the Metro Detroit prefixes
      say(zipOut, ok ? 'ok' : 'no', ok ? `Yes, ${z} is inside our service area.` : `${z} looks outside our 50-mile radius. Call us and we'll confirm.`);
    }, RM ? 0 : 550);
  });

  /* ---------- Quote form (concept: nothing is sent) ---------- */
  const SVC = {
    Residential: ['New Home Construction', 'Home Remodeling and Renovations', 'Additions and Outdoor Spaces', 'Structural Repairs and Remediation'],
    Commercial: ['Ground-Up Commercial Build', 'Tenant Build-Out or Fit-Up', 'Commercial Renovation or Retrofit', 'Facilities Maintenance and Repairs']
  };
  const svc = $('#svc'), fillSvc = t => svc.innerHTML = SVC[t].map(s => `<option>${s}</option>`).join('');
  fillSvc('Residential'); $$('#quote [name=type]').forEach(r => r.addEventListener('change', () => fillSvc(r.value)));
  const formOut = $('#formOut'), sendBtn = $('#quote button[type=submit]'); formOut.dataset.base = 'form-out';
  $('#quote').addEventListener('submit', e => {
    e.preventDefault(); const f = e.target; let bad = false;
    $$('[required]', f).forEach(i => { const b = !i.value.trim(); i.classList.remove('bad'); void i.offsetWidth; i.classList.toggle('bad', b); bad = bad || b; });
    if (bad) return say(formOut, 'show', 'Add your name and a way to reach you.');
    sendBtn.classList.add('is-busy'); setLabel(sendBtn, 'Sending'); formOut.textContent = '';
    setTimeout(() => { sendBtn.classList.remove('is-busy'); setLabel(sendBtn, 'Request a Quote'); say(formOut, 'show', 'Thanks. This is a concept site, so nothing was sent.'); }, RM ? 0 : 900);
  });
  $$('#quote [required]').forEach(i => i.addEventListener('input', () => i.classList.remove('bad')));

  /* ---------- On-site film: click or tap to pause, a label follows the pointer ---------- */
  const film = $('#film'), filmFrame = $('#filmFrame'), filmV = $('#filmVideo'), filmT = $('#filmToggle'), filmPin = $('.film-pin');
  const filmLabel = () => filmT.textContent = filmV.paused ? 'Play' : 'Pause';
  filmFrame.addEventListener('click', () => { if (!filmV.src) filmV.src = filmV.dataset.src; filmV.paused ? filmV.play().catch(() => {}) : filmV.pause(); });
  ['play', 'pause'].forEach(ev => filmV.addEventListener(ev, filmLabel));
  filmFrame.addEventListener('pointermove', e => { const r = filmPin.getBoundingClientRect(); filmT.style.setProperty('--mx', (e.clientX - r.left) + 'px'); filmT.style.setProperty('--my', (e.clientY - r.top) + 'px'); filmT.classList.add('show'); });
  filmFrame.addEventListener('pointerleave', () => filmT.classList.remove('show'));

  /* ---------- One scroll loop drives everything pinned or parallaxed ---------- */
  const hero = $('#top'), heroMedia = $('#heroMedia'), about = $('#about'), floats = $$('.fl'),
    cards = $$('#stack .card'), mq = $('#mq'), area = $('#area'), footWord = $('#footWord'), foot = $('.foot');
  const pinP = el => { const r = el.getBoundingClientRect(); return clamp(-r.top / Math.max(1, r.height - innerHeight)); };
  const passP = el => { const r = el.getBoundingClientRect(); return clamp((innerHeight - r.top) / (innerHeight + r.height)); };
  let seen = '';
  function frame() {
    const vh = innerHeight, now = `${Math.round(scrollY)}|${innerWidth}|${vh}|${body.className}|${document.documentElement.scrollHeight}`;
    if (now === seen) return requestAnimationFrame(frame); seen = now;   // nothing moved: leave the phone's processor alone
    // hero: the picture pushes in a little as the copy scrolls over it
    if (body.classList.contains('is-live')) heroMedia.style.setProperty('--hs', (1 + pinP(hero) * .1).toFixed(4));
    // statement + floating pictures
    const ar = st.getBoundingClientRect(), sp = clamp((vh * .82 - ar.top) / (ar.height + vh * .32));
    const lit = Math.round(sp * words.length); words.forEach((w, i) => w.classList.toggle('on', i < lit));
    const ap = passP(about) - .5; if (!RM) floats.forEach(f => f.style.transform = `translate3d(0,${(-ap * +f.dataset.sp * vh * (wide() ? .2 : .06)).toFixed(1)}px,0)`);
    // stacked cards: the one underneath settles back
    if (!RM) cards.forEach((c, i) => {
      const n = cards[i + 1]; if (!n) return;
      const a = c.getBoundingClientRect(), b = n.getBoundingClientRect(), t = clamp(1 - (b.top - a.top - 26) / a.height);
      c.style.transform = `scale(${(1 - t * .045).toFixed(4)})`; c.style.filter = t > .01 ? `brightness(${(1 - t * .35).toFixed(3)})` : '';
    });
    // film frame: from a centred window to full screen
    if (wide()) { const fp = clamp(pinP(film) * 1.3), k = 1 - fp * fp * (3 - 2 * fp); filmFrame.style.setProperty('--fx', (21 * k).toFixed(2) + 'vw'); filmFrame.style.setProperty('--fy', (19 * k).toFixed(2) + 'vh'); }
    // marquee and footer wordmark
    if (!RM) { mq.style.transform = `translate3d(${(-passP(area) * mq.scrollWidth * .42).toFixed(1)}px,0,0)`;
      const fr = foot.getBoundingClientRect(); footWord.style.transform = `translate3d(0,${(clamp(1 - (vh - fr.top) / fr.height) * 46).toFixed(1)}%,0)`; }
    // nav label
    const mid = vh * .5; for (const s of navSecs) { const r = s.getBoundingClientRect(); if (r.top <= mid && r.bottom > mid) { if (pillNow.textContent !== s.dataset.nav) pillNow.textContent = s.dataset.nav; break; } }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
  window.edgeReady = true;   // tells the safety net in index.html that everything above ran
})();
