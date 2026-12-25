window.ART = (() => {
  const rnd = seed => { let s = (seed % 2147483646) + 1; return () => (s = s * 16807 % 2147483647) / 2147483647; };
  const f = n => Math.round(n * 10) / 10;
  // Catmull-Rom through points, as cubic Bezier
  function smooth(p) {
    if (p.length < 2) return '';
    let d = `M${f(p[0][0])},${f(p[0][1])}`;
    for (let i = 0; i < p.length - 1; i++) {
      const a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c;
      d += ` C${f(b[0] + (c[0] - a[0]) / 6)},${f(b[1] + (c[1] - a[1]) / 6)} ${f(c[0] - (e[0] - b[0]) / 6)},${f(c[1] - (e[1] - b[1]) / 6)} ${f(c[0])},${f(c[1])}`;
    }
    return d;
  }
  function wavy(y, amp, r, w = 400, step = 40) {
    const pts = [];
    for (let x = -20; x <= w + 20; x += step) pts.push([x, y + (r() - .5) * amp * 2]);
    return smooth(pts);
  }

  /* The mountain: altitude zones, contour lines, shadow side, the trail and its progress. */
  function mountain({ progress = 0, zones = 4, seed = 7, label = '' } = {}) {
    const r = rnd(seed);
    const peak = [212, 70];
    const shape = 'M-30,410 C40,350 90,300 120,250 C150,200 175,120 212,70 C240,110 262,150 300,205 C335,255 380,320 430,410 Z';
    const bands = [[300, 'var(--l1)'], [222, 'var(--l2)'], [150, 'var(--l3)'], [-10, 'var(--l4)']];
    const zoneFill = bands.map(([y, fill], i) => `<path d="${wavy(y, 6, r)} L430,${i ? bands[i - 1][0] + 12 : 420} L-30,${i ? bands[i - 1][0] + 12 : 420} Z" fill="${fill}"/>`).reverse().join('');
    let contours = '';
    for (let y = 95; y < 400; y += 17) contours += `<path d="${wavy(y, 4, r, 400, 50)}" fill="none" stroke="var(--topo)" stroke-width="1.1"/>`;
    const trail = [[150, 412], [232, 360], [146, 312], [236, 262], [176, 212], [232, 160], [192, 118], [peak[0], peak[1] + 8]];
    const td = smooth(trail);
    const stations = [trail[2], trail[4], trail[6]];
    const tree = i => { const x = 8 + i * 33 + r() * 14, s = .7 + r() * .6, y = 384 + r() * 16; return `<use href="#pine" transform="translate(${f(x)},${f(y)}) scale(${f(s)})"/>`; };
    const trees = Array.from({ length: 13 }, (_, i) => tree(i)).join('');
    return `<svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><clipPath id="mclip${seed}"><path d="${shape}"/></clipPath>
<g id="pine"><path d="M0,-34 L11,-8 L6,-8 L14,8 L-14,8 L-6,-8 L-11,-8 Z" fill="color-mix(in srgb,var(--ok) 70%,var(--ink))"/><rect x="-2" y="8" width="4" height="7" fill="var(--ink)" opacity=".55"/></g></defs>
<rect width="400" height="400" fill="var(--l4)"/>
<path d="M-20,300 C40,240 90,215 130,196 C160,182 185,205 210,190 C250,168 300,150 340,170 C370,186 400,210 430,240 L430,410 L-20,410 Z" fill="var(--l3)" opacity=".45"/>
<g clip-path="url(#mclip${seed})">${zoneFill}${contours}
<path d="M212,70 C228,140 236,230 262,300 C280,350 300,385 320,410 L430,410 C380,320 335,255 300,205 C262,150 240,110 212,70 Z" fill="var(--ink)" opacity=".09"/></g>
<path d="M-30,410 C40,350 90,300 120,250 C150,200 175,120 212,70" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>
<path d="${td}" fill="none" stroke="var(--red)" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round" opacity=".7"/>
<path d="${td}" pathLength="1" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round" stroke-dasharray="${f(Math.min(1, Math.max(0, progress)))} 1.2" class="tprog"/>
${stations.slice(0, Math.max(0, zones - 1)).map((p, i) => `<circle cx="${p[0]}" cy="${p[1]}" r="7" fill="${progress >= (i + 1) / zones ? 'var(--red)' : 'var(--bg)'}" stroke="var(--ink)" stroke-width="2.5"/>`).join('')}
<path d="M${peak[0]},${peak[1] + 4} L${peak[0]},${peak[1] - 34}" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>
<path d="M${peak[0] + 1},${peak[1] - 34} L${peak[0] + 30},${peak[1] - 26} L${peak[0] + 1},${peak[1] - 17} Z" fill="var(--red)"/>
${trees}
${label ? `<text x="${peak[0] + 38}" y="${peak[1] - 20}" font-size="15" font-weight="700" fill="var(--ink)" style="paint-order:stroke;stroke:var(--l4);stroke-width:5px">${window.SD.esc(label)}</text>` : ''}
</svg>`;
  }

  /* Contour lines for one band of the map, in a 0-100 wide space */
  function contours(H, seed) {
    const r = rnd(seed); let s = '';
    const n = Math.max(3, Math.round(H / 90));
    for (let j = 0; j < n; j++) {
      const y0 = (j + .5) * H / n; const pts = [];
      for (let x = -5; x <= 105; x += 11) pts.push([x, y0 + (r() - .5) * 34]);
      s += `<path d="${smooth(pts)}" fill="none" stroke="var(--topo)" stroke-width="1.2" vector-effect="non-scaling-stroke"/>`;
    }
    return s;
  }
  /* trail between nodes, climbing: pts = [[x%, y, solid]] from bottom to top */
  function trail(pts) {
    let s = '';
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1], my = (a[1] + b[1]) / 2;
      const d = `M${f(a[0])},${f(a[1])} C${f(a[0])},${f(my)} ${f(b[0])},${f(my)} ${f(b[0])},${f(b[1])}`;
      s += b[2]
        ? `<path d="${d}" fill="none" stroke="var(--ink)" stroke-width="6" stroke-linecap="round" vector-effect="non-scaling-stroke"/>`
        : `<path d="${d}" fill="none" stroke="var(--ink)" stroke-opacity=".38" stroke-width="3.5" stroke-dasharray="3 10" stroke-linecap="round" vector-effect="non-scaling-stroke"/>`;
    }
    return s;
  }
  const check = (c = 'currentColor', w = 22) => `<svg width="${w}" height="${w}" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="${c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const flagIcon = (c = 'currentColor') => `<svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V3.5" stroke="${c}" stroke-width="2.2" stroke-linecap="round"/><path d="M6.5 4h11l-3 4 3 4h-11z" fill="${c}"/></svg>`;
  const lock = () => `<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2" fill="currentColor"/><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>`;
  const peakMark = () => `<svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 20L9.5 7l4 6.5 2.5-3.5L22 20z" fill="var(--red)"/><path d="M9.5 7l2.2 3.6-2.2 1.4-2-1.2z" fill="var(--bg)"/></svg>`;
  const chev = () => `<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>`;
  const back = () => `<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const close = () => `<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>`;
  const flame = () => `<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 2-5 3-6 0 2 1 3 2 3 0-4-1-6 1-9z" fill="var(--red)"/></svg>`;
  return { mountain, contours, trail, check, flagIcon, lock, peakMark, chev, back, close, flame };
})();
