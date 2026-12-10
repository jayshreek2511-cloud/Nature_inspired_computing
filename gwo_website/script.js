/* ═══════════════════════════════════════════════════════════
   GWO Website — JavaScript
   ═══════════════════════════════════════════════════════════ */

/* ───────────────────────────────────────────────────────────
   HERO CANVAS  — floating wolf-pack dots with connections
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
      const isLeader = Math.random() < 0.08;
      particles.push({
        x:    Math.random() * W,
        y:    Math.random() * H,
        vx:   (Math.random() - 0.5) * 0.5,
        vy:   (Math.random() - 0.5) * 0.5,
        r:    isLeader ? 4 + Math.random() * 2 : 1.5 + Math.random() * 2,
        alpha: 0.3 + Math.random() * 0.5,
        hue:  isLeader ? 30 + Math.random() * 20 : 120 + Math.random() * 40,
        isLeader,
      });
    }
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);

    const grad = ctx.createRadialGradient(W/2, H/2, 0, W/2, H/2, Math.max(W,H)/1.5);
    grad.addColorStop(0, '#0d1b12');
    grad.addColorStop(1, '#050a08');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, W, H);

    for (let i = 0; i < particles.length; i++) {
      for (let j = i + 1; j < particles.length; j++) {
        const dx = particles[i].x - particles[j].x;
        const dy = particles[i].y - particles[j].y;
        const dist = Math.sqrt(dx*dx + dy*dy);
        if (dist < 140) {
          ctx.beginPath();
          ctx.moveTo(particles[i].x, particles[i].y);
          ctx.lineTo(particles[j].x, particles[j].y);
          ctx.strokeStyle = `rgba(39,174,96,${0.1 * (1 - dist/140)})`;
          ctx.lineWidth = 0.5;
          ctx.stroke();
        }
      }
    }

    particles.forEach(p => {
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = `hsla(${p.hue},70%,55%,${p.alpha})`;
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
   NAV  — mobile toggle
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
   PACK CANVAS  — wolves circling prey (Inspiration section)
   ─────────────────────────────────────────────────────────── */
(function initPackCanvas() {
  const canvas = document.getElementById('packCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const cx = W / 2, cy = H / 2;

  let frame = 0;
  let animId;

  const wolves = [
    { angle: 0,          r: 50,  speed: 0.028, color: '#e74c3c', size: 10, label: 'α' },
    { angle: Math.PI*0.6, r: 70,  speed: 0.022, color: '#e67e22', size: 8,  label: 'β' },
    { angle: Math.PI*1.2, r: 65,  speed: 0.025, color: '#f1c40f', size: 8,  label: 'δ' },
    { angle: Math.PI*0.3, r: 115, speed: 0.018, color: '#2ecc71', size: 6,  label: 'ω' },
    { angle: Math.PI*0.9, r: 120, speed: 0.020, color: '#2ecc71', size: 6,  label: 'ω' },
    { angle: Math.PI*1.5, r: 110, speed: 0.019, color: '#2ecc71', size: 6,  label: 'ω' },
    { angle: Math.PI*1.8, r: 125, speed: 0.017, color: '#27ae60', size: 6,  label: 'ω' },
    { angle: Math.PI*0.1, r: 130, speed: 0.016, color: '#27ae60', size: 6,  label: 'ω' },
  ];

  function reset() {
    frame = 0;
    if (animId) cancelAnimationFrame(animId);
    tick();
  }

  function tick() {
    ctx.fillStyle = 'rgba(10,20,15,0.22)';
    ctx.fillRect(0, 0, W, H);

    // Fading ring circles around prey
    [140, 110, 80, 55, 30].forEach((r, i) => {
      const shrink = Math.max(8, r - (frame % 220) * 0.25);
      ctx.beginPath();
      ctx.arc(cx, cy, shrink, 0, Math.PI * 2);
      ctx.strokeStyle = `rgba(39,174,96,${0.06 + i * 0.025})`;
      ctx.lineWidth = 1;
      ctx.stroke();
    });

    // Update & draw wolves
    wolves.forEach(w => {
      w.angle += w.speed;
      const wx = cx + w.r * Math.cos(w.angle);
      const wy = cy + w.r * Math.sin(w.angle);

      // Line to prey centre
      ctx.beginPath();
      ctx.moveTo(wx, wy);
      ctx.lineTo(cx, cy);
      ctx.strokeStyle = `${w.color}22`;
      ctx.lineWidth = 1;
      ctx.setLineDash([3, 4]);
      ctx.stroke();
      ctx.setLineDash([]);

      // Wolf dot
      ctx.beginPath();
      ctx.arc(wx, wy, w.size, 0, Math.PI * 2);
      ctx.fillStyle = w.color;
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.35)';
      ctx.lineWidth = 1;
      ctx.stroke();

      // Label
      ctx.fillStyle = '#fff';
      ctx.font = `bold ${w.size}px Inter, sans-serif`;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(w.label, wx, wy);
    });

    // Prey (gold star emoji)
    ctx.font = '24px serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('🦌', cx, cy);

    frame++;
    animId = requestAnimationFrame(tick);
  }

  canvas.addEventListener('click', reset);
  reset();
})();


/* ───────────────────────────────────────────────────────────
   TAB SWITCHING
   ─────────────────────────────────────────────────────────── */
document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
  });
});

document.querySelectorAll('.code-tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.code-tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.code-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('ctab-' + btn.dataset.ctab).classList.add('active');
  });
});


/* ───────────────────────────────────────────────────────────
   TRACK CANVAS  — wolf moving toward alpha (exploration)
   ─────────────────────────────────────────────────────────── */
(function drawTrack() {
  const canvas = document.getElementById('trackCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  let t = 0;
  const PERIOD = 160;

  // Fixed positions
  const alpha  = { x: 220, y: 80 };
  const beta   = { x: 60,  y: 120 };
  const delta  = { x: 240, y: 220 };
  const start  = { x: 60,  y: 240 };

  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#0d1b2a';
    ctx.fillRect(0, 0, W, H);

    const prog = (t % PERIOD) / PERIOD;
    // Wolf moves toward alpha
    const wx = start.x + (alpha.x - start.x) * Math.min(1, prog * 1.5);
    const wy = start.y + (alpha.y - start.y) * Math.min(1, prog * 1.5);

    // Draw leaders
    [
      { pos: alpha, color: '#e74c3c', label: 'α' },
      { pos: beta,  color: '#e67e22', label: 'β' },
      { pos: delta, color: '#f1c40f', label: 'δ' },
    ].forEach(l => {
      ctx.beginPath();
      ctx.arc(l.pos.x, l.pos.y, 10, 0, Math.PI * 2);
      ctx.fillStyle = l.color;
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.4)';
      ctx.lineWidth = 1.5;
      ctx.stroke();
      ctx.fillStyle = '#fff';
      ctx.font = 'bold 10px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(l.label, l.pos.x, l.pos.y);
    });

    // Dashed line from omega to alpha (active guidance)
    ctx.beginPath();
    ctx.moveTo(wx, wy);
    ctx.lineTo(alpha.x, alpha.y);
    ctx.strokeStyle = 'rgba(231,76,60,0.6)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([5, 5]);
    ctx.stroke();
    ctx.setLineDash([]);

    // Omega wolf
    ctx.beginPath();
    ctx.arc(wx, wy, 8, 0, Math.PI * 2);
    ctx.fillStyle = '#2ecc71';
    ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.4)';
    ctx.lineWidth = 1.5;
    ctx.stroke();
    ctx.fillStyle = '#fff';
    ctx.font = 'bold 8px Inter';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('ω', wx, wy);

    // Label
    ctx.fillStyle = 'rgba(39,174,96,0.6)';
    ctx.font = 'bold 11px Inter';
    ctx.textAlign = 'center';
    ctx.fillText('TRACKING α', W/2, H - 15);

    t++;
    requestAnimationFrame(draw);
  }
  draw();
})();


/* ───────────────────────────────────────────────────────────
   ENCIRCLE CANVAS  — three wolves converging from all sides
   ─────────────────────────────────────────────────────────── */
(function drawEncircle() {
  const canvas = document.getElementById('encircleCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const cx = W / 2, cy = H / 2;
  let t = 0;

  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#0d1b2a';
    ctx.fillRect(0, 0, W, H);

    // Shrinking rings
    [120, 90, 65, 42, 22].forEach((r, i) => {
      const shrink = Math.max(8, r - (t % 180) * 0.32);
      ctx.beginPath();
      ctx.arc(cx, cy, shrink, 0, Math.PI * 2);
      ctx.strokeStyle = `rgba(39,174,96,${0.07 + i * 0.03})`;
      ctx.lineWidth = 1;
      ctx.stroke();
    });

    // Alpha, beta, delta orbiting inward
    const leaders = [
      { baseR: 90, startAngle: 0,            speed: 1.4, color: '#e74c3c', label: 'α' },
      { baseR: 95, startAngle: (2*Math.PI/3), speed: 1.4, color: '#e67e22', label: 'β' },
      { baseR: 85, startAngle: (4*Math.PI/3), speed: 1.4, color: '#f1c40f', label: 'δ' },
    ];

    leaders.forEach(l => {
      const shrink = Math.max(10, l.baseR - (t % 180) * 0.42);
      const a = l.startAngle + (t * l.speed * Math.PI / 180);
      const lx = cx + shrink * Math.cos(a);
      const ly = cy + shrink * Math.sin(a);

      ctx.beginPath();
      ctx.moveTo(lx, ly);
      ctx.lineTo(cx, cy);
      ctx.strokeStyle = `${l.color}33`;
      ctx.lineWidth = 1;
      ctx.setLineDash([4, 4]);
      ctx.stroke();
      ctx.setLineDash([]);

      ctx.beginPath();
      ctx.arc(lx, ly, 9, 0, Math.PI * 2);
      ctx.fillStyle = l.color;
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.4)';
      ctx.lineWidth = 1;
      ctx.stroke();
      ctx.fillStyle = '#fff';
      ctx.font = 'bold 9px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(l.label, lx, ly);
    });

    // Prey at centre
    ctx.font = '20px serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('🦌', cx, cy);

    ctx.fillStyle = 'rgba(39,174,96,0.6)';
    ctx.font = 'bold 11px Inter';
    ctx.textAlign = 'center';
    ctx.fillText('ENCIRCLING', W/2, H - 15);

    t++;
    requestAnimationFrame(draw);
  }
  draw();
})();


/* ───────────────────────────────────────────────────────────
   ATTACK CANVAS  — averaging X1, X2, X3 to new position
   ─────────────────────────────────────────────────────────── */
(function drawAttack() {
  const canvas = document.getElementById('attackCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const cx = W / 2, cy = H / 2;
  let t = 0;
  const PERIOD = 180;

  // Three candidate positions (X1, X2, X3)
  const candidates = [
    { angle: -0.9,  r: 70, color: '#e74c3c', label: 'X₁' },
    { angle:  0.9,  r: 65, color: '#e67e22', label: 'X₂' },
    { angle:  Math.PI, r: 72, color: '#f1c40f', label: 'X₃' },
  ];

  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#0d1b2a';
    ctx.fillRect(0, 0, W, H);

    const prog = (t % PERIOD) / PERIOD; // 0→1

    // Compute average point
    let avgX = 0, avgY = 0;
    candidates.forEach(c => {
      const px = cx + c.r * Math.cos(c.angle);
      const py = cy + c.r * Math.sin(c.angle);
      avgX += px; avgY += py;
    });
    avgX /= 3; avgY /= 3;

    // Omega start (bottom-left area)
    const startX = cx - 100, startY = cy + 90;
    const omegaX = startX + (avgX - startX) * Math.min(1, prog * 1.6);
    const omegaY = startY + (avgY - startY) * Math.min(1, prog * 1.6);

    // Draw candidate dots and lines to average
    candidates.forEach(c => {
      const px = cx + c.r * Math.cos(c.angle);
      const py = cy + c.r * Math.sin(c.angle);

      ctx.beginPath();
      ctx.moveTo(px, py);
      ctx.lineTo(avgX, avgY);
      ctx.strokeStyle = `${c.color}55`;
      ctx.lineWidth = 1;
      ctx.setLineDash([4, 4]);
      ctx.stroke();
      ctx.setLineDash([]);

      ctx.beginPath();
      ctx.arc(px, py, 9, 0, Math.PI * 2);
      ctx.fillStyle = c.color;
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.3)';
      ctx.lineWidth = 1;
      ctx.stroke();
      ctx.fillStyle = '#fff';
      ctx.font = 'bold 8px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(c.label, px, py);
    });

    // Average position marker
    ctx.beginPath();
    ctx.arc(avgX, avgY, 7, 0, Math.PI * 2);
    ctx.fillStyle = '#2ecc71';
    ctx.fill();
    ctx.strokeStyle = '#fff';
    ctx.lineWidth = 1.5;
    ctx.stroke();
    ctx.fillStyle = '#fff';
    ctx.font = '9px Inter';
    ctx.textAlign = 'center';
    ctx.fillText('avg', avgX, avgY + 20);

    // Omega wolf moving to average
    if (prog > 0.05) {
      ctx.beginPath();
      ctx.moveTo(startX, startY);
      ctx.lineTo(omegaX, omegaY);
      ctx.strokeStyle = 'rgba(39,174,96,0.4)';
      ctx.lineWidth = 1.5;
      ctx.stroke();

      ctx.beginPath();
      ctx.arc(omegaX, omegaY, 8, 0, Math.PI * 2);
      ctx.fillStyle = '#27ae60';
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.4)';
      ctx.lineWidth = 1;
      ctx.stroke();
      ctx.fillStyle = '#fff';
      ctx.font = 'bold 8px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('ω', omegaX, omegaY);
    }

    ctx.fillStyle = 'rgba(39,174,96,0.6)';
    ctx.font = 'bold 11px Inter';
    ctx.textAlign = 'center';
    ctx.fillText('AVERAGING → ATTACK', W/2, H - 15);

    t++;
    requestAnimationFrame(draw);
  }
  draw();
})();


/* ───────────────────────────────────────────────────────────
   LIVE DEMO  — GWO simulation in JS
   ─────────────────────────────────────────────────────────── */
(function initDemo() {
  const canvas  = document.getElementById('demoCanvas');
  const convCvs = document.getElementById('convCanvas');
  if (!canvas || !convCvs) return;

  const ctx     = canvas.getContext('2d');
  const convCtx = convCvs.getContext('2d');
  const W = canvas.width, H = canvas.height;
  const PAD = 20;

  const iterEl  = document.getElementById('iterStat');
  const fitEl   = document.getElementById('fitStat');
  const phaseEl = document.getElementById('phaseStat');
  const wolfSlider = document.getElementById('wolfCount');
  const wolfVal    = document.getElementById('wolfCountVal');
  const speedSel   = document.getElementById('simSpeed');
  const startBtn   = document.getElementById('startBtn');
  const resetBtn   = document.getElementById('resetBtn');

  wolfSlider.addEventListener('input', () => { wolfVal.textContent = wolfSlider.value; });

  // ── Sphere fitness (2-D)
  function sphere(x, y) { return x*x + y*y; }

  const LB = -5, UB = 5;
  function toPixel(v, axis) {
    const range = UB - LB;
    return axis === 'x'
      ? PAD + ((v - LB) / range) * (W - 2*PAD)
      : PAD + ((UB - v) / range) * (H - 2*PAD);
  }
  function fromPixelX(p) { return LB + ((p - PAD) / (W - 2*PAD)) * (UB - LB); }
  function fromPixelY(p) { return UB - ((p - PAD) / (H - 2*PAD)) * (UB - LB); }

  // Pre-compute contour gradient
  let contourImg;
  (function buildContour() {
    const off = document.createElement('canvas');
    off.width = W; off.height = H;
    const oc = off.getContext('2d');
    const id = oc.createImageData(W, H);
    for (let py = 0; py < H; py++) {
      for (let px = 0; px < W; px++) {
        const xr = fromPixelX(px);
        const yr = fromPixelY(py);
        const f  = Math.log1p(sphere(xr, yr));
        const norm = Math.min(1, f / Math.log1p((UB-LB)*(UB-LB)*2));
        const idx = (py * W + px) * 4;
        // Green-tinted landscape
        id.data[idx+0] = Math.round(norm * 20  + (1-norm) * 8);
        id.data[idx+1] = Math.round(norm * 80  + (1-norm) * 55);
        id.data[idx+2] = Math.round(norm * 40  + (1-norm) * 20);
        id.data[idx+3] = 255;
      }
    }
    oc.putImageData(id, 0, 0);
    contourImg = off;
  })();

  // ── State
  let wolves = [], alphaPos = null, betaPos = null, deltaPos = null;
  let alphaFit = Infinity;
  let iter = 0, maxIter = 150, running = false;
  let fitHistory = [];
  let simTimer = null;

  function rnd() { return Math.random(); }
  function clamp(v) { return Math.max(LB, Math.min(UB, v)); }

  function initWolves(n) {
    wolves = [];
    for (let i = 0; i < n; i++) {
      wolves.push({
        x: LB + rnd() * (UB - LB),
        y: LB + rnd() * (UB - LB),
      });
    }
    updateLeaders();
    fitHistory = [alphaFit];
    iter = 0;
  }

  function updateLeaders() {
    let aFit = Infinity, bFit = Infinity, dFit = Infinity;
    let aPos = null, bPos = null, dPos = null;
    wolves.forEach(w => {
      const f = sphere(w.x, w.y);
      if (f < aFit) {
        dFit = bFit; dPos = bPos ? { ...bPos } : null;
        bFit = aFit; bPos = aPos ? { ...aPos } : null;
        aFit = f;    aPos = { ...w };
      } else if (f < bFit) {
        dFit = bFit; dPos = bPos ? { ...bPos } : null;
        bFit = f;    bPos = { ...w };
      } else if (f < dFit) {
        dFit = f;    dPos = { ...w };
      }
    });
    alphaPos = aPos; alphaFit = aFit;
    betaPos  = bPos || aPos;
    deltaPos = dPos || bPos || aPos;
  }

  function stepGWO() {
    const a = 2.0 - iter * (2.0 / maxIter);

    wolves.forEach(wolf => {
      // Candidate from alpha
      const A1x = 2*a*rnd()-a, A1y = 2*a*rnd()-a;
      const C1x = 2*rnd(),     C1y = 2*rnd();
      const D1x = Math.abs(C1x * alphaPos.x - wolf.x);
      const D1y = Math.abs(C1y * alphaPos.y - wolf.y);
      const X1x = alphaPos.x - A1x * D1x;
      const X1y = alphaPos.y - A1y * D1y;

      // Candidate from beta
      const A2x = 2*a*rnd()-a, A2y = 2*a*rnd()-a;
      const C2x = 2*rnd(),     C2y = 2*rnd();
      const D2x = Math.abs(C2x * betaPos.x - wolf.x);
      const D2y = Math.abs(C2y * betaPos.y - wolf.y);
      const X2x = betaPos.x - A2x * D2x;
      const X2y = betaPos.y - A2y * D2y;

      // Candidate from delta
      const A3x = 2*a*rnd()-a, A3y = 2*a*rnd()-a;
      const C3x = 2*rnd(),     C3y = 2*rnd();
      const D3x = Math.abs(C3x * deltaPos.x - wolf.x);
      const D3y = Math.abs(C3y * deltaPos.y - wolf.y);
      const X3x = deltaPos.x - A3x * D3x;
      const X3y = deltaPos.y - A3y * D3y;

      // Average
      wolf.x = clamp((X1x + X2x + X3x) / 3);
      wolf.y = clamp((X1y + X2y + X3y) / 3);
    });

    updateLeaders();
    iter++;
    fitHistory.push(alphaFit);
  }

  function drawScene() {
    if (contourImg) ctx.drawImage(contourImg, 0, 0);

    // Grid lines
    ctx.strokeStyle = 'rgba(255,255,255,0.04)';
    ctx.lineWidth = 0.5;
    for (let v = LB; v <= UB; v++) {
      const px = toPixel(v, 'x'), py = toPixel(v, 'y');
      ctx.beginPath(); ctx.moveTo(px, PAD); ctx.lineTo(px, H-PAD); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(PAD, py); ctx.lineTo(W-PAD, py); ctx.stroke();
    }

    // Axes labels
    ctx.fillStyle = 'rgba(100,200,130,0.4)';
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

    // Omega wolves
    wolves.forEach(w => {
      if (!alphaPos || !betaPos || !deltaPos) return;
      const isAlpha = (Math.abs(w.x - alphaPos.x) < 1e-9 && Math.abs(w.y - alphaPos.y) < 1e-9);
      const isBeta  = (Math.abs(w.x - betaPos.x)  < 1e-9 && Math.abs(w.y - betaPos.y)  < 1e-9);
      const isDelta = (Math.abs(w.x - deltaPos.x)  < 1e-9 && Math.abs(w.y - deltaPos.y)  < 1e-9);
      if (isAlpha || isBeta || isDelta) return;

      const px = toPixel(w.x, 'x'), py = toPixel(w.y, 'y');
      const fit = sphere(w.x, w.y);
      const norm = Math.min(1, Math.log1p(fit) / Math.log1p(50));
      ctx.beginPath();
      ctx.arc(px, py, 5, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(46,204,113,${0.7 + 0.3*(1-norm)})`;
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.2)';
      ctx.lineWidth = 0.8;
      ctx.stroke();
    });

    // Delta (yellow triangle)
    if (deltaPos) {
      const dx = toPixel(deltaPos.x, 'x'), dy = toPixel(deltaPos.y, 'y');
      ctx.beginPath();
      ctx.moveTo(dx, dy - 10);
      ctx.lineTo(dx - 8, dy + 7);
      ctx.lineTo(dx + 8, dy + 7);
      ctx.closePath();
      ctx.fillStyle = '#f1c40f';
      ctx.fill();
      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 1.5;
      ctx.stroke();
      ctx.fillStyle = '#000';
      ctx.font = 'bold 8px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('δ', dx, dy);
    }

    // Beta (orange square)
    if (betaPos) {
      const bx = toPixel(betaPos.x, 'x'), by = toPixel(betaPos.y, 'y');
      ctx.fillStyle = '#e67e22';
      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 1.5;
      ctx.fillRect(bx - 8, by - 8, 16, 16);
      ctx.strokeRect(bx - 8, by - 8, 16, 16);
      ctx.fillStyle = '#fff';
      ctx.font = 'bold 9px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('β', bx, by);
    }

    // Alpha (red star)
    if (alphaPos) {
      const ax = toPixel(alphaPos.x, 'x'), ay = toPixel(alphaPos.y, 'y');
      ctx.font = '22px serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      // Glow
      ctx.shadowBlur = 12;
      ctx.shadowColor = '#e74c3c';
      ctx.fillText('★', ax, ay);
      ctx.shadowBlur = 0;
      ctx.fillStyle = '#fff';
      ctx.font = 'bold 8px Inter';
      ctx.fillText('α', ax, ay + 16);
    }

    // Converged overlay
    if (iter >= maxIter) {
      ctx.fillStyle = 'rgba(0,0,0,0.5)';
      ctx.fillRect(0, 0, W, H);
      ctx.fillStyle = '#2ecc71';
      ctx.font = 'bold 22px Inter';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('✓ Converged', W/2, H/2 - 14);
      ctx.fillStyle = '#a9d9b0';
      ctx.font = '14px Inter';
      ctx.fillText(`Alpha fitness: ${alphaFit.toExponential(3)}`, W/2, H/2 + 18);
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
      const px = pad + (i / maxIter) * (cW - 2*pad);
      const py = cH - pad - ((f - minF) / range) * (cH - 2*pad);
      i === 0 ? convCtx.moveTo(px, py) : convCtx.lineTo(px, py);
    });
    convCtx.strokeStyle = '#2ecc71';
    convCtx.lineWidth = 2;
    convCtx.stroke();

    const lx = pad + ((fitHistory.length-1) / maxIter) * (cW - 2*pad);
    const ly = cH - pad - ((fitHistory[fitHistory.length-1] - minF) / range) * (cH - 2*pad);
    convCtx.beginPath();
    convCtx.arc(lx, ly, 4, 0, Math.PI*2);
    convCtx.fillStyle = '#e74c3c';
    convCtx.fill();
  }

  function updateStats() {
    iterEl.textContent  = iter;
    fitEl.textContent   = alphaFit < 1e-10 ? alphaFit.toExponential(2) : alphaFit.toFixed(4);
    const a = 2.0 - iter * (2.0 / maxIter);
    phaseEl.textContent = a > 1.0 ? 'Exploration' : 'Exploitation';
  }

  function step() {
    if (iter >= maxIter) {
      running = false;
      startBtn.textContent = '▶ Start';
      drawScene(); drawConvergence(); updateStats();
      return;
    }
    stepGWO();
    drawScene(); drawConvergence(); updateStats();
    const delay = parseInt(speedSel.value);
    simTimer = setTimeout(step, delay);
  }

  startBtn.addEventListener('click', () => {
    if (running) {
      clearTimeout(simTimer);
      running = false;
      startBtn.textContent = '▶ Resume';
    } else {
      if (iter === 0) initWolves(parseInt(wolfSlider.value));
      running = true;
      startBtn.textContent = '⏸ Pause';
      step();
    }
  });

  resetBtn.addEventListener('click', () => {
    clearTimeout(simTimer);
    running = false;
    startBtn.textContent = '▶ Start';
    initWolves(parseInt(wolfSlider.value));
    drawScene(); drawConvergence(); updateStats();
  });

  // Initial draw
  initWolves(parseInt(wolfSlider.value));
  drawScene();
  updateStats();
})();
