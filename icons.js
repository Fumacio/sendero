window.IC = (() => {
  const P = {
    home: 'M3 11l9-7 9 7M5 10v10h5v-6h4v6h5V10',
    route: 'M6 21a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM18 8a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM8.5 18.5H15a3.25 3.25 0 0 0 0-6.5H9a3.25 3.25 0 0 1 0-6.5h6.5',
    review: 'M20 12a8 8 0 1 1-2.35-5.65M20 4v5h-5',
    user: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c1-4 4.5-6 8-6s7 2 8 6',
    plus: 'M12 5v14M5 12h14',
    sliders: 'M4 7h8M16 7h4M4 17h3M11 17h9M12 7a2 2 0 1 0 4 0 2 2 0 1 0-4 0M7 17a2 2 0 1 0 4 0 2 2 0 1 0-4 0',
    down: 'M6 9l6 6 6-6',
    right: 'M9 6l6 6-6 6',
    back: 'M15 5l-7 7 7 7',
    close: 'M6 6l12 12M18 6L6 18',
    check: 'M5 12.5l4.5 4.5L19 7.5',
    lock: 'M7.5 11V8a4.5 4.5 0 0 1 9 0v3M5.5 11h13v10h-13z',
    flag: 'M5 21V4M5 4.5h12l-2.5 4 2.5 4H5',
    play: 'M8 5.5v13l10.5-6.5z',
    pause: 'M8.5 5.5v13M15.5 5.5v13',
    stop: 'M6.5 6.5h11v11h-11z',
    audio: 'M4 15v-3a8 8 0 0 1 16 0v3M4 14.5h3.5V20H4zM16.5 14.5H20V20h-3.5z',
    text: 'M3.5 18L8.5 6l5 12M5.5 14h6M14.5 18l3-7 3 7M15.5 16h4',
    book: 'M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5zM5 19.5A1.5 1.5 0 0 0 6.5 21H19',
    clock: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7.5V12l3 2',
    target: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 16.5a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9zM12 12.5a.5.5 0 1 0 0-1',
    cal: 'M4.5 6h15v14h-15zM4.5 10h15M8.5 3.5v4M15.5 3.5v4',
    list: 'M9 6.5h11M9 12h11M9 17.5h11M4.5 6.5h.01M4.5 12h.01M4.5 17.5h.01',
    map: 'M9 4.5L3.5 6.5v13L9 17.5l6 2 5.5-2v-13L15 6.5zM9 4.5v13M15 6.5v13',
    search: 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4-4',
    trash: 'M4.5 7h15M10 11v6M14 11v6M6.5 7l1 13h9l1-13M9.5 7V4h5v3',
    note: 'M4 20h4.5L19 9.5 14.5 5 4 15.5zM13 6.5l4.5 4.5',
    ask: 'M4 5h16v11H9l-5 4zM9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.4M12 14.5h.01',
    spark: 'M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2z',
    bulb: 'M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9V16h7v-2.1A6 6 0 0 0 12 3z',
    chat: 'M4 5h16v11H9l-5 4z',
    lang: 'M3 5h11v8H7l-4 3zM10 15v1.5h7l4 3V9h-4',
    code: 'M8 7.5L3.5 12 8 16.5M16 7.5l4.5 4.5-4.5 4.5M13.5 5l-3 14',
    sigma: 'M18 5H6l6 7-6 7h12',
    sheet: 'M4 4h16v16H4zM4 9h16M4 14.5h16M9.5 4v16',
    flask: 'M9 3h6M10 3v6.5L5 19a1.5 1.5 0 0 0 1.3 2h11.4a1.5 1.5 0 0 0 1.3-2L14 9.5V3M7.5 15h9',
    columns: 'M3 21h18M4.5 10h15M12 3l8 5H4zM6.5 10v8M10 10v8M14 10v8M17.5 10v8',
    chart: 'M4 20V11M10 20V5M16 20v-7M2.5 20h19',
    heart: 'M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.1a4.3 4.3 0 0 1 7.5 2.7C19.5 15.4 12 20 12 20z',
    palette: 'M12 3a9 9 0 1 0 0 18c1.1 0 1.6-.8 1.6-1.5 0-1.1-1-1.4-1-2.4 0-.9.8-1.6 2-1.6H17a4 4 0 0 0 4-4C21 6.9 17 3 12 3zM7.5 12h.01M9.5 7.5h.01M14.5 7.5h.01',
    open: 'M3 5.5h6a3 3 0 0 1 3 3V20a2.2 2.2 0 0 0-2.2-2H3zM21 5.5h-6a3 3 0 0 0-3 3V20a2.2 2.2 0 0 1 2.2-2H21z',
    bars1: 'M4.5 20v-3M9.5 20v-7M14.5 20v-11M19.5 20V5', bars2: 'M4.5 20v-3M9.5 20v-7M14.5 20v-11M19.5 20V5', bars3: 'M4.5 20v-3M9.5 20v-7M14.5 20v-11M19.5 20V5', bars4: 'M4.5 20v-3M9.5 20v-7M14.5 20v-11M19.5 20V5',
    eye: 'M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
    eyeoff: 'M4 4l16 16M10.6 6.1A9.6 9.6 0 0 1 12 6c6 0 9.5 6 9.5 6a17.6 17.6 0 0 1-2.9 3.6M6.5 7.6C4 9.2 2.5 12 2.5 12s3.5 6 9.5 6a9.3 9.3 0 0 0 4.4-1.1M9.9 9.9a3 3 0 0 0 4.2 4.2',
    mail: 'M3.5 6h17v12h-17zM4 6.5l8 6.5 8-6.5',
    copy: 'M8 8h11v12H8zM5 16V4h11',
    keyboard: 'M3 7h18v10H3zM7 11h.01M11 11h.01M15 11h.01M8 14.5h8',
    sort: 'M7 4.5v15M3.5 16L7 19.5l3.5-3.5M13.5 6.5h7M13.5 12h5M13.5 17.5h3',
    link: 'M10 14a4.2 4.2 0 0 0 6 0l3-3a4.2 4.2 0 0 0-6-6l-1 1M14 10a4.2 4.2 0 0 0-6 0l-3 3a4.2 4.2 0 0 0 6 6l1-1',
    medal: 'M8.5 3l2.6 6.2M15.5 3l-2.6 6.2M12 21.5a6.2 6.2 0 1 0 0-12.4 6.2 6.2 0 0 0 0 12.4zM12 18a2.6 2.6 0 1 0 0-5.2 2.6 2.6 0 0 0 0 5.2z',
    bell: 'M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15zM10 21.2h4',
    dl: 'M12 3.5v11.5M7.5 10.5L12 15l4.5-4.5M5 20h14'
  };
  const FILL = { play: 1, stop: 1 };
  function ic(name, size = 22, sw = 2) {
    const d = P[name] || P.spark;
    if (name.startsWith('bars')) {
      const n = +name.slice(4); const segs = d.split('M').filter(Boolean);
      return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke-linecap="round" stroke-width="3">${segs.map((s, i) => `<path d="M${s}" stroke="currentColor" opacity="${i < n ? 1 : .25}"/>`).join('')}</svg>`;
    }
    return FILL[name]
      ? `<svg width="${size}" height="${size}" viewBox="0 0 24 24" aria-hidden="true"><path d="${d}" fill="currentColor" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>`
      : `<svg width="${size}" height="${size}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg>`;
  }
  const flame = (size = 20) => `<svg width="${size}" height="${size}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5c.8 3.6 5.5 5.6 5.5 11a5.5 5.5 0 0 1-11 0c0-2.6 1.6-4.4 2.6-5.3.1 1.9 1 2.9 2 2.9-.3-3.7-.6-5.6.9-8.6z" fill="var(--brand)"/><path d="M12 13c.4 1.6 2.3 2.3 2.3 4.3a2.3 2.3 0 0 1-4.6 0c0-1.4 1.2-2.4 2.3-4.3z" fill="#ffd166"/></svg>`;
  /* the brand: an orange squircle, the S trail and the bead that marks where you are */
  const SQ = 'M64.0 32.0L64.0 42.7L63.9 46.2L63.8 48.6L63.6 50.6L63.3 52.3L63.0 53.8L62.6 55.1L62.2 56.3L61.7 57.3L61.2 58.2L60.5 59.1L59.9 59.9L59.1 60.5L58.2 61.2L57.3 61.7L56.3 62.2L55.1 62.6L53.8 63.0L52.3 63.3L50.6 63.6L48.6 63.8L46.2 63.9L42.7 64.0L32.0 64.0L21.3 64.0L17.8 63.9L15.4 63.8L13.4 63.6L11.7 63.3L10.2 63.0L8.9 62.6L7.7 62.2L6.7 61.7L5.8 61.2L4.9 60.5L4.1 59.9L3.5 59.1L2.8 58.2L2.3 57.3L1.8 56.3L1.4 55.1L1.0 53.8L0.7 52.3L0.4 50.6L0.2 48.6L0.1 46.2L0.0 42.7L0.0 32.0L0.0 21.3L0.1 17.8L0.2 15.4L0.4 13.4L0.7 11.7L1.0 10.2L1.4 8.9L1.8 7.7L2.3 6.7L2.8 5.8L3.5 4.9L4.1 4.1L4.9 3.5L5.8 2.8L6.7 2.3L7.7 1.8L8.9 1.4L10.2 1.0L11.7 0.7L13.4 0.4L15.4 0.2L17.8 0.1L21.3 0.0L32.0 0.0L42.7 0.0L46.2 0.1L48.6 0.2L50.6 0.4L52.3 0.7L53.8 1.0L55.1 1.4L56.3 1.8L57.3 2.3L58.2 2.8L59.1 3.5L59.9 4.1L60.5 4.9L61.2 5.8L61.7 6.7L62.2 7.7L62.6 8.9L63.0 10.2L63.3 11.7L63.6 13.4L63.8 15.4L63.9 17.8L64.0 21.3Z';
  const SP = 'M16.5 46H38.5A7.5 7.5 0 0 0 38.5 31H25.5A7.5 7.5 0 0 1 25.5 16H47.5';
  const WM = 'M23.9 1.2Q19 1.2 14.8 -0.2Q10.5 -1.7 7.4 -4.3Q4.3 -7 2.8 -10.8L15.6 -16.2Q16.9 -13.6 19.2 -12.4Q21.5 -11.1 23.9 -11.1Q26.4 -11.1 27.8 -12Q29.2 -12.8 29.2 -14.3Q29.2 -15.9 27.8 -16.8Q26.3 -17.7 23.6 -18.4L19.3 -19.5Q12.3 -21.3 8.6 -25.5Q4.8 -29.6 4.8 -35.1Q4.8 -42.8 10.1 -47Q15.4 -51.2 24.8 -51.2Q30.1 -51.2 34.2 -49.8Q38.2 -48.4 41 -45.9Q43.7 -43.3 44.9 -39.9L32.5 -34.8Q31.8 -36.8 29.6 -37.9Q27.5 -38.9 24.9 -38.9Q22.7 -38.9 21.5 -38Q20.3 -37 20.3 -35.4Q20.3 -34.2 21.8 -33.4Q23.2 -32.5 26 -31.8L31.3 -30.5Q36 -29.3 39.2 -26.9Q42.4 -24.4 44 -21.2Q45.6 -17.9 45.6 -14.2Q45.6 -9.5 42.9 -6Q40.1 -2.6 35.2 -0.7Q30.3 1.2 23.9 1.2ZM73.5 1.2Q65.7 1.2 59.7 -2.1Q53.7 -5.5 50.3 -11.4Q46.9 -17.3 46.9 -25Q46.9 -32.8 50.4 -38.7Q53.8 -44.6 59.8 -47.9Q65.8 -51.2 73.7 -51.2Q80.8 -51.2 86.5 -47.8Q92.2 -44.4 95.6 -37.7Q98.9 -31 98.9 -21H63.1Q63.6 -16.7 66.7 -14.2Q69.7 -11.6 73.9 -11.6Q77.6 -11.6 80.2 -13.2Q82.7 -14.9 83.7 -17.4L97.5 -12.7Q95.5 -8 91.9 -4.9Q88.2 -1.8 83.5 -0.3Q78.8 1.2 73.5 1.2ZM63.5 -31.4H82.6Q82.2 -34.4 80.7 -36.1Q79.2 -37.9 77.2 -38.7Q75.2 -39.4 73.2 -39.4Q71.3 -39.4 69.2 -38.7Q67.1 -37.9 65.6 -36.1Q64 -34.4 63.5 -31.4ZM102 0V-50H116.7L117.3 -43.6Q119.8 -47.2 123.4 -49.2Q127 -51.2 131.5 -51.2Q137.5 -51.2 141.6 -48.8Q145.7 -46.3 147.8 -41.3Q149.8 -36.3 149.8 -28.5V0H134.2V-25.6Q134.2 -29.6 133.3 -32Q132.4 -34.3 130.8 -35.4Q129.1 -36.5 126.7 -36.6Q122.2 -36.7 119.9 -34.2Q117.6 -31.6 117.6 -26.4V0ZM175.8 1.2Q168.8 1.2 163.8 -2Q158.7 -5.1 156 -11Q153.2 -16.9 153.2 -25Q153.2 -33.2 156 -39.1Q158.7 -44.9 163.8 -48.1Q168.8 -51.2 175.8 -51.2Q180.5 -51.2 184.1 -49.4Q187.6 -47.5 190 -44.1V-70H205.6V0H190.7L190.3 -6.3Q188 -2.7 184.3 -0.8Q180.6 1.2 175.8 1.2ZM179.9 -13.2Q182.7 -13.2 184.9 -14.5Q187 -15.8 188.4 -18.2Q189.7 -20.7 190 -23.7V-26.3Q189.7 -29.3 188.4 -31.7Q187 -34.1 184.8 -35.5Q182.6 -36.8 179.8 -36.8Q176.8 -36.8 174.5 -35.3Q172.1 -33.8 170.8 -31.2Q169.4 -28.5 169.4 -25Q169.4 -21.5 170.8 -18.9Q172.2 -16.2 174.6 -14.7Q176.9 -13.2 179.9 -13.2ZM236.3 1.2Q228.5 1.2 222.5 -2.1Q216.5 -5.5 213.1 -11.4Q209.7 -17.3 209.7 -25Q209.7 -32.8 213.2 -38.7Q216.6 -44.6 222.6 -47.9Q228.6 -51.2 236.5 -51.2Q243.6 -51.2 249.3 -47.8Q255 -44.4 258.4 -37.7Q261.7 -31 261.7 -21H225.9Q226.4 -16.7 229.5 -14.2Q232.5 -11.6 236.7 -11.6Q240.4 -11.6 243 -13.2Q245.5 -14.9 246.5 -17.4L260.3 -12.7Q258.3 -8 254.7 -4.9Q251 -1.8 246.3 -0.3Q241.6 1.2 236.3 1.2ZM226.3 -31.4H245.4Q245 -34.4 243.5 -36.1Q242 -37.9 240 -38.7Q238 -39.4 236 -39.4Q234.1 -39.4 232 -38.7Q229.9 -37.9 228.4 -36.1Q226.8 -34.4 226.3 -31.4ZM264.8 0V-50H280.4V-40.7Q283.5 -45.4 288.3 -47.8Q293.1 -50.2 298.1 -50.2V-35Q293.5 -35 289.4 -34Q285.4 -33 282.9 -31Q280.4 -28.9 280.4 -25.7V0ZM325.3 1.2Q317.4 1.2 311.4 -2.1Q305.4 -5.5 301.9 -11.4Q298.5 -17.3 298.5 -25Q298.5 -32.7 301.9 -38.6Q305.2 -44.5 311.2 -47.9Q317.3 -51.2 325 -51.2Q332.9 -51.2 338.9 -47.9Q345 -44.5 348.4 -38.6Q351.7 -32.7 351.7 -25Q351.7 -17.3 348.4 -11.4Q345 -5.5 339 -2.1Q333 1.2 325.3 1.2ZM325.3 -13.2Q328.3 -13.2 330.6 -14.7Q333 -16.2 334.4 -18.9Q335.7 -21.5 335.7 -25Q335.7 -28.5 334.4 -31.2Q333 -33.8 330.6 -35.3Q328.2 -36.8 325.1 -36.8Q322 -36.8 319.6 -35.3Q317.2 -33.8 315.9 -31.2Q314.5 -28.5 314.5 -25Q314.5 -21.5 315.9 -18.9Q317.2 -16.2 319.6 -14.7Q322.1 -13.2 325.3 -13.2Z';
  const mark = (c = '#f2542d') => `<path d="${SQ}" fill="${c}"/><path d="${SP}" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="31" r="6.6" fill="#fff"/><circle cx="32" cy="31" r="2.7" fill="${c}"/>`;
  const logo = (size = 32) => `<svg width="${size}" height="${size}" viewBox="0 0 64 64" aria-hidden="true">${mark()}</svg>`;
  const lockup = (h = 32) => `<svg class="lk" width="${Math.round(h * 4.185)}" height="${h}" viewBox="0 0 502.2 120" role="img" aria-label="Sendero"><g transform="scale(1.875)">${mark()}</g><path transform="translate(148 89.4)" d="${WM}" fill="currentColor"/></svg>`;
  /* a point on the S, from its start (0) to its end (1) */
  const ARC = 7.5 * Math.PI, SLEN = 57 + 2 * ARC;
  function sPoint(f) {
    let d = Math.max(0, Math.min(1, f)) * SLEN;
    if (d <= 22) return [16.5 + d, 46]; d -= 22;
    if (d <= ARC) { const t = Math.PI / 2 - d / 7.5; return [38.5 + 7.5 * Math.cos(t), 38.5 + 7.5 * Math.sin(t)]; } d -= ARC;
    if (d <= 13) return [38.5 - d, 31]; d -= 13;
    if (d <= ARC) { const t = Math.PI / 2 + d / 7.5; return [25.5 + 7.5 * Math.cos(t), 23.5 + 7.5 * Math.sin(t)]; } d -= ARC;
    return [25.5 + d, 16];
  }
  /* the logo's S drawn big: it runs on past the frame, the walked part is brighter and the bead sits at the progress */
  function trail(f = .5, size = 120, cls = '') {
    const p = Math.max(0, Math.min(1, f || 0)); const [x, y] = sPoint(p).map(v => v.toFixed(2));
    return `<svg class="trl ${cls}" width="${size}" height="${size}" viewBox="9 9 46 46" aria-hidden="true"><path class="t0" d="M16.5 46H38.5A7.5 7.5 0 0 0 38.5 31H25.5A7.5 7.5 0 0 1 25.5 16H900"/><path class="t1" d="${SP}" pathLength="100" stroke-dasharray="${(p * 100).toFixed(1)} 200"/><circle cx="${x}" cy="${y}" r="6.6" fill="#fff"/><circle cx="${x}" cy="${y}" r="2.7" fill="var(--h)"/></svg>`;
  }
  function ring(frac, size = 84, sw = 9, color = 'var(--brand)', inner = '') {
    const r = (size - sw) / 2, c = 2 * Math.PI * r, f = Math.max(0, Math.min(1, frac));
    return `<svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" aria-hidden="true"><circle cx="${size / 2}" cy="${size / 2}" r="${r}" fill="none" stroke="var(--bg3)" stroke-width="${sw}"/><circle cx="${size / 2}" cy="${size / 2}" r="${r}" fill="none" stroke="${color}" stroke-width="${sw}" stroke-linecap="round" stroke-dasharray="${(c * f).toFixed(1)} ${c.toFixed(1)}" transform="rotate(-90 ${size / 2} ${size / 2})"/>${inner ? `<text x="50%" y="50%" text-anchor="middle" dominant-baseline="central" font-size="${size / 3.4}" font-weight="800" fill="var(--ink)" font-family="Figtree,system-ui,sans-serif">${inner}</text>` : ''}</svg>`;
  }
  /* the route as the app draws it, for the sign-in and planning screens */
  function phone({ topic = 'Python desde cero', sub = 'Principiante', lit = 1, hue = 0, unit = 'Primeros pasos', float = true } = {}) {
    const H = 436; const pts = [[50, 124], [66, 242], [50, 326], [34, 400]]; const e = window.SD.esc;
    let line = '';
    for (let i = 0; i < pts.length - 1; i++) {
      const [ax, ay] = pts[i], [bx, by] = pts[i + 1], my = (ay + by) / 2; const on = i < lit;
      line += `<path d="M${ax},${ay} C${ax},${my} ${bx},${my} ${bx},${by}" fill="none" stroke="${on ? 'var(--h)' : 'var(--bg3)'}" stroke-width="${on ? 5 : 4}" stroke-linecap="round" ${on ? '' : 'stroke-dasharray="1 9"'} vector-effect="non-scaling-stroke"/>`;
    }
    const nodes = pts.map(([x, y], i) => {
      const st = i < lit ? 'done' : i === lit ? 'cur' : '';
      const inner = st === 'done' ? ic('check', 26, 3) : st === 'cur' ? ic('play', 26) + (lit === 1 ? '<span class="bub">Empezar</span>' : '') : ic('lock', 20);
      return `<span class="nd ${st}" style="left:${x}%;top:${y}px">${inner}</span>`;
    }).join('');
    return `<div class="phone h${hue}" aria-hidden="true"><div class="pt"><span class="tile sm">${ic('code', 16)}</span><div><b>${e(topic)}</b><small>${e(sub)}</small></div></div>
<div class="mini" style="height:${H}px"><div class="ub on"><div><small>Unidad 1</small><b>${e(unit)}</b></div><span class="ib">${ic('list', 20)}</span></div>
<svg viewBox="0 0 100 ${H}" preserveAspectRatio="none" style="position:absolute;left:0;top:0;width:100%;height:${H}px;overflow:visible">${line}</svg>${nodes}</div>
${float ? `<div class="float"><span class="mk ok">${ic('check', 16, 3)}</span><div><b>+45</b><span class="mute">Lección completa</span></div></div>` : ''}</div>`;
  }
  /* the level badge: the logo in the course colour, with the bead at the end of the trail */
  function badge(size = 156) {
    return `<svg width="${size}" height="${size}" viewBox="0 0 64 64" aria-hidden="true"><path d="${SQ}" fill="var(--h)"/><path d="${SP}" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="47.5" cy="16" r="6.6" fill="#fff"/><circle cx="47.5" cy="16" r="2.7" fill="var(--h)"/></svg>`;
  }
  /* a cover photo from fotos/: 640 px for cards, 1600 px for banners; the browser picks by `sizes` */
  function pic(p, sizes = '360px', cls = 'ph', eager = false) {
    if (!p) return '';
    return `<img class="${cls}" src="fotos/m/${p.id}.webp" srcset="fotos/m/${p.id}.webp 640w, fotos/${p.id}.webp 1600w" sizes="${sizes}" alt="" ${eager ? 'fetchpriority="high"' : 'loading="lazy"'} decoding="async" style="background:${p.bg}">`;
  }
  /* the mark in the course colour with its S being walked, while a lesson is written */
  function drawS(size = 84) {
    return `<svg class="draws" width="${size}" height="${size}" viewBox="0 0 64 64" aria-hidden="true"><path d="${SQ}" fill="var(--h)"/><path d="${SP}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><path class="walk" d="${SP}" pathLength="100" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  }
  /* a legal page (terminos, privacidad, licencias): on the web, the site's own page in a new tab; in the app, the site's page,
     which opens in the browser, or the copy the app carries when it was built without the site's address (only to try it out) */
  function legal(S, page, text) {
    const href = S.native ? (S.site ? `${S.site}/${page}` : `${page}.html`) : `/${page}`;
    return `<a href="${href.replace(/[&"<>]/g, c => ({ '&': '&amp;', '"': '&quot;', '<': '&lt;', '>': '&gt;' })[c])}"${S.native ? '' : ' target="_blank" rel="noopener"'}>${text}</a>`;
  }
  return { ic, flame, logo, lockup, trail, ring, phone, badge, pic, drawS, legal };
})();
