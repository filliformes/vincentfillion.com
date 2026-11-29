/* vincentfillion.com — behaviour. No framework, no tracking, no build step.
   1. frame: mobile menu, Montréal clock, remembered language
   2. dot titles: every page title is redrawn as a field of dots that the cursor pushes around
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

  /* ------------------------------------------------------------ 2. dot titles */
  class DotTitle {
    constructor(el, i) {
      this.el = el; this.text = el.dataset.text;
      this.c = document.createElement('canvas'); el.appendChild(this.c);
      this.ctx = this.c.getContext('2d');
      this.rand = rng(seedOf(SEED + i));
      this.square = this.rand() < 0.35;                 // some pages get square dots
      this.dots = []; this.running = false; this.born = performance.now();
      this.build();
      new ResizeObserver(() => { clearTimeout(this.rt); this.rt = setTimeout(() => this.build(true), 120); }).observe(el);
      addEventListener('pointermove', () => this.wake(), { passive: true });
      addEventListener('scroll', () => this.wake(), { passive: true });
    }
    build(resized) {
      const el = this.el, span = el.firstElementChild;
      el.style.fontSize = '';
      const cs = getComputedStyle(el);
      let size = parseFloat(cs.fontSize);
      const font = (s) => `${cs.fontWeight} ${s}px ${cs.fontFamily}`;
      const m = this.ctx; m.font = font(size);
      if ('letterSpacing' in m) m.letterSpacing = cs.letterSpacing;
      const avail = el.clientWidth - 2, w0 = m.measureText(this.text).width;
      if (w0 > avail) { size *= avail / w0; el.style.fontSize = size + 'px'; }  // shrink long titles to one line
      span.style.whiteSpace = 'nowrap';
      const W = Math.ceil(el.clientWidth), H = Math.ceil(el.clientHeight + size * 0.25);
      const dpr = Math.min(2, devicePixelRatio || 1);
      this.c.width = W * dpr; this.c.height = H * dpr; this.c.style.width = W + 'px'; this.c.style.height = H + 'px';
      this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      this.W = W; this.H = H;
      // rasterise the text, then sample it on a grid
      const off = document.createElement('canvas'); off.width = W; off.height = H;
      const o = off.getContext('2d'); o.font = font(size); if ('letterSpacing' in o) o.letterSpacing = cs.letterSpacing;
      o.textBaseline = 'alphabetic'; o.fillStyle = '#000';
      const box = span.getBoundingClientRect(), mine = el.getBoundingClientRect();
      const met = o.measureText(this.text);
      const baseline = (box.top - mine.top) + (box.height + met.actualBoundingBoxAscent - met.actualBoundingBoxDescent) / 2;
      o.fillText(this.text, 0, baseline);
      const data = o.getImageData(0, 0, W, H).data;
      const step = Math.max(3, Math.round(size / 19));
      this.r = step * (this.square ? 0.36 : 0.42); this.step = step;
      const old = this.dots, rnd = this.rand;
      this.dots = [];
      for (let y = step / 2; y < H; y += step) {
        for (let x = step / 2; x < W; x += step) {
          if (data[((y | 0) * W + (x | 0)) * 4 + 3] > 120) {
            const d = { x0: x, y0: y, x, y, vx: 0, vy: 0, heat: 0 };
            if (!resized && !reduced) {                // first paint: dots fly in from a seeded scatter
              d.x = x + (rnd() - 0.5) * W * 0.6; d.y = y + (rnd() - 0.5) * H * 3;
            }
            this.dots.push(d);
          }
        }
      }
      if (resized && old.length) this.dots.forEach((d) => { d.x = d.x0; d.y = d.y0; });
      this.color = getComputedStyle(el).color;
      this.accent = css('--accent');
      el.classList.add('ready');
      this.wake();
    }
    wake() { if (!this.running) { this.running = true; requestAnimationFrame((t) => this.frame(t)); } }
    frame() {
      const rect = this.c.getBoundingClientRect();
      if (rect.bottom < 0 || rect.top > innerHeight) { this.running = false; return; }
      const mx = ptr.x - rect.left, my = ptr.y - rect.top;
      const R = this.step * 7, R2 = R * R;
      let moving = false;
      for (const d of this.dots) {
        if (!reduced) {
          const dx = d.x - mx, dy = d.y - my, q = dx * dx + dy * dy;
          if (q < R2) {
            const f = (1 - Math.sqrt(q) / R) * 2.4, a = Math.atan2(dy, dx);
            d.vx += Math.cos(a) * f; d.vy += Math.sin(a) * f; d.heat = 1;
          }
          d.vx += (d.x0 - d.x) * 0.07; d.vy += (d.y0 - d.y) * 0.07;
          d.vx *= 0.8; d.vy *= 0.8; d.x += d.vx; d.y += d.vy;
          d.heat *= 0.94;
          if (Math.abs(d.vx) + Math.abs(d.vy) > 0.02 || d.heat > 0.02) moving = true;
        } else { d.x = d.x0; d.y = d.y0; }
      }
      const g = this.ctx, r = this.r;
      g.clearRect(0, 0, this.W, this.H);
      const draw = (hot) => {
        g.beginPath();
        for (const d of this.dots) {
          if ((d.heat > 0.25) !== hot) continue;
          if (this.square) g.rect(d.x - r, d.y - r, r * 2, r * 2);
          else { g.moveTo(d.x + r, d.y); g.arc(d.x, d.y, r, 0, Math.PI * 2); }
        }
        g.fillStyle = hot ? this.accent : this.color; g.fill();
      };
      draw(false); draw(true);
      if (moving) requestAnimationFrame((t) => this.frame(t)); else this.running = false;
    }
  }
  const startDots = () => $$('.dots').forEach((el, i) => new DotTitle(el, i));
  if (document.fonts && document.fonts.load) {
    Promise.race([document.fonts.load('800 100px Switzer'), new Promise((r) => setTimeout(r, 1500))]).then(startDots);
  } else startDots();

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

  /* ------------------------------------------------------------ 5a. lab pads */
  const pads = $$('.pad');
  if (pads.length) {
    const oled = $('#oled');
    const [l1, l2, l3] = ['.oled-1', '.oled-2', '.oled-3'].map((s) => $(s, oled));
    const link = $('.oled-link', oled);
    const stars = {};
    const SCALE = [0, 3, 5, 7, 10, 12, 15, 17, 19, 22];
    const catName = Object.fromEntries($$('.chip').map((c) => [c.dataset.filter, c.textContent.trim()]));
    const env = (g, t, a, peak, dec) => { g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(peak, t + a); g.gain.exponentialRampToValueAtTime(0.0001, t + a + dec); };
    const VOICES = {
      synth(ctx, i, t) {
        const f = 110 * Math.pow(2, SCALE[i % SCALE.length] / 12);
        const vca = ctx.createGain(), lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.Q.value = 6;
        lp.frequency.setValueAtTime(3800, t); lp.frequency.exponentialRampToValueAtTime(300, t + 0.5);
        ['sawtooth', 'square'].forEach((type, k) => { const o = ctx.createOscillator(); o.type = type; o.frequency.value = f; o.detune.value = k ? 7 : -7; o.connect(lp); o.start(t); o.stop(t + 1); });
        lp.connect(vca); env(vca, t, 0.006, 0.3, 0.7); return vca;
      },
      drum(ctx, i, t) {
        const vca = ctx.createGain(), kind = i % 3;
        if (kind === 0) {
          const o = ctx.createOscillator(); o.frequency.setValueAtTime(160, t); o.frequency.exponentialRampToValueAtTime(42, t + 0.16);
          o.connect(vca); o.start(t); o.stop(t + 0.6); env(vca, t, 0.002, 0.9, 0.45);
        } else {
          const n = ctx.createBufferSource(); n.buffer = Audio.noise(0.4);
          const f = ctx.createBiquadFilter(); f.type = kind === 1 ? 'bandpass' : 'highpass'; f.frequency.value = kind === 1 ? 1800 : 7500;
          n.connect(f); f.connect(vca); n.start(t); env(vca, t, 0.001, kind === 1 ? 0.7 : 0.35, kind === 1 ? 0.18 : 0.05);
          if (kind === 1) { const o = ctx.createOscillator(); o.type = 'triangle'; o.frequency.value = 190; const og = ctx.createGain(); o.connect(og); og.connect(vca); env(og, t, 0.001, 0.5, 0.1); o.start(t); o.stop(t + 0.3); }
        }
        return vca;
      },
      fx(ctx, i, t) {
        const n = ctx.createBufferSource(); n.buffer = Audio.noise(1);
        const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = 9;
        const up = i % 2 === 0;
        bp.frequency.setValueAtTime(up ? 250 : 5000, t); bp.frequency.exponentialRampToValueAtTime(up ? 5000 : 250, t + 0.6);
        const vca = ctx.createGain(); n.connect(bp); bp.connect(vca); n.start(t); env(vca, t, 0.02, 0.9, 0.6);
        vca.connect(Audio.delay); return vca;
      },
      midi(ctx, i, t) {
        const vca = ctx.createGain();
        const chord = i % 2 ? [0, 4, 7, 11, 14] : [0, 3, 7, 10, 15];
        chord.forEach((s, k) => {
          const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'triangle';
          o.frequency.value = 330 * Math.pow(2, s / 12); o.connect(g); g.connect(vca);
          const tt = t + k * 0.075; env(g, tt, 0.004, 0.28, 0.12); o.start(tt); o.stop(tt + 0.2);
        });
        vca.connect(Audio.delay); return vca;
      },
      loop(ctx, i, t) {
        const vca = ctx.createGain();
        const lfo = ctx.createOscillator(); lfo.frequency.value = 5.5; const depth = ctx.createGain(); depth.gain.value = 9; lfo.connect(depth); lfo.start(t); lfo.stop(t + 1.4);
        [0, 7, 12].forEach((s) => {
          const o = ctx.createOscillator(); o.type = 'triangle';
          const f = 196 * Math.pow(2, (s + (i % 2) * 2) / 12);
          o.frequency.setValueAtTime(f, t); o.frequency.setValueAtTime(f, t + 0.8); o.frequency.exponentialRampToValueAtTime(f * 0.55, t + 1.3);
          depth.connect(o.detune); o.connect(vca); o.start(t); o.stop(t + 1.4);
        });
        env(vca, t, 0.03, 0.22, 1.25); return vca;
      },
      empty(ctx, i, t) {
        const n = ctx.createBufferSource(); n.buffer = Audio.noise(0.05);
        const vca = ctx.createGain(); n.connect(vca); n.start(t); env(vca, t, 0.001, 0.08, 0.02); return vca;
      },
    };
    const hit = (pad) => {
      const ctx = Audio.init(), i = pads.indexOf(pad), cat = pad.dataset.cat;
      if (ctx) VOICES[cat](ctx, i, ctx.currentTime + 0.005).connect(Audio.out);
      pad.classList.add('hit'); setTimeout(() => pad.classList.remove('hit'), 160);
      if (cat === 'empty') {
        l1.textContent = '· · ·'; l2.textContent = `pad ${String(i + 1).padStart(2, '0')}`; l3.textContent = pad.dataset.desc; link.hidden = true;
      } else {
        const s = stars[`${pad.dataset.name}-move`];
        l1.textContent = pad.dataset.name;
        l2.textContent = `${catName[cat] || cat} · ${pad.dataset.code} · pad ${String(i + 1).padStart(2, '0')}${s ? ` · ★ ${s}` : ''}`;
        l3.textContent = pad.dataset.desc; link.href = pad.dataset.repo; link.hidden = false;
      }
    };
    pads.forEach((p) => p.addEventListener('pointerdown', (e) => { e.preventDefault(); hit(p); }));
    pads.forEach((p) => p.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); hit(p); } }));
    const ROWS = ['12345678', 'qwertyui', 'asdfghjk', 'zxcvbnm,'];
    addEventListener('keydown', (e) => {
      if (e.repeat || e.metaKey || e.ctrlKey || e.altKey || /input|textarea|select/i.test(e.target.tagName)) return;
      const k = e.key.toLowerCase();
      ROWS.forEach((row, r) => { const c = row.indexOf(k); if (c >= 0 && pads[r * 8 + c]) hit(pads[r * 8 + c]); });
    });
    const chips = $$('.chip');
    chips.forEach((chip) => chip.addEventListener('click', () => {
      const f = chip.dataset.filter;
      chips.forEach((c) => c.setAttribute('aria-pressed', c === chip));
      pads.forEach((p) => p.classList.toggle('dim', f !== 'all' && p.dataset.cat !== f));
    }));
    const fill = (list) => {
      list.forEach((r) => { stars[r.name] = r.stargazers_count; });
      $$('.stars[data-repo]').forEach((s) => { const n = stars[s.dataset.repo]; if (n) s.textContent = `★ ${n}`; });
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
    f.src = 'https://bandcamp.com/EmbeddedPlayer/album=' + card.dataset.album + '/size=large/bgcol=' + bg + '/linkcol=' + link + '/tracklist=true/artwork=small/transparent=true/';
    f.title = card.querySelector('.rel-t').textContent; f.setAttribute('seamless', ''); f.allow = 'autoplay';
    cover.replaceChildren(f);
  }));

  /* ------------------------------------------------------------ 5c. copy email */
  const copy = $('#copy');
  if (copy) copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(copy.dataset.email); const old = copy.textContent; copy.textContent = copy.dataset.done; setTimeout(() => { copy.textContent = old; }, 1600); } catch (e) {}
  });
})();
