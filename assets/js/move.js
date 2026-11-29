/* move.js — the lab's playable Ableton Move.
   Rooted in the real modules: the screen, the 8 knob labels, ranges and menu pages come from each
   module's own module.json (tools/extract_modules.py). Pads play the way the module plays on the
   device: synths in fourths, drum machines on the left 4x4, effects over a source, PunchFX's 16
   punch-in effects over a beat, sequencers that generate, tape loopers that loop.
   The sounds are browser sketches of each engine, not the C DSP. */
(() => {
  'use strict';
  const root = document.getElementById('move');
  const dataEl = document.getElementById('move-data');
  if (!root || !dataEl) return;
  const DATA = JSON.parse(dataEl.textContent);
  const MODS = DATA.modules;
  const $ = (s, r = root) => r.querySelector(s);
  const $$ = (s, r = root) => [...r.querySelectorAll(s)];
  const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const NOTE = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'];
  const mtof = (m) => 440 * Math.pow(2, (m - 69) / 12);

  /* ---------------------------------------------------------------- audio graph */
  let ctx = null, master, comp, reverb, revSend, analyser;
  const audio = () => {
    if (ctx) { if (ctx.state === 'suspended') ctx.resume(); return ctx; }
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null;
    ctx = new AC();
    master = ctx.createGain(); master.gain.value = 0.7;
    comp = ctx.createDynamicsCompressor(); comp.threshold.value = -16; comp.ratio.value = 4;
    analyser = ctx.createAnalyser(); analyser.fftSize = 512;
    master.connect(comp); comp.connect(analyser); analyser.connect(ctx.destination);
    reverb = ctx.createConvolver(); reverb.buffer = impulse(2.6, 2.4);
    revSend = ctx.createGain(); revSend.gain.value = 0.25; revSend.connect(reverb); reverb.connect(master);
    return ctx;
  };
  const impulse = (sec, decay) => {
    const n = Math.floor(ctx.sampleRate * sec), b = ctx.createBuffer(2, n, ctx.sampleRate);
    for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, decay); }
    return b;
  };
  const noiseBuf = (() => { let b = null; return () => { if (!b) { const n = ctx.sampleRate * 2; b = ctx.createBuffer(1, n, ctx.sampleRate); const d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1; } return b; }; })();
  const osc = (type, f, t) => { const o = ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(f, t); return o; };
  const gain = (v = 0) => { const g = ctx.createGain(); g.gain.value = v; return g; };
  const filt = (type, f, q = 0.7) => { const b = ctx.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = q; return b; };
  const shaper = (amt) => { const w = ctx.createWaveShaper(), n = 1024, c = new Float32Array(n), k = amt * 60 + 1; for (let i = 0; i < n; i++) { const x = i / (n - 1) * 2 - 1; c[i] = Math.tanh(k * x) / Math.tanh(k); } w.curve = c; return w; };
  const adsr = (g, t, a, d, s, peak = 1) => { g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + a); g.gain.setTargetAtTime(peak * s, t + a, d / 3 + 0.001); };
  const release = (g, t, r) => { g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(Math.max(0.0001, g.gain.value), t); g.gain.setTargetAtTime(0.0001, t, r / 4 + 0.001); };
  const hit = (g, t, a, d, peak = 1) => { g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + a); g.gain.exponentialRampToValueAtTime(0.0001, t + a + d); };
  const noise = (t, dur) => { const n = ctx.createBufferSource(); n.buffer = noiseBuf(); n.start(t, Math.random()); n.stop(t + dur); return n; };

  /* ---------------------------------------------------------------- knob semantics
     A knob's real label decides what it does in the sketch. Unmatched labels still show and
     move, but stay "not modelled" (dimmed). */
  const SEM = [
    [/lpf cut|cutoff|filter$|^filter|bright|tone|lpf|dark/i, 'cutoff'], [/peak|reso|^q$/i, 'reso'],
    [/hpf cut|low ?cut|hpf/i, 'hpcut'], [/drive|sat|dist|boom|grit|bark|tape$/i, 'drive'],
    [/decay|release|length|all decay/i, 'decay'], [/attack/i, 'attack'],
    [/mix|wet|dry/i, 'wet'], [/feedback|^fb/i, 'feedback'], [/reverb|room|space|send/i, 'reverb'],
    [/pitch|tune|octave|semi|root/i, 'tune'], [/mg freq|rate|lfo|tremolo|^speed$|var speed|bpm/i, 'rate'],
    [/depth|mod|morph|amount/i, 'depth'], [/size|position|time|start/i, 'size'], [/density|dens/i, 'density'],
    [/volume|level|gain|master/i, 'gain'], [/pan|side/i, 'pan'], [/texture|scale|init freq/i, 'texture'],
  ];
  const semOf = (k) => { for (const [re, s] of SEM) if (re.test(k.label) || re.test(k.key)) return s; return null; };

  /* ---------------------------------------------------------------- engines */
  // every engine: { kind, layout, noteOn(i, midi, vel) -> handle, noteOff(handle), set(sem, v), stop() }
  const ENGINE_OF = {
    aphex: 'mono', denis: 'mono', essaim: 'swarm', dissolver: 'pad', fizzik: 'pluck', mello: 'tape', wurl: 'ep', concat: 'grains',
    forge: 'drums', krautdrums: 'drums', 'weird-dreams': 'drums', signal: 'drums',
    verglas: 'fx', gresil: 'fx', boris: 'fx', deforme: 'fx', palette: 'fx', 'super-boom': 'fx', spectra: 'fx', structor: 'fx',
    punchfx: 'punch', euclidrum: 'euclid', genera: 'genera', loopex: 'looper', magneto: 'looper',
  };
  const P = {};             // current normalised values by semantic, for the loaded module
  const HANDLES = {
    mono: 'cutoff reso hpcut rate depth drive attack decay', ep: 'cutoff drive rate attack decay', tape: 'cutoff drive attack',
    pluck: 'cutoff decay', pad: 'cutoff', swarm: 'depth decay density', grains: 'size density',
    drums: 'decay', euclid: 'rate decay', punch: 'rate wet', genera: 'density depth', looper: 'rate size cutoff drive feedback',
  };
  const p = (s, d) => (s in P ? P[s] : d);

  function makeEngine(name) {
    const kind = ENGINE_OF[name] || 'mono';
    const out = gain(0.9); out.connect(master);
    const send = gain(0.2); out.connect(send); send.connect(revSend);
    const E = { kind, name, out, layout: 'notes', held: new Map(), stopFns: [] };
    E.set = () => {}; E.stop = () => { E.stopFns.forEach((f) => f()); out.disconnect(); send.disconnect(); };
    E.setCommon = (s, v) => {
      const t = ctx.currentTime;
      if (s === 'gain') out.gain.setTargetAtTime(0.2 + v * 1.1, t, 0.05);
      if (s === 'reverb') send.gain.setTargetAtTime(v * 0.9, t, 0.05);
    };

    if (kind === 'mono') {                    // Aphex (MS-20) / Denis (West Coast): one voice, last-note priority
      const o1 = osc('sawtooth', 110, 0), o2 = osc(name === 'denis' ? 'triangle' : 'square', 110, 0);
      const mix = gain(0.4), hp = filt('highpass', 40, 1), lp = filt('lowpass', 1200, 4), drv = shaper(0.2), vca = gain(0);
      o1.connect(mix); o2.connect(mix); o2.detune.value = name === 'denis' ? 700 : -1200;
      mix.connect(hp); hp.connect(lp); lp.connect(drv); drv.connect(vca); vca.connect(out);
      const lfo = osc('triangle', 2, 0), lfoAmt = gain(0); lfo.connect(lfoAmt); lfoAmt.connect(lp.frequency); lfo.start();
      o1.start(); o2.start();
      const stack = [];
      E.set = (s, v) => {
        const t = ctx.currentTime;
        if (s === 'cutoff') lp.frequency.setTargetAtTime(60 * Math.pow(2, v * 8), t, 0.02);
        if (s === 'reso') lp.Q.setTargetAtTime(0.7 + v * 22, t, 0.02);
        if (s === 'hpcut') hp.frequency.setTargetAtTime(20 * Math.pow(2, v * 8), t, 0.02);
        if (s === 'rate') lfo.frequency.setTargetAtTime(0.1 * Math.pow(2, v * 7), t, 0.05);
        if (s === 'depth') lfoAmt.gain.setTargetAtTime(v * 1600, t, 0.05);
        if (s === 'drive') drv.curve = shaper(v).curve;
        E.setCommon(s, v);
      };
      E.noteOn = (i, m, vel) => {
        const t = ctx.currentTime; stack.push(m);
        [o1, o2].forEach((o) => o.frequency.setTargetAtTime(mtof(m), t, stack.length > 1 ? 0.03 : 0.002));
        if (stack.length === 1) adsr(vca, t, 0.004 + p('attack', 0) * 0.6, 0.25 + p('decay', 0.4) * 1.5, 0.6, 0.5 * vel);
        return m;
      };
      E.noteOff = (m) => {
        const t = ctx.currentTime, i = stack.lastIndexOf(m); if (i >= 0) stack.splice(i, 1);
        if (stack.length) [o1, o2].forEach((o) => o.frequency.setTargetAtTime(mtof(stack[stack.length - 1]), t, 0.03));
        else release(vca, t, 0.2 + p('decay', 0.4));
      };
      E.stopFns.push(() => { o1.stop(); o2.stop(); lfo.stop(); });
      return E;
    }

    if (kind === 'ep' || kind === 'tape' || kind === 'pluck' || kind === 'pad') {
      const trem = gain(1), lfo = osc('sine', 5, 0), lfoAmt = gain(0); lfo.connect(lfoAmt); lfoAmt.connect(trem.gain); lfo.start();
      const wow = osc('sine', 0.55, 0), wowAmt = gain(kind === 'tape' ? 9 : 0); wow.connect(wowAmt); wow.start();
      trem.connect(out); E.stopFns.push(() => { lfo.stop(); wow.stop(); });
      E.set = (s, v) => { const t = ctx.currentTime; if (s === 'rate' && kind === 'ep') { lfoAmt.gain.setTargetAtTime(v * 0.6, t, 0.05); } if (s === 'drive' && kind === 'tape') wowAmt.gain.setTargetAtTime(v * 30, t, 0.1); E.setCommon(s, v); };
      E.noteOn = (i, m, vel) => {
        const t = ctx.currentTime, f = mtof(m), v = gain(0), tone = filt('lowpass', 800 + p('cutoff', 0.55) * 7000, kind === 'pluck' ? 6 : 0.8), parts = [];
        if (kind === 'ep') {                                   // Wurlitzer: reed fundamental + bark harmonic + key click
          const a = osc('sine', f, t), b = osc('sine', f * 2, t), bg = gain(0.18 + p('drive', 0.3) * 0.5);
          b.connect(bg); bg.connect(tone); a.connect(tone); hit(bg, t, 0.002, 0.25 + p('decay', 0.5) * 0.6, 0.3);
          parts.push(a, b); adsr(v, t, 0.003 + p('attack', 0) * 0.08, 0.6 + p('decay', 0.5) * 3, 0.35, 0.45 * vel);
        } else if (kind === 'tape') {                          // Mellotron: tape-replayed flute/strings, slow attack, wow
          const a = osc('sawtooth', f, t), b = osc('triangle', f * 2.002, t), bg = gain(0.4);
          b.connect(bg); bg.connect(tone); a.connect(tone); wowAmt.connect(a.detune); wowAmt.connect(b.detune);
          tone.frequency.value = 600 + p('cutoff', 0.4) * 3500; parts.push(a, b); adsr(v, t, 0.06 + p('attack', 0.1) * 0.4, 1.2, 0.8, 0.3 * vel);
        } else if (kind === 'pluck') {                         // Fizzik: struck/plucked body, resonant decay
          const a = osc('sawtooth', f, t), b = osc('triangle', f * 1.5, t), bg = gain(0.2), body = filt('bandpass', f * 3, 4);
          b.connect(bg); bg.connect(tone); a.connect(tone); tone.connect(body); body.connect(v);
          tone.frequency.setValueAtTime(f * 12, t); tone.frequency.exponentialRampToValueAtTime(f * 1.5, t + 0.15 + p('decay', 0.4));
          parts.push(a, b); hit(v, t, 0.002, 0.5 + p('decay', 0.4) * 3, 0.5 * vel);
        } else {                                               // Dissolver: transients dissolved into a slow pad
          [-9, -3, 4, 11].forEach((d) => { const a = osc('sawtooth', f, t); a.detune.value = d; a.connect(tone); parts.push(a); });
          const n = noise(t, 30), ng = gain(0.05), nb = filt('bandpass', f * 4, 3); n.connect(nb); nb.connect(ng); ng.connect(tone); parts.push(n);
          tone.frequency.value = 400 + p('cutoff', 0.35) * 2500; send.gain.value = 0.7; adsr(v, t, 0.9, 2, 0.8, 0.18 * vel);
        }
        if (kind !== 'pluck') tone.connect(v);
        v.connect(trem); parts.forEach((x) => { if (x.start && x.constructor !== AudioBufferSourceNode) x.start(t); });
        return { v, parts };
      };
      E.noteOff = (h) => { if (!h) return; const t = ctx.currentTime, r = kind === 'pad' ? 2.5 : kind === 'pluck' ? 0.4 : 0.35; release(h.v, t, r); h.parts.forEach((x) => { try { x.stop(t + r + 0.5); } catch (e) {} }); };
      return E;
    }

    if (kind === 'swarm' || kind === 'grains') {               // Essaim (self-triggering swarm) / Concat (corpus grains)
      E.noteOn = (i, m, vel) => {
        const t0 = ctx.currentTime, h = { alive: true, timers: [] };
        const scale = [0, 3, 5, 7, 10, 12, 15, 19];
        const fire = () => {
          if (!h.alive) return;
          const t = ctx.currentTime, f = mtof(m + scale[Math.floor(Math.random() * scale.length)] - (kind === 'swarm' ? 12 : 0));
          const o = osc(kind === 'swarm' ? 'sine' : 'triangle', f, t), g = gain(0), pan = ctx.createStereoPanner();
          pan.pan.value = Math.random() * 2 - 1;
          if (kind === 'swarm') { const mod = osc('sine', f * 2.01, t), mg = gain(f * (0.3 + p('depth', 0.3) * 3)); mod.connect(mg); mg.connect(o.frequency); mod.start(t); mod.stop(t + 0.6); }
          o.connect(g); g.connect(pan); pan.connect(out);
          const len = kind === 'swarm' ? 0.08 + p('decay', 0.4) * 0.5 : 0.03 + p('size', 0.3) * 0.18;
          hit(g, t, kind === 'swarm' ? 0.004 : len * 0.4, len, 0.16 * vel); o.start(t); o.stop(t + len + 0.1);
          h.timers.push(setTimeout(fire, (kind === 'swarm' ? 70 : 25) + (1 - p('density', 0.5)) * (kind === 'swarm' ? 260 : 110) * Math.random()));
        };
        for (let k = 0; k < (kind === 'swarm' ? 3 : 2); k++) h.timers.push(setTimeout(fire, k * 40));
        void t0; return h;
      };
      E.noteOff = (h) => { if (!h) return; h.alive = false; h.timers.forEach(clearTimeout); };
      E.set = (s, v) => E.setCommon(s, v);
      return E;
    }

    if (kind === 'drums' || kind === 'euclid' || kind === 'punch') {
      E.layout = kind === 'euclid' ? 'lanes' : 'drums';
      const style = { forge: 'fm', krautdrums: 'vintage', 'weird-dreams': 'analog', signal: 'micro' }[name] || 'analog';
      const SLOTS = ['kick', 'snare', 'chh', 'ohh', 'clap', 'tomL', 'tomM', 'tomH', 'rim', 'cow', 'perc', 'zap', 'kick2', 'snare2', 'shaker', 'crash'];
      E.slots = SLOTS;
      E.slotOf = (i) => (i % 8 < 4 ? (3 - Math.floor(i / 8)) * 4 + (i % 8) : -1);
      E.drum = (slot, vel = 1, dest = out, t = ctx.currentTime) => {
        const dec = 0.4 + p('decay', 0.5) * 1.2, g = gain(0); g.connect(dest);
        const tone = (f0, f1, len, type = 'sine') => { const o = osc(type, f0, t); o.frequency.exponentialRampToValueAtTime(Math.max(20, f1), t + len * 0.4); o.connect(g); o.start(t); o.stop(t + len + 0.05); return o; };
        const nz = (type, f, q, len, lvl = 1) => { const n = noise(t, len + 0.05), b = filt(type, f, q), ng = gain(lvl); n.connect(b); b.connect(ng); ng.connect(g); };
        const micro = style === 'micro', fm = style === 'fm', k = micro ? 0.25 : 1;
        switch (slot) {
          case 'kick': case 'kick2': tone(slot === 'kick' ? (fm ? 220 : 160) : 120, 42, 0.5 * dec * k); hit(g, t, 0.002, 0.45 * dec * k, vel); break;
          case 'snare': case 'snare2': tone(style === 'vintage' ? 240 : 190, 150, 0.15, 'triangle'); nz('bandpass', 2200, 0.8, 0.22 * k); hit(g, t, 0.001, 0.22 * dec * k, 0.8 * vel); break;
          case 'chh': nz('highpass', micro ? 9000 : 7500, 1, 0.05); hit(g, t, 0.001, 0.05, 0.5 * vel); break;
          case 'ohh': nz('highpass', 7000, 1, 0.35); hit(g, t, 0.001, 0.32 * dec, 0.4 * vel); break;
          case 'clap': [0, 0.012, 0.024].forEach((d) => { const n = noise(t + d, 0.03), b = filt('bandpass', 1400, 2); n.connect(b); b.connect(g); }); nz('bandpass', 1400, 2, 0.2); hit(g, t, 0.001, 0.2, 0.7 * vel); break;
          case 'tomL': case 'tomM': case 'tomH': { const f = { tomL: 110, tomM: 160, tomH: 230 }[slot]; tone(f * 1.6, f, 0.4 * dec, fm ? 'triangle' : 'sine'); hit(g, t, 0.002, 0.4 * dec, 0.7 * vel); break; }
          case 'rim': tone(1700, 1600, 0.03, 'square'); hit(g, t, 0.001, 0.03, 0.35 * vel); break;
          case 'cow': tone(560, 560, 0.25, 'square'); tone(845, 845, 0.25, 'square'); hit(g, t, 0.001, 0.25, 0.25 * vel); break;
          case 'perc': tone(fm ? 700 : 420, fm ? 300 : 380, 0.12, fm ? 'sine' : 'triangle'); hit(g, t, 0.001, 0.12, 0.5 * vel); break;
          case 'zap': tone(3000, 80, 0.12, 'sawtooth'); hit(g, t, 0.001, 0.12, 0.3 * vel); break;
          case 'shaker': nz('highpass', 5000, 1, 0.12); hit(g, t, 0.03, 0.08, 0.35 * vel); break;
          default: nz('highpass', 3000, 0.5, 1.6); hit(g, t, 0.002, 1.5 * dec, 0.35 * vel);
        }
        if (style === 'vintage') { const w = shaper(0.25); g.disconnect(); g.connect(w); w.connect(dest); }
      };
      if (kind === 'drums') {
        E.noteOn = (i, m, vel) => { const k = E.slotOf(i); if (k >= 0) E.drum(SLOTS[k], vel); return null; };
        E.noteOff = () => {};
        E.set = (s, v) => E.setCommon(s, v);
        return E;
      }
      if (kind === 'euclid') {                 // Euclidrum: 8 lanes, each a Euclidean rhythm on its own voice
        const lanes = Array.from({ length: 8 }, () => 0), steps = 16, voices = ['kick', 'snare', 'chh', 'ohh', 'clap', 'tomL', 'rim', 'perc'];
        const eu = (k, n) => Array.from({ length: n }, (_, i) => ((i * k) % n) < k ? 1 : 0);   // Euclidean: k hits spread over n steps
        E.lanes = lanes;
        E.clock = startClock(() => 110 + p('rate', 0.3) * 60, (step) => {
          lanes.forEach((k, l) => { if (k && eu(k, steps)[(step + l * 2) % steps]) E.drum(voices[l], 0.7 + Math.random() * 0.3); });
        });
        E.stopFns.push(() => E.clock.stop());
        E.noteOn = (i) => { const col = i % 8, row = Math.floor(i / 8), k = [7, 5, 3, 2][row]; lanes[col] = lanes[col] === k ? 0 : k; return null; };
        E.noteOff = () => {};
        E.set = (s, v, knob) => { if (knob && /^L[1-8]$/.test(knob.label)) lanes[+knob.label[1] - 1] = Math.round(v * 9); E.setCommon(s, v); };
        return E;
      }
      // PunchFX: a beat runs; the left 4x4 are the real 16 punch-in effects (rows top to bottom)
      E.layout = 'punch';
      E.fxNames = ['Loop 16th', 'Loop Triplet', 'Loop 32nd', 'Loop 48th', 'Unison', 'Unison Low', 'Octave Up', 'Octave Down',
        'Stutter 8th', 'Stutter Trip', 'Scratch', 'Scratch Fast', '6/8 Quantize', 'Retrigger', 'Reverse', 'Kill All'];
      const bpm = () => 40 + p('rate', 0.3) * 260;
      const bars = 2, beatSec = () => 60 / bpm();
      let buf = null, rev = null, src = null, srcStart = 0, srcRate = 1;
      const wet = gain(1); wet.connect(out);
      const render = async () => {
        const len = beatSec() * 4 * bars, off = new OfflineAudioContext(2, Math.ceil(len * ctx.sampleRate), ctx.sampleRate);
        const saved = ctx; ctx = off; const g = off.createGain(); g.connect(off.destination);
        const pat = { kick: [0, 6, 8, 11], snare: [4, 12], chh: [0, 2, 4, 6, 8, 10, 12, 14], ohh: [15], perc: [3, 10] };
        for (let b = 0; b < bars; b++) Object.entries(pat).forEach(([s, st]) => st.forEach((x) => E.drum(s, 0.9, g, (b * 16 + x) * beatSec() / 4)));
        ctx = saved; buf = await off.startRendering();
        rev = ctx.createBuffer(2, buf.length, buf.sampleRate);
        for (let c = 0; c < 2; c++) { const a = buf.getChannelData(c), r = rev.getChannelData(c); for (let i = 0; i < a.length; i++) r[i] = a[a.length - 1 - i]; }
      };
      const pos = () => (src ? ((ctx.currentTime - srcStart) * srcRate) % buf.duration : 0);
      const play = (opts = {}) => {
        if (!buf) return;
        const at = opts.at !== undefined ? opts.at : pos();
        if (src) { try { src.stop(); } catch (e) {} }
        src = ctx.createBufferSource(); src.buffer = opts.reverse ? rev : buf; src.loop = true;
        if (opts.loopLen) { src.loopStart = at; src.loopEnd = Math.min(buf.duration, at + opts.loopLen); }
        srcRate = opts.rate || 1; src.playbackRate.value = srcRate;
        src.connect(wet); src.start(ctx.currentTime, opts.reverse ? buf.duration - at : at); srcStart = ctx.currentTime - at / srcRate;
        E.src = src; return src;
      };
      let extra = [], gateTimer = null;
      const clearFx = () => { extra.forEach((x) => { try { x.stop(); } catch (e) {} }); extra = []; clearInterval(gateTimer); wet.gain.cancelScheduledValues(0); wet.gain.value = 1; };
      render().then(() => play({ at: 0 }));
      E.noteOn = (i) => {
        if (!buf || i % 8 > 3) return null;
        const fx = Math.floor(i / 8) * 4 + (i % 8); clearFx();
        const s16 = beatSec() / 4, at = Math.floor(pos() / s16) * s16;
        switch (fx) {
          case 0: play({ at, loopLen: s16 }); break;
          case 1: play({ at, loopLen: beatSec() / 3 }); break;
          case 2: play({ at, loopLen: s16 / 2 }); break;
          case 3: play({ at, loopLen: s16 / 3 }); break;
          case 4: case 5: { const s2 = ctx.createBufferSource(); s2.buffer = buf; s2.loop = true; s2.playbackRate.value = fx === 4 ? 1.012 : 0.5; s2.connect(wet); s2.start(0, pos()); extra.push(s2); break; }
          case 6: play({ rate: 2 }); break;
          case 7: play({ rate: 0.5 }); break;
          case 8: case 9: { const per = fx === 8 ? beatSec() / 2 : beatSec() / 3; let on = true; gateTimer = setInterval(() => { on = !on; wet.gain.setTargetAtTime(on ? 1 : 0, ctx.currentTime, 0.003); }, per * 500); break; }
          case 10: case 11: { const s = play(); const lfo = osc('sine', fx === 10 ? 1.5 : 5, ctx.currentTime), lg = gain(0.9); lfo.connect(lg); lg.connect(s.playbackRate); lfo.start(); extra.push(lfo); break; }
          case 12: play({ at, loopLen: beatSec() * 1.5 }); break;
          case 13: play({ at: 0, loopLen: beatSec() }); break;
          case 14: play({ reverse: true }); break;
          default: wet.gain.setTargetAtTime(0, ctx.currentTime, 0.005);
        }
        return fx;
      };
      E.noteOff = () => { clearFx(); play(); };
      E.set = (s, v) => { if (s === 'wet') wet.gain.value = v; if (s === 'rate' && buf) { buf = null; render().then(() => play({ at: 0 })); } E.setCommon(s, v); };
      E.stopFns.push(() => { clearFx(); if (src) try { src.stop(); } catch (e) {} });
      return E;
    }

    if (kind === 'genera') {                  // Genera: hold a pad, it generates notes and chords in scale around it
      const scale = [0, 2, 3, 5, 7, 8, 10];
      const held = new Set();
      E.clock = startClock(() => 116, (step) => {
        held.forEach((m) => {
          if (Math.random() > 0.35 + p('density', 0.5) * 0.6) return;
          const deg = Math.floor(Math.random() * 8) - 2, oct = Math.floor(deg / 7), n = m + scale[((deg % 7) + 7) % 7] + oct * 12;
          const chord = Math.random() < 0.2 ? [0, 3, 7] : [0];
          chord.forEach((c) => pluck(n + c, 0.35, out));
          if (step % 4 === 3 && Math.random() < p('depth', 0.3)) setTimeout(() => pluck(n, 0.25, out), 60);   // stutter
        });
      });
      E.noteOn = (i, m) => { held.add(m); return m; };
      E.noteOff = (m) => held.delete(m);
      E.set = (s, v) => E.setCommon(s, v);
      E.stopFns.push(() => E.clock.stop());
      return E;
    }

    if (kind === 'looper') {                   // Loopex / Magneto: tape loop, sound-on-sound, wow and wear
      const inG = gain(1), loop = ctx.createDelay(8), fb = gain(0.82), sat = shaper(0.15), tone = filt('lowpass', 5000, 0.5);
      const wow = osc('sine', 0.5, 0), wowAmt = gain(0.0025); wow.connect(wowAmt); wowAmt.connect(loop.delayTime); wow.start();
      loop.delayTime.value = 2.4;
      inG.connect(loop); loop.connect(sat); sat.connect(tone); tone.connect(fb); fb.connect(loop); tone.connect(out); inG.connect(out);
      E.set = (s, v) => {
        const t = ctx.currentTime;
        if (s === 'rate' || (s === 'size' && name === 'loopex')) loop.delayTime.setTargetAtTime(0.6 + (1 - v) * 4, t, 0.3);   // tape speed: pitch and length move together
        if (s === 'cutoff') tone.frequency.setTargetAtTime(300 + v * 9000, t, 0.05);
        if (s === 'drive') { sat.curve = shaper(v * 0.6).curve; wowAmt.gain.setTargetAtTime(0.001 + v * 0.01, t, 0.1); }
        if (s === 'gain' || s === 'feedback') fb.gain.setTargetAtTime(0.4 + v * 0.55, t, 0.05);
        E.setCommon(s, v);
      };
      E.noteOn = (i, m, vel) => { pluck(m, 0.4 * vel, inG); return null; };
      E.noteOff = () => {};
      E.stopFns.push(() => wow.stop());
      return E;
    }

    // effects: a soft source runs through the module's processing
    const fxIn = gain(1), dry = gain(0.5), wetG = gain(0.7);
    fxIn.connect(dry); dry.connect(out);
    let chainOut = wetG; wetG.connect(out);
    const set = {};
    if (['verglas', 'gresil', 'boris'].includes(name)) {         // granular: modulated delay taps smear the source into grains
      const taps = []; const fbg = gain(0.3);
      for (let k = 0; k < 6; k++) {
        const d = ctx.createDelay(2); d.delayTime.value = 0.05 + Math.random() * 0.5;
        const lfo = osc('sine', 0.2 + Math.random() * 3, 0), la = gain(0.004 + Math.random() * 0.01); lfo.connect(la); la.connect(d.delayTime); lfo.start();
        const pan = ctx.createStereoPanner(); pan.pan.value = Math.random() * 2 - 1; const g = gain(0.25);
        fxIn.connect(d); d.connect(g); g.connect(pan); pan.connect(wetG); g.connect(fbg); taps.push({ d, la, lfo });
      }
      fbg.connect(fxIn); send.gain.value = 0.6;
      set.size = (v) => taps.forEach((x, k) => x.d.delayTime.setTargetAtTime(0.03 + v * (0.2 + k * 0.15), ctx.currentTime, 0.1));
      set.feedback = (v) => fbg.gain.setTargetAtTime(v * 0.65, ctx.currentTime, 0.05);
      set.tune = (v) => taps.forEach((x) => x.la.gain.setTargetAtTime(0.002 + v * 0.03, ctx.currentTime, 0.1));
      set.density = (v) => taps.forEach((x, k) => x.lfo.frequency.setTargetAtTime(0.2 + v * 6 * (k + 1) / 6, ctx.currentTime, 0.1));
      E.stopFns.push(() => taps.forEach((x) => x.lfo.stop()));
    } else if (name === 'deforme') {                               // Warps-style ring/cross modulation with the internal oscillator
      const ring = gain(0), car = osc('sine', 220, 0); car.connect(ring.gain); car.start(); fxIn.connect(ring); ring.connect(wetG);
      set.tune = (v) => car.frequency.setTargetAtTime(50 * Math.pow(2, v * 6), ctx.currentTime, 0.05);
      set.depth = set.tune; E.stopFns.push(() => car.stop());
    } else if (name === 'palette') {                               // 4-slot chain: chorus, delay, filter, reverb
      const ch = ctx.createDelay(0.05), cl = osc('sine', 0.8, 0), cg = gain(0.004); cl.connect(cg); cg.connect(ch.delayTime); cl.start(); ch.delayTime.value = 0.02;
      const dl = ctx.createDelay(1.5), dfb = gain(0.45); dl.delayTime.value = 0.375; const lp = filt('lowpass', 4000, 0.7);
      fxIn.connect(ch); ch.connect(dl); dl.connect(dfb); dfb.connect(dl); dl.connect(lp); ch.connect(lp); lp.connect(wetG); send.gain.value = 0.5;
      set.feedback = (v) => dfb.gain.setTargetAtTime(v * 0.85, ctx.currentTime, 0.05);
      set.size = (v) => dl.delayTime.setTargetAtTime(0.06 + v * 0.9, ctx.currentTime, 0.1);
      set.cutoff = (v) => lp.frequency.setTargetAtTime(300 * Math.pow(2, v * 6), ctx.currentTime, 0.05);
      set.rate = (v) => cl.frequency.setTargetAtTime(0.1 + v * 6, ctx.currentTime, 0.05);
      E.stopFns.push(() => cl.stop());
    } else if (name === 'super-boom') {                             // master-bus destructor: preamp drive, filterbank, comp
      const pre = shaper(0.5), bp = filt('peaking', 1200, 1.2), c2 = ctx.createDynamicsCompressor(); bp.gain.value = 6; c2.threshold.value = -30; c2.ratio.value = 12;
      fxIn.connect(pre); pre.connect(bp); bp.connect(c2); c2.connect(wetG);
      set.drive = (v) => { pre.curve = shaper(0.1 + v).curve; };
      set.cutoff = (v) => bp.frequency.setTargetAtTime(150 * Math.pow(2, v * 6), ctx.currentTime, 0.05);
    } else if (name === 'spectra') {                                // pitch-following resonator bank
      E.res = [1, 2, 3, 4, 5, 6].map((h) => { const b = filt('bandpass', 220 * h, 40); fxIn.connect(b); const g = gain(0.6 / h); b.connect(g); g.connect(wetG); return { b, h }; });
      set.reso = (v) => E.res.forEach((r) => r.b.Q.setTargetAtTime(5 + v * 80, ctx.currentTime, 0.05));
    } else {                                                         // structor: chop and re-trigger the material
      const d = ctx.createDelay(2), fbg = gain(0.7), gate = gain(1); d.delayTime.value = 0.125;
      fxIn.connect(d); d.connect(fbg); fbg.connect(d); d.connect(gate); gate.connect(wetG);
      const lfo = osc('square', 4, 0), la = gain(0.5); lfo.connect(la); la.connect(gate.gain); lfo.start();
      set.size = (v) => d.delayTime.setTargetAtTime(0.03 + v * 0.5, ctx.currentTime, 0.02);
      set.density = (v) => lfo.frequency.setTargetAtTime(1 + v * 16, ctx.currentTime, 0.05);
      set.feedback = (v) => fbg.gain.setTargetAtTime(v * 0.9, ctx.currentTime, 0.05);
      E.stopFns.push(() => lfo.stop());
    }
    set.wet = (v) => { wetG.gain.setTargetAtTime(v, ctx.currentTime, 0.05); dry.gain.setTargetAtTime(1 - v * 0.8, ctx.currentTime, 0.05); };
    E.set = (s, v) => { if (set[s]) set[s](v); E.setCommon(s, v); };
    E.modelled = (s) => !!set[s] || s === 'gain' || s === 'reverb';
    E.noteOn = (i, m, vel) => {
      if (E.res) E.res.forEach((r) => r.b.frequency.setTargetAtTime(mtof(m) * r.h, ctx.currentTime, 0.02));
      return pluck(m, 0.45 * vel, fxIn, true);
    };
    E.noteOff = (h) => { if (h) release(h.g, ctx.currentTime, 0.3); };
    void chainOut;
    return E;
  }

  // a small source voice used by effects, sequencers and loopers
  function pluck(m, vel, dest, sustain = false) {
    const t = ctx.currentTime, f = mtof(m), a = osc('sawtooth', f, t), b = osc('triangle', f * 2, t), lp = filt('lowpass', f * 6, 2), g = gain(0);
    a.connect(lp); b.connect(lp); lp.connect(g); g.connect(dest);
    lp.frequency.setValueAtTime(f * 10, t); lp.frequency.exponentialRampToValueAtTime(f * 2, t + 0.4);
    if (sustain) adsr(g, t, 0.005, 0.5, 0.5, vel); else hit(g, t, 0.003, 0.5, vel);
    a.start(t); b.start(t); a.stop(t + (sustain ? 30 : 1)); b.stop(t + (sustain ? 30 : 1));
    return { g, stop: () => { a.stop(); b.stop(); } };
  }

  // 16-step clock shared by the step LEDs
  let stepCb = null;
  function startClock(bpmFn, onStep) {
    let step = 0, alive = true, next = performance.now();
    const tick = () => {
      if (!alive) return;
      onStep(step); if (stepCb) stepCb(step);
      step = (step + 1) % 16; next += 60000 / bpmFn() / 4;
      setTimeout(tick, Math.max(0, next - performance.now()));
    };
    tick();
    return { stop: () => { alive = false; } };
  }

  /* ---------------------------------------------------------------- the device UI */
  const oled = $('.oled-px'), og = oled.getContext('2d');
  const pads = $$('.mpad'), knobs = $$('.mknob'), stepsEls = $$('.mstep');
  const list = document.getElementById('move-list');
  const L = DATA.ui;
  let cur = null, engine = null, octave = 0, overlay = null, overlayUntil = 0, lastNote = null;
  const catColor = { synth: '--c-synth', drum: '--c-drum', fx: '--c-fx', midi: '--c-midi', loop: '--c-loop' };

  // 1-bit OLED, drawn like a Schwung knob page: a header, then the 8 parameters as arcs with labels
  let touched = -1;
  function drawOLED() {
    og.fillStyle = '#000'; og.fillRect(0, 0, 128, 64);
    og.fillStyle = '#fff'; og.strokeStyle = '#fff'; og.textBaseline = 'top';
    const txt = (s, x, y, size = 7, align = 'left') => { og.font = `${size}px "Fragment Mono", monospace`; og.textAlign = align; og.fillText(s, x, y); og.textAlign = 'left'; };
    if (!cur) { txt('> MOVE', 2, 2, 8); txt(L.pick, 64, 30, 8, 'center'); return threshold(); }
    txt('> ' + cur.abbrev.slice(0, 10), 1, 1, 8);
    let right = '';
    if (overlay && performance.now() < overlayUntil) right = overlay.text;
    else if (engine && engine.layout === 'punch') right = engine.lastFx !== undefined ? engine.fxNames[engine.lastFx] : (cur.pages[0] || '');
    else if (engine && engine.layout === 'lanes') right = engine.lanes.map((k) => k || '-').join('');
    else if (lastNote !== null) right = engine && engine.layout === 'drums' ? engine.slots[lastNote] : NOTE[lastNote % 12] + (Math.floor(lastNote / 12) - 1);
    else right = cur.pages[0] || '';
    txt(String(right).slice(0, 12), 127, 1, 8, 'right');
    og.fillRect(0, 10, 128, 1);
    cur.knobs.slice(0, 8).forEach((k, i) => {
      const cx = 16 + (i % 4) * 32, cy = 21 + Math.floor(i / 4) * 24, r = 6.5;
      const v = +knobs[i].dataset.v || 0, a0 = Math.PI * 0.75, a1 = a0 + Math.PI * 1.5 * v;
      og.lineWidth = 1; og.beginPath(); og.arc(cx, cy, r, a0, Math.PI * 2.25); og.stroke();
      og.lineWidth = 2.6; og.beginPath(); og.arc(cx, cy, r, a0, a1); og.stroke();
      og.beginPath(); og.arc(cx + Math.cos(a1) * r, cy + Math.sin(a1) * r, 1.6, 0, Math.PI * 2); og.fill();
      const lab = k.label.replace(/[^A-Za-z0-9 /.+-]/g, '').toUpperCase().replace(/\s+/g, '').slice(0, 6);
      if (i === touched && overlay && performance.now() < overlayUntil) { og.fillRect(cx - 15, cy + 9, 30, 9); og.fillStyle = '#000'; txt(lab, cx, cy + 10, 7, 'center'); og.fillStyle = '#fff'; }
      else txt(lab, cx, cy + 10, 7, 'center');
    });
    threshold();
  }
  function threshold() {
    const d = og.getImageData(0, 0, 128, 64), px = d.data;
    for (let i = 0; i < px.length; i += 4) { const on = px[i] > 110; px[i] = px[i + 1] = px[i + 2] = on ? 235 : 0; px[i + 3] = 255; }
    og.putImageData(d, 0, 0);
  }

  function padNote(i) { const row = 3 - Math.floor(i / 8), col = i % 8; return 36 + 12 + octave * 12 + col + row * 5; }  // rows a fourth apart, like the Move
  function paintPads() {
    const col = cur ? css(catColor[cur.cat]) : '#888';
    pads.forEach((pd, i) => {
      let state = 'off', c = col;
      if (!engine || engine.layout === 'notes') { const n = padNote(i) % 12; state = n === 0 ? 'root' : [2, 4, 5, 7, 9, 11].includes(n) ? 'scale' : 'off'; }
      else if (engine.layout === 'drums' || engine.layout === 'punch') state = i % 8 < 4 ? 'scale' : 'dark';
      else if (engine.layout === 'lanes') { const k = engine.lanes[i % 8], need = [7, 5, 3, 2][Math.floor(i / 8)]; state = k === need ? 'root' : 'scale'; }
      pd.dataset.state = state; pd.style.setProperty('--pc', c);
    });
  }

  function load(name) {
    const m = MODS.find((x) => x.name === name); if (!m) return;
    audio();
    if (engine) engine.stop();
    cur = m; lastNote = null; engine = makeEngine(name);
    for (const k in P) delete P[k];
    knobs.forEach((kn, i) => {
      const k = m.knobs[i];
      kn.hidden = !k; if (!k) return;
      // module.json often leaves the default out (the DSP sets it): start volumes high, continuous knobs centred, switches off
      const v = k.def == null ? (/vol|level|gain/i.test(k.label) ? 0.8 : k.type === 'float' ? 0.5 : 0)
        : k.max > k.min ? clamp((k.def - k.min) / (k.max - k.min)) : 0.5;
      kn.dataset.v = v; kn.querySelector('.mk-l').textContent = k.label;
      const s = semOf(k); kn.dataset.sem = s || '';
      const common = s === 'gain' || s === 'reverb';
      const modelled = engine.kind === 'euclid' && /^L[1-8]$/.test(k.label) || s && (common || (engine.modelled ? engine.modelled(s) : (HANDLES[engine.kind] || '').split(' ').includes(s)));
      kn.classList.toggle('unmodelled', !modelled);
      kn.style.setProperty('--v', v);
      if (s) { P[s] = v; engine.set(s, v, k); }
    });
    document.querySelector('.move-name').textContent = m.name;
    document.querySelector('.move-desc').textContent = m.desc;
    const a = document.querySelector('.move-repo'); a.href = m.repo; a.hidden = false;
    $$('button', list).forEach((b) => b.setAttribute('aria-pressed', b.dataset.mod === name));
    stepCb = (s) => stepsEls.forEach((el, k) => el.classList.toggle('on', k === s));
    if (!engine.clock) stepsEls.forEach((el) => el.classList.remove('on'));
    paintPads(); drawOLED();
  }

  // pads: hold to sustain, release to stop
  const active = new Map();
  const down = (i, vel = 0.9) => {
    if (!cur) load(MODS[0].name);
    audio(); const m = padNote(i);
    const h = engine.noteOn(i, m, vel);
    if (engine.layout === 'punch') engine.lastFx = h; else if (engine.layout === 'drums') { const k = engine.slotOf(i); if (k >= 0) lastNote = k; } else lastNote = m;
    active.set(i, h); pads[i].classList.add('hit');
    if (engine.layout === 'lanes') paintPads();
    drawOLED();
  };
  const up = (i) => { if (!active.has(i)) return; engine.noteOff(active.get(i)); active.delete(i); pads[i].classList.remove('hit'); if (engine.layout === 'punch') { engine.lastFx = undefined; drawOLED(); } };
  pads.forEach((pd, i) => {
    pd.addEventListener('pointerdown', (e) => { e.preventDefault(); pd.setPointerCapture(e.pointerId); down(i, e.pressure && e.pressure !== 0.5 ? 0.4 + e.pressure * 0.6 : 0.9); });
    pd.addEventListener('pointerup', () => up(i));
    pd.addEventListener('pointercancel', () => up(i));
    pd.addEventListener('keydown', (e) => { if ((e.key === 'Enter' || e.key === ' ') && !e.repeat) { e.preventDefault(); down(i); } });
    pd.addEventListener('keyup', (e) => { if (e.key === 'Enter' || e.key === ' ') up(i); });
  });
  const ROWS = ['12345678', 'qwertyui', 'asdfghjk', 'zxcvbnm,'];
  const keyPad = (e) => { const k = e.key.toLowerCase(); for (let r = 0; r < 4; r++) { const c = ROWS[r].indexOf(k); if (c >= 0) return r * 8 + c; } return -1; };
  addEventListener('keydown', (e) => {
    if (e.repeat || e.metaKey || e.ctrlKey || e.altKey || /input|textarea|select/i.test(e.target.tagName)) return;
    const r = root.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;   // only while the device is on screen
    const i = keyPad(e); if (i >= 0) { down(i); return; }
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') jog(e.key === 'ArrowRight' ? 1 : -1);
  });
  addEventListener('keyup', (e) => { const i = keyPad(e); if (i >= 0) up(i); });

  // knobs: drag vertically (Shift for fine), wheel, arrows; the screen shows label and value like the Move
  knobs.forEach((kn, i) => {
    let y0 = 0, v0 = 0;
    const setV = (v) => {
      v = clamp(v); kn.dataset.v = v; kn.style.setProperty('--v', v);
      const k = cur && cur.knobs[i]; if (!k) return;
      const real = k.min + v * (k.max - k.min);
      const text = (k.type === 'int' || k.type === 'enum' || Number.isInteger(k.min) && Number.isInteger(k.max) && k.max - k.min > 1 && k.max - k.min <= 400) ? String(Math.round(real)) : real.toFixed(2);
      const s = kn.dataset.sem;
      overlay = { label: k.label, text, v, modelled: !kn.classList.contains('unmodelled') }; overlayUntil = performance.now() + 1400; touched = i;
      if (s && engine) { P[s] = v; engine.set(s, v, k); }
      drawOLED(); setTimeout(drawOLED, 1450);
    };
    kn.addEventListener('pointerdown', (e) => { if (!cur) load(MODS[0].name); kn.setPointerCapture(e.pointerId); y0 = e.clientY; v0 = +kn.dataset.v || 0; e.preventDefault(); });
    kn.addEventListener('pointermove', (e) => { if (kn.hasPointerCapture(e.pointerId)) setV(v0 + (y0 - e.clientY) / (e.shiftKey ? 600 : 160)); });
    kn.addEventListener('wheel', (e) => { if (!cur) return; e.preventDefault(); setV((+kn.dataset.v || 0) - Math.sign(e.deltaY) * 0.03); }, { passive: false });
    kn.addEventListener('keydown', (e) => { const d = { ArrowUp: 0.03, ArrowRight: 0.03, ArrowDown: -0.03, ArrowLeft: -0.03 }[e.key]; if (d && cur) { e.preventDefault(); e.stopPropagation(); setV((+kn.dataset.v || 0) + d); } });
  });
  const vol = $('.mvol');
  if (vol) {
    let y0 = 0, v0 = 0.7;
    vol.addEventListener('pointerdown', (e) => { vol.setPointerCapture(e.pointerId); y0 = e.clientY; v0 = +vol.dataset.v; e.preventDefault(); });
    vol.addEventListener('pointermove', (e) => {
      if (!vol.hasPointerCapture(e.pointerId)) return;
      const v = clamp(v0 + (y0 - e.clientY) / 160); vol.dataset.v = v; vol.style.setProperty('--v', v);
      if (master) master.gain.setTargetAtTime(v, ctx.currentTime, 0.05);
    });
  }

  // jog wheel, octave buttons, module list
  const jog = (d) => { const i = cur ? MODS.findIndex((m) => m.name === cur.name) : -1; load(MODS[(i + d + MODS.length) % MODS.length].name); };
  // the jog wheel: turn it (drag or wheel) to browse modules, like scrolling Move's browser
  const wheel = $('.mjog');
  if (wheel) {
    let y0 = 0, acc = 0, rot = 0;
    const turn = (d) => { acc += d; rot += d * 2; wheel.style.setProperty('--rot', rot + 'deg'); while (Math.abs(acc) >= 28) { jog(acc > 0 ? 1 : -1); acc -= Math.sign(acc) * 28; } };
    wheel.addEventListener('pointerdown', (e) => { wheel.setPointerCapture(e.pointerId); y0 = e.clientY; e.preventDefault(); });
    wheel.addEventListener('pointermove', (e) => { if (!wheel.hasPointerCapture(e.pointerId)) return; turn(y0 - e.clientY); y0 = e.clientY; });
    wheel.addEventListener('wheel', (e) => { e.preventDefault(); turn(-Math.sign(e.deltaY) * 28); }, { passive: false });
    wheel.addEventListener('keydown', (e) => { if (e.key === 'ArrowUp' || e.key === 'ArrowRight') { e.preventDefault(); jog(1); } if (e.key === 'ArrowDown' || e.key === 'ArrowLeft') { e.preventDefault(); jog(-1); } });
  }
  $('.mjog-l').addEventListener('click', () => jog(-1));
  $('.mjog-r').addEventListener('click', () => jog(1));
  $('.moct-d').addEventListener('click', () => { octave = Math.max(-2, octave - 1); paintPads(); });
  $('.moct-u').addEventListener('click', () => { octave = Math.min(2, octave + 1); paintPads(); });
  list.addEventListener('click', (e) => { const b = e.target.closest('button[data-mod]'); if (b) load(b.dataset.mod); });

  // output level, read straight from the analyser (also used by tests: document.getElementById('move').level())
  root.level = () => {
    if (!analyser) return 0;
    const a = new Float32Array(analyser.fftSize); analyser.getFloatTimeDomainData(a);
    let s = 0; for (let i = 0; i < a.length; i++) s += a[i] * a[i];
    return Math.sqrt(s / a.length);
  };
  root.state = () => ({ ctx: ctx && ctx.state, module: cur && cur.name, P: { ...P } });

  // the screen also shows the output level while sound plays
  (function meter() {
    requestAnimationFrame(meter);
    if (!analyser || !cur) return;
    const a = new Uint8Array(analyser.fftSize); analyser.getByteTimeDomainData(a);
    let s = 0; for (let i = 0; i < a.length; i += 4) { const v = (a[i] - 128) / 128; s += v * v; }
    root.style.setProperty('--lvl', Math.min(1, Math.sqrt(s / (a.length / 4)) * 4).toFixed(3));
  })();

  const first = () => { if (!cur) load(MODS[0].name); else drawOLED(); };
  document.fonts && document.fonts.ready.then(first); first(); paintPads();
})();
