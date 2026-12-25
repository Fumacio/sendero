/* Hito, the mascot: a cairn of warm grey stones with an orange bandana, drawn as SVG in the browser.
   The same shapes as the mascot boards: seeded stones, the faces, pebble hands, things to wear,
   short moves made of frames, the week's pile of stones and the trail where finished weeks stay planted.
   Every picture is plain SVG turned into a data URL and kept, so drawing it again costs nothing. */
window.HITO = (() => {
  const INK = '#16181d', INK2 = '#61656e', ORANGE = '#f2542d', ORANGE_D = '#d63f17', YELLOW = '#ffd166';
  const GREEN = '#169a63', GREEN_D = '#0e7c4d', BLUE = '#2f6db3', BLUE_D = '#1f4f8a', BLUE_L = '#5b8fd0';
  /* fill, light, shade, speck: warm mountain greys */
  const BASE = ['#a39382', '#b8aa9b', '#8c7d6d', '#8a7b6a'];
  const BODY = ['#bdb0a0', '#d0c5b8', '#a59685', '#a19281'];
  const HEAD = ['#ddd3c6', '#eee8e0', '#c4b6a5', '#c3b5a4'];
  const TOPS = [['#b3a593', '#c9bdb0', '#9b8c7a', '#988977'], ['#cbbfb0', '#ddd4c8', '#b2a492', '#ae9f8d'],
    ['#a89a89', '#bdb1a3', '#918371', '#8e806f'], ['#c2b5a5', '#d6ccc0', '#a99a88', '#a69785']];
  const HAND = ['#cdc1b2', '#e2dad0', '#b0a290', '#ae9f8e'];
  const SCARF = '#e9a23b', SCARF_D = '#cf8521', SCARF_S = '#fbf3e6';

  const f = v => { const s = (Math.round(v * 10) / 10).toFixed(1).replace(/\.0$/, ''); return s === '-0' ? '0' : s; };
  const rad = a => a * Math.PI / 180;

  /* Python's random.Random(seed).random(): the stones keep exactly the outlines of the boards */
  function mt(seed) {
    const m = new Uint32Array(624); let i = 1;
    m[0] = 19650218;
    for (let k = 1; k < 624; k++) m[k] = (Math.imul(1812433253, m[k - 1] ^ (m[k - 1] >>> 30)) + k) >>> 0;
    for (let k = 624; k; k--) {
      m[i] = ((m[i] ^ Math.imul(m[i - 1] ^ (m[i - 1] >>> 30), 1664525)) + (seed >>> 0)) >>> 0;
      if (++i >= 624) { m[0] = m[623]; i = 1; }
    }
    for (let k = 623; k; k--) {
      m[i] = ((m[i] ^ Math.imul(m[i - 1] ^ (m[i - 1] >>> 30), 1566083941)) - i) >>> 0;
      if (++i >= 624) { m[0] = m[623]; i = 1; }
    }
    m[0] = 0x80000000;
    let p = 624;
    const next = () => {
      if (p >= 624) {
        for (let k = 0; k < 624; k++) {
          const y = (m[k] & 0x80000000) | (m[(k + 1) % 624] & 0x7fffffff);
          m[k] = m[(k + 397) % 624] ^ (y >>> 1) ^ (y & 1 ? 0x9908b0df : 0);
        }
        p = 0;
      }
      let y = m[p++];
      y ^= y >>> 11; y ^= (y << 7) & 0x9d2c5680; y ^= (y << 15) & 0xefc60000; y ^= y >>> 18;
      return y >>> 0;
    };
    return () => ((next() >>> 5) * 67108864 + (next() >>> 6)) / 9007199254740992;
  }
  const JIT = {};
  const jit = seed => JIT[seed] || (JIT[seed] = (() => { const r = mt(seed); return Array.from({ length: 12 }, () => -.035 + .07 * r()); })());

  function stonePts(cx, cy, w, h, seed, n = 2.7, flat = .9) {
    const J = jit(seed); const pts = [];
    for (let k = 0; k < 12; k++) {
      const t = 2 * Math.PI * k / 12 + .13, c = Math.cos(t), s = Math.sin(t);
      const x = (w / 2) * Math.sign(c) * Math.abs(c) ** (2 / n);
      let y = (h / 2) * Math.sign(s) * Math.abs(s) ** (2 / n);
      if (y > 0) y *= flat;
      const r = 1 + J[k];
      pts.push([cx + x * r, cy + y * r]);
    }
    return pts;
  }
  function smooth(pts, closed = true) {
    const n = pts.length; let d = `M${f(pts[0][0])} ${f(pts[0][1])}`;
    for (let i = 0; i < (closed ? n : n - 1); i++) {
      const p0 = closed || i > 0 ? pts[(i - 1 + n) % n] : pts[0], p1 = pts[i], p2 = pts[(i + 1) % n];
      const p3 = closed || i + 2 < n ? pts[(i + 2) % n] : pts[n - 1];
      d += ` C${f(p1[0] + (p2[0] - p0[0]) / 6)} ${f(p1[1] + (p2[1] - p0[1]) / 6)} ${f(p2[0] - (p3[0] - p1[0]) / 6)} ${f(p2[1] - (p3[1] - p1[1]) / 6)} ${f(p2[0])} ${f(p2[1])}`;
    }
    return d + (closed ? 'Z' : '');
  }
  let docs = 0;
  const doc = () => { const pre = 'h' + (++docs).toString(36) + '_'; let n = 0; return { o: [], cid: () => pre + (++n) }; };

  function stone(D, cx, cy, w, h, seed, tone, thick = 4, specks = [], hi = true, n = 2.7) {
    const [fill, light, shade, speck] = tone;
    const p = smooth(stonePts(cx, cy, w, h, seed, n)), low = smooth(stonePts(cx, cy + thick, w, h, seed, n)), c = D.cid();
    D.o.push(`<path d="${low}" fill="${shade}"/><clipPath id="${c}"><path d="${p}"/></clipPath><path d="${p}" fill="${shade}"/><g clip-path="url(#${c})"><ellipse cx="${f(cx - .07 * w)}" cy="${f(cy - .16 * h)}" rx="${f(.58 * w)}" ry="${f(.6 * h)}" fill="${fill}"/>`);
    for (const [sx, sy, sr] of specks) D.o.push(`<circle cx="${f(cx + sx * w)}" cy="${f(cy + sy * h)}" r="${f(sr)}" fill="${speck}"/>`);
    D.o.push('</g>');
    if (hi) {
      const x = cx - .25 * w, y = cy - .26 * h;
      D.o.push(`<ellipse cx="${f(x)}" cy="${f(y)}" rx="${f(Math.max(Math.min(6, .2 * w), .13 * w))}" ry="${f(Math.max(Math.min(3, .14 * h), .085 * h))}" transform="rotate(-14 ${f(x)} ${f(y)})" fill="${light}"/>`);
    }
    return c;
  }
  const contact = (D, clip, cx, y, w, op = .19, ry = 7) => D.o.push(`<g clip-path="url(#${clip})"><ellipse cx="${f(cx)}" cy="${f(y)}" rx="${f(.47 * w)}" ry="${f(ry)}" fill="${INK}" fill-opacity="${op}"/></g>`);
  function star(x, y, s, color) {
    const k = .2 * s;
    return `<path d="M${f(x)} ${f(y - s)} Q${f(x + k)} ${f(y - k)} ${f(x + s)} ${f(y)} Q${f(x + k)} ${f(y + k)} ${f(x)} ${f(y + s)} Q${f(x - k)} ${f(y + k)} ${f(x - s)} ${f(y)} Q${f(x - k)} ${f(y - k)} ${f(x)} ${f(y - s)}Z" fill="${color}"/>`;
  }
  function arc(cx, cy, r, a0, a1, color = INK2, w = 3) {
    return `<path d="M${f(cx + r * Math.cos(rad(a0)))} ${f(cy + r * Math.sin(rad(a0)))} A${f(r)} ${f(r)} 0 0 1 ${f(cx + r * Math.cos(rad(a1)))} ${f(cy + r * Math.sin(rad(a1)))}" fill="none" stroke="${color}" stroke-width="${f(w)}" stroke-linecap="round"/>`;
  }
  const line = (x0, y0, x1, y1, color = INK2, w = 3, op = 1) => `<path d="M${f(x0)} ${f(y0)} L${f(x1)} ${f(y1)}" stroke="${color}" stroke-width="${f(w)}" stroke-linecap="round"${op === 1 ? '' : ` stroke-opacity="${op}"`}/>`;
  function dust(x, y, s = 1, flip = false) {
    const k = flip ? -1 : 1;
    return [[0, 0, 7], [k * 10, -6, 5.5], [k * 19, -1, 4]].map(([dx, dy, r]) => `<circle cx="${f(x + dx * s)}" cy="${f(y + dy * s)}" r="${f(r * s)}" fill="#d9d1c5"/>`).join('');
  }

  /* ---------- Hito ---------- */
  const TILT = { hola: -3, bien: 0, piensa: 4, animo: -2, racha: -3, duerme: 4, cumbre: 0, ups: 2, mira: -1, decidido: -2 };
  const W_TOP = [84, 72, 62, 52], H_TOP = [27, 24, 22, 20], DX_TOP = [3, -4, 4, -2], R_TOP = [-5, 5, -4, 6], SEED_TOP = [51, 52, 53, 54];
  /* how much higher the stack reaches with 1 to 4 stones on the head */
  const STACK = [0, 0, 20, 38, 54];

  function face(D, mood, hx, ey, look) {
    const o = D.o;
    if (mood === 'bien' || mood === 'cumbre') for (const x of [hx - 23, hx + 23]) o.push(`<path d="M${f(x - 9)} ${f(ey + 3)} Q${f(x)} ${f(ey - 10)} ${f(x + 9)} ${f(ey + 3)}" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`);
    else if (mood === 'duerme') for (const x of [hx - 23, hx + 23]) o.push(`<path d="M${f(x - 9)} ${f(ey - 1)} Q${f(x)} ${f(ey + 7)} ${f(x + 9)} ${f(ey - 1)}" fill="none" stroke="${INK}" stroke-width="4.5" stroke-linecap="round"/>`);
    else {
      const [dx, dy] = look || (mood === 'piensa' ? [3, -4] : [0, 0]);
      const [rx, ry] = mood === 'ups' ? [9.5, 12] : [8.5, 11];
      for (const x of [hx - 23, hx + 23]) o.push(`<ellipse cx="${f(x + dx)}" cy="${f(ey + dy)}" rx="${f(rx)}" ry="${f(ry)}" fill="${INK}"/><circle cx="${f(x + dx - 2.6)}" cy="${f(ey + dy - 4)}" r="3.3" fill="#fff"/><circle cx="${f(x + dx + 2.4)}" cy="${f(ey + dy + 4.5)}" r="1.5" fill="#fff"/>`);
    }
    const worried = [[-32, -19, -15, -25], [15, -25, 32, -19]], firm = [[-33, -25, -15, -19], [15, -19, 33, -25]];
    const brows = { piensa: [[-33, -22, -15, -27], [13, -21, 31, -19]], animo: worried, racha: firm, ups: [[-33, -21, -15, -28], [15, -28, 33, -21]], decidido: firm }[mood] || [];
    for (const [x1, y1, x2, y2] of brows) o.push(`<path d="M${f(hx + x1)} ${f(ey + y1)} L${f(hx + x2)} ${f(ey + y2)}" stroke="${INK}" stroke-width="4.5" stroke-linecap="round"/>`);
    for (const x of [hx - 44, hx + 44]) o.push(`<ellipse cx="${f(x)}" cy="${f(ey + 19)}" rx="11" ry="6.5" fill="${ORANGE}" fill-opacity=".32"/>`);
    const my = ey + 19;
    if (mood === 'bien' || mood === 'cumbre') {
      o.push(`<path d="M${f(hx - 16)} ${f(my - 3)} Q${f(hx)} ${f(my - 3)} ${f(hx + 16)} ${f(my - 3)} Q${f(hx + 14)} ${f(my + 9)} ${f(hx)} ${f(my + 12)} Q${f(hx - 14)} ${f(my + 9)} ${f(hx - 16)} ${f(my - 3)}Z" fill="${INK}"/>`);
      o.push(`<path d="M${f(hx - 9)} ${f(my + 7)} Q${f(hx)} ${f(my + 2)} ${f(hx + 9)} ${f(my + 7)} Q${f(hx)} ${f(my + 12)} ${f(hx - 9)} ${f(my + 7)}Z" fill="#ef7b6a"/>`);
    } else if (mood === 'duerme') o.push(`<ellipse cx="${f(hx)}" cy="${f(my + 1)}" rx="5" ry="6" fill="${INK}"/>`);
    else if (mood === 'ups') o.push(`<ellipse cx="${f(hx)}" cy="${f(my + 2)}" rx="5.5" ry="7" fill="${INK}"/>`);
    else if (mood === 'piensa') o.push(`<path d="M${f(hx - 8)} ${f(my)} Q${f(hx + 2)} ${f(my - 3)} ${f(hx + 11)} ${f(my - 1)}" fill="none" stroke="${INK}" stroke-width="4.5" stroke-linecap="round"/>`);
    else if (mood === 'racha') o.push(`<path d="M${f(hx - 16)} ${f(my - 3)} Q${f(hx)} ${f(my + 10)} ${f(hx + 16)} ${f(my - 3)}" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`);
    else o.push(`<path d="M${f(hx - 12)} ${f(my - 2)} Q${f(hx)} ${f(my + 9)} ${f(hx + 12)} ${f(my - 2)}" fill="none" stroke="${INK}" stroke-width="4.5" stroke-linecap="round"/>`);
  }
  function glasses(D, hx, ey) {
    for (const x of [hx - 23, hx + 23]) D.o.push(`<circle cx="${f(x)}" cy="${f(ey - 1)}" r="17.5" fill="#ffffff" fill-opacity=".22" stroke="${INK}" stroke-width="3.8"/><path d="M${f(x - 11)} ${f(ey - 6)} Q${f(x - 9)} ${f(ey - 12)} ${f(x - 3)} ${f(ey - 13)}" fill="none" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round" stroke-opacity=".85"/>`);
    D.o.push(`<path d="M${f(hx - 6)} ${f(ey - 4)} Q${f(hx)} ${f(ey - 9)} ${f(hx + 6)} ${f(ey - 4)}" fill="none" stroke="${INK}" stroke-width="3.8" stroke-linecap="round"/>`, line(hx - 40, ey - 5, hx - 64, ey - 10, INK, 3.8), line(hx + 40, ey - 5, hx + 64, ey - 10, INK, 3.8));
  }
  function headlamp(D, hx, ey, clip) {
    const glow = D.cid();
    D.o.push(`<radialGradient id="${glow}"><stop offset="0" stop-color="${YELLOW}" stop-opacity=".6"/><stop offset=".45" stop-color="${YELLOW}" stop-opacity=".22"/><stop offset="1" stop-color="${YELLOW}" stop-opacity="0"/></radialGradient><circle cx="${f(hx)}" cy="${f(ey - 29)}" r="30" fill="url(#${glow})"/><g clip-path="url(#${clip})"><path d="M${f(hx - 92)} ${f(ey - 14)} Q${f(hx)} ${f(ey - 40)} ${f(hx + 92)} ${f(ey - 14)}" fill="none" stroke="#454a53" stroke-width="9"/></g><rect x="${f(hx - 16)}" y="${f(ey - 39.5)}" width="32" height="21" rx="7" fill="${ORANGE_D}"/><circle cx="${f(hx)}" cy="${f(ey - 29)}" r="7" fill="${YELLOW}"/><circle cx="${f(hx - 2.2)}" cy="${f(ey - 31.2)}" r="2.2" fill="#ffffff"/>`);
  }
  const phonesBand = (D, hx, ey) => D.o.push(`<path d="M${f(hx - 72)} ${f(ey - 6)} C${f(hx - 82)} ${f(ey - 84)} ${f(hx + 82)} ${f(ey - 84)} ${f(hx + 72)} ${f(ey - 6)}" fill="none" stroke="${BLUE_D}" stroke-width="8" stroke-linecap="round"/>`);
  function phonesCups(D, hx, ey) {
    for (const s of [-1, 1]) {
      const x = hx + s * 76;
      D.o.push(`<rect x="${f(x - 13)}" y="${f(ey - 17)}" width="26" height="42" rx="12" fill="${BLUE}"/><rect x="${f(x - 4.5 - s * 12)}" y="${f(ey - 11)}" width="9" height="30" rx="4.5" fill="${BLUE_D}"/><rect x="${f(x - 2.5 + s * 3)}" y="${f(ey - 10)}" width="5" height="16" rx="2.5" fill="${BLUE_L}"/>`);
    }
  }
  function bandana(D, hx, nb, t, [c1, c2]) {
    const o = D.o, L = hx - 65, R = hx + 68, l2 = f(hx - 30), r2 = f(hx + 30);
    o.push(`<g transform="rotate(${f(t * .5)} ${f(hx)} ${f(nb)})">`);
    o.push(`<path d="M${f(L)} ${f(nb - 12)} C${l2} ${f(nb + 4)} ${r2} ${f(nb + 4)} ${f(R)} ${f(nb - 12)} L${f(R + 1)} ${f(nb + 2)} C${r2} ${f(nb + 18)} ${l2} ${f(nb + 18)} ${f(L + 1)} ${f(nb + 2)} C${f(L - 5)} ${f(nb - 2)} ${f(L - 5)} ${f(nb - 9)} ${f(L)} ${f(nb - 12)}Z" fill="${c1}"/>`);
    o.push(`<path d="M${f(L + 1)} ${f(nb + 2)} C${l2} ${f(nb + 18)} ${r2} ${f(nb + 18)} ${f(R + 1)} ${f(nb + 2)} L${f(R - 1)} ${f(nb + 6)} C${r2} ${f(nb + 22)} ${l2} ${f(nb + 22)} ${f(L + 5)} ${f(nb + 6)} Q${f(L + 1)} ${f(nb + 6)} ${f(L + 1)} ${f(nb + 2)}Z" fill="${c2}"/>`);
    const fx = hx - 4;
    o.push(`<path d="M${f(fx - 26)} ${f(nb + 10)} Q${f(fx)} ${f(nb + 16)} ${f(fx + 26)} ${f(nb + 10)} Q${f(fx + 15)} ${f(nb + 22)} ${f(fx + 4)} ${f(nb + 34)} Q${f(fx)} ${f(nb + 37)} ${f(fx - 4)} ${f(nb + 34)} Q${f(fx - 15)} ${f(nb + 22)} ${f(fx - 26)} ${f(nb + 10)}Z" fill="${c1}"/>`);
    o.push(`<path d="M${f(fx)} ${f(nb + 15)} Q${f(fx + 14)} ${f(nb + 14)} ${f(fx + 26)} ${f(nb + 15)} Q${f(fx + 15)} ${f(nb + 22)} ${f(fx + 4)} ${f(nb + 34)} Q${f(fx + 2)} ${f(nb + 36)} ${f(fx)} ${f(nb + 36)}Z" fill="${c2}"/>`);
    for (const [x, y] of [[fx - 12, nb + 17], [fx + 3, nb + 18], [fx - 5, nb + 26], [fx + 12, nb + 24]]) o.push(`<circle cx="${f(x)}" cy="${f(y)}" r="2.3" fill="#fff" fill-opacity=".9"/>`);
    const kx = R - 6, ky = nb - 2;
    o.push(`<path d="M${f(kx)} ${f(ky - 4)} C${f(kx + 12)} ${f(ky - 14)} ${f(kx + 27)} ${f(ky - 14)} ${f(kx + 38)} ${f(ky - 6)} C${f(kx + 27)} ${f(ky + 1)} ${f(kx + 12)} ${f(ky + 3)} ${f(kx)} ${f(ky + 3)}Z" fill="${c1}"/>`);
    o.push(`<path d="M${f(kx)} ${f(ky + 2)} C${f(kx + 12)} ${f(ky + 8)} ${f(kx + 21)} ${f(ky + 17)} ${f(kx + 23)} ${f(ky + 28)} C${f(kx + 13)} ${f(ky + 21)} ${f(kx + 6)} ${f(ky + 14)} ${f(kx - 2)} ${f(ky + 7)}Z" fill="${c2}"/>`);
    o.push(`<circle cx="${f(kx)}" cy="${f(ky)}" r="7.5" fill="${c2}"/></g>`);
  }
  /* a thick wool scarf in place of the bandana: knit ribs, a striped tail with a fringe */
  function scarf(D, hx, nb, t) {
    const o = D.o, L = hx - 68, R = hx + 70, tx = hx + 30;
    o.push(`<g transform="rotate(${f(t * .5)} ${f(hx)} ${f(nb)})">`);
    o.push(`<path d="M${f(tx + 6)} ${f(nb + 6)} L${f(tx + 30)} ${f(nb + 50)} Q${f(tx + 22)} ${f(nb + 56)} ${f(tx + 12)} ${f(nb + 54)} L${f(tx - 6)} ${f(nb + 10)} Z" fill="${SCARF_D}"/>`);
    const band = `M${f(L)} ${f(nb - 15)} C${f(hx - 30)} ${f(nb + 3)} ${f(hx + 30)} ${f(nb + 3)} ${f(R)} ${f(nb - 15)} C${f(R + 7)} ${f(nb - 9)} ${f(R + 7)} ${f(nb + 3)} ${f(R)} ${f(nb + 9)} C${f(hx + 30)} ${f(nb + 28)} ${f(hx - 30)} ${f(nb + 28)} ${f(L)} ${f(nb + 9)} C${f(L - 7)} ${f(nb + 3)} ${f(L - 7)} ${f(nb - 9)} ${f(L)} ${f(nb - 15)}Z`;
    const c = D.cid();
    o.push(`<clipPath id="${c}"><path d="${band}"/></clipPath><path d="${band}" fill="${SCARF}"/><g clip-path="url(#${c})">`);
    o.push(`<path d="M${f(L - 10)} ${f(nb + 6)} C${f(hx - 30)} ${f(nb + 26)} ${f(hx + 30)} ${f(nb + 26)} ${f(R + 10)} ${f(nb + 6)} L${f(R + 10)} ${f(nb + 40)} L${f(L - 10)} ${f(nb + 40)} Z" fill="${SCARF_D}"/>`);
    for (let k = -6; k <= 6; k++) { const x = hx + k * 11, yt = nb - 15 + 18 * (1 - (k / 6.5) ** 2) - 1; o.push(line(x, yt, x + 1, yt + 22, SCARF_D, 2.2, .55)); }
    o.push('</g>');
    const tail = `M${f(tx - 8)} ${f(nb + 8)} L${f(tx + 14)} ${f(nb + 6)} L${f(tx + 20)} ${f(nb + 58)} L${f(tx - 4)} ${f(nb + 60)} Z`;
    const c2 = D.cid();
    o.push(`<clipPath id="${c2}"><path d="${tail}"/></clipPath><path d="${tail}" fill="${SCARF}"/><g clip-path="url(#${c2})">`);
    for (const yy of [nb + 30, nb + 44]) o.push(`<path d="M${f(tx - 12)} ${f(yy)} L${f(tx + 26)} ${f(yy - 1.5)} L${f(tx + 26)} ${f(yy + 6)} L${f(tx - 12)} ${f(yy + 7.5)} Z" fill="${SCARF_S}"/>`);
    o.push('</g>');
    for (let k = 0; k < 5; k++) { const x = tx - 3 + k * 5.6, y = nb + 59.5 - k * .4; o.push(line(x, y, x + .6, y + 8, SCARF_D, 2.4)); }
    o.push('</g>');
  }
  function hand(D, x, y, rot = 0, w = 33, h = 26, seed = 71) {
    D.o.push(`<g transform="rotate(${f(rot)} ${f(x)} ${f(y)})">`);
    stone(D, x, y, w, h, seed, HAND, 3, [[-.22, .22, 1.3], [.25, .05, 1.1]], true, 2.4);
    D.o.push('</g>');
  }
  /* Hito standing on the ground line G, centred on x=120 */
  function hito(D, o) {
    const { mood = 'hola', stones = 1, G = 258, flag = false, lift = 0, squash = null, lean = 0, look = null, tilt = null, top = null, slip = false, hands = [], acc = [], neck = 'naranja', shadow = true, behind = '', marks = '', A = null } = o;
    /* A: class names of the parts that move, when Hito is drawn for a move (see hitoMove) */
    const out = D.o;
    if (shadow) out.push(`<ellipse${A ? ` class="${A.shadow}"` : ''} cx="120" cy="${f(G + 2)}" rx="${f(A ? 92 : 92 - lift * 1.8)}" ry="${f(A ? 9 : Math.max(4, 9 - lift * .15))}" fill="${INK}" fill-opacity=".1"/>`);
    const tr = [];
    if (!A) {
      if (lift) tr.push(`translate(0 ${f(-lift)})`);
      if (lean) tr.push(`rotate(${f(lean)} 120 ${f(G)})`);
      if (squash) tr.push(`translate(120 ${f(G)}) scale(${f(squash[0])} ${f(squash[1])}) translate(-120 ${f(-G)})`);
      if (mood === 'duerme' && !squash) tr.push(`translate(0 ${f(G)}) scale(1 .97) translate(0 ${f(-G)})`);
    }
    out.push(A ? `<g class="${A.body}">` : tr.length ? `<g transform="${tr.join(' ')}">` : '<g>');
    const bh = 38, yh = 52, ycx = 123, ycy = G - bh - yh / 2 + 4;
    const cb = stone(D, 120, G - bh / 2 - 3, 186, bh, 11, BASE, 4, [[-.32, .1, 2.2], [.28, .18, 1.8], [.38, -.05, 1.5], [-.1, .25, 1.6]], false);
    contact(D, cb, ycx, ycy + yh / 2 + 1, 150);
    const cy = stone(D, ycx, ycy, 150, yh, 23, BODY, 4, [[-.36, .2, 1.8], [.34, .24, 2], [-.22, .32, 1.4]]);
    const t = tilt == null ? (TILT[mood] || 0) : tilt;
    const hh = 98, hx = 119, hb = ycy - yh / 2 + 7, hy = hb - hh / 2;
    contact(D, cy, hx, hb + 2, 152 * .9);
    out.push(A ? `<g class="${A.head}">` : `<g transform="rotate(${f(t)} ${f(hx)} ${f(hb)})">`);
    const ch = stone(D, hx, hy, 152, hh, 37, HEAD, 5, [[-.4, .22, 1.8], [.41, -.12, 1.6], [.36, .3, 2], [-.3, -.33, 1.4]]);
    const ey = hy - 4;
    if (A && A.faces) A.faces.forEach(fc => { if (fc.cls) out.push(`<g class="${fc.cls}">`); face(D, fc.mood, hx, ey, fc.look); if (fc.cls) out.push('</g>'); });
    else face(D, mood, hx, ey, look);
    if (acc.includes('auriculares')) phonesBand(D, hx, ey);
    if (acc.includes('linterna')) headlamp(D, hx, ey, ch);
    if (acc.includes('anteojos')) glasses(D, hx, ey);
    let y = hy - hh / 2 + 5, below = ch, tip = null, topC = null;
    for (let i = 0; i < stones; i++) {
      const w = W_TOP[i], h = H_TOP[i], last = i === stones - 1, moving = last && A && A.top;
      let cx = hx + DX_TOP[i], rot = R_TOP[i], dy = 0, touch = true;
      if (last && slip && !moving) { cx += 24; rot = 18; touch = false; }
      if (last && top && !moving) { cx += top.dx || 0; dy = top.dy || 0; if (top.rot != null) rot = top.rot; touch = !!top.touch; }
      const cyy = y - h / 2 + dy;
      if (touch) {
        if (moving && A.topShade) out.push(`<g class="${A.topShade}">`);
        contact(D, below, cx, y + 1, w);
        if (moving && A.topShade) out.push('</g>');
      }
      if (moving) out.push(`<g class="${A.top}">`);
      out.push(`<g transform="rotate(${f(rot)} ${f(cx)} ${f(cyy)})">`);
      below = stone(D, cx, cyy, w, h, SEED_TOP[i], TOPS[i], 3, [[-.3, .15, 1.4], [.3, .2, 1.3]]);
      out.push('</g>');
      if (moving) { out.push(A.topExtra ? A.topExtra(cx, cyy) : '', '</g>'); topC = [cx, cyy]; }
      tip = [cx, y - h + 1 + dy];
      y -= h - 4;
    }
    if (acc.includes('auriculares')) phonesCups(D, hx, ey);
    out.push('</g>');
    if (neck === 'bufanda') scarf(D, hx, hb, t); else bandana(D, hx, hb, t, neck === 'verde' ? [GREEN, GREEN_D] : [ORANGE, ORANGE_D]);
    if (flag && tip) {
      const [x0, y0] = tip;
      out.push(A && A.flag ? `<g class="${A.flag}">` : '', `<path d="M${f(x0)} ${f(y0 + 2)} L${f(x0)} ${f(y0 - 52)}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`, A && A.cloth ? `<g class="${A.cloth}">` : '', `<path d="M${f(x0 + 1)} ${f(y0 - 52)} C${f(x0 + 14)} ${f(y0 - 58)} ${f(x0 + 24)} ${f(y0 - 46)} ${f(x0 + 40)} ${f(y0 - 48)} C${f(x0 + 30)} ${f(y0 - 36)} ${f(x0 + 16)} ${f(y0 - 32)} ${f(x0 + 1)} ${f(y0 - 30)}Z" fill="${ORANGE}"/><circle cx="${f(x0 + 17)}" cy="${f(y0 - 42)}" r="5" fill="#fff"/><circle cx="${f(x0 + 17)}" cy="${f(y0 - 42)}" r="2" fill="${ORANGE}"/>`, A && A.cloth ? '</g>' : '', A && A.flag ? '</g>' : '');
    }
    if (slip && tip) for (const k of [0, 1]) out.push(`<path d="M${f(tip[0] + 34 + k * 4)} ${f(tip[1] + 2 - k * 9)} q6 -4 12 0" fill="none" stroke="${INK2}" stroke-width="3" stroke-linecap="round"/>`);
    out.push(marks, behind);
    hands.forEach((hd, k) => {
      const ex = hd[3] || {}, c = A && A.hands && A.hands[k];
      if (c) out.push(`<g class="${c}">`);
      hand(D, hd[0], hd[1], hd[2], ex.w || 33, ex.h || 26, ex.seed || 71 + k);
      if (c) out.push('</g>');
    });
    out.push('</g>');
    return { hx, hy, ey, hb, tip, topY: y + 4, G, topC };
  }

  /* ---------- little things around Hito ---------- */
  function sparkList(G, big = false, dx = 0) {
    const pts = [[30, G - 150, 9, ORANGE], [210, G - 170, 11, YELLOW], [220, G - 112, 7, ORANGE], [22, G - 98, 6, YELLOW]];
    if (big) pts.push([52, G - 250, 8, YELLOW], [196, G - 276, 7, ORANGE]);
    return pts.map(([x, y, s, c]) => star(x + dx, y, s, c));
  }
  const sparkles = (G, big = false, dx = 0) => sparkList(G, big, dx).join('');
  const moon = (x, y, r, color = YELLOW) => `<path d="M${f(x + r * .35)} ${f(y - r * .94)} A${f(r)} ${f(r)} 0 1 0 ${f(x + r * .35)} ${f(y + r * .94)} A${f(r * .8)} ${f(r * .8)} 0 0 1 ${f(x + r * .35)} ${f(y - r * .94)}Z" fill="${color}"/>`;
  const note = (x, y, s, color) => `<g transform="translate(${f(x)} ${f(y)}) scale(${f(s)})"><ellipse cx="0" cy="0" rx="6" ry="4.6" transform="rotate(-22)" fill="${color}"/><path d="M5 -1 L5 -24 Q11 -20 15 -14" fill="none" stroke="${color}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>`;
  function bulb(G, up = 0) {
    const x = 198, y = G - 232 - up;
    return `<circle cx="170" cy="${f(G - 192 - up)}" r="4" fill="#fff" stroke="#e5e5e2" stroke-width="2"/><circle cx="181" cy="${f(G - 205 - up)}" r="6.5" fill="#fff" stroke="#e5e5e2" stroke-width="2"/><circle cx="${f(x)}" cy="${f(y)}" r="25" fill="#fff" stroke="#e5e5e2" stroke-width="2"/><g transform="translate(${f(x - 21)} ${f(y - 21)}) scale(1.75)"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9V16h7v-2.1A6 6 0 0 0 12 3z" fill="none" stroke="${ORANGE}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>`;
  }
  const flame = (x, y, s) => `<g transform="translate(${f(x)} ${f(y)}) scale(${f(s)})"><path d="M12 2.5c.8 3.6 5.5 5.6 5.5 11a5.5 5.5 0 0 1-11 0c0-2.6 1.6-4.4 2.6-5.3.1 1.9 1 2.9 2 2.9-.3-3.7-.6-5.6.9-8.6z" fill="${ORANGE}"/><path d="M12 13c.4 1.6 2.3 2.3 2.3 4.3a2.3 2.3 0 0 1-4.6 0c0-1.4 1.2-2.4 2.3-4.3z" fill="${YELLOW}"/></g>`;
  const zzz = (G, up = 0) => [[172, G - 196, 11], [190, G - 220, 14], [210, G - 248, 17]].map(([x, y, s]) => `<path d="M${f(x)} ${f(y - up)} h${f(s)} l-${f(s)} ${f(s)} h${f(s)}" fill="none" stroke="${INK2}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>`).join('');
  const card = G => `<g transform="rotate(9 232 ${f(G - 120)})"><rect x="207" y="${f(G - 152)}" width="52" height="64" rx="8" fill="#ffffff" stroke="#d9d4cc" stroke-width="2"/><rect x="207" y="${f(G - 152)}" width="52" height="13" rx="7" fill="${ORANGE}"/><rect x="207" y="${f(G - 146)}" width="52" height="7" fill="${ORANGE}"/><path d="M216 ${f(G - 125)} h34 M216 ${f(G - 115)} h28 M216 ${f(G - 105)} h32" stroke="#cfc9c0" stroke-width="3.4" stroke-linecap="round"/></g>`;
  const pdots = G => [0, 1, 2].map(k => `<circle cx="${f(266 + k * 11)}" cy="${f(G - 95 - k * 1.5)}" r="${f(3.4 - k * .5)}" fill="${ORANGE}" fill-opacity="${f(1 - k * .25)}"/>`).join('');
  const RH = G => [[21, G - 64, 14], [222, G - 60, -14]];
  const UP = G => [[14, G - 168, 26], [226, G - 170, -26]];

  /* the poses, in Hito's own coordinates (centre x=120, ground G); s is how much higher the stack reaches */
  const POSES = {
    hola: (G) => ({ mood: 'hola', hands: RH(G) }),
    saluda: (G) => ({ mood: 'hola', tilt: -5, hands: [[21, G - 64, 14], [214, G - 156, -24]], marks: arc(214, G - 156, 27, -80, -32) + arc(214, G - 156, 37, -74, -38) + arc(214, G - 156, 27, 148, 196) }),
    senala: (G) => ({ mood: 'mira', look: [5, 0], tilt: 2, hands: [[21, G - 64, 14], [238, G - 92, -6, { w: 40, h: 23 }]], marks: pdots(G) }),
    tarjeta: (G) => ({ mood: 'hola', look: [3, 1], tilt: 3, hands: [[21, G - 64, 14], [214, G - 96, -12]], behind: card(G) }),
    festeja: (G, s) => ({ mood: 'bien', lift: 10, hands: UP(G), over: sparkles(G - 10 - s * .5) }),
    bien: (G) => ({ mood: 'bien', lift: 14, hands: RH(G), over: sparkles(G - 14) }),
    piensa: (G, s) => ({ mood: 'piensa', hands: RH(G), over: bulb(G, s) }),
    animo: (G) => ({ mood: 'animo', slip: true, hands: RH(G) }),
    racha: (G, s) => ({ mood: 'racha', hands: RH(G), over: flame(178, G - 236 - s, 2.6) }),
    duerme: (G, s) => ({ mood: 'duerme', hands: [[26, G - 40, 20], [216, G - 38, -20]], over: zzz(G, s) }),
    mira: (G) => ({ mood: 'mira', look: [0, -6], hands: RH(G) }),
    decidido: (G) => ({ mood: 'decidido', hands: RH(G) }),
    cumbre: (G) => ({ mood: 'cumbre', stones: 4, flag: true, lift: 6, hands: UP(G), over: sparkles(G, true) })
  };
  const LABEL = {
    hola: 'Hito, contento', saluda: 'Hito saludando con una mano de piedra', senala: 'Hito señalando hacia adelante', tarjeta: 'Hito te alcanza una tarjeta de lectura',
    festeja: 'Hito festejando con las dos manos arriba', bien: 'Hito festejando', piensa: 'Hito pensando, con una lamparita en un globo', animo: 'Hito con la piedra de arriba corrida, dando ánimo',
    racha: 'Hito decidido, con la llama de la racha', duerme: 'Hito durmiendo', mira: 'Hito mirando para arriba', decidido: 'Hito decidido', cumbre: 'Hito en la cumbre, con la bandera'
  };

  /* what Hito wears everywhere, chosen in the wardrobe */
  let WEAR = { head: null, neck: 'naranja' };
  const wearOf = o => ({ acc: o.acc || (o.head !== undefined ? (o.head ? [o.head] : []) : (WEAR.head ? [WEAR.head] : [])), neck: o.neck || WEAR.neck || 'naranja' });

  const svgDoc = (vb, w, h, body) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" width="${w}" height="${h}">${body}</svg>`;
  const cache = new Map();
  function memo(key, build) {
    let v = cache.get(key);
    if (!v) { const r = build(); v = { src: 'data:image/svg+xml,' + encodeURIComponent(r.svg), w: r.w, h: r.h }; cache.set(key, v); }
    return v;
  }

  /* one pose: 300 wide, as tall as the stones, the flag and the jump need */
  /* the bubble and the z's float above the head, so they need room as the stack grows */
  const TOPROOM = { piensa: 266, duerme: 256, racha: 244 };
  const roomFor = (stones, flag, lift) => Math.max(270, 240 + STACK[Math.max(1, Math.min(4, stones))] + (flag ? 64 : 0) + (lift || 0));
  function pose(name, o = {}) {
    const st = Math.max(1, Math.min(4, o.stones || (name === 'cumbre' ? 4 : 1)));
    const wr = wearOf(o);
    return memo(['p', name, st, wr.acc.join(','), wr.neck, o.up || ''].join('|'), () => {
      const base0 = (POSES[name] || POSES.hola)(1000, 0);
      const up = o.up || Math.max(roomFor(st, base0.flag, base0.lift), (TOPROOM[name] || 0) + STACK[st]);
      const G = up; const s = STACK[st];
      const P = (POSES[name] || POSES.hola)(G, s);
      const D = doc();
      D.o.push('<g transform="translate(30 0)">');
      hito(D, { ...P, stones: st, G, acc: wr.acc, neck: wr.neck });
      D.o.push(P.over || '', '</g>');
      return { svg: svgDoc(`0 0 300 ${up + 22}`, 300, up + 22, D.o.join('')), w: 300, h: up + 22 };
    });
  }

  /* ---------- moves: one SVG whose parts glide with CSS keyframes ----------
     Each part (body, head, top stone, hands, faces, the flag, the sparkles) keeps its own track of
     [time in ms, values..., easing]. The browser draws every frame in between, so the motion is smooth
     at any refresh rate: a crouch before a jump, a slow rise, a fall that speeds up, a squash on landing. */
  /* how long a scene that idles moves once it comes into view, before it rests: at most 5 seconds, so it never
     keeps moving beside what you read */
  const LIVE = 5000;
  const EO = 'cubic-bezier(.2,.8,.3,1)', EI = 'cubic-bezier(.6,0,.9,.45)', EIO = 'cubic-bezier(.45,0,.3,1)', SPR = 'cubic-bezier(.3,1.55,.5,1)';
  const f3 = v => String(Math.round(v * 1000) / 1000);
  /* turn and stretch around the pivot (px, py), then move the pivot to (x, y): same functions in every key, so they blend */
  const tf = (px, py, x, y, r = 0, sx = 1, sy = 1) => `transform:translate(${f(x)}px,${f(y)}px) rotate(${f(r)}deg) scale(${f3(sx)},${f3(sy)}) translate(${f(-px)}px,${f(-py)}px)`;
  const op = v => `opacity:${f3(v)}`;
  /* loop: for how long (ms) the timeline may repeat; it then rests on its last key, which is also its first */
  function timeline(dur, loop = 0) {
    const rules = []; let n = 0;
    const pc = t => f3(Math.max(0, Math.min(1, t / dur)) * 100) + '%';
    const tl = {
      dur,
      id: () => 'k' + (++n),
      /* keys: [t, css, easing to the next key]; box: turn around the part's own centre */
      add(keys, box = false, c = tl.id()) {
        const ks = keys.slice().sort((x, y) => x[0] - y[0]);
        if (ks[0][0] > 0) ks.unshift([0, ks[0][1]]);
        if (ks[ks.length - 1][0] < dur) ks.push([dur, ks[ks.length - 1][1]]);
        rules.push(`.${c}{animation:${c} ${dur}ms linear ${loop ? Math.max(1, Math.floor(loop / dur)) + ' ' : ''}both${box ? ';transform-box:fill-box;transform-origin:50% 50%' : ''}}@keyframes ${c}{${ks.map(([t, v, e]) => `${pc(t)}{${v};animation-timing-function:${e || EIO}}`).join('')}}`);
        return c;
      },
      css: () => `<style>${rules.join('')}</style>`
    };
    return tl;
  }
  const fade = (tl, svg, pts) => `<g class="${tl.add(pts.map(([t, v, e]) => [t, op(v), e || 'linear']))}">${svg}</g>`;
  /* stars pop in one after another and stay */
  const pops = (tl, list, t0, step = 90) => list.map((s, i) => {
    const t = t0 + i * step;
    return `<g class="${tl.add([[0, 'transform:scale(.01);opacity:0'], [t, 'transform:scale(.01);opacity:0', EO], [t + 220, 'transform:scale(1.25);opacity:1', EIO], [t + 380, 'transform:scale(1);opacity:1']], true)}">${s}</g>`;
  }).join('');
  /* when each face shows: [t, mood, look]; faces cross-fade in 40 ms, quick like a cartoon */
  function faceTracks(seq, X = 40) {
    const idOf = x => x[1] + '|' + (x[2] ? x[2].join(',') : '');
    const ids = [...new Set(seq.map(idOf))];
    return ids.map(id => {
      const [mood, lk] = id.split('|'), pts = [];
      seq.forEach((x, i) => {
        const on = idOf(x) === id;
        if (!i) pts.push([0, on ? 1 : 0]);
        else { const was = idOf(seq[i - 1]) === id; if (was !== on) pts.push([x[0], was ? 1 : 0], [x[0] + X, on ? 1 : 0]); }
      });
      return { mood, look: lk ? lk.split(',').map(Number) : null, pts };
    });
  }
  const HLOW = G => [[18, G - 46, 20], [225, G - 44, -20]], HHIGH = G => [[12, G - 166, 26], [228, G - 168, -26]], HMID = G => [[16, G - 92, 18], [226, G - 92, -18]];
  /* both hands from a list of [t, [left, right], easing] */
  const htr = list => [0, 1].map(k => list.map(([t, set, e]) => [t, set[k][0], set[k][1], set[k][2], e]));
  /* Hito in motion, in his own coordinates. M: G, stones, dur, faces, head, body, top, shade, hands, flag, cloth, over */
  function hitoMove(D, tl, M, wr) {
    const G = M.G, lastOf = a => a[a.length - 1];
    const ft = faceTracks(M.faces);
    const A = {
      body: tl.id(), shadow: tl.id(), head: tl.id(), hands: [tl.id(), tl.id()],
      faces: ft.map(x => ({ mood: x.mood, look: x.look, cls: ft.length > 1 ? tl.id() : '' })),
      top: M.top ? tl.id() : '', topShade: M.shade ? tl.id() : '', flag: M.flag ? tl.id() : '', cloth: M.cloth ? tl.id() : '',
      topExtra: M.topExtra ? (cx, cy) => fade(tl, M.topExtra(cx, cy), M.topExtraPts) : null
    };
    const hands = M.hands.map((tr, k) => { const h = lastOf(tr).slice(1, 4); if (M.handEx && M.handEx[k]) h.push(M.handEx[k]); return h; });
    const fm = lastOf(M.faces);
    const head = M.head || [[0, TILT[fm[1]] || 0]];
    const g = hito(D, { mood: fm[1], look: fm[2], tilt: lastOf(head)[1], stones: M.stones, G, hands, flag: !!M.flag, acc: wr.acc, neck: wr.neck, A });
    tl.add(M.body.map(([t, lift, sx, sy, lean, e]) => [t, tf(120, G, 120, G - lift, lean, sx, sy), e]), false, A.body);
    tl.add(M.body.map(([t, lift, , , , e]) => [t, tf(120, G + 2, 120, G + 2, 0, Math.max(.3, (92 - lift * 1.8) / 92), Math.max(4, 9 - lift * .15) / 9), e]), false, A.shadow);
    tl.add(head.map(([t, r, e]) => [t, tf(g.hx, g.hb, g.hx, g.hb, r), e]), false, A.head);
    M.hands.forEach((tr, k) => { const [x0, y0, r0] = hands[k]; tl.add(tr.map(([t, x, y, r, e]) => [t, tf(x0, y0, x, y, r - r0), e]), false, A.hands[k]); });
    ft.forEach((x, i) => { if (A.faces[i].cls) tl.add(x.pts.map(([t, v]) => [t, op(v), 'linear']), false, A.faces[i].cls); });
    if (M.top && g.topC) { const [cx, cy] = g.topC; tl.add(M.top.map(([t, dx, dy, dr, e]) => [t, tf(cx, cy, cx + dx, cy + dy, dr), e]), false, A.top); }
    if (M.shade) tl.add(M.shade.map(([t, v]) => [t, op(v), 'linear']), false, A.topShade);
    if (M.flag && g.tip) {
      const [x0, y0] = g.tip;
      tl.add(M.flag.map(([t, v, e]) => [t, tf(x0, y0 + 2, x0, y0 + 2, 0, 1, Math.max(.01, v)) + ';' + op(v > .02 ? 1 : 0), e]), false, A.flag);
      if (M.cloth) tl.add(M.cloth.map(([t, r, e]) => [t, tf(x0 + 1, y0 - 41, x0 + 1, y0 - 41, r), e]), false, A.cloth);
    }
    for (const o of M.over || []) D.o.push(o.pop ? pops(tl, o.pop, o.at, o.step) : fade(tl, o.svg, o.pts));
    return g;
  }

  const MOVES = {
    /* a right answer: crouch, a slow rise, a fall that speeds up, a squash on landing; the top stone bounces and settles */
    salta: (G, n) => {
      const s = STACK[n];
      return {
        G, stones: n, dur: 1150, faces: [[0, 'bien']],
        body: [[0, 0, 1, 1, 0, EO], [170, 0, 1.08, .9, 0, EO], [430, 46, .95, 1.06, 0, EI], [610, 0, 1.07, .93, 0, EO], [770, 0, .98, 1.02, 0, EIO], [910, 0, 1.01, .99, 0, EIO], [1060, 0, 1, 1, 0]],
        top: [[0, 0, 0, 0, EO], [170, 0, 2, 0, EO], [430, 0, -4, -3, EI], [610, 0, -2, -2, EO], [700, 0, -14, -8, EI], [820, 0, 0, 2, EO], [900, 0, -3, -1, EI], [970, 0, 0, 0]],
        shade: [[0, 1], [640, 1], [680, 0], [800, 0], [840, 1]],
        hands: htr([[0, RH(G), EO], [170, HLOW(G), EO], [430, HHIGH(G), EI], [610, HMID(G), EIO], [920, RH(G)]]),
        over: [
          { svg: [88, 120, 152].map(x => line(x, G - 30, x, G - 14, '#cfc8bd', 3.4)).join(''), pts: [[0, 0], [280, 0], [360, 1], [520, 1], [600, 0]] },
          { svg: dust(26, G - 4) + dust(214, G - 4, 1, true) + line(92, G - 222 - s, 86, G - 232 - s) + line(150, G - 222 - s, 156, G - 232 - s), pts: [[0, 0], [600, 0], [660, 1], [880, 1], [1040, 0]] },
          { pop: sparkList(G - 4), at: 760 }
        ],
        end: { mood: 'bien', hands: RH(G), over: sparkles(G - 4) }
      };
    },
    /* the end of a lesson: the same jump, then a second hop that ends with both hands up */
    festeja: (G, n) => {
      const s = STACK[n];
      return {
        G, stones: n, dur: 1700, faces: [[0, 'bien']],
        body: [[0, 0, 1, 1, 0, EO], [180, 0, 1.08, .9, 0, EO], [450, 50, .95, 1.06, 0, EI], [640, 0, 1.07, .93, 0, EO], [800, 0, .98, 1.03, 0, EO], [1060, 16, .99, 1.02, 0, EIO], [1320, 10, 1, 1, 0]],
        top: [[0, 0, 0, 0, EO], [180, 0, 2, 0, EO], [450, 0, -5, -3, EI], [640, 0, -2, -2, EO], [730, 0, -14, -8, EI], [860, 0, 0, 2, EO], [950, 0, -3, -1, EI], [1020, 0, 0, 0]],
        shade: [[0, 1], [680, 1], [720, 0], [840, 0], [880, 1]],
        hands: htr([[0, RH(G), EO], [180, HLOW(G), EO], [450, HHIGH(G), EI], [640, HMID(G), EO], [1060, UP(G), EIO], [1320, UP(G)]]),
        over: [
          { svg: [88, 120, 152].map(x => line(x, G - 30, x, G - 14, '#cfc8bd', 3.4)).join(''), pts: [[0, 0], [290, 0], [370, 1], [540, 1], [620, 0]] },
          { svg: dust(26, G - 4) + dust(214, G - 4, 1, true), pts: [[0, 0], [630, 0], [690, 1], [900, 1], [1080, 0]] },
          { pop: sparkList(G - 10 - s * .5), at: 1000 }
        ],
        end: { mood: 'bien', lift: 10, hands: UP(G), over: sparkles(G - 10 - s * .5) }
      };
    },
    /* a miss: surprise, the top stone slides off, Hito reaches for it, pushes it back and it settles with a small wobble */
    tambalea: (G, n) => {
      const s = STACK[n], R = R_TOP[n - 1];
      const reach = [[20, G - 60, 14], [214, G - 176 - s, -30]], push = [[21, G - 64, 14], [178, G - 196 - s, -16]], back = [[21, G - 64, 14], [196, G - 150 - s * .5, -20]];
      return {
        G, stones: n, dur: 1600, faces: [[0, 'ups'], [300, 'animo'], [720, 'decidido']],
        head: [[0, 2, EIO], [300, 0, EIO], [720, -2]],
        body: [[0, 0, 1, 1, 0, EO], [240, 0, 1, 1, -6, EIO], [560, 0, 1, 1, 5, EIO], [880, 0, 1, 1, -1.5, EIO], [1080, 0, 1, 1, .5, EIO], [1240, 0, 1, 1, 0]],
        top: [[0, 0, 0, 0, EO], [240, 12, 2, 10 - R, EIO], [560, 24, 0, 18 - R, EO], [880, 4, 0, -3, EO], [1020, -2, 0, 2, EIO], [1150, 1, 0, -1, EIO], [1270, 0, 0, 0]],
        shade: [[0, 1], [120, 1], [200, 0], [900, 0], [980, 1]],
        hands: htr([[0, RH(G), EO], [240, [[16, G - 74, 18], [222, G - 52, -10]], EIO], [560, reach, EO], [880, push, EIO], [1120, back, EIO], [1420, RH(G)]]),
        over: [
          { svg: arc(120, G - 120, 112, -150, -120) + arc(120, G - 120, 112, -60, -30), pts: [[0, 0], [120, 0], [220, 1], [520, 1], [640, 0]] },
          { svg: line(200, G - 206 - s, 212, G - 208 - s) + line(200, G - 194 - s, 212, G - 192 - s), pts: [[0, 0], [820, 0], [880, 1], [1080, 1], [1200, 0]] }
        ],
        end: { mood: 'decidido', hands: RH(G) }
      };
    },
    /* a level done: a new stone falls from above, lands on the head, bounces once and Hito hops with joy */
    piedra: (G, n) => {
      const s = STACK[n + 1], R = R_TOP[n];
      const catchH = [[14, G - 150, 24], [228, G - 150, -24]], soft = [[16, G - 110, 20], [226, G - 110, -20]], up = [[14, G - 178, 26], [226, G - 180, -26]];
      return {
        G, stones: n + 1, dur: 2000, faces: [[0, 'mira', [0, -6]], [360, 'ups', [0, -6]], [720, 'bien']],
        head: [[0, -1, EIO], [700, 0]],
        body: [[0, 0, 1, 1, 0], [700, 0, 1, 1, 0, EO], [760, 0, 1.06, .93, 0, EO], [920, 0, .99, 1.02, 0, EIO], [1070, 0, 1, 1, 0, EO], [1320, 12, .99, 1.02, 0, EIO], [1570, 8, 1, 1, 0]],
        top: [[0, 0, -175, -8 - R], [150, 0, -175, -8 - R, EI], [700, 0, 0, 0, EO], [810, 0, -12, 3, EI], [920, 0, 0, 0, EO], [990, 0, -3, -1, EI], [1050, 0, 0, 0]],
        shade: [[0, 0], [690, 0], [720, 1], [800, 0], [910, 0], [930, 1]],
        topExtra: (cx, cy) => [-22, 0, 22].map(dx => line(cx + dx, cy - 70, cx + dx, cy - 50, '#cfc8bd', 3.4)).join(''),
        topExtraPts: [[0, 0], [320, 0], [400, 1], [660, 1], [710, 0]],
        hands: htr([[0, RH(G)], [340, RH(G), EO], [620, catchH, EO], [780, soft, EIO], [1070, RH(G), EO], [1340, up]]),
        over: [
          { svg: star(70, G - 194 - s, 7, YELLOW) + star(172, G - 200 - s, 8, ORANGE) + line(62, G - 214 - s, 54, G - 220 - s) + line(178, G - 216 - s, 186, G - 222 - s), pts: [[0, 0], [710, 0], [770, 1], [1170, 1], [1340, 0]] },
          { pop: sparkList(G - 8 - s * .6, true), at: 1370 }
        ],
        end: { mood: 'bien', lift: 8, hands: up, over: sparkles(G - 8 - s * .6, true) }
      };
    },
    /* the last level: a crouch, then the flag rises from the top stone and waves */
    cumbre: (G) => ({
      G, stones: 4, dur: 2200, faces: [[0, 'mira', [0, -6]], [460, 'cumbre']],
      head: [[0, -1, EIO], [460, 0]],
      body: [[0, 0, 1, 1, 0], [250, 0, 1, 1, 0, EO], [460, 0, 1.05, .94, 0, EO], [720, 0, 1, 1, 0, EO], [1000, 10, .99, 1.02, 0, EIO], [1260, 6, 1, 1, 0]],
      hands: htr([[0, RH(G)], [250, RH(G), EO], [460, HMID(G), EIO], [1000, UP(G), EIO], [1260, UP(G)]]),
      flag: [[0, 0], [620, 0, SPR], [1200, 1]],
      cloth: [[0, 0], [1150, 0, EIO], [1350, -7, EIO], [1550, 5, EIO], [1750, -3, EIO], [1950, 0]],
      over: [{ pop: sparkList(G, true), at: 1150 }],
      end: { mood: 'cumbre', flag: true, lift: 6, hands: UP(G), over: sparkles(G, true) }
    }),
    /* hello: the raised hand waves three times */
    saluda: (G) => {
      /* the hand turns around a wrist below it: centre and angle for a swing of d degrees */
      const wave = d => [214 + 34 * Math.sin(rad(d)), G - 156 + 34 * (1 - Math.cos(rad(d))), -24 + d];
      return {
        G, stones: 1, dur: 1900, faces: [[0, 'hola']],
        head: [[0, -3, EIO], [400, -5]],
        body: [[0, 0, 1, 1, 0, EIO], [380, 3, .99, 1.01, 0, EIO], [700, 0, 1, 1, 0]],
        hands: [[[0, 21, G - 64, 14]], [[0, 222, G - 60, -14, EO], [380, ...wave(0), EIO], [600, ...wave(22), EIO], [820, ...wave(-18), EIO], [1040, ...wave(20), EIO], [1260, ...wave(-16), EIO], [1480, ...wave(12), EIO], [1680, ...wave(0)]]],
        over: [{ svg: arc(214, G - 156, 27, -80, -32) + arc(214, G - 156, 37, -74, -38) + arc(214, G - 156, 27, 148, 196), pts: [[0, 0], [420, 0], [540, 1], [1500, 1], [1700, 0]] }],
        end: { mood: 'hola', tilt: -5, hands: [[21, G - 64, 14], [214, G - 156, -24]], marks: arc(214, G - 156, 27, -80, -32) + arc(214, G - 156, 37, -74, -38) + arc(214, G - 156, 27, 148, 196) }
      };
    }
  };
  /* a move: the moving picture, and the still one it ends on (for a second look, or when motion is reduced) */
  function frames(name, o = {}) {
    const n = Math.max(1, Math.min(name === 'piedra' ? 3 : 4, o.stones || 1));
    const wr = wearOf(o);
    const key = ['m', name, n, wr.acc.join(','), wr.neck].join('|');
    const up = name === 'piedra' ? Math.max(300, 172 + STACK[n + 1] + 150) : name === 'cumbre' ? roomFor(4, true, 6) : roomFor(n, false, name === 'salta' || name === 'festeja' ? 50 : 0);
    const M = (MOVES[name] || MOVES.salta)(up, n);
    const vb = `0 0 300 ${up + 22}`, wrap = body => ({ svg: svgDoc(vb, 300, up + 22, body), w: 300, h: up + 22 });
    const still = memo(key + '|end', () => {
      const D = doc();
      D.o.push('<g transform="translate(30 0)">');
      hito(D, { stones: M.stones, G: up, acc: wr.acc, neck: wr.neck, ...M.end });
      D.o.push(M.end.over || '', '</g>');
      return wrap(D.o.join(''));
    });
    const mv = memo(key + '|mv', () => {
      const tl = timeline(M.dur), D = doc();
      D.o.push('<g transform="translate(30 0)">');
      hitoMove(D, tl, M, wr);
      D.o.push('</g>');
      return wrap(tl.css() + D.o.join(''));
    });
    return { src: mv.src, w: mv.w, h: mv.h, still, dur: M.dur };
  }

  /* ---------- the week's pile ---------- */
  const PW = [98, 86, 77, 68, 60, 52, 45], PH = [31, 29, 27, 25, 23, 21, 19], PDX = [0, 3, -3, 4, -2, 3, -1], PR = [0, -3, 4, -3, 4, -4, 3];
  const PTONE = [BASE, BODY, TOPS[0], HEAD, TOPS[2], TOPS[1], TOPS[3]];
  /* the cuña: a small wedge stone that props the pile up for a day without studying */
  function wedge(D, x, y, sx = 1, sy = sx) {
    const pts = [[-22, 9], [20, 9], [16, 3], [-12, -9], [-20, -6]].map(([a, b]) => [x + a * sx, y + b * sy]);
    const p = smooth(pts), low = smooth(pts.map(([a, b]) => [a, b + 3 * sy])), c = D.cid();
    D.o.push(`<path d="${low}" fill="${TOPS[2][2]}"/><clipPath id="${c}"><path d="${p}"/></clipPath><path d="${p}" fill="${TOPS[0][2]}"/><g clip-path="url(#${c})"><ellipse cx="${f(x - 4 * sx)}" cy="${f(y - 3 * sy)}" rx="${f(22 * sx)}" ry="${f(10 * sy)}" fill="${TOPS[0][0]}"/></g><ellipse cx="${f(x - 10 * sx)}" cy="${f(y - 3 * sy)}" rx="${f(6 * sx)}" ry="${f(2.2 * sy)}" transform="rotate(24 ${f(x - 10 * sx)} ${f(y - 3 * sy)})" fill="${TOPS[0][1]}"/>`);
    return c;
  }
  const hOf = (i, kind) => (kind === 'w' ? Math.round(PH[i] * .62) : PH[i]);
  /* where each stone sits: kinds holds 's' for a day studied and 'w' for a day held by a cuña */
  function stack(G, kinds) {
    let y = G - 2; const at = [];
    kinds.forEach((k, i) => { const h = hOf(i, k); at.push({ y, h, cy: y - h / 2 }); y -= h - 4; });
    return { at, y };
  }
  function pile(D, x, G, kinds, o = {}) {
    const { slot = false, wobble = false, shadow = true, seed = 61, slotCls = '', topCls = '' } = o;
    const n = kinds.length;
    if (shadow) D.o.push(`<ellipse cx="${f(x)}" cy="${f(G + 2)}" rx="${f(PW[0] / 2 + 8)}" ry="7" fill="${INK}" fill-opacity=".1"/>`);
    let y = G - 2, below = null, topC = null, topB = null;
    for (let i = 0; i < n; i++) {
      const w = PW[i], h = hOf(i, kinds[i]), moving = wobble && i === n - 1, own = topCls && i === n - 1;
      let cx = x + PDX[i], rot = PR[i];
      if (moving) { cx += 13; rot = 17; }
      const cyy = y - h / 2;
      if (below && !moving && !own) contact(D, below, cx, y + 1, w, .17, 5);
      if (own) D.o.push(`<g class="${topCls}">`);
      D.o.push(`<g transform="rotate(${f(rot)} ${f(cx)} ${f(cyy)})">`);
      below = kinds[i] === 'w' ? wedge(D, cx, cyy - 1, w / 42, h / 21) : stone(D, cx, cyy, w, h, seed + i, PTONE[i], 3, [[-.3, .18, 1.4], [.28, .22, 1.2]], i > 0 || n === 1);
      D.o.push(own ? '</g></g>' : '</g>');
      topC = [cx, cyy]; topB = [cx, y];
      y -= h - 4;
    }
    let slotC = null;
    if (slot && n < 7) {
      const w = PW[n], h = PH[n], cx = x + PDX[n];
      D.o.push(`${slotCls ? `<g class="${slotCls}">` : ''}<path d="${smooth(stonePts(cx, y - h / 2, w, h, seed + n))}" fill="${ORANGE}" fill-opacity=".12" stroke="${ORANGE}" stroke-width="2.6" stroke-dasharray="6 5" stroke-linecap="round"/>${slotCls ? '</g>' : ''}`);
      slotC = [cx, y - h / 2];
    }
    return { top: topC, base: topB, slot: slotC, y, clip: below };
  }
  function fallingStone(D, x, i, cy, rot) {
    D.o.push(`<g transform="rotate(${f(rot)} ${f(x + PDX[i])} ${f(cy)})">`);
    stone(D, x + PDX[i], cy, PW[i], PH[i], 61 + i, PTONE[i], 3, [[-.3, .18, 1.4], [.28, .22, 1.2]], true);
    D.o.push('</g>');
  }

  /* the sparkles over the pile's top stone (its centre, and how many stones there are) */
  const pileStars = (top, n) => { const hw = PW[Math.max(0, n - 1)] / 2; return [star(top[0] - hw + 4, top[1] - 18, 7, YELLOW), star(top[0] + hw - 6, top[1] - 28, 8, ORANGE), star(top[0] + hw + 9, top[1] + 1, 5, YELLOW), star(206, 60, 6, ORANGE)]; };
  /* Hito next to the pile, 340 wide: the scenes of the week card and the day's screen */
  const PG = 232, PX = 262, HS = .74, HG = 258;
  const hitoAt = (D, P, wr) => {
    D.o.push(`<g transform="translate(${f(104 - 120 * HS)} ${f(PG - HG * HS)}) scale(${HS})">`);
    hito(D, { ...P, G: HG, acc: wr.acc, neck: wr.neck });
    D.o.push(P.over || '', '</g>');
  };
  /* a spot of the pile, seen from Hito's own coordinates */
  const toHito = y => (y - (PG - HG * HS)) / HS;
  function pointAt(slotY) {
    const hy = Math.max(HG - 178, Math.min(HG - 36, toHito(slotY)));
    return { hands: [[21, HG - 64, 14], [238, hy, -26 + (hy - (HG - 150)) * .28, { w: 40, h: 23 }]], look: [5, hy < HG - 110 ? -3 : 2] };
  }
  function scene(state, o = {}) {
    const kinds = (o.kinds || []).slice(0, 7); const wr = wearOf(o);
    const key = ['s', state, kinds.join(''), wr.acc.join(','), wr.neck, o.sleep ? 'z' : ''].join('|');
    return memo(key, () => {
      const D = doc(); const n = kinds.length; let extra = '';
      if (state === 'tambalea' && n >= 2) {
        const g = stack(PG, kinds), t = g.at[n - 1];
        hitoAt(D, { mood: 'ups', look: [5, -3], tilt: 3, hands: [[30, HG - 150, 20], [228, HG - 150, -26]] }, wr);
        pile(D, PX, PG, kinds, { wobble: true });
        const ax = PX + PDX[n - 1] + 10, ay = t.cy;
        extra = arc(ax, ay, 46, -162, -132) + arc(ax, ay, 46, -48, -18) + moon(312, 30, 13) + star(30, 22, 5, YELLOW) + star(250, 18, 4, YELLOW);
      } else if (state === 'completa') {
        hitoAt(D, { mood: 'bien', lift: 8, hands: [[14, HG - 170, 26], [226, HG - 172, -26]] }, wr);
        pile(D, PX, PG, kinds);
        extra = star(206, 52, 8, YELLOW) + star(318, 86, 9, ORANGE) + star(316, 150, 6, YELLOW) + star(212, 128, 5, ORANGE);
      } else if (state === 'hecha') {
        hitoAt(D, { mood: 'bien', hands: RH(HG) }, wr);
        const r = pile(D, PX, PG, kinds);
        if (r.top) extra = pileStars(r.top, n).slice(0, 3).join('');
      } else {
        /* today's stone is missing: Hito points at its dashed place, or sleeps next to it */
        const g = stack(PG, kinds); const slotY = g.y - PH[n] / 2;
        if (o.sleep) hitoAt(D, { mood: 'duerme', hands: [[26, HG - 40, 20], [216, HG - 38, -20]], over: zzz(HG) }, wr);
        else { const pa = pointAt(slotY); hitoAt(D, { mood: 'mira', tilt: 2, ...pa }, wr); }
        pile(D, PX, PG, kinds, { slot: n < 7 });
        if (state === 'tambalea') extra = moon(312, 30, 13) + star(30, 22, 5, YELLOW) + star(250, 18, 4, YELLOW);
      }
      D.o.push(extra);
      const y0 = state === 'tambalea' ? 0 : state === 'completa' ? 30 : state === 'hecha' ? 56 : o.sleep ? 34 : 58;
      return { svg: svgDoc(`0 ${y0} 340 ${250 - y0}`, 340, 250 - y0, D.o.join('')), w: 340, h: 250 - y0 };
    });
  }
  /* the week card's scene with a little life: every few seconds Hito hops (today's stone is on), points at the gap
     (it is missing), breathes in his sleep, or tries to hold the wobbling stone; the sparkles twinkle. The still is scene() */
  const twinkle = (tl, list, t0, step = 520) => list.map((s, i) => {
    const t = t0 + i * step;
    return `<g class="${tl.add([[0, 'transform:scale(1);opacity:1'], [t, 'transform:scale(1);opacity:1', EIO], [t + 260, 'transform:scale(.5);opacity:.5', EIO], [t + 560, 'transform:scale(1.18);opacity:1', EIO], [t + 760, 'transform:scale(1);opacity:1']], true)}">${s}</g>`;
  }).join('');
  function sceneLoop(state, o = {}) {
    const kinds = (o.kinds || []).slice(0, 7), n = kinds.length, wr = wearOf(o), still = scene(state, o);
    const key = ['sl', state, kinds.join(''), wr.acc.join(','), wr.neck, o.sleep ? 'z' : ''].join('|');
    const y0 = state === 'tambalea' ? 0 : state === 'completa' ? 30 : state === 'hecha' ? 56 : o.sleep ? 34 : 58;
    const mv = memo(key, () => {
      const G = HG, D = doc(), wob = state === 'tambalea' && n >= 2;
      const dur = wob ? 2600 : 4200, tl = timeline(dur, LIVE);
      const open = () => D.o.push(`<g transform="translate(${f(104 - 120 * HS)} ${f(PG - HG * HS)}) scale(${HS})">`);
      const still2 = (x, y, r) => [[0, x, y, r]];
      let extra = '';
      if (wob) {
        open();
        hitoMove(D, tl, { G, stones: 1, dur, faces: [[0, 'ups', [5, -3]]], head: [[0, 3]],
          body: [[0, 0, 1, 1, 0, EIO], [650, 0, 1, 1, -1.5, EIO], [1300, 0, 1, 1, 1, EIO], [1950, 0, 1, 1, -1.5, EIO], [2600, 0, 1, 1, 0]],
          hands: [still2(30, G - 150, 20), [[0, 228, G - 150, -26, EIO], [650, 234, G - 157, -31, EIO], [1300, 225, G - 146, -23, EIO], [1950, 234, G - 157, -31, EIO], [2600, 228, G - 150, -26]]] }, wr);
        D.o.push('</g>');
        const tc = tl.id(), r = pile(D, PX, PG, kinds, { topCls: tc }), [bx, by] = r.base;
        tl.add([[0, 8, 10], [650, 13, 16], [1300, 6, 7], [1950, 13, 15], [2600, 8, 10]].map(([t, dx, a]) => [t, tf(bx, by, bx + dx, by, a), EIO]), false, tc);
        const ax = PX + PDX[n - 1] + 10, ay = r.top[1];
        extra = arc(ax, ay, 46, -162, -132) + arc(ax, ay, 46, -48, -18) + moon(312, 30, 13) + star(30, 22, 5, YELLOW) + star(250, 18, 4, YELLOW);
      } else if (state === 'completa') {
        open();
        const U = [[14, G - 170, 26], [226, G - 172, -26]];
        hitoMove(D, tl, { G, stones: 1, dur, faces: [[0, 'bien']],
          body: [[0, 8, 1, 1, 0, EIO], [1900, 8, 1, 1, 0, EO], [2080, 4, 1.04, .95, 0, EO], [2320, 18, .98, 1.03, 0, EI], [2560, 6, 1.03, .97, 0, EO], [2760, 8, 1, 1, 0]],
          hands: [[[0, ...U[0], EIO], [2080, 18, G - 160, 22, EO], [2320, 10, G - 178, 30, EI], [2760, ...U[0]]], [[0, ...U[1], EIO], [2080, 222, G - 162, -22, EO], [2320, 230, G - 180, -30, EI], [2760, ...U[1]]]] }, wr);
        D.o.push('</g>');
        pile(D, PX, PG, kinds);
        extra = twinkle(tl, [star(206, 52, 8, YELLOW), star(318, 86, 9, ORANGE), star(316, 150, 6, YELLOW), star(212, 128, 5, ORANGE)], 300, 420);
      } else if (state === 'hecha') {
        open();
        hitoMove(D, tl, { G, stones: 1, dur, faces: [[0, 'bien']],
          body: [[0, 0, 1, 1, 0, EIO], [2300, 0, 1, 1, 0, EO], [2480, 0, 1.05, .94, 0, EO], [2720, 8, .98, 1.03, 0, EI], [2940, 0, 1.04, .96, 0, EO], [3120, 0, .99, 1.01, 0, EIO], [3300, 0, 1, 1, 0]],
          hands: [[[0, 21, G - 64, 14, EIO], [2480, 20, G - 58, 16, EO], [2720, 16, G - 96, 22, EI], [2940, 21, G - 62, 14, EIO], [3300, 21, G - 64, 14]], [[0, 222, G - 60, -14, EIO], [2480, 223, G - 54, -16, EO], [2720, 228, G - 94, -22, EI], [2940, 222, G - 58, -14, EIO], [3300, 222, G - 60, -14]]] }, wr);
        D.o.push('</g>');
        const r = pile(D, PX, PG, kinds);
        if (r.top) extra = twinkle(tl, pileStars(r.top, n).slice(0, 3), 200);
      } else {
        const g = stack(PG, kinds), slotY = g.y - PH[n] / 2;
        open();
        if (o.sleep) {
          hitoMove(D, tl, { G, stones: 1, dur, faces: [[0, 'duerme']], body: [[0, 0, 1, .97, 0, EIO], [2100, 0, 1.012, .953, 0, EIO], [4200, 0, 1, .97, 0]], hands: [still2(26, G - 40, 20), still2(216, G - 38, -20)] }, wr);
          D.o.push(`<g class="${tl.add([[0, 'transform:translate(0px,6px);opacity:0'], [700, 'transform:translate(0px,0px);opacity:1', EO], [3000, 'transform:translate(0px,-12px);opacity:1', 'linear'], [3800, 'transform:translate(0px,-16px);opacity:0'], [4199, 'transform:translate(0px,6px);opacity:0']])}">${zzz(G)}</g>`);
        } else {
          const pa = pointAt(slotY), [px, py, pr, ex] = pa.hands[1];
          hitoMove(D, tl, { G, stones: 1, dur, faces: [[0, 'mira', pa.look]], head: [[0, 2]], handEx: [null, ex],
            body: [[0, 0, 1, 1, 0, EIO], [1800, 0, 1, 1, 0, EIO], [2100, 0, 1, 1, 1.5, EIO], [2600, 0, 1, 1, 0]],
            hands: [still2(...pa.hands[0]), [[0, px, py, pr, EIO], [1800, px, py, pr, EO], [1980, px + 9, py - 2, pr + 5, EIO], [2160, px, py, pr, EO], [2340, px + 9, py - 2, pr + 5, EIO], [2560, px, py, pr]]] }, wr);
        }
        D.o.push('</g>');
        pile(D, PX, PG, kinds, { slot: n < 7, slotCls: n < 7 ? tl.add([[0, op(1)], [1800, op(1), EIO], [2160, op(.4), EIO], [2560, op(1)]]) : '' });
        if (state === 'tambalea') extra = moon(312, 30, 13) + star(30, 22, 5, YELLOW) + star(250, 18, 4, YELLOW);
      }
      D.o.push(extra);
      return { svg: svgDoc(`0 ${y0} 340 ${250 - y0}`, 340, 250 - y0, tl.css() + D.o.join('')), w: 340, h: 250 - y0 };
    });
    return { src: mv.src, w: mv.w, h: mv.h, still };
  }
  /* the day's stone falls into its place: Hito points at the gap, watches it fall, it lands with a bounce and he hops */
  function sceneDrop(o = {}) {
    const kinds = (o.kinds || []).slice(0, 7); const n = kinds.length - 1; const wr = wearOf(o);
    if (n < 0) return [scene('hecha', o)];
    const before = kinds.slice(0, n); const key = ['d', kinds.join(''), wr.acc.join(','), wr.neck].join('|');
    const g0 = stack(PG, before), hN = hOf(n, kinds[n]), restC = g0.y - hN / 2, pa = pointAt(restC), cx = PX + PDX[n];
    const up = [[14, HG - 170, 26], [226, HG - 172, -26]], watch = [[24, HG - 120, 20], [230, HG - 128, -22]];
    const stars = top => pileStars(top, kinds.length);
    const doc340 = body => ({ svg: svgDoc('0 0 340 250', 340, 250, body), w: 340, h: 250 });
    const still = memo(key + '|end', () => {
      const D = doc();
      hitoAt(D, { mood: 'bien', lift: 8, hands: up }, wr);
      const r = pile(D, PX, PG, kinds);
      if (r.top) D.o.push(stars(r.top).join(''));
      return doc340(D.o.join(''));
    });
    const dur = 1800;
    const mv = memo(key + '|mv', () => {
      const tl = timeline(dur), D = doc();
      D.o.push(`<g transform="translate(${f(104 - 120 * HS)} ${f(PG - HG * HS)}) scale(${HS})">`);
      hitoMove(D, tl, {
        G: HG, stones: 1, dur, faces: [[0, 'mira', [5, -6]], [330, 'ups', [5, -4]], [730, 'bien']],
        head: [[0, 2], [730, 2, EIO], [910, 0]],
        body: [[0, 0, 1, 1, 0], [710, 0, 1, 1, 0, EO], [770, 0, 1.05, .95, 0, EO], [930, 0, 1, 1, 0, EO], [1090, 0, 1, 1, 0, EO], [1330, 12, .99, 1.02, 0, EIO], [1550, 8, 1, 1, 0]],
        hands: htr([[0, pa.hands, EIO], [250, pa.hands, EO], [560, watch, EIO], [810, HMID(HG), EO], [1090, HMID(HG), EO], [1340, up]])
      }, wr);
      D.o.push('</g>');
      const sc = tl.id(), cs = tl.id();
      const r = pile(D, PX, PG, before, { slot: true, slotCls: tl.add([[0, op(1)], [670, op(1), 'linear'], [730, op(0)]]) });
      if (r.clip) { D.o.push(`<g class="${cs}">`); contact(D, r.clip, cx, g0.y + 1, PW[n], .17, 5); D.o.push('</g>'); tl.add([[0, op(0)], [700, op(0), 'linear'], [750, op(1)]], false, cs); }
      D.o.push(`<g class="${sc}">`);
      if (kinds[n] === 'w') { D.o.push(`<g transform="rotate(${f(PR[n])} ${f(cx)} ${f(restC)})">`); wedge(D, cx, restC - 1, PW[n] / 42, hN / 21); D.o.push('</g>'); }
      else fallingStone(D, PX, n, restC, PR[n]);
      D.o.push(fade(tl, [-20, 0, 20].map(dx => line(cx + dx, restC - 70, cx + dx, restC - 50, '#cfc8bd', 3)).join(''), [[0, 0], [300, 0], [380, 1], [650, 1], [700, 0]]), '</g>');
      const at = (dy, r2 = 0, sx = 1, sy = 1) => tf(cx, restC, cx, restC + dy, r2, sx, sy);
      tl.add([[0, at(-195, -10)], [150, at(-195, -10), EI], [700, at(0, 0, 1.1, .86), EO], [790, at(-10, 2, .97, 1.03), EI], [890, at(0), EO], [960, at(-2.5, -1), EI], [1020, at(0)]], false, sc);
      D.o.push(fade(tl, dust(PX - PW[0] / 2 - 6, PG - 2, .8) + dust(PX + PW[0] / 2 + 6, PG - 2, .8, true) + line(PX - 30, restC - 20, PX - 38, restC - 28) + line(PX + 30, restC - 20, PX + 38, restC - 28), [[0, 0], [700, 0], [760, 1], [1060, 1], [1260, 0]]));
      D.o.push(pops(tl, stars([cx, restC]), 1210, 100));
      return doc340(tl.css() + D.o.join(''));
    });
    return { src: mv.src, w: 340, h: 250, still, dur };
  }
  const wedgeIcon = () => memo('wedge', () => { const D = doc(); wedge(D, 30, 21, 1); return { svg: svgDoc('0 0 60 40', 60, 40, D.o.join('')), w: 60, h: 40 }; });

  /* ---------- the trail: each finished week stands as a cairn along the path ---------- */
  function cr(pts, n = 24) {
    const out = [];
    for (let i = 0; i < pts.length - 1; i++) {
      const p0 = pts[Math.max(i - 1, 0)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(i + 2, pts.length - 1)];
      for (let k = 0; k < n; k++) {
        const t = k / n, t2 = t * t, t3 = t2 * t;
        out.push([0, 1, 2].map(j => .5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3)));
      }
    }
    out.push([...pts[pts.length - 1]]);
    return out;
  }
  function band(S) {
    const left = [], right = [];
    S.forEach(([x, y, w], i) => {
      const a = S[Math.max(i - 1, 0)], b = S[Math.min(i + 1, S.length - 1)];
      const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
      left.push([x + nx * w / 2, y + ny * w / 2]); right.push([x - nx * w / 2, y - ny * w / 2]);
    });
    return 'M' + [...left, ...right.reverse()].map(([x, y]) => f(x) + ' ' + f(y)).join(' L') + 'Z';
  }
  const ridge = (pts, H, sm = true) => (sm ? smooth(pts, false) : 'M' + pts.map(([x, y]) => f(x) + ' ' + f(y)).join(' L')) + ` L${f(pts[pts.length - 1][0])} ${f(H + 4)} L${f(pts[0][0])} ${f(H + 4)} Z`;
  /* where Hito stands on the trail (his feet, and his size there), and the box his own picture covers, in his units */
  const TH = { x: 1062, y: 290, s: .56 }, TB = [-10, 30, 266, 244];
  /* the raised hand turns around a wrist below it: centre and angle for a swing of d degrees */
  const wave = (G, d) => [214 + 34 * Math.sin(rad(d)), G - 156 + 34 * (1 - Math.cos(rad(d))), -24 + d];
  const waveMarks = G => arc(214, G - 156, 27, -80, -32) + arc(214, G - 156, 37, -74, -38);
  /* Hito on the trail, saying hello: he waves, rests a few seconds, and waves again; the still for reduced motion.
     box: where his picture goes over the panorama, as fractions of its width and height */
  function senderoHito(o = {}) {
    const wr = wearOf(o), G = HG, [bx, by, bw, bh] = TB;
    const key = ['th', wr.acc.join(','), wr.neck].join('|');
    const vb = `${bx} ${by} ${bw} ${bh}`, wrap = body => ({ svg: svgDoc(vb, bw, bh, body), w: bw, h: bh });
    const still = memo(key + '|end', () => {
      const D = doc();
      hito(D, { G, mood: 'hola', tilt: -4, hands: [[16, G - 64, 14], wave(G, 0)], marks: waveMarks(G), acc: wr.acc, neck: wr.neck });
      return wrap(D.o.join(''));
    });
    const mv = memo(key + '|mv', () => {
      const dur = 4600, tl = timeline(dur, LIVE), D = doc(), sw = [[0, 0], [380, 0], [600, 20], [820, -16], [1040, 18], [1260, -14], [1480, 10], [1680, 0]];
      hitoMove(D, tl, {
        G, stones: 1, dur, faces: [[0, 'hola']],
        head: [[0, -4, EIO], [520, -7, EIO], [1700, -4]],
        body: [[0, 0, 1, 1, 0, EIO], [700, 3, .99, 1.01, -1, EIO], [1500, 0, 1, 1, 0]],
        hands: [[[0, 16, G - 64, 14, EIO], [700, 18, G - 70, 18, EIO], [1500, 16, G - 64, 14]], sw.map(([t, d]) => [t, ...wave(G, d), EIO])],
        over: [{ svg: waveMarks(G) + arc(214, G - 156, 27, 148, 196), pts: [[0, 0], [420, 0], [540, 1], [1500, 1], [1720, 0]] }]
      }, wr);
      return wrap(tl.css() + D.o.join(''));
    });
    const T = { w: 1312, h: 300 }, x0 = TH.x - 120 * TH.s + bx * TH.s, y0 = TH.y - HG * TH.s + by * TH.s;
    return { src: mv.src, w: bw, h: bh, still, box: [x0 / T.w, y0 / T.h, bw * TH.s / T.w, bh * TH.s / T.h] };
  }
  const DAY = { sky: '#ffece5', far: '#f7d7c9', far2: '#f2cbbb', mid: '#ece2d6', ground: '#f5efe7', path: '#fffaf5', edge: '#e6dccf', snow: '#ffffff', cloud: '#ffffff', cloudOp: .75 };
  const NIGHT = { sky: '#1a1d2b', far: '#262a3b', far2: '#212534', mid: '#2c3040', ground: '#33363f', path: '#3d4049', edge: '#4a4d57', snow: '#d9dde6', cloud: '#ffffff', cloudOp: .07 };
  function sendero(o = {}) {
    const planted = Math.max(0, o.planted || 0), kinds = (o.kinds || []).slice(0, 7), dark = !!o.dark, wr = wearOf(o);
    const solo = o.hito === false;
    const key = ['t', Math.min(planted, 4), kinds.join(''), dark ? 1 : 0, o.slot ? 1 : 0, solo ? '-' : wr.acc.join(',') + wr.neck].join('|');
    return memo(key, () => {
      const W = 1312, H = 300, C = dark ? NIGHT : DAY, D = doc(), o2 = D.o;
      o2.push(`<rect width="${W}" height="${H}" fill="${C.sky}"/>`);
      if (dark) o2.push(moon(1236, 40, 16, '#f3e3b0') + [[120, 30, 3], [300, 60, 2.5], [520, 26, 3], [700, 64, 2], [860, 30, 3.4], [1010, 52, 2.4], [1290, 70, 2.6], [420, 90, 2], [980, 18, 2]].map(([x, y, s]) => star(x, y, s * 1.6, '#f3e3b0')).join(''));
      const far = [[-20, 156], [60, 118], [130, 140], [210, 104], [300, 134], [390, 112], [470, 138], [560, 106], [650, 130], [740, 100], [830, 128], [930, 96], [1010, 118], [1080, 84], [1148, 44], [1214, 88], [1262, 108], [1340, 96]];
      o2.push(`<path d="${ridge(far, H, false)}" fill="${C.far}"/>`);
      o2.push(`<path d="M1148 44 L1214 88 L1262 108 L1240 146 L1200 170 L1166 178 Z" fill="${C.far2}"/>`);
      o2.push(`<path d="M1148 44 L1178 64 L1166 70 L1156 63 L1146 72 L1135 64 L1121 72 Z" fill="${C.snow}"/>`);
      for (const [cx, cy, s] of [[236, 52, 1], [612, 34, .8], [930, 58, .7]]) o2.push(`<g transform="translate(${f(cx)} ${f(cy)}) scale(${f(s)})" fill="${C.cloud}" fill-opacity="${C.cloudOp}"><rect x="-46" y="-6" width="92" height="16" rx="8"/><circle cx="-14" cy="-6" r="14"/><circle cx="12" cy="-10" r="17"/></g>`);
      const fx = 1148, fy = 44;
      o2.push(`<path d="M${fx} ${fy + 1} L${fx} ${fy - 34}" stroke="${dark ? '#d9dde6' : INK}" stroke-width="3" stroke-linecap="round"/><path d="M${fx + 1} ${fy - 34} C${fx + 10} ${fy - 38} ${fx + 17} ${fy - 30} ${fx + 28} ${fy - 31} C${fx + 21} ${fy - 23} ${fx + 11} ${fy - 20} ${fx + 1} ${fy - 19}Z" fill="${ORANGE}"/><circle cx="${fx + 12}" cy="${fy - 27}" r="3.4" fill="#fff"/>`);
      const mid = [[-30, 186], [90, 168], [230, 182], [380, 164], [520, 180], [660, 166], [800, 182], [930, 170], [1060, 184], [1190, 168], [1340, 178]];
      o2.push(`<path d="${ridge(mid, H)}" fill="${C.mid}"/>`);
      const near = [[-30, 202], [200, 198], [460, 208], [760, 204], [1040, 212], [1340, 204]];
      o2.push(`<path d="${ridge(near, H)}" fill="${C.ground}"/>`);
      const S = cr([[-20, 205, 5], [150, 211, 9], [330, 222, 15], [520, 240, 24], [700, 264, 36], [860, 292, 56], [900, 312, 64]]);
      o2.push(`<path d="${band(S)}" fill="${C.path}" stroke="${C.edge}" stroke-width="2"/>`);
      o2.push(`<path d="${smooth([[1112, 290], [1150, 262], [1170, 222], [1172, 180], [1162, 136], [1152, 96], [1149, 60]], false)}" fill="none" stroke="${ORANGE}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>`);
      for (const [x, y, w, h, sd] of [[40, 226, 14, 7, 91], [402, 236, 12, 6, 92], [598, 270, 16, 8, 93], [770, 236, 12, 6, 94], [1250, 252, 18, 9, 95], [1196, 232, 10, 5, 96]]) stone(D, x, y, w, h, sd, TOPS[sd % 4], 1.5, [], false);
      const atX = x => S.reduce((b, q) => (Math.abs(q[0] - x) < Math.abs(b[0] - x) ? q : b));
      const spots = [[92, .3], [268, .4], [462, .52], [660, .66]].slice(4 - Math.min(planted, 4));
      for (const [x, s] of spots) {
        const [cx, cy, w] = atX(x); const gy = cy - w / 2 - 3;
        o2.push(`<g transform="translate(${f(cx)} ${f(gy)}) scale(${f(s)}) translate(${f(-cx)} ${f(-gy)})">`);
        pile(D, cx, gy, 'sssssss'.split(''), { seed: 61 + Math.trunc(x) % 7 });
        o2.push('</g>');
      }
      const px = 958, py = 286, ps = .62;
      o2.push(`<g transform="translate(${px} ${py}) scale(${ps}) translate(${-px} ${-py})">`);
      pile(D, px, py, kinds, { slot: o.slot !== false && kinds.length < 7 });
      o2.push('</g>');
      if (!solo) {
        o2.push(`<g transform="translate(${f(TH.x - 120 * TH.s)} ${f(TH.y - HG * TH.s)}) scale(${TH.s})">`);
        hito(D, { G: HG, mood: 'hola', tilt: -4, hands: [[16, HG - 64, 14], wave(HG, 0)], marks: waveMarks(HG), acc: wr.acc, neck: wr.neck });
        o2.push('</g>');
      }
      return { svg: svgDoc(`0 0 ${W} ${H}`, W, H, o2.join('')), w: W, h: H };
    });
  }

  /* ---------- HTML ---------- */
  const attr = s => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  /* one picture at a given width; alt '' marks it as decoration */
  const img = (pic, width, alt = '', cls = '') => `<img class="hito${cls ? ' ' + cls : ''}" src="${pic.src}" width="${width}" height="${Math.round(width * pic.h / pic.w)}" alt="${attr(alt)}"${alt ? '' : ' aria-hidden="true"'} draggable="false">`;
  /* a move played once, from the start; without play (a second look, or reduced motion), the still it ends on */
  let plays = 0;
  const calm = () => { try { return matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) { return false; } };
  function play(list, width, alt = '', cls = '', on = true, t = 160) {
    if (!Array.isArray(list)) {
      if (!on || calm()) return img(list.still, width, alt, cls);
      /* a copy with its own mark, so the browser starts the move again instead of reusing a finished one */
      return img({ src: list.src.replace('%3Csvg%20', `%3Csvg%20data-n%3D%22${++plays}%22%20`), w: list.w, h: list.h }, width, alt, cls);
    }
    if (!on || list.length < 2) return img(list[list.length - 1], width, alt, cls);
    const h = Math.round(width * list[0].h / list[0].w);
    return `<span class="hanim${cls ? ' ' + cls : ''}" ${alt ? `role="img" aria-label="${attr(alt)}"` : 'aria-hidden="true"'} style="--t:${t}ms;width:${width}px;height:${h}px">${list.map((p, i) => `<img src="${p.src}" width="${width}" height="${h}" alt="" style="--i:${i}" draggable="false">`).join('')}</span>`;
  }
  /* a picture that moves by itself once it comes into view (wake), then rests. It shows its still until then. visit:
     the same number while you stay on a screen, so drawing it again does not restart the motion; on a new visit it
     waits to be seen again. cls names the picture: one of each on a screen. With reduced motion, always the still */
  const woken = new Map(), lives = new Map();
  const loop = (pic, width, alt = '', cls = '', style = '', visit = 0) => {
    let p = pic.still, tag = '';
    if (!calm()) {
      const src = pic.src.replace('%3Csvg%20', `%3Csvg%20data-v%3D%22${visit}%22%20`);
      if (woken.get(cls) === visit) p = { src, w: pic.w, h: pic.h };
      else { lives.set(cls, [visit, src]); tag = ` data-live="${cls}" data-visit="${visit}"`; }
    }
    return img(p, width, alt, cls).replace('<img ', `<img${tag}${style ? ` style="${style}"` : ''} `);
  };
  /* the picture is in view: it starts moving, and drawing the screen again keeps it so */
  const wake = el => {
    const cls = el.dataset.live, visit = +el.dataset.visit, l = lives.get(cls);
    if (!l || l[0] !== visit) return;
    woken.set(cls, visit); lives.delete(cls);
    el.removeAttribute('data-live'); el.removeAttribute('data-visit'); el.src = l[1];
  };
  const setWear = w => { WEAR = { head: w && w.head || null, neck: w && w.neck || 'naranja' }; };

  return { pose, frames, scene, sceneLoop, sceneDrop, wedge: wedgeIcon, sendero, senderoHito, img, play, loop, wake, setWear, LABEL, stack };
})();
