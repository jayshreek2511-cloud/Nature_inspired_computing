/* ═══════════════════════════════════════════════════════════
   WOA Website — JavaScript
   ═══════════════════════════════════════════════════════════ */

/* ───────────────────────────────────────────────────────────
   HERO CANVAS  — floating whale dots
   ─────────────────────────────────────────────────────────── */
(function initHeroCanvas() {
  const canvas = document.getElementById('heroCanvas');
  const ctx    = canvas.getContext('2d');
  let W, H, particles;

  function resize() {
    W = canvas.width  = window.innerWidth;
    H = canvas.height = window.innerHeight;
  }

  function createParticles() {
    particles = [];
    const count = Math.floor(W * H / 14000);
    for (let i = 0; i < count; i++) {
      particles.push({
        x:  Math.random() * W,
        y:  Math.random() * H,
        vx: (Math.random() - 0.5) * 0.4,
        vy: (Math.random() - 0.5) * 0.4,
        r:  1.5 + Math.random() * 2.5,
        alpha: 0.3 + Math.random() * 0.5,
        hue:  180 + Math.random() * 60,
      });
    }
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);

    // Dark gradient background
    const grad = ctx.createRadialGradient(W/2, H/2, 0, W/2, H/2, Math.max(W,H)/1.5);
    grad.addColorStop(0, '#0d1b2a');
    grad.addColorStop(1, '#050a13');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, W, H);

    // Draw connection lines
    for (let i = 0; i < particles.length; i++) {
      for (let j = i + 1; j < particles.length; j++) {
        const dx = particles[i].x - particles[j].x;
        const dy = particles[i].y - particles[j].y;
        const dist = Math.sqrt(dx*dx + dy*dy);
        if (dist < 130) {
          ctx.beginPath();
          ctx.moveTo(particles[i].x, particles[i].y);
          ctx.lineTo(particles[j].x, particles[j].y);
          ctx.strokeStyle = `rgba(41,128,185,${0.12 * (1 - dist/130)})`;
          ctx.lineWidth = 0.6;
          ctx.stroke();
        }
      }
    }

    // Draw particles
    particles.forEach(p => {
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = `hsla(${p.hue},70%,60%,${p.alpha})`;
      ctx.fill();

      p.x += p.vx;
      p.y += p.vy;
      if (p.x < 0) p.x = W;
      if (p.x > W) p.x = 0;
      if (p.y < 0) p.y = H;
      if (p.y > H) p.y = 0;
    });

    requestAnimationFrame(draw);
  }

  resize();
  createParticles();
  draw();
  window.addEventListener('resize', () => { resize(); createParticles(); });
})();


/* ───────────────────────────────────────────────────────────
   NAV  — mobile toggle + scroll highlight
   ─────────────────────────────────────────────────────────── */
document.getElementById('navToggle').addEventListener('click', () => {
  document.querySelector('.nav-links').classList.toggle('open');
});
document.querySelectorAll('.nav-links a').forEach(a => {
  a.addEventListener('click', () => {
    document.querySelector('.nav-links').classList.remove('open');
  });
});


/* ───────────────────────────────────────────────────────────
   BUBBLE CANVAS  — spiral animation (Inspiration section)
   ─────────────────────────────────────────────────────────── */
(function initBubbleCanvas() {
  const canvas = document.getElementById('bubbleCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const cx = W / 2, cy = H / 2;

  let angle = 0;
  let bubbles = [];
  let frame = 0;
  let animId;

  function reset() {
    bubbles = [];
    angle   = 0;
    frame   = 0;
    if (animId) cancelAnimationFrame(animId);
    tick();
  }

  function tick() {
    ctx.fillStyle = 'rgba(10,15,30,0.18)';
    ctx.fillRect(0, 0, W, H);

    // Spawn bubble on the spiral
    if (frame % 3 === 0) {
      const b = 0.18;
      const r = b * angle * 2.5;
      if (r < (W / 2 - 15)) {
        bubbles.push({
          x:     cx + r * Math.cos(angle),
          y:     cy - r * Math.sin(angle),
          r:     3 + Math.random() * 4,
          alpha: 0.8,
          vx:    (Math.random() - 0.5) * 0.3,
          vy:    -(0.6 + Math.random() * 0.5),
          hue:   190 + Math.random() * 30,
        });
      }
      angle += 0.14;
    }

    // Draw spiral guide
    ctx.beginPath();
    for (let a = 0; a <= angle; a += 0.05) {
      const rr = 0.18 * a * 2.5;
      const sx = cx + rr * Math.cos(a);
      const sy = cy - rr * Math.sin(a);
      a === 0 ? ctx.moveTo(sx, sy) : ctx.lineTo(sx, sy);
    }
    ctx.strokeStyle = 'rgba(41,128,185,0.25)';
    ctx.lineWidth = 1;
    ctx.stroke();

    // Update & draw bubbles
    bubbles = bubbles.filter(b => b.alpha > 0.02);
    bubbles.forEach(b => {
      ctx.beginPath();
      ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
      const grad = ctx.createRadialGradient(b.x - b.r*0.3, b.y - b.r*0.3, 0, b.x, b.y, b.r);
      grad.addColorStop(0, `hsla(${b.hue},80%,80%,${b.alpha})`);
      grad.addColorStop(1, `hsla(${b.hue},60%,50%,${b.alpha * 0.3})`);
      ctx.fillStyle = grad;
      ctx.fill();
      ctx.strokeStyle = `hsla(${b.hue},60%,70%,${b.alpha * 0.5})`;
      ctx.lineWidth = 0.5;
      ctx.stroke();

      b.x += b.vx;
      b.y += b.vy;
      b.alpha -= 0.008;
    });

    // Whale emoji at centre
    ctx.font = '28px serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('🐋', cx, cy);

    frame++;
    if (angle > 32) {
      // Auto restart after full spiral
      setTimeout(reset, 1000);
      return;
    }
    animId = requestAnimationFrame(tick);
  }

  canvas.addEventListener('click', reset);
  reset();
})();


/* ───────────────────────────────────────────────────────────
   BEHAVIOUR TAB CANVASES
   ─────────────────────────────────────────────────────────── */

// Tab switching
document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
  });
});

// Code tabs
document.querySelectorAll('.code-tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.code-tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.code-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('ctab-' + btn.dataset.ctab).classList.add('active');
  });
});

// Encircle canvas
(function drawEncircle() {
  const canvas = document.getElementById('encircleCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const cx = W/2, cy = H/2;
  let t = 0;

  function draw() {
    ctx.clearRect(0,0,W,H);
    ctx.fillStyle = '#0d1b2a';
    ctx.fillRect(0,0,W,H);

    // Best position (star)
    const bx = cx, by = cy;

    // Multiple whales encircling
    const whales = [0, 72, 144, 216, 288].map((deg, i) => {
      const baseR = 70 + i * 8;
      const shrink = Math.max(10, baseR - (t % 180) * 0.35);
      const a = (deg + t * 1.5) * Math.PI / 180;
      return { x: cx + shrink * Math.cos(a), y: cy + shrink * Math.sin(a) };
    });

    // Draw shrinking circles
    [120, 95, 70, 50, 30].forEach((r, i) => {
      const alpha = 0.08 + i * 0.03;
      ctx.beginPath();
      ctx.arc(cx, cy, Math.max(5, r - (t % 180) * 0.28), 0, Math.PI*2);
      ctx.strokeStyle = `rgba(41,128,185,${alpha})`;
      ctx.lineWidth = 1;
      ctx.stroke();
    });

    // Lines from whales to best
    whales.forEach(w => {
      ctx.beginPath();
      ctx.moveTo(w.x, w.y);
      ctx.lineTo(bx, by);
      ctx.strokeStyle = 'rgba(41,128,185,0.25)';
      ctx.lineWidth = 1;
      ctx.setLineDash([4,4]);
      ctx.stroke();
      ctx.setLineDash([]);
    });

    // Whales
    whales.forEach(w => {
      ctx.beginPath();
      ctx.arc(w.x, w.y, 7, 0, Math.PI*2);
      ctx.fillStyle = '#2980b9';
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.4)';
      ctx.lineWidth = 1;
      ctx.stroke();
    });

    // Best (gold star)
    ctx.font = '20px serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('⭐', bx, by);

    t++;
    requestAnimationFrame(draw);
  }
  draw();
})();

// Spiral canvas
(function drawSpiral() {
  const canvas = document.getElementById('spiralCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const cx = W/2, cy = H/2;
  let t = 0;
  const PERIOD = 180;

  function draw() {
    ctx.clearRect(0,0,W,H);
    ctx.fillStyle = '#0d1b2a';
    ctx.fillRect(0,0,W,H);

    const prog = (t % PERIOD) / PERIOD;  // 0 → 1
    const b = 1.0;

    // Draw the full logarithmic spiral path
    ctx.beginPath();
    for (let lv = -1; lv <= 1; lv += 0.02) {
      const r = 90 * Math.exp(b * lv);
      const angle = 2 * Math.PI * lv;
      const sx = cx + r * Math.cos(angle);
      const sy = cy + r * Math.sin(angle);
      lv === -1 ? ctx.moveTo(sx, sy) : ctx.lineTo(sx, sy);
    }
    ctx.strokeStyle = 'rgba(26,188,156,0.25)';
    ctx.lineWidth = 1;
    ctx.stroke();

    // Animate whale along spiral
    const lv = -1 + prog * 2;         // -1 → 1
    const r  = 90 * Math.exp(b * lv);
    const angle = 2 * Math.PI * lv;
    const wx = cx + r * Math.cos(angle);
    const wy = cy + r * Math.sin(angle);

    // Trail
    ctx.beginPath();
    for (let i = 0; i < 20; i++) {
      const pp = prog - i * 0.015;
      if (pp < 0) break;
      const ll = -1 + pp * 2;
      const rr = 90 * Math.exp(b * ll);
      const aa = 2 * Math.PI * ll;
      const tx = cx + rr * Math.cos(aa);
      const ty = cy + rr * Math.sin(aa);
      i === 0 ? ctx.moveTo(tx, ty) : ctx.lineTo(tx, ty);
    }
    ctx.strokeStyle = 'rgba(26,188,156,0.6)';
    ctx.lineWidth = 2;
    ctx.stroke();

    // Best position
    ctx.font = '18px serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('⭐', cx, cy);

    // Whale dot
    ctx.beginPath();
    ctx.arc(wx, wy, 8, 0, Math.PI*2);
    ctx.fillStyle = '#1abc9c';
    ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.5)';
    ctx.lineWidth = 1.5;
    ctx.stroke();

    // Line to best
    ctx.beginPath();
    ctx.moveTo(wx, wy);
    ctx.lineTo(cx, cy);
    ctx.strokeStyle = 'rgba(26,188,156,0.3)';
    ctx.lineWidth = 1;
    ctx.setLineDash([4,4]);
    ctx.stroke();
    ctx.setLineDash([]);

    t++;
    requestAnimationFrame(draw);
  }
  draw();
})();

// Random search canvas
(function drawRandom() {
  const canvas = document.getElementById('randomCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  let t = 0;
  const PERIOD = 200;
  const PAD = 30;

  // Fixed random whale positions (for clarity)
  const randWhale   = { x: 220, y: 80  };
  const targetWhale = { x: 80,  y: 200 };

  function draw() {
    ctx.clearRect(0,0,W,H);
    ctx.fillStyle = '#0d1b2a';
    ctx.fillRect(0,0,W,H);

    const prog = (t % PERIOD) / PERIOD;
    const wx = targetWhale.x + (randWhale.x - targetWhale.x) * Math.min(1, prog * 1.6);
    const wy = targetWhale.y + (randWhale.y - targetWhale.y) * Math.min(1, prog * 1.6);

    // Best position (far corner — not being targeted)
    const bestX = 240, bestY = 230;
    ctx.font = '16px serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('⭐', bestX, bestY);

    // Label
    ctx.fillStyle = 'rgba(100,150,200,0.5)';
    ctx.font = '10px Inter, sans-serif';
    ctx.fillText('best (ignored)', bestX, bestY + 18);

    // Dashed line from moving whale to random whale
    ctx.beginPath();
    ctx.moveTo(wx, wy);
    ctx.lineTo(randWhale.x, randWhale.y);
    ctx.strokeStyle = 'rgba(155,89,182,0.5)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([5,5]);
    ctx.stroke();
    ctx.setLineDash([]);

    // Random whale (target)
    ctx.beginPath();
    ctx.arc(randWhale.x, randWhale.y, 9, 0, Math.PI*2);
    ctx.fillStyle = '#9b59b6';
    ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.4)';
    ctx.lineWidth = 1.5;
    ctx.stroke();
    ctx.fillStyle = '#fff';
    ctx.font = 'bold 9px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('R', randWhale.x, randWhale.y);

    // Moving whale
    ctx.beginPath();
    ctx.arc(wx, wy, 8, 0, Math.PI*2);
    ctx.fillStyle = '#2980b9';
    ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.4)';
    ctx.lineWidth = 1.5;
    ctx.stroke();

    // Labels
    ctx.fillStyle = 'rgba(155,89,182,0.8)';
    ctx.font = '10px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('X_rand', randWhale.x, randWhale.y - 18);

    ctx.fillStyle = 'rgba(100,180,255,0.8)';
    ctx.fillText('X_i', wx, wy + 18);

    // "Exploration" label
    ctx.fillStyle = 'rgba(26,188,156,0.6)';
    ctx.font = 'bold 11px Inter, sans-serif';
    ctx.fillText('EXPLORATION', W/2, H - 15);

    t++;
    requestAnimationFrame(draw);
  }
  draw();
})();


/* ───────────────────────────────────────────────────────────
   LIVE DEMO  — WOA simulation in JS
   ─────────────────────────────────────────────────────────── */
(function initDemo() {
  const canvas   = document.getElementById('demoCanvas');
  const convCvs  = document.getElementById('convCanvas');
  if (!canvas || !convCvs) return;

  const ctx    = canvas.getContext('2d');
  const convCtx = convCvs.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const PAD = 20;

  const iterEl  = document.getElementById('iterStat');
  const fitEl   = document.getElementById('fitStat');
  const phaseEl = document.getElementById('phaseStat');
  const whaleSlider = document.getElementById('whaleCount');
  const whaleVal    = document.getElementById('whaleCountVal');
  const speedSel    = document.getElementById('simSpeed');
  const startBtn    = document.getElementById('startBtn');
  const resetBtn    = document.getElementById('resetBtn');

  whaleSlider.addEventListener('input', () => { whaleVal.textContent = whaleSlider.value; });

  // ── Sphere fitness (2-D)
  function sphere(x, y) { return x*x + y*y; }

  // Map [lb,ub] → canvas pixels
  const LB = -5, UB = 5;
  function toPixel(v, axis) {
    const range = UB - LB;
    const pix   = axis === 'x'
      ? PAD + ((v - LB) / range) * (W - 2*PAD)
      : PAD + ((UB - v) / range) * (H - 2*PAD);
    return pix;
  }
  function fromPixel(p, size) { return LB + ((p - PAD) / (size - 2*PAD)) * (UB - LB); }

  // Pre-compute contour gradient image
  let contourImg;
  (function buildContour() {
    const off = document.createElement('canvas');
    off.width = W; off.height = H;
    const oc = off.getContext('2d');
    const id = oc.createImageData(W, H);
    for (let py = 0; py < H; py++) {
      for (let px = 0; px < W; px++) {
        const xv = fromPixel(px, W);
        const yv = fromPixel(H - py + PAD - (H - 2*PAD)/2, H);
        // recalculate properly
        const xr = LB + ((px - PAD) / (W - 2*PAD)) * (UB - LB);
        const yr = UB - ((py - PAD) / (H - 2*PAD)) * (UB - LB);
        const f  = Math.log1p(sphere(xr, yr));
        const norm = Math.min(1, f / Math.log1p((UB-LB)*(UB-LB)*2));
        const idx = (py * W + px) * 4;
        id.data[idx+0] = Math.round(norm * 30 + (1-norm) * 10);
        id.data[idx+1] = Math.round(norm * 60 + (1-norm) * 50);
        id.data[idx+2] = Math.round(norm * 100 + (1-norm) * 50);
        id.data[idx+3] = 255;
      }
    }
    oc.putImageData(id, 0, 0);
    contourImg = off;
  })();

  // ── State
  let whales = [], best = null, bestFit = Infinity;
  let iter = 0, maxIter = 150, running = false;
  let fitHistory = [];
  let simTimer = null;
  let lastPhase = '—';

  function rnd() { return Math.random(); }
  function clamp(v) { return Math.max(LB, Math.min(UB, v)); }

  function initWhales(n) {
    whales = [];
    for (let i = 0; i < n; i++) {
      const x = LB + rnd() * (UB - LB);
      const y = LB + rnd() * (UB - LB);
      whales.push({ x, y, fit: sphere(x, y) });
    }
    best = { ...whales.reduce((a, b) => a.fit < b.fit ? a : b) };
    bestFit = best.fit;
    fitHistory = [bestFit];
    iter = 0;
  }

  function stepWOA() {
    const a = 2.0 - iter * (2.0 / maxIter);
    lastPhase = '';
    let phaseCounts = { encircle: 0, spiral: 0, random: 0 };

    whales.forEach(whale => {
      const r1 = rnd(), r2 = rnd();
      const A = 2 * a * r1 - a;
      const C = 2 * r2;
      const p = rnd();

      let nx, ny;
      if (p < 0.5) {
        if (Math.abs(A) < 1) {
          // Encircle
          const Dx = Math.abs(C * best.x - whale.x);
          const Dy = Math.abs(C * best.y - whale.y);
          nx = best.x - A * Dx;
          ny = best.y - A * Dy;
          phaseCounts.encircle++;
        } else {
          // Random
          const rw = whales[Math.floor(rnd() * whales.length)];
          const Dx = Math.abs(C * rw.x - whale.x);
          const Dy = Math.abs(C * rw.y - whale.y);
          nx = rw.x - A * Dx;
          ny = rw.y - A * Dy;
          phaseCounts.random++;
        }
      } else {
        // Spiral
        const l  = rnd() * 2 - 1;
        const Dpx = Math.abs(best.x - whale.x);
        const Dpy = Math.abs(best.y - whale.y);
        nx = Dpx * Math.exp(l) * Math.cos(2 * Math.PI * l) + best.x;
        ny = Dpy * Math.exp(l) * Math.cos(2 * Math.PI * l) + best.y;
        phaseCounts.spiral++;
      }

      whale.x = clamp(nx);
      whale.y = clamp(ny);
      whale.fit = sphere(whale.x, whale.y);
    });

    // Find new best
    const newBest = whales.reduce((a, b) => a.fit < b.fit ? a : b);
    if (newBest.fit < bestFit) {
      bestFit = newBest.fit;
      best = { ...newBest };
    }
    iter++;
    fitHistory.push(bestFit);

    // Dominant phase label
    const dominant = Object.entries(phaseCounts).reduce((a, b) => a[1] > b[1] ? a : b);
    const labels = { encircle: 'Encircling', spiral: 'Spiral', random: 'Random Search' };
    lastPhase = labels[dominant[0]];
  }

  function drawScene() {
    // Contour background
    if (contourImg) ctx.drawImage(contourImg, 0, 0);

    // Grid lines
    ctx.strokeStyle = 'rgba(255,255,255,0.05)';
    ctx.lineWidth = 0.5;
    for (let v = LB; v <= UB; v++) {
      const px = toPixel(v, 'x'), py = toPixel(v, 'y');
      ctx.beginPath(); ctx.moveTo(px, PAD); ctx.lineTo(px, H-PAD); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(PAD, py); ctx.lineTo(W-PAD, py); ctx.stroke();
    }

    // Axes labels
    ctx.fillStyle = 'rgba(100,150,200,0.5)';
    ctx.font = '10px Inter';
    ctx.textAlign = 'center';
    ctx.fillText('x₁', W/2, H - 4);
    ctx.save(); ctx.translate(10, H/2); ctx.rotate(-Math.PI/2);
    ctx.fillText('x₂', 0, 0); ctx.restore();

    // Global optimum star
    const ox = toPixel(0, 'x'), oy = toPixel(0, 'y');
    ctx.font = '18px serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('⭐', ox, oy);

    // Whales
    whales.forEach(w => {
      const px = toPixel(w.x, 'x'), py = toPixel(w.y, 'y');
      const norm = Math.min(1, Math.log1p(w.fit) / Math.log1p(50));
      const r = Math.round(norm * 100);
      const g = Math.round((1-norm) * 200);
      ctx.beginPath();
      ctx.arc(px, py, 5, 0, Math.PI*2);
      ctx.fillStyle = `rgba(${r},${g},255,0.85)`;
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.3)';
      ctx.lineWidth = 0.8;
      ctx.stroke();
    });

    // Best position (red diamond)
    if (best) {
      const bx = toPixel(best.x, 'x'), by = toPixel(best.y, 'y');
      ctx.save();
      ctx.translate(bx, by);
      ctx.rotate(Math.PI / 4);
      ctx.fillStyle = '#e74c3c';
      ctx.fillRect(-6, -6, 12, 12);
      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 1.5;
      ctx.strokeRect(-6, -6, 12, 12);
      ctx.restore();
    }

    // Overlay text
    if (iter >= maxIter) {
      ctx.fillStyle = 'rgba(0,0,0,0.5)';
      ctx.fillRect(0, 0, W, H);
      ctx.fillStyle = '#1abc9c';
      ctx.font = 'bold 22px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('✓ Converged', W/2, H/2 - 14);
      ctx.fillStyle = '#a9cce3';
      ctx.font = '14px Inter';
      ctx.fillText(`Best fitness: ${bestFit.toExponential(3)}`, W/2, H/2 + 18);
    }
  }

  function drawConvergence() {
    const cW = convCvs.width, cH = convCvs.height;
    convCtx.clearRect(0, 0, cW, cH);
    convCtx.fillStyle = '#0a0f1a';
    convCtx.fillRect(0, 0, cW, cH);

    if (fitHistory.length < 2) return;

    const minF = Math.min(...fitHistory);
    const maxF = Math.max(...fitHistory);
    const range = maxF - minF + 1e-15;
    const pad = 10;

    convCtx.beginPath();
    fitHistory.forEach((f, i) => {
      const px = pad + (i / (maxIter)) * (cW - 2*pad);
      const py = cH - pad - ((f - minF) / range) * (cH - 2*pad);
      i === 0 ? convCtx.moveTo(px, py) : convCtx.lineTo(px, py);
    });
    convCtx.strokeStyle = '#2ecc71';
    convCtx.lineWidth = 2;
    convCtx.stroke();

    // Current point
    const lx = pad + ((fitHistory.length-1) / maxIter) * (cW - 2*pad);
    const ly = cH - pad - ((fitHistory[fitHistory.length-1] - minF) / range) * (cH - 2*pad);
    convCtx.beginPath();
    convCtx.arc(lx, ly, 4, 0, Math.PI*2);
    convCtx.fillStyle = '#e74c3c';
    convCtx.fill();
  }

  function updateStats() {
    iterEl.textContent  = iter;
    fitEl.textContent   = bestFit < 1e-10 ? bestFit.toExponential(2) : bestFit.toFixed(4);
    phaseEl.textContent = lastPhase || (iter === 0 ? 'Idle' : '—');
  }

  function step() {
    if (iter >= maxIter) {
      running = false;
      startBtn.textContent = '▶ Start';
      drawScene();
      drawConvergence();
      updateStats();
      return;
    }
    stepWOA();
    drawScene();
    drawConvergence();
    updateStats();

    const delay = parseInt(speedSel.value);
    simTimer = setTimeout(step, delay);
  }

  startBtn.addEventListener('click', () => {
    if (running) {
      clearTimeout(simTimer);
      running = false;
      startBtn.textContent = '▶ Resume';
    } else {
      if (iter === 0) initWhales(parseInt(whaleSlider.value));
      running = true;
      startBtn.textContent = '⏸ Pause';
      step();
    }
  });

  resetBtn.addEventListener('click', () => {
    clearTimeout(simTimer);
    running = false;
    startBtn.textContent = '▶ Start';
    initWhales(parseInt(whaleSlider.value));
    drawScene();
    drawConvergence();
    updateStats();
  });

  // Initial draw
  initWhales(parseInt(whaleSlider.value));
  drawScene();
  updateStats();
})();
