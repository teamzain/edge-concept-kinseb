// Edge Contracting: the moving parts only the inner pages have. Plain JavaScript, loaded after site.js
// (which still does the navigation bar, button labels, reveals, count-ups, the before/after slider, the ZIP check and the quote form).
(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Decks (process steps, featured projects, reviews): one card of words and one photo at a time ----------
     Arrows, the small bars, the left and right keys and a sideways swipe all move it. A deck marked data-auto moves on by itself
     while it is on screen and the pointer is not over it. */
  $$('[data-deck]').forEach(d => {
    const P = $$('.dk-p', d), M = $$('.dk-m', d), N = $('.dk-n', d), dots = $$('.w-dots button', d), n = P.length;
    let cur = 0, timer = 0, held = false, seen = false;
    const set = i => {
      cur = (i + n) % n;
      P.forEach((p, k) => { p.classList.toggle('on', k === cur); p.setAttribute('aria-hidden', k !== cur); });
      M.forEach((m, k) => m.classList.toggle('on', k === cur));
      dots.forEach((b, k) => { b.classList.toggle('on', k === cur); b.setAttribute('aria-pressed', k === cur); });
      if (N) N.textContent = String(cur + 1).padStart(2, '0');
      arm();
    };
    const arm = () => { clearTimeout(timer); if (d.dataset.auto && !RM) timer = setTimeout(() => { if (seen && !held) set(cur + 1); else arm(); }, +d.dataset.auto || 7000); };
    $$('.dk-prev', d).forEach(b => b.addEventListener('click', () => set(cur - 1)));
    $$('.dk-next', d).forEach(b => b.addEventListener('click', () => set(cur + 1)));
    dots.forEach((b, k) => b.addEventListener('click', () => set(k)));
    d.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') set(cur - 1); if (e.key === 'ArrowRight') set(cur + 1); });
    let sx = null;
    d.addEventListener('pointerdown', e => { sx = e.pointerType === 'mouse' ? null : e.clientX; });
    d.addEventListener('pointerup', e => { if (sx === null) return; const dx = e.clientX - sx; sx = null; if (Math.abs(dx) > 44) set(cur + (dx < 0 ? 1 : -1)); });
    d.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') held = true; });
    d.addEventListener('pointerleave', () => { held = false; });
    new IntersectionObserver(es => es.forEach(e => { seen = e.isIntersecting; }), { threshold: .3 }).observe(d);
    set(0);
  });

  /* ---------- The photo that opens as you scroll: a small card in the middle grows to fill the screen, then its words rise ----------
     Only on screens wide enough for it, and never with reduced motion; otherwise the section is a plain card (see west.css). */
  const grows = $$('.w-grow'), wide = matchMedia('(min-width: 901px)');
  if (grows.length) {
    const live = () => { grows.forEach(g => g.classList.toggle('live', wide.matches && !RM)); draw(); };
    const ease = u => u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
    let raf = 0;
    function draw() {
      raf = 0; const vh = innerHeight;
      grows.forEach(g => {
        if (!g.classList.contains('live')) return;
        const r = g.getBoundingClientRect(); if (r.bottom < -vh || r.top > vh * 2) return;
        const p = clamp(-r.top / Math.max(1, r.height - vh)), k = ease(clamp((p + .06) / .66)), to = clamp((p - .5) / .26);
        g.style.setProperty('--k', k.toFixed(4)); g.style.setProperty('--to', to.toFixed(3)); g.style.setProperty('--sh', (.12 + .34 * to).toFixed(3));
      });
    }
    const kick = () => { if (!raf) raf = requestAnimationFrame(draw); };
    addEventListener('scroll', kick, { passive: true }); addEventListener('resize', kick);
    wide.addEventListener('change', live); live();
  }

  /* ---------- Projects: filter by type; a card that has a "before" photo shows it while hovered or held ---------- */
  const fb = $$('#wFilter button');
  fb.forEach(b => b.addEventListener('click', () => {
    fb.forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    const f = b.dataset.f; $$('.w-post').forEach(c => c.classList.toggle('off', !(f === 'all' || c.dataset.t === f)));
  }));
  $$('.w-post.has-bf').forEach(c => {
    c.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') c.classList.add('hold'); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev => c.addEventListener(ev, () => c.classList.remove('hold')));
    c.addEventListener('contextmenu', e => e.preventDefault());
  });
})();
