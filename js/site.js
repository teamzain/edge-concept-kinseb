// Edge Contracting concept site: parts every page shares. Plain JavaScript, no libraries.
// The home page also loads main.js (loader, hero film, moving sections); the inner pages only load this file.
(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const body = document.body, PAGE = body.dataset.page || 'home';
  const EDGE = window.EDGE = { $, $$, clamp, RM };

  /* ---------- Navigation, as on fluid.glass ----------
     A small bar at the bottom: logo, the name of the page (or section) and a menu icon. Opening it: the logo and icon fade,
     the bar shrinks to a square while the name rolls up into a close cross, and a dark panel grows upward out of it,
     then the button, label and links rise into it one after another. Closing runs the same steps backwards. */
  const PAGES = [['about', 'About'], ['excavation', 'Excavation &amp; Utilities'], ['concrete', 'Concrete &amp; Demolition'], ['projects', 'Projects'], ['process', 'Process'], ['contact', 'Contact']];
  const href = p => p === 'home' ? 'index.html' : p + '.html';
  const word = '<svg viewBox="0 0 540.92 83.48"><use href="#edge-word"/></svg>';
  const nav = document.createElement('div'); nav.className = 'nav';
  nav.innerHTML = `
    <nav class="nav-bar" id="navBar" aria-label="Main">
      <i class="nav-bg"></i>
      <a class="nav-logo" href="index.html" aria-label="Edge Contracting, home">${word}</a>
      <button class="nav-mid" id="navToggle" type="button" aria-expanded="false" aria-controls="navPanel" aria-label="Open menu">
        <span class="nav-t"><span class="nav-now" id="pillNow">${PAGE === 'home' ? 'Home' : (PAGES.find(p => p[0] === PAGE) || ['', 'Home'])[1]}</span>
        <span class="nav-x" aria-hidden="true"><svg viewBox="0 0 13 13"><path d="M.5 12.5 12.5.5M.5.5l12 12"/></svg></span></span>
      </button>
      <span class="nav-burger" aria-hidden="true"><i></i><i></i><i></i></span>
    </nav>
    <div class="nav-panel" id="navPanel" aria-hidden="true">
      <div class="np-in">
        <p class="np-k"><span>Menu</span></p>
        <ul class="np-main">${PAGES.map(([p, n], i) => `<li style="--k:${i}"><a href="${href(p)}"${p === PAGE ? ' aria-current="page"' : ''}>${n}</a></li>`).join('')}</ul>
        <div class="np-sub">
          <ul><li style="--k:0"><a href="index.html#area">Service area</a></li><li style="--k:1"><a href="projects.html#grid">Recent work</a></li><li style="--k:2"><a href="index.html#aff">Affiliations</a></li></ul>
          <ul><li style="--k:0"><a href="contact.html">(313) 555-0100</a></li><li style="--k:1"><a href="contact.html">hello@edgecontracting.com</a></li><li style="--k:2"><span>Mon to Fri, 7am to 5pm</span></li></ul>
        </div>
        <a class="btn btn-g np-btn" href="contact.html">Get a Quote <span class="ar"></span></a>
      </div>
    </div>
    <div class="nav-dim" id="navDim"></div>`;
  body.appendChild(nav);
  const bar = $('#navBar'), panel = $('#navPanel'), tog = $('#navToggle');
  let busy = 0, want = null;
  const setMenu = on => {
    if (on === body.classList.contains('menu-open')) { want = null; return; }
    const now = performance.now(); if (now < busy) { want = on; return; }
    const ms = RM ? 0 : on ? 1250 : 1200; busy = now + ms;
    body.classList.toggle('menu-open', on); body.classList.add('menu-moving');
    tog.setAttribute('aria-expanded', on); tog.setAttribute('aria-label', on ? 'Close menu' : 'Open menu'); panel.setAttribute('aria-hidden', !on);
    setTimeout(() => { body.classList.remove('menu-moving'); if (want !== null) { const w = want; want = null; setMenu(w); } }, ms + 30);
    if (on) setTimeout(() => { const a = $('a', panel); if (a) a.focus({ preventScroll: true }); }, RM ? 0 : 900);
  };
  bar.addEventListener('click', e => { if (e.target.closest('.nav-logo') && !body.classList.contains('menu-open')) return; setMenu(!body.classList.contains('menu-open')); });
  $('#navDim').addEventListener('click', () => setMenu(false));
  addEventListener('keydown', e => { if (e.key === 'Escape' && body.classList.contains('menu-open')) { setMenu(false); tog.focus(); } });
  EDGE.setMenu = setMenu;

  /* ---------- Jumping to a section by its link ----------
     "Service area" must show its heading and the whole map, not the row of town names above them. So for #area the view lands
     on the section's own content (.area-in), centred in the space above the navigation bar when it fits, and at the top when it doesn't. */
  const goTo = EDGE.goTo = (hash, smooth) => {
    let t = null; try { t = hash && $(hash); } catch (x) {}
    if (!t) return false;
    let top = scrollY + t.getBoundingClientRect().top;
    const inner = hash === '#area' && $('.area-in', t);
    if (inner) { const r = inner.getBoundingClientRect(), pad = parseFloat(getComputedStyle(inner).paddingTop) || 0, room = innerHeight - 96;   // 96: the bar at the bottom
      top = scrollY + r.top + pad - Math.max(20, (room - (r.height - pad)) / 2); }
    scrollTo({ top: Math.max(0, top), behavior: smooth && !RM ? 'smooth' : 'instant' });
    return true;
  };
  const flat = p => p.replace(/(index)?\.html$/, '');   // "/index.html" and "/" are the same page, with or without clean addresses

  /* ---------- Page to page: no cover and no loader, the next page simply opens ----------
     Moving within the site is remembered for this visit, so the home page skips its logo loader after the first time. */
  const local = a => a && a.href && a.origin === location.origin && !a.target && !a.hasAttribute('download') && /\.html$|\/$/.test(a.pathname);
  document.addEventListener('click', e => {
    const a = e.target.closest('a'); if (!local(a) || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    if (a.hash === '#area' && flat(a.pathname) === flat(location.pathname) && goTo('#area', true)) {   // already on that page: glide to it
      e.preventDefault(); if (body.classList.contains('menu-open')) setMenu(false); history.replaceState(null, '', '#area'); return; }
    if (a.pathname === location.pathname && !a.hash) { e.preventDefault(); if (body.classList.contains('menu-open')) setMenu(false); scrollTo({ top: 0, behavior: 'smooth' }); return; }
    try { sessionStorage.setItem('edge-nav', '1'); } catch (x) {}
  });
  // a page restored from the back/forward cache must not come back with its menu open (if it was left through a menu link)
  addEventListener('pageshow', e => { if (!e.persisted) return;
    body.classList.add('menu-snap'); body.classList.remove('menu-open', 'menu-moving');
    busy = 0; want = null; tog.setAttribute('aria-expanded', false); tog.setAttribute('aria-label', 'Open menu'); panel.setAttribute('aria-hidden', true);
    requestAnimationFrame(() => requestAnimationFrame(() => body.classList.remove('menu-snap'))); });
  // same-page anchors inside the menu: close the menu, then scroll
  $$('a', panel).forEach(a => a.addEventListener('click', () => { if (a.pathname === location.pathname && a.hash) setMenu(false); }));

  /* ---------- Button icon (as on fluid.glass): a corner arrow whose line retracts while the head closes into a diamond ---------- */
  const IC = '<svg class="ic" viewBox="0 0 14 11" aria-hidden="true"><path d="M0.6 0V6H13.1"/><rect x="9.189" y="2.225" width="5.56" height="5.56" transform="matrix(.7071 .7071 -.7071 .7071 4.26 -5.85)"/></svg>';
  $$('.ar').forEach(el => el.outerHTML = IC);
  /* ---------- Button labels roll on hover: the text slides up and a copy follows it in ---------- */
  const setLabel = EDGE.setLabel = (el, txt) => $$('.roll > span', el).forEach(sp => sp.textContent = txt);
  $$('.btn, .who-c div > span').forEach(el => {
    const t = [...el.childNodes].find(n => n.nodeType === 3 && n.textContent.trim()); if (!t) return;
    const txt = t.textContent.trim(), roll = document.createElement('span'); roll.className = 'roll';
    roll.innerHTML = '<span></span><span aria-hidden="true"></span>'; t.replaceWith(roll); setLabel(el, txt);
  });

  /* ---------- Reveal on enter, and videos that only run while visible ---------- */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  $$('.rv, .rv-ln, .cta3, #map').forEach(el => io.observe(el));

  /* ---------- Notched shapes (inner pages): tab-shaped cuts in a panel's edges, as on the Vertex concept ----------
     Drawn as a clip path from the panel's real size, so the corners of every cut stay round at any width.
     data-notch="hero": a slot in the top edge and one in the left edge; "panel": two cut-outs along the top; "slot": one top slot. */
  const roundPath = pts => {   // pts: [[x, y, radius], ...] around the shape; each corner is rounded with a near-circular curve
    const n = pts.length, K = .5523; let d = '';
    pts.forEach((P, i) => {
      const A = pts[(i + n - 1) % n], B = pts[(i + 1) % n], la = Math.hypot(A[0] - P[0], A[1] - P[1]), lb = Math.hypot(B[0] - P[0], B[1] - P[1]), r = Math.min(P[2], la / 2, lb / 2);
      const p1 = [P[0] + (A[0] - P[0]) / la * r, P[1] + (A[1] - P[1]) / la * r], p2 = [P[0] + (B[0] - P[0]) / lb * r, P[1] + (B[1] - P[1]) / lb * r];
      const c1 = [p1[0] + (P[0] - p1[0]) * K, p1[1] + (P[1] - p1[1]) * K], c2 = [p2[0] + (P[0] - p2[0]) * K, p2[1] + (P[1] - p2[1]) * K], f = v => v.map(x => x.toFixed(1)).join(' ');
      d += `${i ? 'L' : 'M'}${f(p1)}C${f(c1)} ${f(c2)} ${f(p2)}`;
    });
    return d + 'Z';
  };
  const notchPts = (w, h, kind) => {
    const R = w < 600 ? 18 : 26, q = 12, small = w < 600, top = [], left = [];
    if (kind === 'hero') { const sw = 22; top.push([w * .33, w * .33 + sw, Math.min(70, h * .11)]); if (!small) left.push([h * .68, h * .68 + sw, Math.min(64, w * .045)]); }
    if (kind === 'slot') top.push([w / 2 - 11, w / 2 + 11, Math.min(48, h * .1)]);
    if (kind === 'panel') { const D = Math.max(48, Math.min(96, w * .066)); top.push([0, w * (small ? .2 : .15), D], [w * .5, w * (small ? .64 : .6), D]); }
    const pts = [];
    if (top.length && top[0][0] <= 0) { const [, x2, d] = top.shift(); pts.push([0, d, R], [x2, d, q], [x2, 0, q]); } else pts.push([0, 0, R]);
    top.forEach(([x1, x2, d]) => pts.push([x1, 0, q], [x1, d, q], [x2, d, q], [x2, 0, q]));
    pts.push([w, 0, R], [w, h, R], [0, h, R]);
    left.sort((a, b) => b[0] - a[0]).forEach(([y1, y2, d]) => pts.push([0, y2, q], [d, y2, q], [d, y1, q], [0, y1, q]));
    return pts;
  };
  const notched = $$('[data-notch]');
  if (notched.length) {
    const shape = el => { const w = el.offsetWidth, h = el.offsetHeight; if (w && h) { el.style.clipPath = `path('${roundPath(notchPts(w, h, el.dataset.notch))}')`; el.style.borderRadius = '0'; } };
    const ro = new ResizeObserver(es => es.forEach(e => shape(e.target))); notched.forEach(el => { shape(el); ro.observe(el); });
  }

  /* ---------- Header reveal (inner pages): the pointer paints the photo back over the pencil sketch, in soft blobs that fade ----------
     On touch screens, and as a hint when a page opens, a blob drifts across by itself. The photo is drawn through a mask on a canvas. */
  const RV = $('.lh-img[data-reveal]');
  if (RV && !RM) {
    const ph = $('img:not(.lh-sk)', RV), cv = $('.lh-cv', RV), g = cv.getContext('2d'), mk = document.createElement('canvas'), mg = mk.getContext('2d');
    let W = 0, H = 0, dpr = 1, raf = 0, vis = true, last = null, pts = [], wander = 0, ready = false;
    const LIFE = 1600, touch = matchMedia('(hover:none)').matches;
    const size = () => { dpr = Math.min(1.5, devicePixelRatio || 1); W = RV.clientWidth; H = RV.clientHeight; cv.width = mk.width = Math.round(W * dpr); cv.height = mk.height = Math.round(H * dpr); kick(); };
    const R0 = () => Math.max(70, Math.min(150, W * .085));
    const add = (x, y) => { const r = R0(), t = performance.now();
      pts.push({ x, y, r: r * (.85 + Math.random() * .3), t });
      for (let k = 0; k < 2; k++) pts.push({ x: x + (Math.random() - .5) * r * .9, y: y + (Math.random() - .5) * r * .9, r: r * (.5 + Math.random() * .35), t: t + k * 40 }); kick(); };
    const cover = () => { const iw = ph.naturalWidth, ih = ph.naturalHeight, sc = Math.max(W / iw, H / ih), dw = iw * sc, dh = ih * sc, op = getComputedStyle(ph).objectPosition.split(' ').map(v => parseFloat(v) / 100); g.drawImage(ph, (W - dw) * op[0] * dpr, (H - dh) * op[1] * dpr, dw * dpr, dh * dpr); };
    const draw = now => {
      raf = 0; if (!ready || !W) return;
      if (wander && vis) { const u = (now - wander) / 1000, x = W * (.5 + .34 * Math.sin(u * .55)), y = H * (.48 + .28 * Math.sin(u * .83 + 1)); if (!last || Math.hypot(x - last[0], y - last[1]) > 26) { add(x, y); last = [x, y]; } }
      pts = pts.filter(p => now - p.t < LIFE);
      mg.setTransform(1, 0, 0, 1, 0, 0); mg.clearRect(0, 0, mk.width, mk.height);
      for (const p of pts) { const age = Math.max(0, (now - p.t) / LIFE), a = age < .12 ? age / .12 : 1 - Math.pow((age - .12) / .88, 1.6);
        const gr = mg.createRadialGradient(p.x * dpr, p.y * dpr, 0, p.x * dpr, p.y * dpr, p.r * dpr);
        gr.addColorStop(0, `rgba(0,0,0,${a})`); gr.addColorStop(.62, `rgba(0,0,0,${a * .9})`); gr.addColorStop(1, 'rgba(0,0,0,0)');
        mg.fillStyle = gr; mg.beginPath(); mg.arc(p.x * dpr, p.y * dpr, p.r * dpr, 0, 7); mg.fill(); }
      g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, cv.width, cv.height);
      if (pts.length) { cover(); g.globalCompositeOperation = 'destination-in'; g.drawImage(mk, 0, 0); g.globalCompositeOperation = 'source-over'; }
      if ((pts.length || wander) && vis) raf = requestAnimationFrame(draw);
    };
    function kick() { if (!raf && vis) raf = requestAnimationFrame(draw); }
    RV.addEventListener('pointermove', e => { const r = RV.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      if (!last || Math.hypot(x - last[0], y - last[1]) > 22) { add(x, y); last = [x, y]; RV.classList.add('touched'); if (!touch) wander = 0; } });
    new ResizeObserver(size).observe(RV);
    new IntersectionObserver(es => es.forEach(e => { vis = e.isIntersecting; if (vis) kick(); }), { threshold: .05 }).observe(RV);
    const start = () => { ready = true; size();
      // a short drift across the picture when the page opens shows what it does; on touch screens it keeps drifting
      setTimeout(() => { if (!RV.classList.contains('touched') || touch) { wander = performance.now(); kick(); if (!touch) setTimeout(() => { wander = 0; }, 2600); } }, 1300); };
    if (ph.complete && ph.naturalWidth) start(); else ph.addEventListener('load', start, { once: true });
  }

  /* ---------- Projects: "Our finest work" carousel; the open card is wider and centred, its details show below ---------- */
  const fw = $('#fw');
  if (fw) {
    const tr = $('.fw-track', fw), C = $$('.fw-c', fw), cap = $('.fw-cap'), n = C.length;
    let cur = 0, timer = 0, held = false, away = false;
    // the widths cards settle at (CSS variables), so the open card is centred on its final size while it eases in
    const finalW = () => { const t = document.createElement('div'); t.style.cssText = 'position:absolute;visibility:hidden;width:var(--wa)'; fw.appendChild(t); const w = t.getBoundingClientRect().width; t.remove(); return w; };
    const restWidth = () => { const t = document.createElement('div'); t.style.cssText = 'position:absolute;visibility:hidden;width:var(--wi)'; fw.appendChild(t); const w = t.getBoundingClientRect().width; t.remove(); return w; };
    const go = i => { cur = (i + n) % n; C.forEach((c, k) => c.classList.toggle('on', k === cur));
      const gap = parseFloat(getComputedStyle(tr).columnGap) || 14;
      tr.style.transform = `translateX(${(fw.clientWidth / 2 - (cur * (restWidth() + gap) + finalW() / 2)).toFixed(1)}px)`;
      cap.classList.add('out'); setTimeout(() => { const c = C[cur]; $('h3', cap).textContent = c.getAttribute('aria-label'); $('.fw-m', cap).innerHTML = c.dataset.meta; $('p', cap).textContent = c.dataset.desc; $('.fw-n b', cap).textContent = String(cur + 1).padStart(2, '0'); cap.classList.remove('out'); }, 260);
      clearTimeout(timer); timer = setTimeout(auto, 6000); };
    const auto = () => { if (held || away) { timer = setTimeout(auto, 1500); return; } go(cur + 1); };
    C.forEach((c, i) => c.addEventListener('click', () => { if (moved) return; if (i === cur) location.hash = 'grid'; else go(i); }));
    $('.fw-prev').addEventListener('click', () => go(cur - 1)); $('.fw-next').addEventListener('click', () => go(cur + 1));
    fw.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(cur - 1); if (e.key === 'ArrowRight') go(cur + 1); });
    let sx = null, moved = false;
    fw.addEventListener('pointerdown', e => { sx = e.clientX; moved = false; fw.classList.add('drag'); });
    addEventListener('pointerup', e => { if (sx === null) return; const dx = e.clientX - sx; sx = null; fw.classList.remove('drag'); if (Math.abs(dx) > 40) { moved = true; go(cur + (dx < 0 ? 1 : -1)); setTimeout(() => moved = false, 50); } });
    fw.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') held = true; }); fw.addEventListener('pointerleave', () => held = false);
    new IntersectionObserver(es => es.forEach(e => away = !e.isIntersecting), { threshold: .3 }).observe(fw);
    addEventListener('resize', () => go(cur));
    go(Math.floor(n / 2));   // open on the middle project, so there are cards on both sides from the start
  }

  /* ---------- Services panel (older service pages): tabs, a fanned photo stack, and a timer line that moves it on ----------
     The open service's photo comes to the front; only its film plays. Hovering holds it; a link like excavation.html#septic opens that tab. */
  const tbx = $('#tbx');
  if (tbx) {
    const T = $$('.tb-t', tbx), P = $$('.tb-p', tbx), M = $$('.tb-m', tbx), num = $('.tb-n b', tbx), n = T.length; let cur = 0;
    const set = (i, user) => { cur = (i + n) % n;
      T.forEach((t, k) => { t.classList.toggle('on', k === cur); t.setAttribute('aria-selected', k === cur); }); P.forEach((p, k) => p.classList.toggle('on', k === cur));
      M.forEach((m, k) => { m.dataset.d = (k - cur + n) % n; const v = $('video', m); if (v) { if (k === cur) { if (!v.src) v.src = v.dataset.src; v.play().catch(() => {}); } else v.pause(); } });
      num.textContent = String(cur + 1).padStart(2, '0');
      tbx.classList.remove('run'); void tbx.offsetWidth; tbx.classList.add('run');
      if (user) T[cur].scrollIntoView({ block: 'nearest', inline: 'nearest' }); };
    $$('video', tbx).forEach(v => v.classList.remove('auto'));   // the panel decides which film plays, not the on-screen check
    T.forEach((t, i) => t.addEventListener('click', () => set(i, true)));
    $('.tb-bar i', tbx).addEventListener('animationend', e => { if (e.animationName === 'comfill') set(cur + 1); });
    tbx.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') tbx.classList.add('hold'); });
    tbx.addEventListener('pointerleave', () => tbx.classList.remove('hold'));
    new IntersectionObserver(es => es.forEach(e => tbx.classList.toggle('away', !e.isIntersecting)), { threshold: .3 }).observe(tbx);
    const fromHash = () => { const i = T.findIndex(t => '#' + t.dataset.id === location.hash); if (i > -1) set(i); };
    addEventListener('hashchange', fromHash);
    set(0); fromHash();
  }

  /* ---------- About: tabs (arrow keys move between them) ---------- */
  const fxT = $('#fxTabs');
  if (fxT) {
    const T = $$('[role=tab]', fxT), P = $$('.fx-pane', fxT);
    const set = i => { T.forEach((t, k) => { t.classList.toggle('on', k === i); t.setAttribute('aria-selected', k === i); t.tabIndex = k === i ? 0 : -1; }); P.forEach((p, k) => p.classList.toggle('on', k === i)); };
    T.forEach((t, i) => { t.addEventListener('click', () => set(i));
      t.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); const k = (i + d + T.length) % T.length; set(k); T[k].focus(); } }); });
    set(0);
  }

  /* ---------- About: photo reviews. The row drifts by itself, holds under the mouse, and steps with the arrows or a drag ----------
     The cards are in the page twice, so the position can wrap round without a seam. */
  const fxR = $('#fxRevs');
  if (fxR) {
    const tr = $('.fx-rtrack', fxR), cards = $$('.fx-rv', tr), half = cards.length / 2, [bp, bn] = $$('.fx-arrows button');
    let x = 0, to = null, held = false, vis = false, prev = 0, dragX = null, loop = 0, stepW = 0;
    const size = () => { stepW = cards[1].offsetLeft - cards[0].offsetLeft; loop = cards[half].offsetLeft - cards[0].offsetLeft; };
    const run = now => { const dt = Math.min(50, now - prev) / 1000; prev = now;
      if (to !== null) { x += (to - x) * (1 - Math.exp(-dt * 7)); if (Math.abs(to - x) < .5) { x = to; to = null; } }
      else if (!held && dragX === null && !RM) x += 34 * dt;
      if (loop) { const w = Math.floor(x / loop) * loop; if (w) { x -= w; if (to !== null) to -= w; } }
      tr.style.transform = `translate3d(${(-x).toFixed(2)}px,0,0)`;
      if (vis) requestAnimationFrame(run); };
    const step = d => { const at = (to === null ? x : to) / stepW; to = (d > 0 ? Math.floor(at + .02) + 1 : Math.ceil(at - .02) - 1) * stepW; };
    bn.addEventListener('click', () => step(1)); bp.addEventListener('click', () => step(-1));
    [fxR, bp.parentNode].forEach(el => { el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') held = true; }); el.addEventListener('pointerleave', () => { held = false; }); });
    fxR.addEventListener('pointerdown', e => { dragX = e.clientX; to = null; });
    addEventListener('pointermove', e => { if (dragX === null) return; x -= e.clientX - dragX; dragX = e.clientX; });
    ['pointerup', 'pointercancel'].forEach(ev => addEventListener(ev, () => { dragX = null; }));
    new ResizeObserver(size).observe(fxR); size();
    new IntersectionObserver(es => es.forEach(e => { const was = vis; vis = e.isIntersecting; if (vis && !was) { prev = performance.now(); requestAnimationFrame(run); } })).observe(fxR);
  }

  /* ---------- Process accordion (inner pages): one stage open at a time, moving on by itself ---------- */
  EDGE.afterLoad = () => {
    const fs = $('#fxSteps'); if (fs) { const ph = $$('.fx-steps-md img', fs); EDGE.autoCycle(fs, fs, $$('.fx-st', fs), i => ph.forEach((p, k) => p.classList.toggle('on', k === i))); }
    const j = $('#jour'); if (!j) return; EDGE.autoCycle(j, j, $$('.jp', j));
    $$('.jp', j).forEach(p => p.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); p.click(); } })); };

  /* ---------- Closing card: the contact detail typed here is carried over to the quote form (kept in this tab only) ---------- */
  const clf = $('#clForm');
  if (clf) clf.addEventListener('submit', e => { e.preventDefault(); const v = $('input', clf).value.trim(), out = $('#clOut');
    if (!v) { out.textContent = 'Add a phone number or email first.'; return; }
    try { sessionStorage.setItem('edge-reach', v); sessionStorage.setItem('edge-nav', '1'); } catch (x) {}
    location.href = 'contact.html#quote'; });
  const vio = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) { if (!v.src) v.src = v.dataset.src; v.play().catch(() => {}); } else v.pause();
  }), { threshold: .25 });
  EDGE.lazyMedia = () => $$('video.auto').forEach(v => vio.observe(v));

  /* ---------- Count-up facts ---------- */
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, to = +el.dataset.count, s = performance.now();
    if (RM || to < 5) return; (function run(n) { const u = clamp((n - s) / 1400), k = 1 - Math.pow(1 - u, 4); el.textContent = Math.round(to * k); if (u < 1) requestAnimationFrame(run); })(s);
  }), { threshold: .6 });
  $$('[data-count]').forEach(el => cio.observe(el));

  /* ---------- Statement: words light up as you scroll ---------- */
  const st = $('#statement'); let words = [];
  if (st) { st.innerHTML = st.textContent.trim().split(/\s+/).map(w => `<span class="w">${w}</span>`).join(' '); words = $$('.w', st); }

  /* ---------- Sections that move on by themselves; the green line on the open item is the timer ---------- */
  EDGE.autoCycle = (section, holdEl, items, show) => {
    let idx = 0;
    const set = i => { idx = i; items.forEach((el, k) => el.classList.toggle('on', k === i)); if (show) show(i);
      const el = items[i]; el.classList.remove('run'); void el.offsetWidth; el.classList.add('run'); };
    items.forEach((el, i) => {
      el.addEventListener('animationend', e => { if (e.animationName.startsWith('comfill') && i === idx) set((i + 1) % items.length); });
      el.addEventListener('click', () => set(i));
      el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && i !== idx) set(i); });
    });
    holdEl.addEventListener('pointerenter', () => section.classList.add('hold'));
    holdEl.addEventListener('pointerleave', () => section.classList.remove('hold'));
    new IntersectionObserver(es => es.forEach(e => section.classList.toggle('away', !e.isIntersecting)), { threshold: .35 }).observe(section);
    items[0].classList.add('run');
  };

  /* ---------- Affiliations marquee: each row is filled twice so the loop has no seam ---------- */
  // one line icon per tile, all drawn on the same 24px grid with the same stroke:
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
    ['Excavating Contractors', 'Member', 5, 'd'], ['Chamber of Commerce', 'Metro Detroit', 2, 'b'], ['Safety Council', 'Certified crew', 6, 'c'], ['Concrete Association', 'Member', 7, 'd']];   // [name, line, icon, type style]
  const tile = ([n, s, k, v]) => `<div class="aff-i v-${v}"><svg viewBox="0 0 24 24" aria-hidden="true">${SHAPES[k]}</svg><span><b>${n}</b><small>${s}</small></span></div>`;
  [['#affA', AFF], ['#affB', [...AFF.slice(4), ...AFF.slice(0, 4)]]].forEach(([id, list]) => { const el = $(id); if (el) { const one = list.map(tile).join(''); el.innerHTML = `<div class="aff-track">${one}${one}</div>`; } });

  /* ---------- Before and after: drag the handle to compare; tabs switch the project ---------- */
  const ba = $('#ba');
  if (ba) {
    const baA = $('#baAfter'), baB = $('#baBefore'), baH = $('#baHandle'), wTabs = $$('#workTabs .wt');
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
      wTabs.slice(1).forEach(t => { new Image().src = `assets/img/${t.dataset.k}-after.jpg`; });   // warm the other projects once this is on screen
    } }), { threshold: .45 }).observe(ba);
  }

  /* ---------- Recent jobs (home): one photo per job; the tabs choose it, and it moves on by itself while in view ---------- */
  const jobs = $('#jobs');
  if (jobs) {
    const im = $('#jobImg'), tag = $('#jobTag'), T = $$('#workTabs .wt'); let cur = 0, held = false, seen = false, busy = false, want = null, last = performance.now();
    const src = t => `assets/img/stock/${t.dataset.k}.jpg`;
    const show = async i => { last = performance.now(); if (busy) { want = i; return; }   // a click during a change is kept, and shown next
      if (i === cur) return; busy = true; cur = i; const t = T[i];
      T.forEach(x => { x.classList.toggle('on', x === t); x.setAttribute('aria-selected', x === t); });
      jobs.classList.add('swap'); await new Promise(r => setTimeout(r, RM ? 0 : 320));
      await new Promise(r => { im.onload = im.onerror = r; im.src = src(t); });
      im.alt = $('b', t).textContent; tag.textContent = $('span', t).textContent; jobs.classList.remove('swap'); busy = false;
      if (want !== null) { const w = want; want = null; show(w); } };
    T.forEach((t, i) => t.addEventListener('click', () => show(i)));
    [jobs, $('#workTabs')].forEach(el => { el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') held = true; }); el.addEventListener('pointerleave', () => { held = false; }); });
    new IntersectionObserver(es => es.forEach(e => { seen = e.isIntersecting; if (seen) T.slice(1).forEach(t => { new Image().src = src(t); }); }), { threshold: .4 }).observe(jobs);
    if (!RM) setInterval(() => { if (seen && !held && !busy && !document.hidden && performance.now() - last > 6000) show((cur + 1) % T.length); }, 500);
    new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) last = performance.now(); }), { threshold: .4 }).observe(jobs);   // the 6 seconds start when it comes into view
  }

  /* ---------- Service-area map and ZIP check ---------- */
  const say = (el, cls, txt) => { el.className = el.dataset.base; void el.offsetWidth; el.className = el.dataset.base + ' ' + cls; el.textContent = txt; };
  if ($('#cities')) {
    const CITIES = [['Dearborn', 252, 9], ['Royal Oak', 336, 12], ['Troy', 354, 20], ['Livonia', 286, 19], ['Novi', 303, 27], ['Pontiac', 338, 28], ['Mt Clemens', 40, 23], ['Ann Arbor', 262, 37], ['Monroe', 214, 35], ['Brighton', 294, 42], ['Wyandotte', 200, 12]];
    $('#cities').innerHTML = CITIES.map(([n, deg, mi], i) => {
      const a = deg * Math.PI / 180, x = 300 + Math.sin(a) * mi * 5, y = 300 - Math.cos(a) * mi * 5, left = x < 300;
      return `<g style="transition-delay:${.3 + i * .07}s"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3"/><text x="${(x + (left ? -8 : 8)).toFixed(1)}" y="${(y + 3.5).toFixed(1)}" text-anchor="${left ? 'end' : 'start'}">${n}</text></g>`;
    }).join('');
  }
  /* ZIP check: real distance, with the answer in a popup.
     assets/zip-miles.json holds the straight-line miles from downtown Detroit to the middle of every ZIP area within 100 miles
     (from the US Census Bureau's ZIP list), and every three-digit ZIP prefix that exists.
       inside 50 miles, in Michigan -> yes        inside 50 miles, across the state line (Toledo's edge, the Lake Erie islands) -> "call us"
       past 50 miles -> no, with the distance      a prefix that does not exist -> "we couldn't find it"
     A ZIP the list doesn't have (a PO-box ZIP) borrows the distance of the nearest ZIP number with the same first three digits.
     If the table can't be loaded, the old rough rule (ZIPs starting 480 to 483) answers instead. */
  if ($('#zipForm')) {
    const zipIn = $('#zip'), zipOut = $('#zipOut'), zipBtn = $('#zipForm button'); zipOut.dataset.base = 'zip-out';
    let table = null; const load = () => table || (table = fetch('assets/zip-miles.json').then(r => r.ok ? r.json() : null).catch(() => null));
    zipIn.addEventListener('focus', load, { once: true });
    const judge = (z, T) => {   // -> { kind: 'in' | 'edge' | 'out' | 'far' | 'unknown', mi, limit } or, without the table, { kind, rough }
      if (!T || !T.miles) return { kind: /^48[0-3]/.test(z) ? 'in' : 'out', rough: true };
      let mi = T.miles[z];
      if (mi === undefined) {
        const p = z.slice(0, 3); if (!(T.prefixes.match(/.{3}/g) || []).includes(p)) return { kind: 'unknown' };
        let best = null; for (const k in T.miles) if (k.slice(0, 3) === p && (best === null || Math.abs(k - z) < Math.abs(best - z))) best = k;
        if (best === null) return { kind: 'far', limit: T.limit };
        mi = T.miles[best];
      }
      return { kind: mi > T.limit ? 'out' : /^4[89]/.test(z) ? 'in' : 'edge', mi, limit: T.limit };
    };
    const CHECK = '<svg viewBox="0 0 24 24"><path d="m5 13 4.500 4.500L19 7.500"/></svg>', PIN = '<svg viewBox="0 0 24 24"><path d="M12 21.500s-7-6.200-7-11.500a7 7 0 0 1 14 0c0 5.300-7 11.500-7 11.500z"/><circle cx="12" cy="10" r="2.600"/></svg>';
    const modal = document.createElement('div'); modal.className = 'zm'; modal.hidden = true;
    modal.innerHTML = `<div class="zm-dim" data-close></div>
      <div class="zm-card" role="dialog" aria-modal="true" aria-labelledby="zmTitle" aria-describedby="zmText" tabindex="-1">
        <button class="zm-x" type="button" aria-label="Close" data-close><svg viewBox="0 0 13 13"><path d="M.5 12.5 12.5.5M.5.5l12 12"/></svg></button>
        <span class="zm-ico" aria-hidden="true"></span>
        <p class="label">Service area check</p>
        <h3 id="zmTitle"></h3>
        <p class="zm-text" id="zmText"></p>
        <div class="zm-bar" aria-hidden="true"><i></i><b></b><span class="zm-0">Detroit</span><span class="zm-50">50 mi</span></div>
        <div class="zm-btns"></div>
      </div>`;
    body.appendChild(modal);
    const card = $('.zm-card', modal), bar = $('.zm-bar', modal);
    const about = mi => mi < 1 ? 'less than a mile' : `about ${Math.round(mi)} ${Math.round(mi) === 1 ? 'mile' : 'miles'}`;
    const close = again => { if (modal.hidden) return; modal.classList.remove('on'); setTimeout(() => { modal.hidden = true; }, RM ? 0 : 320);
      zipIn.focus({ preventScroll: true }); if (again) zipIn.select(); };
    const show = (z, r) => {
      const L = r.limit || 50, quote = $('#quote') ? '#quote' : 'contact.html#quote';
      const CALL = '<a class="btn btn-g" href="tel:+13135550100">Call (313) 555-0100</a>', AGAIN = '<button class="btn btn-o" type="button" data-again>Check another ZIP</button>';
      let title, text, btns;
      if (r.kind === 'in') { title = `Yes, we cover ${z}.`; btns = `<a class="btn btn-g" href="${quote}">Get a Quote</a><button class="btn btn-o" type="button" data-close>Close</button>`;
        text = r.rough ? 'It is inside our service area. Walkthroughs are free and usually booked within a week.'
          : `It is ${about(r.mi)} from downtown Detroit, inside our ${L}-mile service area. Walkthroughs are free and usually booked within a week.`; }
      else if (r.kind === 'edge') { title = `${z} is close, but across the state line.`; btns = CALL + AGAIN;
        text = `It is ${about(r.mi)} from downtown Detroit, inside the ${L}-mile circle but outside Michigan. Call us and we’ll tell you whether we can take it on.`; }
      else if (r.kind === 'unknown') { title = `We couldn’t find ${z}.`; btns = '<button class="btn btn-g" type="button" data-again>Try again</button>';
        text = 'That doesn’t look like a US ZIP code. Check the number and try again.'; }
      else { title = `${z} is outside our area.`; btns = CALL + AGAIN; const over = r.mi - L;
        text = r.rough ? `It looks outside our ${L}-mile radius. Call us and we’ll confirm.`
          : r.kind === 'far' ? `It is more than 100 miles from downtown Detroit. Our service area is a ${L}-mile radius.`
          : `It is ${about(r.mi)} from downtown Detroit, ${over < 1.5 ? 'just' : `about ${Math.round(over)} miles`} past our ${L}-mile radius. Call us and we’ll confirm.`; }
      $('#zmTitle').textContent = title; $('#zmText').textContent = text; $('.zm-btns', modal).innerHTML = btns;
      $('.zm-ico', modal).innerHTML = r.kind === 'in' ? CHECK : r.kind === 'unknown' ? '<b>?</b>' : PIN;
      bar.hidden = r.rough || r.kind === 'unknown';   // the line runs from Detroit to 75 miles, so the 50-mile mark sits two thirds along
      bar.style.setProperty('--at', '0%'); modal.className = 'zm' + (r.kind === 'in' ? '' : ' no');
      modal.hidden = false; void modal.offsetWidth; modal.classList.add('on');
      bar.style.setProperty('--at', (r.kind === 'far' ? 100 : clamp((r.mi || 0) / (L * 1.5)) * 100).toFixed(1) + '%');
      const first = $('.zm-btns .btn', modal); (first || card).focus({ preventScroll: true });
    };
    modal.addEventListener('click', e => { const t = e.target.closest('[data-close], [data-again], a'); if (t) close(t.hasAttribute('data-again')); });
    modal.addEventListener('keydown', e => {
      if (e.key === 'Escape') { e.stopPropagation(); return close(); }
      if (e.key !== 'Tab') return;   // keep the Tab key inside the popup while it is open
      const f = $$('a, button', card), i = f.indexOf(document.activeElement), n = f.length;
      e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + n) % n].focus();
    });
    ['wheel', 'touchmove'].forEach(ev => modal.addEventListener(ev, e => { if (!card.contains(e.target) || card.scrollHeight <= card.clientHeight) e.preventDefault(); }, { passive: false }));   // the page behind stays put
    $('#zipForm').addEventListener('submit', async e => {
      e.preventDefault(); const z = zipIn.value.trim();
      if (!/^\d{5}$/.test(z)) return say(zipOut, 'no', 'Enter a 5-digit ZIP code.');
      zipBtn.classList.add('is-busy'); zipOut.className = 'zip-out'; zipOut.textContent = 'Checking…';
      const [T] = await Promise.all([load(), new Promise(r => setTimeout(r, RM ? 0 : 550))]);
      zipBtn.classList.remove('is-busy');
      const r = judge(z, T);
      say(zipOut, r.kind === 'in' ? 'ok' : 'no', r.kind === 'in' ? `Yes, ${z} is inside our service area.` : r.kind === 'unknown' ? `We couldn’t find ${z}. Check the number.`
        : r.kind === 'edge' ? `${z} is inside the circle but outside Michigan. Call us.` : `${z} is outside our ${r.limit || 50}-mile radius.`);
      show(z, r);
    });
  }

  /* ---------- Quote form (concept: nothing is sent). contact.html?type=Concrete&svc=2 opens on that service ---------- */
  if ($('#quote')) {
    const SVC = {
      Excavation: ['Septic Field', 'Water Tap', 'Sewer Tap', 'Building Pad'],
      Concrete: ['New Building Foundation', 'New Basement Walls', 'Concrete Driveway', 'Demolition']
    };
    const q = new URLSearchParams(location.search), type0 = SVC[q.get('type')] ? q.get('type') : 'Excavation';
    let paint = () => {};   // redraws the styled list below, when there is one
    const svc = $('#svc'), fillSvc = (t, i = 0) => { svc.innerHTML = SVC[t].map(s => `<option>${s}</option>`).join(''); svc.selectedIndex = clamp(i, 0, 3); paint(); };
    $$('#quote [name=type]').forEach(r => { r.checked = r.value === type0; r.addEventListener('change', () => fillSvc(r.value)); });
    fillSvc(type0, +q.get('svc') || 0);
    /* The "What do you need?" list. With a mouse, the system's own drop-down (a plain white box with a blue bar) is replaced by one
       drawn in the site's style. The real <select> stays in the form and keeps the value; phones and tablets keep their own picker.
       Keys: up and down move, Enter or Space choose, Escape closes. */
    if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
      const dd = document.createElement('div'), lab = $('span', svc.closest('.fld')); dd.className = 'dd'; if (lab) lab.id = 'svcLabel';
      dd.innerHTML = '<button class="dd-btn" type="button" aria-haspopup="listbox" aria-expanded="false" aria-labelledby="svcLabel svcValue"><span id="svcValue"></span><i></i></button><ul class="dd-list" role="listbox" aria-labelledby="svcLabel"></ul>';
      svc.classList.add('dd-native'); svc.after(dd);
      const btn = $('.dd-btn', dd), list = $('.dd-list', dd); let at = 0;
      const mark = () => $$('li', list).forEach((li, i) => li.classList.toggle('on', i === at));
      const open = on => { dd.classList.toggle('open', on); btn.setAttribute('aria-expanded', on); if (on) { at = svc.selectedIndex; mark(); } };
      const pick = i => { svc.selectedIndex = i; svc.dispatchEvent(new Event('change', { bubbles: true })); paint(); open(false); btn.focus(); };
      paint = () => { $('#svcValue').textContent = svc.options[svc.selectedIndex] ? svc.options[svc.selectedIndex].text : '';
        list.innerHTML = [...svc.options].map((o, i) => `<li role="option" aria-selected="${i === svc.selectedIndex}" data-i="${i}">${o.text}</li>`).join(''); };
      btn.addEventListener('click', () => open(!dd.classList.contains('open')));
      list.addEventListener('click', e => { const li = e.target.closest('li'); if (li) { e.preventDefault(); pick(+li.dataset.i); } });
      list.addEventListener('pointermove', e => { const li = e.target.closest('li'); if (li && +li.dataset.i !== at) { at = +li.dataset.i; mark(); } });
      btn.addEventListener('keydown', e => { const n = svc.options.length, isOpen = dd.classList.contains('open');
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (!isOpen) return open(true); at = (at + (e.key === 'ArrowDown' ? 1 : -1) + n) % n; mark(); }
        else if ((e.key === 'Enter' || e.key === ' ') && isOpen) { e.preventDefault(); pick(at); }
        else if (e.key === 'Escape' && isOpen) { e.stopPropagation(); open(false); }
        else if (e.key === 'Tab') open(false); });
      document.addEventListener('pointerdown', e => { if (!dd.contains(e.target)) open(false); });
      paint();
    }
    try { const r = sessionStorage.getItem('edge-reach'); if (r) { $('#quote [name=reach]').value = r; sessionStorage.removeItem('edge-reach'); } } catch (x) {}
    const formOut = $('#formOut'), sendBtn = $('#quote button[type=submit]'); formOut.dataset.base = 'form-out';
    $('#quote').addEventListener('submit', e => {
      e.preventDefault(); const f = e.target; let bad = false;
      $$('[required]', f).forEach(i => { const b = !i.value.trim(); i.classList.remove('bad'); void i.offsetWidth; i.classList.toggle('bad', b); bad = bad || b; });
      if (bad) return say(formOut, 'show', 'Add your name and a way to reach you.');
      sendBtn.classList.add('is-busy'); setLabel(sendBtn, 'Sending'); formOut.textContent = '';
      setTimeout(() => { sendBtn.classList.remove('is-busy'); setLabel(sendBtn, 'Request a Quote'); say(formOut, 'show', 'Thanks. This is a concept site, so nothing was sent.'); }, RM ? 0 : 900);
    });
    $$('#quote [required]').forEach(i => i.addEventListener('input', () => i.classList.remove('bad')));
  }

  /* ---------- Questions: one open at a time, the answer slides open ---------- */
  $$('.faq details').forEach(d => d.addEventListener('toggle', () => { if (d.open) $$('.faq details').forEach(o => { if (o !== d && o.closest('.faq') === d.closest('.faq')) o.open = false; }); }));

  /* ---------- Projects: filter by type; cards with a "before" photo show it while held or hovered ---------- */
  const fTabs = $$('#pfilter button');
  fTabs.forEach(b => b.addEventListener('click', () => {
    fTabs.forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    const f = b.dataset.f; $$('#grid .pc').forEach(c => { const show = f === 'all' || c.dataset.t === f; c.classList.toggle('off', !show); });
  }));
  // on touch screens, holding a card shows the photo from before the work
  $$('.pc.has-bf').forEach(c => { c.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') c.classList.add('hold'); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev => c.addEventListener(ev, () => c.classList.remove('hold'))); c.addEventListener('contextmenu', e => e.preventDefault()); });

  /* ---------- One scroll loop for the shared moving parts (statement, nav label, footer wordmark) ---------- */
  const navSecs = $$('[data-nav]'), pillNow = $('#pillNow'), footWord = $('#footWord'), foot = $('.foot');
  const hooks = EDGE.hooks = [];
  let seen = '';
  (function frame() {
    const vh = innerHeight, now = `${Math.round(scrollY)}|${innerWidth}|${vh}|${body.className}|${document.documentElement.scrollHeight}`;
    if (now !== seen) {
      seen = now;
      if (st) { const ar = st.getBoundingClientRect(), sp = clamp((vh * .82 - ar.top) / (ar.height + vh * .32)), lit = Math.round(sp * words.length); words.forEach((w, i) => w.classList.toggle('on', i < lit)); }
      if (footWord && !RM) { const fr = foot.getBoundingClientRect(); footWord.style.transform = `translate3d(0,${(clamp(1 - (vh - fr.top) / fr.height) * 46).toFixed(1)}%,0)`; }
      const mid = vh * .5; for (const s of navSecs) { const r = s.getBoundingClientRect(); if (r.top <= mid && r.bottom > mid) { if (pillNow.textContent !== s.dataset.nav) { pillNow.textContent = s.dataset.nav; } break; } }
      hooks.forEach(f => f(vh));
    }
    requestAnimationFrame(frame);
  })();

  /* ---------- Inner pages: no loader; the picture opens and the title rises ---------- */
  if (PAGE !== 'home') {
    EDGE.lazyMedia();
    if (location.hash === '#area') addEventListener('load', () => goTo('#area'));
    const go = () => { body.classList.add('is-in'); setTimeout(() => body.classList.add('is-live'), 1600); };
    (document.fonts ? Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 250))]) : Promise.resolve()).then(() => requestAnimationFrame(go));
  }
  EDGE.afterLoad();
  window.edgeReady = true;
})();
