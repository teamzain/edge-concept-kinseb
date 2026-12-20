// Edge Contracting concept site: the home page's own parts (loader, hero film, moving sections, on-site film).
// Loads after site.js, which holds everything the pages share (navigation, buttons, reveals, forms, footer).
(() => {
  const { $, $$, clamp, RM, autoCycle, lazyMedia, hooks } = window.EDGE;
  const wide = () => innerWidth > 1100;   // same line as the tablet block in style.css
  const body = document.body;
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  if (!location.hash) scrollTo(0, 0);

  /* ---------- Loader: logo draws, then the hero frame opens ---------- */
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
  // The logo loader only plays on the first visit. Coming to the home page from another page of the site, there is no
  // loader at all (index.html hides it before it can show): the hero frame opens straight away and the film starts when it can.
  let back = false; try { back = !!sessionStorage.getItem('edge-nav'); } catch (x) {}
  let ready = false, fontsOk = false, shown = 0; const t0 = performance.now(), MIN = RM ? 300 : cut ? 2100 : 2500, MAX = cut ? 3400 : 6500;
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => fontsOk = true);
  if (back) { const l = $('#loader'); if (l) l.remove(); requestAnimationFrame(() => open(0)); }
  else (function tick() {
    const el = performance.now() - t0, cap = ready && el > MIN ? 100 : Math.min(92, el / MIN * 92);
    if (el > MAX || (fontsOk && (heroV.readyState >= 4 || heroV.error))) ready = true;
    shown = Math.min(100, shown + Math.max(.6, (cap - shown) * .09)); if (shown > cap) shown = cap;
    if (shown >= 100) return setTimeout(enter, cut ? 80 : 260);
    requestAnimationFrame(tick);
  })();
  function enter() { body.classList.add('ld-out'); open(420); }
  function open(wait) {
    setTimeout(() => { body.classList.remove('is-loading'); body.classList.add('is-in'); playHero();
      // arriving on a link to a section (the menu's "Service area"): land on it, and once more when the page has settled
      const h = location.hash; if (h) { window.EDGE.goTo(h); setTimeout(() => window.EDGE.goTo(h), 600); } }, wait);
    setTimeout(() => { const l = $('#loader'); if (l) l.remove(); body.classList.add('is-live'); lazyMedia(); }, wait + 1880);
  }
  /* ---------- Hero video: the house builds once, then holds on the finished frame ---------- */
  function playHero() { heroV.playbackRate = 1.35; if (heroV.currentTime > 0) heroV.currentTime = 0; tryPlay(); }

  /* ---------- Sections that move on by themselves: Process panels and the Commercial list ---------- */
  autoCycle($('#process'), $('#procPanels'), $$('#procPanels .pp'));
  const panes = $$('#comPanel .pane');
  autoCycle($('#commercial'), $('#comList'), $$('#comList li'), i => panes.forEach((p, k) => p.classList.toggle('on', k === i)));

  /* ---------- On-site film: click or tap to pause, a label follows the pointer ---------- */
  const film = $('#film'), filmFrame = $('#filmFrame'), filmV = $('#filmVideo'), filmT = $('#filmToggle'), filmPin = $('.film-pin');
  const filmLabel = () => filmT.textContent = filmV.paused ? 'Play' : 'Pause';
  filmFrame.addEventListener('click', () => { if (!filmV.src) filmV.src = filmV.dataset.src; filmV.paused ? filmV.play().catch(() => {}) : filmV.pause(); });
  ['play', 'pause'].forEach(ev => filmV.addEventListener(ev, filmLabel));
  filmFrame.addEventListener('pointermove', e => { const r = filmPin.getBoundingClientRect(); filmT.style.setProperty('--mx', (e.clientX - r.left) + 'px'); filmT.style.setProperty('--my', (e.clientY - r.top) + 'px'); filmT.classList.add('show'); });
  filmFrame.addEventListener('pointerleave', () => filmT.classList.remove('show'));

  /* ---------- The home page's scroll-driven parts, run from site.js's single scroll loop ---------- */
  const hero = $('#top'), heroMedia = $('#heroMedia'), about = $('#about'), floats = $$('.fl'), cards = $$('#stack .card'), mq = $('#mq'), area = $('#area');
  const pinP = el => { const r = el.getBoundingClientRect(); return clamp(-r.top / Math.max(1, r.height - innerHeight)); };
  const passP = el => { const r = el.getBoundingClientRect(); return clamp((innerHeight - r.top) / (innerHeight + r.height)); };
  hooks.push(vh => {
    // hero: the picture pushes in a little as the copy scrolls over it
    if (body.classList.contains('is-live')) heroMedia.style.setProperty('--hs', (1 + pinP(hero) * .1).toFixed(4));
    const ap = passP(about) - .5; if (!RM) floats.forEach(f => f.style.transform = `translate3d(0,${(-ap * +f.dataset.sp * vh * (wide() ? .2 : .06)).toFixed(1)}px,0)`);
    // stacked cards: the one underneath settles back
    if (!RM) cards.forEach((c, i) => {
      const n = cards[i + 1]; if (!n) return;
      const a = c.getBoundingClientRect(), b = n.getBoundingClientRect(), t = clamp(1 - (b.top - a.top - 26) / a.height);
      c.style.transform = `scale(${(1 - t * .045).toFixed(4)})`; c.style.filter = t > .01 ? `brightness(${(1 - t * .35).toFixed(3)})` : '';
    });
    // film frame: from a centred window to full screen
    if (wide()) { const fp = clamp(pinP(film) * 1.3), k = 1 - fp * fp * (3 - 2 * fp); filmFrame.style.setProperty('--fx', (21 * k).toFixed(2) + 'vw'); filmFrame.style.setProperty('--fy', (19 * k).toFixed(2) + 'vh'); }
    if (!RM) mq.style.transform = `translate3d(${(-passP(area) * mq.scrollWidth * .42).toFixed(1)}px,0,0)`;
  });
})();
