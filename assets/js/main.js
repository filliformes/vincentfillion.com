/* vincentfillion.com — behaviour. No framework, no tracking, no build step.
   1. frame: mobile menu, Montréal clock, remembered language
   2. signal lines: a thin seeded waveform under every title, swelling under the cursor
   3. palinopsia: the home photo is black and white until the cursor burns colour into it;
      the colour fades like an afterimage. A slow ghost wanders when nobody touches it.
   4. sound (home, opt-in): a drone that follows the gesture
   5. lab pads, Bandcamp covers, copy email */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = (name, el = root) => getComputedStyle(el).getPropertyValue(name).trim();

  // seeded random: each page draws its own variations (idea borrowed from artificiel.org)
  const seedOf = (str) => { let h = 2166136261; for (const c of str) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; };
  const rng = (seed) => () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const SEED = root.dataset.seed || 'home';

  /* ------------------------------------------------------------ 1. frame */
  const frame = $('.frame'), toggle = $('.nav-toggle');
  if (frame && toggle) {
    const label = toggle.textContent;
    const set = (open) => {
      frame.classList.toggle('open', open);
      toggle.setAttribute('aria-expanded', open);
      toggle.textContent = open ? toggle.dataset.close : label;
      document.body.style.overflow = open ? 'hidden' : '';
    };
    toggle.addEventListener('click', () => set(!frame.classList.contains('open')));
    addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
  }
  $$('.nav .lang').forEach((a) => a.addEventListener('click', () => { try { localStorage.setItem('vf-lang', a.dataset.lang); } catch (e) {} }));
  const clock = $('#clock');
  if (clock) {
    const fmt = new Intl.DateTimeFormat('en-GB', { timeZone: 'America/Toronto', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false });
    const tick = () => { clock.textContent = fmt.format(new Date()); };
    tick(); setInterval(tick, 1000);
  }

  // shared pointer, in viewport coordinates
  const ptr = { x: -9999, y: -9999, vx: 0, vy: 0, t: 0, down: false };
  addEventListener('pointermove', (e) => {
    const now = performance.now(), dt = Math.max(8, now - ptr.t);
    ptr.vx = (e.clientX - ptr.x) / dt; ptr.vy = (e.clientY - ptr.y) / dt;
    ptr.x = e.clientX; ptr.y = e.clientY; ptr.t = now;
  }, { passive: true });
  addEventListener('pointerleave', () => { ptr.x = ptr.y = -9999; });
  document.addEventListener('mouseleave', () => { ptr.x = ptr.y = -9999; });

  /* ------------------------------------------------------------ 2. signal lines */
  // Under every title: one thin waveform, its partials seeded by the page (each page has its own),
  // drifting slowly like a scope trace. The cursor swells it locally.
  class Signal {
    constructor(el, i) {
      this.c = document.createElement('canvas'); this.c.className = 'signal'; this.c.setAttribute('aria-hidden', 'true');
      el.after(this.c);
      this.g = this.c.getContext('2d');
      const r = rng(seedOf(SEED + ':' + i));
      this.parts = Array.from({ length: 5 }, (_, k) => ({
        f: 1 + Math.floor(r() * (k < 2 ? 4 : 22)), a: (k < 2 ? 0.55 : 0.16) * (0.5 + r()), p: r() * 6.28, s: (r() - 0.5) * 0.6,
      }));
      this.color = getComputedStyle(el).color; this.accent = css('--accent');
      this.bump = 0; this.visible = true;
      this.layout();
      new ResizeObserver(() => this.layout()).observe(this.c);
      new IntersectionObserver(([e]) => { this.visible = e.isIntersecting; }).observe(this.c);
      requestAnimationFrame((t) => this.draw(t));
    }
    layout() {
      const dpr = Math.min(2, devicePixelRatio || 1), w = this.c.clientWidth, h = this.c.clientHeight;
      this.c.width = w * dpr; this.c.height = h * dpr; this.g.setTransform(dpr, 0, 0, dpr, 0, 0); this.W = w; this.H = h;
    }
    draw(now) {
      requestAnimationFrame((t) => this.draw(t));
      if (!this.visible || document.hidden || !this.W) return;
      const g = this.g, W = this.W, H = this.H, mid = H / 2, t = reduced ? 0 : now / 1000;
      const rect = this.c.getBoundingClientRect();
      const mx = ptr.x - rect.left, near = ptr.y > rect.top - 140 && ptr.y < rect.bottom + 140 && mx > -100 && mx < W + 100;
      this.bump += ((near ? 1 : 0) - this.bump) * 0.06;
      g.clearRect(0, 0, W, H);
      g.lineWidth = 1; g.strokeStyle = this.color; g.beginPath();
      for (let x = 0; x <= W; x += 2) {
        const u = x / W;
        let y = 0;
        for (const p of this.parts) y += p.a * Math.sin(u * p.f * 6.283 + p.p + t * p.s);
        const local = Math.exp(-((x - mx) ** 2) / (2 * 90 * 90)) * this.bump;   // swell under the cursor
        const amp = mid * 0.32 + mid * 0.6 * local;
        x ? g.lineTo(x, mid + y * amp * 0.9) : g.moveTo(x, mid + y * amp * 0.9);
      }
      g.stroke();
      if (this.bump > 0.02 && mx > 0 && mx < W) {           // a single red marker where the cursor reads the signal
        g.fillStyle = this.accent; g.fillRect(mx, 0, 1, H);
      }
    }
  }
  const startSignals = () => $$('.dots').forEach((el, i) => new Signal(el, i));
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(startSignals); else startSignals();

  /* ------------------------------------------------------------ 3. palinopsia (home) */
  const palin = $('canvas.palin');
  const Sound = { ctx: null, out: null };
  if (palin) {
    const g = palin.getContext('2d');
    const img = new Image(); img.src = palin.dataset.src;
    const base = document.createElement('canvas'), color = document.createElement('canvas'), trail = document.createElement('canvas');
    const rand = rng(seedOf(SEED));
    const ghost = { a: 1 + rand() * 2, b: 1 + rand() * 2, p: rand() * 6.28, x: 0, y: 0, px: null, py: null };
    let W = 0, H = 0, dpr = 1, lastMove = 0, prev = null, visible = true;
    const layout = () => {
      const r = palin.getBoundingClientRect(); dpr = Math.min(1.5, devicePixelRatio || 1);
      W = Math.round(r.width * dpr); H = Math.round(r.height * dpr);
      [palin, base, color, trail].forEach((c) => { c.width = W; c.height = H; });
      // object-fit: cover, biased towards the left where the player stands
      const ir = img.naturalWidth / img.naturalHeight, cr = W / H;
      let dw = W, dh = H, dx = 0, dy = 0;
      if (ir > cr) { dw = H * ir; dx = (W - dw) * 0.35; } else { dh = W / ir; dy = (H - dh) / 2; }
      const c = color.getContext('2d'); c.drawImage(img, dx, dy, dw, dh);
      // base: the same photo, black and white and dim (done by hand so Safari matches Chrome)
      const b = base.getContext('2d'); b.drawImage(img, dx, dy, dw, dh);
      const id = b.getImageData(0, 0, W, H), p = id.data;
      for (let i = 0; i < p.length; i += 4) {
        const l = (0.299 * p[i] + 0.587 * p[i + 1] + 0.114 * p[i + 2]) * 0.42;
        p[i] = p[i + 1] = p[i + 2] = l;
      }
      b.putImageData(id, 0, 0);
    };
    const brush = document.createElement('canvas'), bg = brush.getContext('2d');
    const stamp = (x, y, rad, alpha) => {
      // a soft round brush made of the colour photo: copy the patch, feather it with a radial mask
      const s = Math.ceil(rad * 2);
      if (brush.width < s) { brush.width = brush.height = s; }
      bg.globalCompositeOperation = 'copy';
      bg.drawImage(color, x - rad, y - rad, s, s, 0, 0, s, s);
      bg.globalCompositeOperation = 'lighter';                 // a faint chromatic ghost, offset sideways
      bg.globalAlpha = 0.25; bg.drawImage(color, x - rad + rad * 0.1, y - rad, s, s, 0, 0, s, s); bg.globalAlpha = 1;
      bg.globalCompositeOperation = 'destination-in';
      const grd = bg.createRadialGradient(rad, rad, 0, rad, rad, rad);
      grd.addColorStop(0, 'rgba(0,0,0,1)'); grd.addColorStop(0.55, 'rgba(0,0,0,.6)'); grd.addColorStop(1, 'rgba(0,0,0,0)');
      bg.fillStyle = grd; bg.fillRect(0, 0, s, s);
      const t = trail.getContext('2d');
      t.globalAlpha = alpha; t.drawImage(brush, 0, 0, s, s, x - rad, y - rad, s, s); t.globalAlpha = 1;
    };
    const stroke = (x0, y0, x1, y1, rad, alpha) => {
      const dist = Math.hypot(x1 - x0, y1 - y0), n = Math.max(1, Math.ceil(dist / (rad * 0.35)));
      for (let i = 1; i <= n; i++) stamp(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, rad, alpha);
    };
    let speed = 0;
    const loop = (now) => {
      requestAnimationFrame(loop);
      if (!W || !visible || document.hidden) return;
      const t = trail.getContext('2d');
      t.globalCompositeOperation = 'destination-out'; t.fillStyle = 'rgba(0,0,0,0.022)'; t.fillRect(0, 0, W, H);
      t.globalCompositeOperation = 'source-over';
      const r = palin.getBoundingClientRect();
      const inside = ptr.x >= r.left && ptr.x <= r.right && ptr.y >= r.top && ptr.y <= r.bottom;
      if (inside) {
        const x = (ptr.x - r.left) * dpr, y = (ptr.y - r.top) * dpr;
        const v = Math.hypot(ptr.vx, ptr.vy); speed += (v - speed) * 0.2;
        const rad = (44 + Math.min(90, v * 70)) * dpr;
        if (prev) stroke(prev[0], prev[1], x, y, rad, 0.22); else stamp(x, y, rad, 0.22);
        prev = [x, y]; if (Math.abs(ptr.vx) + Math.abs(ptr.vy) > 0.01) lastMove = now;
      } else { prev = null; speed *= 0.95; }
      if (!reduced && now - lastMove > 2200) {             // the ghost: a slow lissajous when nobody plays
        const k = now / 9000;
        ghost.x = W * (0.5 + 0.38 * Math.sin(ghost.a * k + ghost.p));
        ghost.y = H * (0.45 + 0.3 * Math.sin(ghost.b * k));
        if (ghost.px !== null) stroke(ghost.px, ghost.py, ghost.x, ghost.y, 60 * dpr, 0.08);
        ghost.px = ghost.x; ghost.py = ghost.y;
      } else ghost.px = null;
      g.globalCompositeOperation = 'source-over';
      g.drawImage(base, 0, 0); g.drawImage(trail, 0, 0);
      if (Sound.drone) Sound.drone(speed, inside ? (ptr.x - r.left) / r.width : 0.5);
    };
    img.onload = () => { layout(); requestAnimationFrame(loop); };
    new ResizeObserver(() => { if (img.complete) layout(); }).observe(palin);
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(palin);
  }

  /* ------------------------------------------------------------ audio (shared) */
  const Audio = {
    ctx: null, out: null, delay: null,
    init() {
      if (this.ctx) { if (this.ctx.state === 'suspended') this.ctx.resume(); return this.ctx; }
      const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null;
      const ctx = this.ctx = new AC();
      const comp = ctx.createDynamicsCompressor(); comp.threshold.value = -18; comp.ratio.value = 4;
      this.out = ctx.createGain(); this.out.gain.value = 0.8; this.out.connect(comp); comp.connect(ctx.destination);
      this.delay = ctx.createDelay(1); this.delay.delayTime.value = 0.19;
      const fb = ctx.createGain(); fb.gain.value = 0.38; const tone = ctx.createBiquadFilter(); tone.type = 'lowpass'; tone.frequency.value = 2600;
      this.delay.connect(tone); tone.connect(fb); fb.connect(this.delay); tone.connect(this.out);
      return ctx;
    },
    noise(sec = 1) { const c = this.ctx, n = Math.floor(c.sampleRate * sec), b = c.createBuffer(1, n, c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1; return b; },
  };

  /* ------------------------------------------------------------ 4. home drone (opt-in) */
  const soundBtn = $('#sound');
  if (soundBtn) {
    let v = null;
    soundBtn.addEventListener('click', () => {
      const on = soundBtn.getAttribute('aria-pressed') !== 'true';
      soundBtn.setAttribute('aria-pressed', on); soundBtn.querySelector('i').textContent = on ? 'on' : 'off';
      if (on) {
        const ctx = Audio.init(); if (!ctx) return;
        const vca = ctx.createGain(); vca.gain.value = 0;
        const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.Q.value = 4; lp.frequency.value = 300;
        const oscs = [55, 82.4, 110.3].map((f, i) => { const o = ctx.createOscillator(); o.type = i === 2 ? 'triangle' : 'sawtooth'; o.frequency.value = f; o.connect(lp); o.start(); return o; });
        const n = ctx.createBufferSource(); n.buffer = Audio.noise(2); n.loop = true;
        const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 700; bp.Q.value = 2;
        const ng = ctx.createGain(); ng.gain.value = 0.18; n.connect(bp); bp.connect(ng); ng.connect(lp); n.start();
        lp.connect(vca); vca.connect(Audio.out); vca.gain.setTargetAtTime(0.12, ctx.currentTime, 0.8);
        v = { vca, lp, oscs, n };
        Sound.drone = (speed, x) => {
          const t = ctx.currentTime;
          lp.frequency.setTargetAtTime(220 + Math.min(1, speed) * 3200, t, 0.12);
          oscs[1].detune.setTargetAtTime((x - 0.5) * 40, t, 0.2);
          vca.gain.setTargetAtTime(0.1 + Math.min(1, speed) * 0.08, t, 0.2);
        };
      } else if (v) {
        const d = v; v = null; Sound.drone = null;
        d.vca.gain.setTargetAtTime(0, Audio.ctx.currentTime, 0.15);
        setTimeout(() => { d.oscs.forEach((o) => o.stop()); d.n.stop(); d.vca.disconnect(); }, 900);
      }
    });
  }

  /* ------------------------------------------------------------ 5a. lab: GitHub stars (the playable Move lives in move.js) */
  if ($('.stars[data-repo]') || $('[data-pending-repo]')) {
    const stars = {};
    const fill = (list) => {
      list.forEach((r) => { stars[r.name] = r.stargazers_count; });
      $$('.stars[data-repo]').forEach((s) => { const n = stars[s.dataset.repo]; if (n) s.textContent = `★ ${n}`; });
      // a repo that was private when the site was built: link it as soon as GitHub lists it as public
      $$('[data-pending-repo]').forEach((el) => {
        if (!(el.dataset.pendingRepo in stars)) return;
        const a = document.createElement('a');
        a.href = el.dataset.url; a.target = '_blank'; a.rel = 'noopener';
        a.textContent = el.firstChild.textContent.trim();
        el.replaceWith(a);
      });
    };
    try {
      const cached = sessionStorage.getItem('vf-gh');
      if (cached) fill(JSON.parse(cached));
      else fetch('https://api.github.com/users/filliformes/repos?per_page=100', { headers: { Accept: 'application/vnd.github+json' } })
        .then((r) => (r.ok ? r.json() : [])).then((list) => {
          const slim = list.map(({ name, stargazers_count }) => ({ name, stargazers_count }));
          sessionStorage.setItem('vf-gh', JSON.stringify(slim)); fill(slim);
        }).catch(() => {});
    } catch (e) {}
  }

  /* ------------------------------------------------------------ 5b. Bandcamp: cover becomes the player, same square */
  $$('.rel .cover-play').forEach((btn) => btn.addEventListener('click', () => {
    const card = btn.closest('.rel'), cover = btn.parentElement;
    const bg = (css('--bg') || '#ffffff').replace('#', ''), link = (css('--accent') || '#e2401c').replace('#', '');
    const f = document.createElement('iframe');
    f.src = 'https://bandcamp.com/EmbeddedPlayer/' + (card.dataset.track ? 'track=' + card.dataset.track : 'album=' + card.dataset.album) + '/size=large/bgcol=' + bg + '/linkcol=' + link + '/tracklist=true/artwork=small/transparent=true/';
    f.title = card.querySelector('.rel-t').textContent; f.setAttribute('seamless', ''); f.allow = 'autoplay';
    cover.replaceChildren(f);
  }));

  /* ------------------------------------------------------------ 5c. copy email */
  // a work's main image is its video thumbnail: one click swaps it for the player, in the same place
  document.querySelectorAll('.lead-play').forEach((b) => b.addEventListener('click', () => {
    const fig = b.closest('.lead');
    const box = document.createElement('div');
    box.className = 'player';
    const f = document.createElement('iframe');
    f.src = 'https://drive.google.com/file/d/' + b.dataset.drive + '/preview';
    f.title = b.dataset.title || '';
    f.allow = 'autoplay; fullscreen';
    f.allowFullscreen = true;
    box.appendChild(f);
    const pic = fig.querySelector('img');
    if (pic) { box.style.aspectRatio = 'auto'; box.style.height = pic.getBoundingClientRect().height + 'px'; }   // same frame as the thumbnail: the page does not jump
    fig.querySelectorAll('img, .lead-play').forEach((el) => el.remove());
    fig.prepend(box);
    fig.classList.add('playing');
  }));

  const copy = $('#copy');
  if (copy) copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(copy.dataset.email); const old = copy.textContent; copy.textContent = copy.dataset.done; setTimeout(() => { copy.textContent = old; }, 1600); } catch (e) {}
  });
})();
