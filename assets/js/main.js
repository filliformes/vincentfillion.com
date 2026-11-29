/* vincentfillion.com — behaviour. No framework, no tracking, no build step. */
(() => {
  'use strict';

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const lang = root.lang || 'fr';
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = (name) => getComputedStyle(root).getPropertyValue(name).trim();

  /* ------------------------------------------------------------ theme */
  const themeBtn = $('#theme');
  if (themeBtn) {
    const sync = () => themeBtn.setAttribute('aria-pressed', root.dataset.theme === 'dark');
    sync();
    themeBtn.addEventListener('click', () => {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('vf-theme', root.dataset.theme); } catch (e) {}
      sync();
      document.dispatchEvent(new Event('vf:theme'));
    });
  }
  $$('.seg a[data-lang]').forEach((a) => a.addEventListener('click', () => {
    try { localStorage.setItem('vf-lang', a.dataset.lang); } catch (e) {}
  }));

  /* ------------------------------------------------------------ mobile nav */
  const toggle = $('.nav-toggle');
  const nav = $('#nav');
  if (toggle && nav) {
    const set = (open) => {
      nav.classList.toggle('open', open);
      toggle.setAttribute('aria-expanded', open);
      document.body.style.overflow = open ? 'hidden' : '';
    };
    toggle.addEventListener('click', () => set(!nav.classList.contains('open')));
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
    addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
  }

  /* ------------------------------------------------------------ clock */
  const clock = $('#clock');
  if (clock) {
    const fmt = new Intl.DateTimeFormat('fr-CA', { timeZone: 'America/Toronto', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false });
    const tick = () => { clock.textContent = fmt.format(new Date()); };
    tick(); setInterval(tick, 1000);
  }

  /* ------------------------------------------------------------ roles cycle */
  const roles = $$('.roles li');
  if (roles.length) {
    let i = 0;
    roles[0].classList.add('on');
    if (!reduced) setInterval(() => {
      roles[i].classList.remove('on');
      i = (i + 1) % roles.length;
      roles[i].classList.add('on');
    }, 1700);
  }

  /* ------------------------------------------------------------ audio engine (lazy) */
  const Audio = {
    ctx: null, out: null, analyser: null, delay: null,
    init() {
      if (this.ctx) { if (this.ctx.state === 'suspended') this.ctx.resume(); return this.ctx; }
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      const ctx = this.ctx = new AC();
      const comp = ctx.createDynamicsCompressor();
      comp.threshold.value = -18; comp.ratio.value = 4;
      this.out = ctx.createGain(); this.out.gain.value = 0.8;
      this.analyser = ctx.createAnalyser(); this.analyser.fftSize = 1024;
      this.out.connect(comp); comp.connect(this.analyser); this.analyser.connect(ctx.destination);
      // shared tape-ish echo for the pads
      this.delay = ctx.createDelay(1); this.delay.delayTime.value = 0.19;
      const fb = ctx.createGain(); fb.gain.value = 0.38;
      const tone = ctx.createBiquadFilter(); tone.type = 'lowpass'; tone.frequency.value = 2600;
      this.delay.connect(tone); tone.connect(fb); fb.connect(this.delay); tone.connect(this.out);
      return ctx;
    },
    noise(seconds = 1) {
      const ctx = this.ctx, len = Math.floor(ctx.sampleRate * seconds);
      const buf = ctx.createBuffer(1, len, ctx.sampleRate), d = buf.getChannelData(0);
      for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;
      return buf;
    },
  };
  const level = () => {
    if (!Audio.analyser) return 0;
    const a = new Uint8Array(Audio.analyser.fftSize);
    Audio.analyser.getByteTimeDomainData(a);
    let s = 0; for (let i = 0; i < a.length; i++) { const v = (a[i] - 128) / 128; s += v * v; }
    return Math.sqrt(s / a.length);
  };

  /* ------------------------------------------------------------ knobs */
  const params = {};
  $$('.knob').forEach((k) => {
    const p = k.dataset.param;
    const out = $(`.knob-val[data-for="${p}"]`);
    let v = (+k.getAttribute('aria-valuenow') || 0) / 100;
    params[p] = v;
    const set = (nv) => {
      v = Math.min(1, Math.max(0, nv));
      params[p] = v;
      const n = Math.round(v * 100);
      k.style.setProperty('--v', v.toFixed(3));
      k.setAttribute('aria-valuenow', n);
      if (out) out.textContent = String(n).padStart(3, '0');
      const hud = $(`[data-hud="${p}"]`);
      if (hud) hud.textContent = `${p[0].toUpperCase()} ${String(n).padStart(3, '0')}`;
      document.dispatchEvent(new CustomEvent('vf:knob', { detail: { param: p, value: v } }));
    };
    let startY = 0, startV = 0;
    k.addEventListener('pointerdown', (e) => {
      k.setPointerCapture(e.pointerId); startY = e.clientY; startV = v; e.preventDefault();
    });
    k.addEventListener('pointermove', (e) => {
      if (!k.hasPointerCapture(e.pointerId)) return;
      set(startV + (startY - e.clientY) / (e.shiftKey ? 600 : 180));
    });
    k.addEventListener('wheel', (e) => { e.preventDefault(); set(v - Math.sign(e.deltaY) * 0.03); }, { passive: false });
    k.addEventListener('dblclick', () => set(+k.dataset.default || 0.5));
    k.addEventListener('keydown', (e) => {
      const step = { ArrowUp: .02, ArrowRight: .02, ArrowDown: -.02, ArrowLeft: -.02, PageUp: .1, PageDown: -.1 }[e.key];
      if (step) { e.preventDefault(); set(v + step); }
      if (e.key === 'Home') { e.preventDefault(); set(0); }
      if (e.key === 'End') { e.preventDefault(); set(1); }
    });
  });

  /* ------------------------------------------------------------ dither screens */
  // 8x8 Bayer matrix: ordered dithering, the 1-bit signature of the site.
  const BAYER = (() => {
    const m = [[0, 2], [3, 1]];
    let b = m;
    for (let n = 2; n < 8; n *= 2) {
      const nb = [];
      for (let y = 0; y < n * 2; y++) { nb[y] = []; for (let x = 0; x < n * 2; x++) nb[y][x] = 4 * b[y % n][x % n] + m[(y / n) | 0][(x / n) | 0]; }
      b = nb;
    }
    return Float32Array.from(b.flat(), (v) => (v + 0.5) / 64);
  })();
  const hex = (h) => { h = h.replace('#', ''); if (h.length === 3) h = h.replace(/./g, '$&$&'); const n = parseInt(h, 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; };

  class Dither {
    constructor(canvas) {
      this.c = canvas; this.ctx = canvas.getContext('2d', { willReadFrequently: true });
      this.box = canvas.parentElement;
      this.grain = +canvas.dataset.grain || params.grain || 0.35;
      this.seuil = +canvas.dataset.seuil || params.seuil || 0.5;
      this.teinte = params.teinte || 0;
      this.mouse = null; this.visible = true; this.t0 = performance.now();
      this.img = new Image(); this.img.decoding = 'async'; this.img.src = canvas.dataset.src;
      this.lens = document.createElement('div');
      this.lens.setAttribute('aria-hidden', 'true');
      Object.assign(this.lens.style, { position: 'absolute', inset: '0', backgroundImage: `url("${canvas.dataset.src}")`, backgroundRepeat: 'no-repeat', clipPath: 'circle(0 at 50% 50%)', pointerEvents: 'none', transition: 'clip-path .25s cubic-bezier(.2,.7,.2,1)' });
      this.box.appendChild(this.lens);
      this.img.onload = () => { this.colors(); this.layout(); this.loop(); };
      new ResizeObserver(() => this.img.complete && this.layout()).observe(this.box);
      new IntersectionObserver(([e]) => { this.visible = e.isIntersecting; }).observe(this.box);
      document.addEventListener('vf:theme', () => { this.colors(); this.dirty = true; });
      document.addEventListener('vf:knob', (e) => {
        const { param, value } = e.detail;
        if (param in this) { this[param] = value; if (param === 'grain') this.layout(); this.dirty = true; }
      });
      const move = (e) => {
        const r = this.box.getBoundingClientRect();
        this.mouse = [e.clientX - r.left, e.clientY - r.top];
        const rad = Math.max(60, Math.min(r.width, r.height) * 0.16);
        this.lens.style.transition = 'clip-path .08s linear';
        this.lens.style.clipPath = `circle(${rad}px at ${this.mouse[0]}px ${this.mouse[1]}px)`;
      };
      canvas.addEventListener('pointermove', move);
      canvas.addEventListener('pointerdown', move);
      canvas.addEventListener('pointerleave', () => {
        this.lens.style.transition = 'clip-path .3s cubic-bezier(.2,.7,.2,1)';
        if (this.mouse) this.lens.style.clipPath = `circle(0 at ${this.mouse[0]}px ${this.mouse[1]}px)`;
        this.mouse = null;
      });
    }
    colors() {
      this.pal = { ink: hex(css('--ink')), bg: hex(css('--bg')), accent: hex(css('--accent')), fx: hex(css('--c-fx')), drum: hex(css('--c-drum')) };
    }
    layout() {
      const r = this.box.getBoundingClientRect();
      if (!r.width || !r.height) return;
      const cell = 2 + this.grain * 10;              // css px per dot
      const w = Math.max(16, Math.round(r.width / cell));
      const h = Math.max(16, Math.round(r.height / cell));
      this.c.width = w; this.c.height = h;
      // object-fit: cover, in low-res space
      const ir = this.img.naturalWidth / this.img.naturalHeight, cr = w / h;
      let sw = this.img.naturalWidth, sh = this.img.naturalHeight, sx = 0, sy = 0;
      if (ir > cr) { sw = sh * cr; sx = (this.img.naturalWidth - sw) / 2; } else { sh = sw / cr; sy = (this.img.naturalHeight - sh) / 2; }
      const off = document.createElement('canvas'); off.width = w; off.height = h;
      const o = off.getContext('2d'); o.drawImage(this.img, sx, sy, sw, sh, 0, 0, w, h);
      this.src = o.getImageData(0, 0, w, h).data;
      // luminance with a 2-98 % contrast stretch, so dark stage photos still read
      const n = w * h, lum = new Float32Array(n), hist = new Uint32Array(256);
      for (let i = 0; i < n; i++) { const L = 0.299 * this.src[i * 4] + 0.587 * this.src[i * 4 + 1] + 0.114 * this.src[i * 4 + 2]; lum[i] = L; hist[L | 0]++; }
      let lo = 0, hi = 255, acc = 0;
      for (let k = 0; k < 256; k++) { acc += hist[k]; if (acc > n * 0.02) { lo = k; break; } }
      acc = 0; for (let k = 255; k >= 0; k--) { acc += hist[k]; if (acc > n * 0.02) { hi = k; break; } }
      const span = Math.max(1, hi - lo);
      for (let i = 0; i < n; i++) lum[i] = Math.min(1, Math.max(0, (lum[i] - lo) / span));
      this.lum = lum;
      this.out = this.ctx.createImageData(w, h);
      // lens: same cover geometry at full css size
      const dw = r.width / (sw / this.img.naturalWidth), dh = r.height / (sh / this.img.naturalHeight);
      this.lens.style.backgroundSize = `${dw}px ${dh}px`;
      this.lens.style.backgroundPosition = `${-sx / this.img.naturalWidth * dw}px ${-sy / this.img.naturalHeight * dh}px`;
      this.dirty = true;
    }
    render(time) {
      const { src, out } = this; if (!src) return;
      const w = this.c.width, h = this.c.height, d = out.data, P = this.pal;
      const breath = reduced ? 0 : Math.sin((time - this.t0) / 1600) * 0.035;
      const bias = (this.seuil - 0.5) * 0.9 - breath - level() * 0.9;
      const mode = Math.min(3, Math.floor(this.teinte * 4));
      const fg = [P.ink, P.accent, P.fx, null][mode];
      const bg = mode === 2 ? [10, 10, 9] : P.bg;
      for (let y = 0, i = 0; y < h; y++) {
        const row = (y & 7) * 8;
        for (let x = 0; x < w; x++, i += 4) {
          const t = BAYER[row + (x & 7)];
          if (mode === 3) {
            const r = src[i] / 255, g = src[i + 1] / 255, b = src[i + 2] / 255;                         // 3-bit colour, per channel
            d[i] = r - bias > t ? 255 : 0;
            d[i + 1] = g - bias > t ? 230 : 0;
            d[i + 2] = b - bias > t ? 210 : 10;
          } else {
            const l = this.lum[i >> 2];
            const on = (mode === 2 ? l : 1 - l) - bias * (mode === 2 ? 1 : -1) > t;
            const c = on ? fg : bg;
            d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2];
          }
          d[i + 3] = 255;
        }
      }
      this.ctx.putImageData(out, 0, 0);
    }
    loop() {
      let last = 0;
      const step = (now) => {
        requestAnimationFrame(step);
        if (!this.visible || document.hidden) return;
        const animated = !reduced || this.dirty || Audio.ctx;
        if (!animated) return;
        if (!this.dirty && now - last < 66) return; // ~15 fps idle, immediate on change
        last = now; this.dirty = false;
        this.render(now);
      };
      requestAnimationFrame(step);
    }
  }
  $$('canvas.dither').forEach((c) => new Dither(c));

  /* ------------------------------------------------------------ home drone */
  const soundBtn = $('#sound');
  const scope = $('#scope');
  if (soundBtn) {
    let drone = null;
    const ROOTS = [55, 65.41, 73.42, 49];            // A1, C2, D2, G1 — follows the tint mode
    const mapDrone = () => {
      if (!drone) return;
      const ctx = Audio.ctx, t = ctx.currentTime;
      const cutoff = 120 * Math.pow(2, (1 - (params.grain ?? .35)) * 5.2);
      drone.filter.frequency.setTargetAtTime(cutoff, t, 0.08);
      drone.filter.Q.setTargetAtTime(0.7 + (params.seuil ?? .5) * 9, t, 0.08);
      const root = ROOTS[Math.min(3, Math.floor((params.teinte ?? 0) * 4))];
      const spread = 4 + (params.seuil ?? .5) * 22;
      drone.oscs.forEach((o, i) => {
        o.frequency.setTargetAtTime(root * [1, 1.5, 2, 3][i], t, 0.25);
        o.detune.setTargetAtTime([-1, 1, -0.5, 0.5][i] * spread, t, 0.2);
      });
      drone.hum.frequency.setTargetAtTime(cutoff * 0.6 + 200, t, 0.1);
    };
    const start = () => {
      const ctx = Audio.init(); if (!ctx) return;
      const t = ctx.currentTime;
      const vca = ctx.createGain(); vca.gain.value = 0;
      const filter = ctx.createBiquadFilter(); filter.type = 'lowpass';
      const oscs = ['sawtooth', 'sawtooth', 'triangle', 'sine'].map((type) => { const o = ctx.createOscillator(); o.type = type; o.connect(filter); o.start(); return o; });
      const lfo = ctx.createOscillator(); lfo.frequency.value = 0.09;
      const lfoAmt = ctx.createGain(); lfoAmt.gain.value = 180; lfo.connect(lfoAmt); lfoAmt.connect(filter.frequency); lfo.start();
      // everyday drone: a fridge hum of filtered noise underneath
      const n = ctx.createBufferSource(); n.buffer = Audio.noise(2); n.loop = true;
      const hum = ctx.createBiquadFilter(); hum.type = 'bandpass'; hum.Q.value = 3;
      const humGain = ctx.createGain(); humGain.gain.value = 0.25;
      n.connect(hum); hum.connect(humGain); humGain.connect(filter); n.start();
      filter.connect(vca); vca.connect(Audio.out);
      vca.gain.setTargetAtTime(0.16, t, 0.6);
      drone = { vca, filter, oscs, lfo, n, hum };
      mapDrone();
    };
    const stop = () => {
      if (!drone) return;
      const d = drone, t = Audio.ctx.currentTime; drone = null;
      d.vca.gain.setTargetAtTime(0, t, 0.15);
      setTimeout(() => { d.oscs.forEach((o) => o.stop()); d.lfo.stop(); d.n.stop(); d.vca.disconnect(); }, 900);
    };
    soundBtn.addEventListener('click', () => {
      const on = soundBtn.getAttribute('aria-pressed') !== 'true';
      soundBtn.setAttribute('aria-pressed', on);
      document.body.classList.toggle('sound-on', on);
      on ? start() : stop();
    });
    document.addEventListener('vf:knob', mapDrone);
  }

  if (scope) {
    const g = scope.getContext('2d');
    const dpr = Math.min(2, devicePixelRatio || 1);
    scope.width = 160 * dpr; scope.height = 48 * dpr; g.scale(dpr, dpr);
    let col = css('--accent');
    document.addEventListener('vf:theme', () => { col = css('--accent'); });
    const buf = new Uint8Array(512);
    const draw = (now) => {
      requestAnimationFrame(draw);
      g.clearRect(0, 0, 160, 48);
      g.strokeStyle = 'rgba(255,255,255,.08)'; g.lineWidth = 1;
      for (let x = 20; x < 160; x += 20) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 48); g.stroke(); }
      g.strokeStyle = col; g.lineWidth = 1.5; g.beginPath();
      if (Audio.analyser) Audio.analyser.getByteTimeDomainData(buf); else buf.fill(128);
      for (let i = 0; i < 160; i++) {
        const v = (buf[i * 3] - 128) / 128;
        const y = 24 - v * 40 + (Audio.analyser ? 0 : Math.sin(now / 400 + i / 9) * (reduced ? 0 : 0.8));
        i ? g.lineTo(i, y) : g.moveTo(i, y);
      }
      g.stroke();
    };
    requestAnimationFrame(draw);
  }

  /* ------------------------------------------------------------ lab: pads */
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
        const vca = ctx.createGain(); vca.gain.value = 1;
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
          o.frequency.setValueAtTime(f, t); o.frequency.setValueAtTime(f, t + 0.8); o.frequency.exponentialRampToValueAtTime(f * 0.55, t + 1.3); // tape stop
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
      const ctx = Audio.init();
      const i = pads.indexOf(pad), cat = pad.dataset.cat;
      if (ctx) { const v = VOICES[cat](ctx, i, ctx.currentTime + 0.005); v.connect(Audio.out); }
      pad.classList.add('hit'); setTimeout(() => pad.classList.remove('hit'), 160);
      if (cat === 'empty') {
        l1.textContent = '— — —'; l2.textContent = `PAD ${String(i + 1).padStart(2, '0')}`; l3.textContent = pad.dataset.desc; link.hidden = true;
      } else {
        const s = stars[`${pad.dataset.name}-move`];
        l1.textContent = pad.dataset.name;
        l2.textContent = `${catName[cat] || cat} · ${pad.dataset.code} · PAD ${String(i + 1).padStart(2, '0')}${s ? ` · ★ ${s}` : ''}`;
        l3.textContent = pad.dataset.desc;
        link.href = pad.dataset.repo; link.hidden = false;
      }
    };
    pads.forEach((p) => p.addEventListener('pointerdown', (e) => { e.preventDefault(); hit(p); }));
    pads.forEach((p) => p.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); hit(p); } }));

    // the computer keyboard as a 4x8 pad grid
    const ROWS = ['12345678', 'qwertyui', 'asdfghjk', 'zxcvbnm,'];
    addEventListener('keydown', (e) => {
      if (e.repeat || e.metaKey || e.ctrlKey || e.altKey || /input|textarea|select/i.test(e.target.tagName)) return;
      const k = e.key.toLowerCase();
      ROWS.forEach((row, r) => { const c = row.indexOf(k); if (c >= 0 && pads[r * 8 + c]) hit(pads[r * 8 + c]); });
    });

    // filters
    const chips = $$('.chip');
    chips.forEach((chip) => chip.addEventListener('click', () => {
      const f = chip.dataset.filter;
      chips.forEach((c) => c.setAttribute('aria-pressed', c === chip));
      pads.forEach((p) => p.classList.toggle('dim', f !== 'all' && p.dataset.cat !== f));
      $$('.list tbody tr').forEach((tr) => { tr.hidden = f !== 'all' && tr.dataset.cat !== f; });
    }));

    // live star counts from GitHub (public API, cached for the session)
    const fill = (list) => {
      list.forEach((r) => { stars[r.name] = r.stargazers_count; });
      $$('.stars[data-repo]').forEach((s) => { const n = stars[s.dataset.repo]; if (n) s.textContent = `★ ${n}`; });
    };
    try {
      const cached = sessionStorage.getItem('vf-gh');
      if (cached) fill(JSON.parse(cached));
      else fetch('https://api.github.com/users/filliformes/repos?per_page=100', { headers: { Accept: 'application/vnd.github+json' } })
        .then((r) => (r.ok ? r.json() : []))
        .then((list) => { const slim = list.map(({ name, stargazers_count }) => ({ name, stargazers_count })); sessionStorage.setItem('vf-gh', JSON.stringify(slim)); fill(slim); })
        .catch(() => {});
    } catch (e) {}
  }

  /* ------------------------------------------------------------ projects: hover preview */
  const preview = $('.preview');
  if (preview && matchMedia('(hover: hover)').matches) {
    let x = 0, y = 0, raf = 0;
    const place = () => { raf = 0; preview.style.transform = `translate(${x + 24}px, ${y - 90}px)`; };
    $$('summary[data-preview]').forEach((s) => {
      s.addEventListener('pointerenter', () => { if (s.parentElement.open) return; preview.src = s.dataset.preview; preview.classList.add('on'); });
      s.addEventListener('pointerleave', () => preview.classList.remove('on'));
      s.addEventListener('click', () => preview.classList.remove('on'));
    });
    addEventListener('pointermove', (e) => { x = e.clientX; y = e.clientY; if (!raf) raf = requestAnimationFrame(place); }, { passive: true });
  }

  /* ------------------------------------------------------------ music: cover -> player, same square */
  $$('.rel .cover-play').forEach((btn) => btn.addEventListener('click', () => {
    const card = btn.closest('.rel'), cover = btn.parentElement;
    const bg = css('--bg-2').replace('#', ''), link = css('--accent').replace('#', '');
    const f = document.createElement('iframe');
    f.src = 'https://bandcamp.com/EmbeddedPlayer/album=' + card.dataset.album + '/size=large/bgcol=' + bg + '/linkcol=' + link + '/tracklist=true/artwork=small/transparent=true/';
    f.title = card.querySelector('h3').textContent;
    f.setAttribute('seamless', '');
    f.allow = 'autoplay';
    cover.replaceChildren(f);
    card.classList.add('playing');
  }));

  /* ------------------------------------------------------------ contact */
  const copy = $('#copy');
  if (copy) copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(copy.dataset.email); const old = copy.textContent; copy.textContent = copy.dataset.done; setTimeout(() => { copy.textContent = old; }, 1800); } catch (e) {}
  });
  const form = $('#composer');
  if (form) {
    const q = new URLSearchParams(location.search).get('type');
    if (q !== null && form.type.options[+q]) form.type.selectedIndex = +q;
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const type = form.type.options[form.type.selectedIndex].text;
      const subject = `[${type}] ${form.name.value}`;
      location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(form.msg.value + '\n\n— ' + form.name.value)}`;
    });
  }

  /* ------------------------------------------------------------ reveal on scroll */
  if (!reduced && 'IntersectionObserver' in window) {
    const els = $$('main .block, main .rows, main .gallery, main .modules, main .about');
    const io = new IntersectionObserver((entries) => entries.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    els.forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.top > innerHeight) { el.classList.add('reveal'); io.observe(el); }
    });
  }
})();
