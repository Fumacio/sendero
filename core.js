window.SD = (() => {
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const pad = n => String(n).padStart(2, '0');
  const dstr = d => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  const today = () => dstr(new Date());
  const pdate = s => { const [y, m, d] = String(s).split('-').map(Number); return new Date(y, m - 1, d); };
  const daysUntil = s => Math.round((pdate(s) - pdate(today())) / 86400000);
  const num = (n, d = 1) => Number(n).toLocaleString('es-AR', { maximumFractionDigits: d });
  const uid = () => Math.random().toString(36).slice(2, 8) + Date.now().toString(36).slice(-4);
  const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many);

  const LEVELS = ['Principiante', 'Intermedio', 'Avanzado', 'Experto'];
  const NICHES = [
    { id: 'idiomas', name: 'Idiomas', icon: 'lang', topics: ['Inglés para viajar', 'Inglés técnico', 'Portugués básico', 'Francés desde cero'] },
    { id: 'prog', name: 'Programación', icon: 'code', topics: ['Python desde cero', 'JavaScript moderno', 'SQL para análisis de datos', 'Git y GitHub'] },
    { id: 'mate', name: 'Matemática', icon: 'sigma', topics: ['Álgebra lineal', 'Cálculo I', 'Estadística básica', 'Probabilidad'] },
    { id: 'ciencias', name: 'Ciencias', icon: 'flask', topics: ['Química general', 'Biología celular', 'Física: mecánica', 'Genética'] },
    { id: 'historia', name: 'Historia', icon: 'columns', topics: ['Revolución francesa', 'Historia de América Latina', 'Segunda Guerra Mundial', 'Imperio romano'] },
    { id: 'negocios', name: 'Negocios', icon: 'chart', topics: ['Finanzas personales', 'Contabilidad básica', 'Marketing digital', 'Microeconomía'] },
    { id: 'salud', name: 'Salud', icon: 'heart', topics: ['Anatomía humana', 'Nutrición', 'Primeros auxilios', 'Psicología general'] },
    { id: 'arte', name: 'Arte y música', icon: 'palette', topics: ['Teoría musical', 'Historia del arte', 'Fotografía', 'Diseño gráfico'] },
    { id: 'humanidades', name: 'Humanidades', icon: 'open', topics: ['Filosofía antigua', 'Ética', 'Derecho constitucional', 'Sociología'] },
    { id: 'otro', name: 'Otro', icon: 'spark', topics: [] }
  ];
  /* ---------- cover photos (Unsplash, served from fotos/): id, area, key words (accents off, prefix match), alt, colour while it loads ---------- */
  /* none with recognisable people or brands: the Unsplash licence covers the photo, not the people or the trademarks in it */
  const PHOTOS = [
    ['londres', 'idiomas', 'idioma ingles english londres britanic viaj', 'Londres y el río Támesis vistos desde arriba', '#7e7e80'],
    ['paris', 'idiomas', 'frances francia french paris', 'La torre Eiffel junto al Sena al atardecer', '#807c8b'],
    ['rio', 'idiomas', 'portugues brasil', 'Río de Janeiro y el Pan de Azúcar', '#ada59d'],
    ['laptop', 'prog', 'programacion software', 'Una notebook con código sobre un escritorio blanco', '#7a7a7c'],
    ['python', 'prog', 'python django', 'Código de Python en una pantalla', '#2c2927'],
    ['web', 'prog', 'javascript html css web react typescript frontend node', 'Código HTML en una pantalla', '#313545'],
    ['codigo', 'prog', 'git github sql backend algoritmo java kotlin swift', 'Código de colores en un monitor', '#3c3c3e'],
    ['pizarron', 'mate', 'matematica geometria trigonometria', 'Fórmulas y figuras dibujadas con tiza sobre negro', '#0e0e0e'],
    ['algebra', 'mate', 'algebra ecuacion lineal matriz matrices vector', 'Un sistema de ecuaciones impreso', '#d9d4d3'],
    ['calculo', 'mate', 'calculo derivada integral limite', 'Un pizarrón con ecuaciones', '#6f615e'],
    ['cuentas', 'mate', 'aritmetica fraccion multiplic', 'Una hoja de multiplicaciones y un lápiz', '#c5bfc9'],
    ['laboratorio', 'ciencias', 'quimica laboratorio', 'Material de vidrio de laboratorio', '#acb0bb'],
    ['celulas', 'ciencias', 'biologia celula celular genetica adn microbio bacteria virus', 'Células vistas con un microscopio', '#0f051d'],
    ['plasma', 'ciencias', 'fisica electric magnet energia mecanica cuantica optica', 'Una esfera de plasma con rayos de luz', '#6f3d60'],
    ['nebulosa', 'ciencias', 'astronomia espacio universo planeta cosmo estrella', 'Una nebulosa en el espacio', '#353946'],
    ['tierra', 'ciencias', 'geografia clima tierra geologia ecologia ambiente oceano', 'La Tierra vista desde el espacio', '#768190'],
    ['cartas', 'historia', 'historia', 'Cartas atadas, un tintero y fotos antiguas', '#7e725a'],
    ['coliseo', 'historia', 'roma romano imperio antigua antiguedad grecia griego medieval', 'El Coliseo de Roma al anochecer', '#597f98'],
    ['archivo', 'historia', 'guerra mundial siglo revolucion america latina argentina independencia', 'Fotos antiguas en un archivo', '#65482d'],
    ['tablero', 'negocios', 'marketing estadistica probabilidad datos analisis metricas digital', 'Una notebook con un tablero de métricas', '#6d6c6f'],
    ['ahorro', 'negocios', 'finanzas ahorro inversion dinero presupuesto', 'Una planta que crece entre monedas', '#9c9790'],
    ['contable', 'negocios', 'contabilidad contable impuesto auditoria administracion', 'Formularios, una calculadora y una lapicera', '#827d78'],
    ['bolsa', 'negocios', 'economia microeconomia macroeconomia bolsa mercado trading cripto', 'Un gráfico de velas de la bolsa', '#08070c'],
    ['corazon', 'salud', 'anatomia cuerpo cardio fisiologia', 'Un modelo anatómico del corazón', '#776459'],
    ['nutricion', 'salud', 'nutricion alimentacion dieta cocina comida vegan receta', 'Un plato de comida fresca y colorida', '#7c7b66'],
    ['cerebro', 'salud', 'psicologia mente mental cerebro neuro emocion conducta', 'Un modelo del cerebro humano', '#7a6d6c'],
    ['estetoscopio', 'salud', 'auxilio medicina enfermeria farmacologia medico salud', 'Un estetoscopio sobre una tela', '#9e9e9e'],
    ['pinceles', 'arte', 'pintura dibujo acuarela oleo arte', 'Pinceles con pintura naranja sobre un lienzo', '#ba8e6c'],
    ['partitura', 'arte', 'musical solfeo armonia composicion partitura', 'Una partitura abierta', '#939292'],
    ['guitarras', 'arte', 'musica guitarra canto banda', 'Guitarras y un teclado en una sala de música', '#757271'],
    ['piano', 'arte', 'piano teclado', 'Las teclas de un piano', '#5a5555'],
    ['camara', 'arte', 'fotografia camara video', 'Una cámara antigua y fotos sobre un mapa', '#6d5d4f'],
    ['colores', 'arte', 'diseno grafico ilustracion color tipografia', 'Pinceles gastados de muchos colores', '#6d6666'],
    ['biblioteca', 'humanidades', 'sociologia antropologia biblioteca', 'Un pasillo de biblioteca con luces cálidas', '#645a62'],
    ['justicia', 'humanidades', 'derecho leyes constitucion constitucional juridico penal abogacia justicia', 'Una estatua de la Justicia con su balanza', '#9a9896'],
    ['filosofia', 'humanidades', 'filosofia etica logica pensamiento politica', 'Bustos de filósofos en una biblioteca antigua', '#3d3e3c'],
    ['paginas', 'humanidades', 'literatura novela poesia escritura lectura lengua gramatica redaccion ortografia', 'Páginas de libros que cubren una pared', '#ad978b'],
    ['sendero', 'paisaje', '', 'Dos personas caminan por un sendero de montaña', '#7c7c6f'],
    ['bosque', 'paisaje', '', 'Un camino entre árboles altos', '#464435'],
    ['valle', 'paisaje', '', 'Un valle verde con un camino entre la niebla', '#6c6f67'],
    ['puente', 'paisaje', '', 'Un puente de metal en el bosque', '#323427'],
    ['montanas', 'paisaje', '', 'Montañas nevadas sobre un bosque de pinos', '#59696e'],
    ['cumbres', 'paisaje', '', 'Cordilleras en capas al atardecer', '#b49884']
  ].map(([id, niche, kw, alt, bg]) => ({ id, niche, kw: kw ? kw.split(' ') : [], alt, bg }))
    /* the own app ships only the photos it can show (scripts/build.js lists them in config.js) */
    .filter(p => !(window.SENDERO_CONFIG && Array.isArray(window.SENDERO_CONFIG.photos)) || window.SENDERO_CONFIG.photos.includes(p.id));
  const fold = s => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const hash = s => [...String(s || '')].reduce((a, ch) => (a * 31 + ch.charCodeAt(0)) >>> 0, 7);
  const LAND = PHOTOS.filter(p => p.niche === 'paisaje');
  function autoPhoto(c) {
    const words = fold(c.topic).split(/[^a-z0-9+#]+/).filter(Boolean);
    const hit = p => p.kw.some(k => words.some(w => w.startsWith(k)));
    return PHOTOS.find(p => p.niche === c.niche && hit(p)) || PHOTOS.find(hit) || PHOTOS.find(p => p.niche === c.niche) || LAND[hash(c.id || c.topic) % LAND.length];
  }
  const photoById = id => PHOTOS.find(p => p.id === id) || null;
  const photoOf = c => (c.photo === 'none' ? null : photoById(c.photo) || autoPhoto(c));
  /* the cover it has first, then the others of its area and the landscapes */
  const photoChoices = c => { const a = photoById(c.photo) || autoPhoto(c); return [...new Set([a, ...PHOTOS.filter(p => p.niche === c.niche), ...LAND])]; };
  /* a lesson's size: concept cards and exercises */
  const LENGTHS = [
    { id: 'corta', name: 'Corta', min: 5, learn: 3, ex: 6 },
    { id: 'media', name: 'Media', min: 8, learn: 4, ex: 8 },
    { id: 'larga', name: 'Larga', min: 12, learn: 6, ex: 12 }
  ];
  const lenOf = c => LENGTHS.find(l => l.id === c.length) || LENGTHS[1];
  const GRADE_WORDS = ['', 'Muy bajo', 'Muy bajo', 'Bajo', 'Aprobar', 'Aprobar', 'Bien', 'Bien', 'Muy bien', 'Distinguido', 'Perfecto'];

  /* ---------- course logic ---------- */
  const need = c => (c.exam && c.exam.target >= 8 ? 4 : 3);
  const sessionsOf = lv => (lv.units || []).flatMap((u, ui) => u.sessions.map(s => ({ ...s, unit: u.title, ui })));
  /* lessons of a course from before the catalog that were never saved: they can no longer be made, so the course ends there */
  const GONE = {};
  const markGone = (cid, sid) => { (GONE[cid] = GONE[cid] || new Set()).add(sid); };
  function walk(c) {
    const out = []; let n = 0, cur = null, open = true, end = -1;
    const gone = !c.cat && GONE[c.id];
    c.levels.forEach((lv, li) => {
      sessionsOf(lv).forEach(s => {
        n++;
        const p = c.progress[s.id];
        const passed = !!p && (p.pass || p.best >= need(c));
        let st = 'lock', g = false;
        if (passed) st = 'done';
        else if (end >= 0) g = true;
        else if (open && gone && gone.has(s.id)) { open = false; end = li; g = true; }
        else if (open) { st = 'cur'; open = false; cur = { ...s, li, n }; }
        out.push(g ? { ...s, li, n, st, p, gone: true } : { ...s, li, n, st, p });
      });
      if (!lv.units) open = false;
    });
    return { list: out, cur, end };
  }
  function levelDone(c, li) {
    const lv = c.levels[li];
    if (!lv || !lv.units) return false;
    return sessionsOf(lv).every(s => { const p = c.progress[s.id]; return !!p && (p.pass || p.best >= need(c)); });
  }
  /* share of exercises right at the first try; older records kept a score out of 5 */
  const accOf = p => (!p ? 0 : p.acc != null ? p.acc : Math.min(1, (p.best || 0) / 5));
  function stats(c) {
    const ps = Object.values(c.progress || {}).filter(Boolean);
    const done = walk(c).list.filter(s => s.st === 'done').length;
    const total = c.levels.reduce((a, lv) => a + (lv.units ? sessionsOf(lv).length : c.per), 0);
    const acc = ps.length ? ps.reduce((a, p) => a + accOf(p), 0) / ps.length : null;
    const out = { done, total, acc, grade: acc == null ? null : acc * 10 };
    if (c.exam) {
      out.days = daysUntil(c.exam.date);
      const left = total - done;
      out.pace = out.days > 0 ? Math.ceil(left / out.days) : null;
    }
    return out;
  }
  const curLevel = c => { let i = c.levels.findIndex((lv, li) => !levelDone(c, li)); return i < 0 ? c.levels.length - 1 : i; };
  /* Hito carries one stone per level, counted from Principiante, so a course started at Intermedio begins with two */
  const stonesOf = (c, li) => { if (!c) return 1; const lv = c.levels[li == null ? curLevel(c) : li]; const k = lv ? LEVELS.indexOf(lv.name) : 0; return Math.max(1, Math.min(4, k + 1)); };
  const courseDone = c => !!c && c.levels.length > 0 && levelDone(c, c.levels.length - 1);

  /* ---------- courses: colour, defaults, review bank ---------- */
  const HUES = 8;
  function hueFor(courses) {
    const used = Array(HUES).fill(0); courses.forEach(c => { if (Number.isInteger(c.color)) used[c.color % HUES]++; });
    return used.indexOf(Math.min(...used));
  }
  function norm(c, i) {
    if (!c.progress || typeof c.progress !== 'object') c.progress = {};
    if (!Array.isArray(c.weak)) c.weak = [];
    if (!Array.isArray(c.review)) c.review = [];
    /* the review bank used to hold quiz questions: they come back as multiple-choice exercises */
    c.review = c.review.map(r => (!r ? null : r.ex ? r : r.q && Array.isArray(r.options)
      ? { k: r.k || uid(), ex: { type: 'choice', q: String(r.q), options: r.options.map(String), answer: +r.answer || 0, why: String(r.why || ''), hint: '', topic: String(r.topic || '') }, sid: r.sid, title: r.title, ok: r.ok || 0 }
      : null)).filter(r => r && r.ex);
    /* the bank before it was spaced: one right answer in a row becomes the first box, and everything is due today */
    c.review.forEach(r => {
      if (!Number.isInteger(r.box)) r.box = Math.max(0, Math.min(BOX_DAYS.length - 1, r.ok | 0));
      if (typeof r.due !== 'string') r.due = today();
      delete r.ok;
    });
    if (!Number.isInteger(c.color)) c.color = i % HUES;
    if (!c.nicheName) c.nicheName = (NICHES.find(n => n.id === c.niche) || {}).name || 'General';
    return c;
  }
  const nicheIcon = c => (NICHES.find(n => n.id === c.niche) || { icon: 'spark' }).icon;
  /* what tells two exercises apart: the question and what goes with it (a text, code, a phrase to hear, a dialog,
     the things to sort or to order, the pairs to join, or else the solution of a program) */
  const exKey = ex => ex.type + '|' + (ex.q || '') + '|' + (ex.text || ex.code || ex.say || (Array.isArray(ex.chat) ? ex.chat.map(l => l[1]).join('/') : '')
    || (Array.isArray(ex.items) ? ex.items.map(x => (Array.isArray(x) ? x[0] : x)).join('/') : '')
    || (Array.isArray(ex.pairs) ? ex.pairs.map(p => (Array.isArray(p) ? p[0] : '')).join('/') : '') || ex.solution || '');
  /* ---------- the review bank, spaced ----------
     Exercises missed at the first try go to the bank, due today. Each time you get one right on its day it comes back later:
     the next day, in 3 days, in a week and in two weeks; right on that last day, it leaves the bank. A miss sends it back to today. */
  const BOX_DAYS = [0, 1, 3, 7, 14];
  const isDue = (r, t) => !r.due || r.due <= (t || today());
  function reviewAdd(c, exs, s) {
    let n = 0; const t = today();
    exs.forEach(ex => {
      const key = exKey(ex);
      const old = c.review.find(r => exKey(r.ex) === key);
      if (old) { old.box = 0; old.due = t; return; }
      c.review.push({ k: uid(), ex, sid: s.id, title: s.title, box: 0, due: t }); n++;
    });
    if (c.review.length > 120) c.review = c.review.slice(-120);
    /* the bank travels inside the course, and the server keeps up to 400 KB per value: code exercises are big, so past 200 KB the oldest leave first */
    let size = 0, from = c.review.length;
    while (from > 0) { const add = utf8Len(JSON.stringify(c.review[from - 1])); if (size + add > REVIEW_BYTES) break; size += add; from--; }
    if (from > 0) c.review = c.review.slice(from);
    return n;
  }
  const REVIEW_BYTES = 200 * 1024;
  /* the bytes a text takes in UTF-8, as the server counts them */
  const utf8Len = s => { let n = 0; for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); n += c < 0x80 ? 1 : c < 0x800 ? 2 : c >= 0xd800 && c < 0xdc00 ? (i++, 4) : 3; } return n; };
  /* one first try in a review or a practice: returns true when the exercise leaves the bank. Answering one before its day moves nothing */
  function reviewGrade(c, r, ok) {
    const t = today();
    if (!ok) { r.box = 0; r.due = t; return false; }
    if (!isDue(r, t)) return false;
    r.box = (r.box || 0) + 1;
    if (r.box >= BOX_DAYS.length) { c.review = c.review.filter(x => x !== r); return true; }
    r.due = shift(t, BOX_DAYS[r.box]);
    return false;
  }
  const reviewDue = c => (c && c.review ? c.review.filter(r => isDue(r)).length : 0);
  const reviewCount = cs => cs.reduce((a, c) => a + reviewDue(c), 0);
  const reviewTotal = cs => cs.reduce((a, c) => a + (c.review ? c.review.length : 0), 0);
  /* the first day something comes back, when nothing is due today */
  function reviewNext(cs) {
    const t = today(); let m = null;
    cs.forEach(c => (c.review || []).forEach(r => { if (r.due > t && (!m || r.due < m)) m = r.due; }));
    return m;
  }
  /* "mañana", "en 3 días", "el lunes"… for a day ahead */
  function whenIs(d) {
    const n = daysUntil(d);
    if (n <= 0) return 'hoy';
    if (n === 1) return 'mañana';
    if (n < 7) return 'el ' + pdate(d).toLocaleDateString('es-AR', { weekday: 'long' });
    return 'en ' + n + ' días';
  }

  /* ---------- points ----------
     a lesson: 10 for finishing it, 5 for each exercise right at the first try, 10 more with no errors and 10 more the first time you pass it.
     a review or a practice: 5 for each exercise right at the first try */
  const PTS = { lesson: 10, ok: 5, perfect: 10, first: 10 };
  const lessonPts = (right, n, firstTime) => PTS.lesson + right * PTS.ok + (n > 0 && right >= n ? PTS.perfect : 0) + (firstTime ? PTS.first : 0);
  const reviewPts = right => right * PTS.ok;

  /* ---------- days, stones, cuñas, streak, goal ----------
     A day gets its stone in the week's pile when you meet your goal. A cuña holds the pile up for a day
     without studying. The streak counts the days with a stone; a cuña keeps it going without adding to it. */
  const shift = (d, n) => { const x = pdate(d); x.setDate(x.getDate() + n); return dstr(x); };
  const CUNA_MAX = 2;
  const trimDays = o => { const keys = Object.keys(o).sort(); while (keys.length > 400) delete o[keys.shift()]; };
  /* profiles from before the pile: every day with a lesson already counted, so it keeps its stone */
  function upgrade(p) {
    p.days = p.days || {}; p.stones = p.stones || {}; p.wedges = p.wedges || {};
    if (!p.pv) { Object.keys(p.days).forEach(d => { if (p.days[d] > 0) p.stones[d] = 1; }); p.pv = 1; }
    if (typeof p.cunas !== 'number') p.cunas = 1;
    if (!Array.isArray(p.planted)) p.planted = [];
    if (!Array.isArray(p.seen)) p.seen = [];
    if (!p.wear || typeof p.wear !== 'object') p.wear = { head: null, neck: 'naranja' };
    if (!['light', 'dark', 'system'].includes(p.theme)) p.theme = 'system';
    if (typeof p.sound !== 'boolean') p.sound = true;
    return p;
  }
  const stoneOn = (p, d) => !!(p.stones || {})[d];
  const wedgeOn = (p, d) => !!(p.wedges || {})[d] && !stoneOn(p, d);
  const covered = (p, d) => stoneOn(p, d) || wedgeOn(p, d);
  function streakOf(p) {
    let t = today(); let n = 0;
    if (!covered(p, t)) t = shift(t, -1);
    while (covered(p, t)) { if (stoneOn(p, t)) n++; t = shift(t, -1); }
    return n;
  }
  /* a lesson done today: returns true when it is the one that puts today's stone on the pile */
  function addDay(p) {
    upgrade(p);
    const t = today();
    p.days[t] = (p.days[t] || 0) + 1; trimDays(p.days);
    let got = false;
    if (!p.stones[t] && p.days[t] >= (p.goal || 1)) {
      p.stones[t] = 1; got = true; trimDays(p.stones);
      /* a cuña used today comes back when you study after all */
      if (p.wedges[t]) { delete p.wedges[t]; p.cunas = Math.min(CUNA_MAX, (p.cunas || 0) + 1); }
    }
    const s = streakOf(p); p.best = Math.max(p.best || 0, s);
    p.streak = { last: t, n: s };
    return got;
  }
  const monday = d => { const x = pdate(d); return shift(d, -((x.getDay() + 6) % 7)); };
  function weekOf(p) {
    const t = today(); const m = monday(t); const L = ['L', 'M', 'M', 'J', 'V', 'S', 'D'];
    return L.map((l, i) => { const d = shift(m, i); return { l, d, n: (p.days || {})[d] || 0, stone: stoneOn(p, d), wedge: wedgeOn(p, d), now: d === t, future: d > t, missed: d < t && !covered(p, d) }; });
  }
  /* this week's pile, bottom to top: 's' a day with its stone, 'w' a day held by a cuña */
  const pileOf = p => weekOf(p).filter(x => x.stone || x.wedge).map(x => (x.stone ? 's' : 'w'));
  const todayCount = p => (p.days || {})[today()] || 0;
  const todayDone = p => covered(p, today());
  /* the evening without today's stone: the top of the pile wobbles */
  const hoursLeft = () => { const n = new Date(); return 24 - n.getHours() - (n.getMinutes() > 0 ? 1 : 0); };
  const wobbly = p => !todayDone(p) && new Date().getHours() >= 20 && (streakOf(p) > 0 || pileOf(p).length > 0);
  function useCuna(p) {
    upgrade(p); const t = today();
    if (covered(p, t) || (p.cunas || 0) < 1) return false;
    p.wedges[t] = 1; p.cunas--; trimDays(p.wedges);
    return true;
  }
  /* days missed since the last one with a stone or a cuña: if there are cuñas for all of them, they hold the streak */
  function autoCunas(p) {
    upgrade(p);
    let d = shift(today(), -1); const gap = [];
    while (!covered(p, d) && gap.length < 8) { gap.push(d); d = shift(d, -1); }
    if (!gap.length || gap.length > 7 || !covered(p, d) || gap.length > (p.cunas || 0)) return [];
    gap.forEach(x => { p.wedges[x] = 1; }); p.cunas -= gap.length;
    return gap;
  }
  /* a week whose seven days have a stone or a cuña stays planted on the trail, and gives a cuña */
  function plantWeeks(p) {
    upgrade(p); const out = [];
    for (let w = monday(today()), k = 0; k < 3; k++, w = shift(w, -7)) {
      if (p.planted.includes(w)) continue;
      let all = true; for (let i = 0; i < 7; i++) if (!covered(p, shift(w, i))) { all = false; break; }
      if (!all) continue;
      const before = p.cunas || 0;
      p.planted.push(w); p.cunas = Math.min(CUNA_MAX, before + 1);
      out.push({ w, cuna: p.cunas > before });
    }
    return out;
  }

  /* ---------- the name the app shows: an optional nickname from the profile, else the account name ---------- */
  const NICK_MAX = 24;
  const nickClean = v => Array.from(String(v ?? '').replace(/[\u0000-\u001f\u007f-\u009f\u202a-\u202e\u2066-\u2069]/g, '').replace(/\s+/g, ' ').trim()).slice(0, NICK_MAX).join('').trim();
  const nickOf = p => nickClean(p && p.nick);
  const nameFull = (p, me) => nickOf(p) || String(me && me.name || '').trim();
  const nameFirst = (p, me) => nickOf(p) || String(me && me.name || '').trim().split(/\s+/)[0];
  /* ---------- profile pictures: eight things of the trail, one per course hue. Everyone gets one at random the first
     time and can change it in the profile. The account picture is not shown: the app shows nothing of the account
     but the name ---------- */
  const AW = '#ffffff', ACREAM = '#fff4e6', AGLOW = '#ffd66b', AEMBER = '#ff9f43';
  const aGround = d => `<path d="M0 49c10-4 21-5 32-3s22 2 32-2v20H0z" fill="${d}"/>`;
  const AVATARS = [
    { id: 'montana', name: 'Montaña', b: '#f2542d', d: '#c23d1b', l: '#f8906f', draw: (d, l) =>
      `<circle cx="19" cy="19" r="5" fill="${ACREAM}"/><path d="M30 52 44 29l18 23z" fill="${l}"/><path d="M44 29l-4.6 7.6 2.6-1.2 2 2.2 2.2-2 2.4 1z" fill="${AW}"/>` +
      `<path d="M4 52 25 18l21 34z" fill="${d}"/><path d="M25 18l-6.4 10.4 3.4-1.4 3 2.8 3-2.6 3.6 1.4z" fill="${AW}"/><path d="M0 50c12-2 22-1 33 1s21 1 31-1v14H0z" fill="${d}" opacity=".55"/>` },
    { id: 'carpa', name: 'Carpa', b: '#2f6fed', d: '#1f4fbf', l: '#8fb0f6', draw: (d, l) => aGround(d) +
      `<path d="M14 15l1.1 2.4 2.4 1.1-2.4 1.1L14 22l-1.1-2.4-2.4-1.1 2.4-1.1z" fill="${ACREAM}"/><circle cx="48" cy="15" r="1.6" fill="${ACREAM}"/><circle cx="53" cy="23" r="1.1" fill="${ACREAM}"/>` +
      `<path d="M32 17.5V13" stroke="${AW}" stroke-width="2.4" stroke-linecap="round"/><path d="M32 18 51 47H13z" fill="${AW}" stroke="${AW}" stroke-width="2" stroke-linejoin="round"/>` +
      `<path d="M32 27 39.5 47h-15z" fill="${d}"/><path d="M32 27v20h7.5z" fill="${l}"/>` },
    { id: 'pino', name: 'Pino', b: '#13a06b', d: '#0b7a50', l: '#6fcca5', draw: (d, l) =>
      `<path d="M48 22l6 8h-3l5 7h-3l5 7H39l5-7h-3l5-7h-3z" fill="${l}"/>` + aGround(d) +
      `<path d="M30 12l9 11.5h-4.2L43 34h-4.6L47 45H17l8.6-11H21l8.2-10.5H25z" fill="${AW}" stroke="${AW}" stroke-width="1.6" stroke-linejoin="round"/><rect x="29" y="44" width="6" height="8" rx="1.5" fill="${AW}"/>` },
    { id: 'brujula', name: 'Brújula', b: '#7c4ddb', d: '#5a32ad', l: '#b39cf0', draw: (d, l) => aGround(d) +
      `<circle cx="32" cy="12.6" r="3.2" fill="none" stroke="${AW}" stroke-width="2.4"/><circle cx="32" cy="32" r="17" fill="${AW}"/><circle cx="32" cy="32" r="13.2" fill="none" stroke="${l}" stroke-width="1.6"/>` +
      `<path d="M32 18.8v2.6M32 42.6v2.6M18.8 32h2.6M42.6 32h2.6" stroke="${d}" stroke-width="2" stroke-linecap="round"/><path d="M32 22l4.4 10h-8.8z" fill="#f2542d"/><path d="M27.6 32h8.8L32 42z" fill="${d}"/>` +
      `<circle cx="32" cy="32" r="2.2" fill="${AW}" stroke="${d}" stroke-width="1.4"/>` },
    { id: 'mochila', name: 'Mochila', b: '#e0457b', d: '#b32d5c', l: '#f39cbc', draw: (d, l) => aGround(d) +
      `<path d="M27 19.5c0-4.2 2.4-6.5 5-6.5s5 2.3 5 6.5" fill="none" stroke="${AW}" stroke-width="2.6" stroke-linecap="round"/><rect x="18" y="18.5" width="28" height="32" rx="9" fill="${AW}"/>` +
      `<path d="M18 28.5c0-6 4-10 10-10h8c6 0 10 4 10 10v2H18z" fill="${l}"/><rect x="29.6" y="28" width="4.8" height="6" rx="1.4" fill="${d}"/>` +
      `<rect x="23.5" y="37" width="17" height="10.5" rx="3.4" fill="${l}"/><path d="M26.5 40.6h11" stroke="${d}" stroke-width="1.6" stroke-linecap="round"/>` },
    { id: 'cartel', name: 'Cartel', b: '#0e98a5', d: '#08707a', l: '#79cdd5', draw: (d, l) => aGround(d) +
      `<rect x="29.8" y="14" width="4.4" height="37" rx="2" fill="${ACREAM}"/><path d="M17 18.5h24.5l5.5 5-5.5 5H17a1.6 1.6 0 0 1-1.6-1.6v-6.8a1.6 1.6 0 0 1 1.6-1.6z" fill="${AW}"/>` +
      `<path d="M47 32H22.5L17 37l5.5 5H47a1.6 1.6 0 0 0 1.6-1.6v-6.8A1.6 1.6 0 0 0 47 32z" fill="${l}"/><path d="M20.5 23.5h14M28 37h14" stroke="${d}" stroke-width="1.8" stroke-linecap="round"/>` },
    { id: 'fogata', name: 'Fogata', b: '#c07e00', d: '#8f5e00', l: '#e6b450', draw: d => aGround(d) +
      `<circle cx="20" cy="20" r="1.4" fill="${ACREAM}"/><circle cx="45" cy="17" r="1.1" fill="${ACREAM}"/>` +
      `<path d="M32 12.5c5.5 7 11 11 10.4 19.6C42 39 37.6 43.5 32 43.5S22 39 21.6 32.6c-.4-6 3.6-9.4 5.6-14 1.2 4 2.6 6 4.6 6.6.6-4.2-.6-8-.4-12.7z" fill="${AW}"/>` +
      `<path d="M32.4 26.5c3 3.6 5.4 6.3 5 10-.3 3.4-2.6 5.6-5.4 5.6s-5.1-2-5.3-5c-.2-3.3 2.4-5.2 3.4-7.6.8 1.4 1.6 2.2 2.6 2.4.3-1.8-.2-3.6-.3-5.4z" fill="${AGLOW}"/>` +
      `<rect x="17" y="43" width="30" height="5.6" rx="2.8" fill="${ACREAM}" transform="rotate(14 32 45.8)"/><rect x="17" y="43" width="30" height="5.6" rx="2.8" fill="${AW}" transform="rotate(-14 32 45.8)"/>` },
    { id: 'farol', name: 'Farol', b: '#4b5563', d: '#343b46', l: '#8a93a3', draw: d =>
      `<radialGradient id="g"><stop offset="0" stop-color="${AGLOW}" stop-opacity=".5"/><stop offset=".55" stop-color="${AGLOW}" stop-opacity=".16"/><stop offset="1" stop-color="${AGLOW}" stop-opacity="0"/></radialGradient>` +
      `<circle cx="32" cy="31" r="22" fill="url(#g)"/>` + aGround(d) +
      `<path d="M25.5 17c0-5.5 3-8.5 6.5-8.5s6.5 3 6.5 8.5" fill="none" stroke="${AW}" stroke-width="2.4" stroke-linecap="round"/><path d="M23 21.5h18l-3.4-5h-11.2z" fill="${AW}" stroke="${AW}" stroke-width="1.4" stroke-linejoin="round"/>` +
      `<rect x="24" y="21.5" width="16" height="19" rx="2.4" fill="${AGLOW}"/><path d="M32 26c2.6 3 3.6 5 3.6 7.2a3.6 3.6 0 0 1-7.2 0c0-2.2 1-4.2 3.6-7.2z" fill="${AEMBER}"/>` +
      `<path d="M24 21.5h16v19H24z" fill="none" stroke="${AW}" stroke-width="2.2" stroke-linejoin="round"/><path d="M28.6 21.5v19M35.4 21.5v19" stroke="${AW}" stroke-width="1.2" opacity=".75"/><rect x="21.5" y="40" width="21" height="5.6" rx="2.2" fill="${AW}"/>` }
  ];
  const avatarOk = p => !!p && Number.isInteger(p.avatar) && p.avatar >= 0 && p.avatar < AVATARS.length;
  const avatarPics = AVATARS.map(a => 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="${a.b}"/>${a.draw(a.d, a.l)}</svg>`));
  const avatarOf = p => avatarPics[avatarOk(p) ? p.avatar : 0];

  /* ---------- Hito's wardrobe: things earned by studying, none of them sold ---------- */
  const WARDROBE = [
    { id: 'naranja', slot: 'neck', name: 'Pañuelo naranja', d: 'El de siempre' },
    { id: 'anteojos', slot: 'head', name: 'Anteojos', d: '100 ejercicios bien', need: p => [p.okTotal || 0, 100] },
    { id: 'linterna', slot: 'head', name: 'Linterna de cabeza', d: 'Una lección después de las 22', need: p => [p.night ? 1 : 0, 1] },
    { id: 'auriculares', slot: 'head', name: 'Auriculares', d: '10 lecturas escuchadas', need: p => [p.listens || 0, 10] },
    { id: 'bufanda', slot: 'neck', name: 'Bufanda de lana', d: '4 semanas completas', need: p => [(p.planted || []).length, 4] },
    { id: 'verde', slot: 'neck', name: 'Pañuelo verde', d: 'Tu primer curso terminado', need: p => [p.summit ? 1 : 0, 1] }
  ];
  const progressOf = (p, it) => { if (!it.need) return [1, 1]; const [a, b] = it.need(p); return [Math.min(a, b), b]; };
  const owned = (p, it) => { const [a, b] = progressOf(p, it); return a >= b; };
  /* items earned and not yet announced; marks them as announced */
  function newItems(p) {
    upgrade(p);
    const out = WARDROBE.filter(it => it.need && owned(p, it) && !p.seen.includes(it.id));
    out.forEach(it => p.seen.push(it.id));
    return out;
  }
  function wearItem(p, id) {
    upgrade(p); const it = WARDROBE.find(x => x.id === id); if (!it || !owned(p, it)) return false;
    if (it.slot === 'head') p.wear.head = p.wear.head === id ? null : id;
    else p.wear.neck = id;
    return true;
  }

  /* ---------- the day's three challenges: picked from the date, kept in the profile until the day ends ---------- */
  const QUESTS = {
    lec1: { t: 'Completá una lección', k: 'lessons', n: 1 },
    lec2: { t: 'Completá dos lecciones', k: 'lessons', n: 2 },
    ok10: { t: 'Resolvé bien 10 ejercicios', k: 'ok', n: 10 },
    ok20: { t: 'Resolvé bien 20 ejercicios', k: 'ok', n: 20 },
    xp50: { t: 'Sumá 50 puntos', k: 'xp', n: 50 },
    xp100: { t: 'Sumá 100 puntos', k: 'xp', n: 100 },
    run5: { t: 'Acertá 5 ejercicios seguidos', k: 'run', n: 5 },
    run8: { t: 'Acertá 8 ejercicios seguidos', k: 'run', n: 8 },
    perf: { t: 'Terminá una lección sin errores', k: 'perfect', n: 1 },
    rev5: { t: 'Repasá 5 ejercicios', k: 'rev', n: 5 }
  };
  /* one easy, one about getting things right, one longer; the review one only on days with enough to review */
  const Q_SLOTS = [['lec1', 'ok10', 'xp50'], ['run5', 'perf', 'run8'], ['lec2', 'ok20', 'xp100']];
  const Q_PTS = 10, Q_BONUS = 20;
  function questsOf(p, due) {
    const t = today();
    if (!p.q || p.q.d !== t || !Array.isArray(p.q.ids) || !p.q.ids.every(id => QUESTS[id])) {
      let h = 7; for (const ch of t) h = (Math.imul(h, 31) + ch.charCodeAt(0)) >>> 0;
      const a = Q_SLOTS[0][h % 3]; const b = Q_SLOTS[1][(h >>> 4) % 3];
      const pool = [...Q_SLOTS[2].filter(id => QUESTS[id].k !== QUESTS[a].k), ...((due || 0) >= 5 ? ['rev5'] : [])];
      p.q = { d: t, ids: [a, b, pool[(h >>> 8) % pool.length]], got: {}, done: [] };
    }
    const g = p.q.got || (p.q.got = {}); const done = p.q.done || (p.q.done = []);
    return p.q.ids.map(id => { const Q = QUESTS[id]; return { id, k: Q.k, t: Q.t, n: Q.n, a: Math.min(Q.n, g[Q.k] || 0), ok: done.includes(id) }; });
  }
  /* what a lesson or a review added: run is {head, tail, top, all}, the clean answers in a row at its start, at its end and at most,
     so a run can carry on into the next lesson of the day. Returns the challenges it completed and the points they gave */
  function questTrack(p, ev, due) {
    questsOf(p, due);
    const q = p.q; const g = q.got;
    ['lessons', 'ok', 'xp', 'perfect', 'rev'].forEach(k => { if (ev[k]) g[k] = (g[k] || 0) + ev[k]; });
    const R = ev.run;
    if (R) { const carry = g.cur || 0; g.run = Math.max(g.run || 0, R.top, carry + R.head); g.cur = R.all ? carry + R.tail : R.tail; }
    const now = q.ids.filter(id => !q.done.includes(id) && (g[QUESTS[id].k] || 0) >= QUESTS[id].n);
    q.done.push(...now);
    const all = now.length > 0 && q.ids.every(id => q.done.includes(id));
    const pts = now.length * Q_PTS + (all ? Q_BONUS : 0);
    p.xp = (p.xp || 0) + pts;
    if (all) { p.qDays = (p.qDays || 0) + 1; p.qDates = [...(p.qDates || []), q.d].slice(-400); }
    return { done: now.map(id => QUESTS[id].t), all, pts };
  }
  const questMonth = p => { const m = today().slice(0, 7); return (p.qDates || []).filter(d => String(d).startsWith(m)).length; };

  /* ---------- achievements: seven, each in four steps ---------- */
  const ACH = [
    { id: 'racha', name: 'Constancia', icon: 'flame', tiers: [3, 7, 30, 100], of: n => `Una racha de ${n} días`, val: p => p.best || 0 },
    { id: 'lecc', name: 'Caminante', icon: 'route', tiers: [1, 10, 50, 150], of: n => (n === 1 ? 'Tu primera lección' : n + ' lecciones completadas'), val: p => p.lessons || 0 },
    { id: 'perf', name: 'Sin errores', icon: 'target', tiers: [1, 5, 20, 50], of: n => (n === 1 ? 'Una lección sin errores' : n + ' lecciones sin errores'), val: p => p.perfect || 0 },
    { id: 'punt', name: 'Puntería', icon: 'check', tiers: [50, 250, 1000, 3000], of: n => num(n, 0) + ' ejercicios bien', val: p => p.okTotal || 0 },
    { id: 'memo', name: 'Memoria', icon: 'review', tiers: [5, 25, 100, 300], of: n => n + ' ejercicios que salieron del repaso', val: p => p.mastered || 0 },
    { id: 'desa', name: 'Desafiante', icon: 'spark', tiers: [1, 7, 30, 100], of: n => (n === 1 ? 'Los tres desafíos de un día' : `Los tres desafíos en ${n} días`), val: p => p.qDays || 0 },
    { id: 'nivel', name: 'Escalador', icon: 'flag', tiers: [1, 3, 6, 12], of: n => (n === 1 ? 'Tu primer nivel completo' : n + ' niveles completos'), val: p => p.lvls || 0 }
  ];
  const achTier = (a, p) => a.tiers.filter(n => a.val(p) >= n).length;
  const achOf = p => ACH.map(a => { const tier = achTier(a, p); return { ...a, v: a.val(p), tier, next: a.tiers[tier] || null }; });
  /* steps reached and not announced yet, and marks them; the first time, what was already reached is marked without announcing it */
  function newAch(p) {
    const first = !p.ach || typeof p.ach !== 'object'; if (first) p.ach = {};
    const out = [];
    ACH.forEach(a => {
      const t = achTier(a, p); if (t <= (p.ach[a.id] || 0)) return;
      p.ach[a.id] = t;
      if (!first) out.push({ id: a.id, name: a.name, icon: a.icon, tier: t, text: a.of(a.tiers[t - 1]) });
    });
    return out;
  }
  /* days of streak that get their own line on the stone screen */
  const MILESTONES = { 3: 'Tres días seguidos: así empieza un hábito.', 7: 'Una semana entera sin cortar.', 14: 'Dos semanas seguidas.', 30: 'Un mes entero, todos los días.', 50: 'Cincuenta días seguidos.', 100: 'Cien días seguidos.', 200: 'Doscientos días seguidos.', 365: 'Un año entero, día por día.' };

  /* ---------- certificates: one for each level completed ---------- */
  const levelDate = (c, li) => { const lv = c.levels[li]; return lv.doneAt || sessionsOf(lv).map(s => c.progress[s.id] && c.progress[s.id].at).filter(Boolean).sort().pop() || today(); };
  /* one certificate per level done, and one for the whole course of the catalog (li -1) once its last level is done */
  function certsOf(courses) {
    const out = [];
    courses.forEach(c => {
      const all = [];
      c.levels.forEach((lv, li) => {
        if (!levelDone(c, li)) return;
        const ss = sessionsOf(lv); const ps = ss.map(s => c.progress[s.id]).filter(Boolean); all.push(...ps);
        out.push({ cid: c.id, li, topic: c.topic, level: lv.name, color: c.color, n: ss.length, acc: ps.length ? ps.reduce((a, x) => a + accOf(x), 0) / ps.length : 0, at: levelDate(c, li), last: li === c.levels.length - 1 });
      });
      if (c.cat && courseDone(c) && c.levels.every((lv, li) => levelDone(c, li))) {
        const n = c.levels.reduce((a, lv) => a + sessionsOf(lv).length, 0); const last = c.levels.length - 1;
        out.push({ cid: c.id, li: -1, course: true, topic: c.topic, level: 'Curso completo', from: c.levels[0].name, to: c.levels[last].name, color: c.color, n, acc: all.length ? all.reduce((a, x) => a + accOf(x), 0) / all.length : 0, at: levelDate(c, last), last: true });
      }
    });
    /* newest first; on the same day the course one goes first, then the higher levels */
    return out.sort((a, b) => (a.at < b.at ? 1 : a.at > b.at ? -1 : (b.course ? 1 : 0) - (a.course ? 1 : 0) || b.li - a.li));
  }
  const fullDate = d => pdate(d).toLocaleDateString('es-AR', { day: 'numeric', month: 'long', year: 'numeric' });
  const longDate = () => new Date().toLocaleDateString('es-AR', { weekday: 'long', day: 'numeric', month: 'long' });

  /* ---------- markdown, escaped first ---------- */
  function inline(t) {
    return String(t).split(/(`[^`\n]+`)/).map(part => {
      if (/^`[^`\n]+`$/.test(part)) return '<code>' + esc(part.slice(1, -1)) + '</code>';
      return esc(part)
        .replace(/\[([^\]]+)\]\((https:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>')
        .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
        .replace(/(^|[^*\w])\*([^*\n]+)\*(?!\w)/g, '$1<em>$2</em>')
        .replace(/(^|[^\w])_([^_\n]+)_(?!\w)/g, '$1<em>$2</em>');
    }).join('');
  }
  const CALLS = [[/^(idea clave|clave|importante)$/i, 'idea', 'Idea clave'], [/^(ejemplo|ejemplo resuelto|caso)$/i, 'ej', 'Ejemplo'], [/^(ojo|cuidado|error común|atención)$/i, 'ojo', 'Ojo']];
  const isTableSep = l => /^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$/.test(l);
  const cells = l => l.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(x => x.trim());
  const LIST = /^\s*([-*+]|\d+[.)])\s+/;
  function md(src) {
    const L = String(src || '').replace(/\r/g, '').split('\n');
    const out = []; let i = 0;
    const special = l => /^```/.test(l) || /^#{1,4}\s/.test(l) || /^>/.test(l) || LIST.test(l) || /^\s*(-{3,}|\*{3,})\s*$/.test(l) || (/^\s*\|/.test(l));
    while (i < L.length) {
      const l = L[i];
      if (!l.trim()) { i++; continue; }
      if (/^```/.test(l)) {
        const buf = []; i++;
        while (i < L.length && !/^```/.test(L[i])) buf.push(L[i++]);
        i++; out.push('<pre><code>' + esc(buf.join('\n')) + '</code></pre>'); continue;
      }
      const h = l.match(/^(#{1,4})\s+(.*)/);
      if (h) { const lv = Math.min(4, Math.max(2, h[1].length === 1 ? 2 : h[1].length)); out.push('<h' + lv + '>' + inline(h[2].replace(/#+\s*$/, '')) + '</h' + lv + '>'); i++; continue; }
      if (/^\s*(-{3,}|\*{3,})\s*$/.test(l)) { out.push('<hr>'); i++; continue; }
      if (/^>/.test(l)) {
        const buf = [];
        while (i < L.length && /^>/.test(L[i])) buf.push(L[i++].replace(/^>\s?/, ''));
        let body = buf.join('\n'); let kind = null, label = '';
        const m = body.match(/^\s*\*\*([^*:]+?)\s*:?\s*\*\*\s*:?\s*/);
        if (m) { const hit = CALLS.find(c => c[0].test(m[1].trim())); if (hit) { kind = hit[1]; label = hit[2]; body = body.slice(m[0].length).replace(/^\s*([a-záéíóúñ])/, (x, ch) => ch.toUpperCase()); } }
        out.push(kind ? '<aside class="call ' + kind + '"><b>' + label + '</b>' + md(body) + '</aside>' : '<blockquote>' + md(body) + '</blockquote>');
        continue;
      }
      if (/^\s*\|/.test(l) && i + 1 < L.length && isTableSep(L[i + 1])) {
        const head = cells(l); i += 2; const rows = [];
        while (i < L.length && /^\s*\|/.test(L[i])) rows.push(cells(L[i++]));
        out.push('<div class="scroll"><table><thead><tr>' + head.map(c => '<th>' + inline(c) + '</th>').join('') + '</tr></thead><tbody>' +
          rows.map(r => '<tr>' + head.map((_, k) => '<td>' + inline(r[k] ?? '') + '</td>').join('') + '</tr>').join('') + '</tbody></table></div>');
        continue;
      }
      if (LIST.test(l)) {
        const ordered = /^\s*\d/.test(l); const items = [];
        while (i < L.length && (LIST.test(L[i]) || (/^\s{2,}\S/.test(L[i]) && items.length))) {
          if (LIST.test(L[i])) items.push(L[i].replace(LIST, '')); else items[items.length - 1] += ' ' + L[i].trim();
          i++;
        }
        out.push((ordered ? '<ol>' : '<ul>') + items.map(t => '<li>' + inline(t) + '</li>').join('') + (ordered ? '</ol>' : '</ul>'));
        continue;
      }
      const buf = [];
      while (i < L.length && L[i].trim() && !(buf.length && special(L[i]))) buf.push(L[i++].trim());
      out.push('<p>' + inline(buf.join(' ')) + '</p>');
    }
    return out.join('');
  }

  /* ---------- storage: Claude account (db) or this browser ---------- */
  function dbStore(db, id) {
    const col = db.collection('data/users/' + id);
    const q = {};
    return {
      kind: 'cuenta',
      async get(k) { const s = await col.doc(k).get(); return s.exists ? JSON.parse(JSON.stringify(s.data())) : null; },
      set(k, v) { q[k] = (q[k] || Promise.resolve()).catch(() => {}).then(() => col.doc(k).set(v)); return q[k]; },
      async del(k) { await col.doc(k).delete(); },
      async list(kind) { const s = await col.where('kind', '==', kind).get(); return s.docs.map(d => JSON.parse(JSON.stringify(d.data()))); }
    };
  }
  function localStore() {
    const mem = {}; const P = 'sendero:';
    const r = k => { try { const v = localStorage.getItem(P + k); return v ? JSON.parse(v) : (mem[k] ?? null); } catch { return mem[k] ?? null; } };
    const w = (k, v) => { mem[k] = v; try { localStorage.setItem(P + k, JSON.stringify(v)); } catch {} };
    return {
      kind: 'navegador',
      async get(k) { return r(k); },
      async set(k, v) { w(k, v); },
      async del(k) { delete mem[k]; try { localStorage.removeItem(P + k); } catch {} },
      async list(kind) {
        const keys = new Set(Object.keys(mem));
        try { for (let j = 0; j < localStorage.length; j++) { const k = localStorage.key(j); if (k.startsWith(P)) keys.add(k.slice(P.length)); } } catch {}
        return [...keys].map(r).filter(v => v && v.kind === kind);
      }
    };
  }

  /* ---------- the catalog: courses written beforehand, served as files of the app ----------
     cursos/catalogo.json lists the areas and the courses, with the outline of each level that is ready;
     the steps of each lesson live in one file per level. A level without units is still being written. */
  const clip = (v, n) => String(v == null ? '' : v).trim().slice(0, n);
  const okId = v => /^[a-z0-9-]+$/.test(v);
  const okFile = f => typeof f === 'string' && /^cursos\/[a-z0-9_-]+(\/[a-z0-9_-]+)*\.json$/.test(f);
  const copy = v => JSON.parse(JSON.stringify(v));
  function outline(units) {
    const out = (Array.isArray(units) ? units : []).map(u => ({
      title: clip(u && u.title, 60) || 'Unidad',
      sessions: (Array.isArray(u && u.sessions) ? u.sessions : []).map(s => ({
        id: clip(s && s.id, 40), title: clip(s && s.title, 80), desc: clip(s && s.desc, 240),
        points: (Array.isArray(s && s.points) ? s.points : []).map(p => clip(p, 120)).filter(Boolean).slice(0, 4)
      })).filter(s => okId(s.id) && s.title)
    })).filter(u => u.sessions.length);
    return out.length ? out : null;
  }
  function cleanCatalog(v) {
    const areas = (Array.isArray(v && v.areas) ? v.areas : []).map(a => ({ id: clip(a && a.id, 40), name: clip(a && a.name, 40), icon: clip(a && a.icon, 20) || 'spark' })).filter(a => okId(a.id) && a.name);
    const courses = (Array.isArray(v && v.courses) ? v.courses : []).map(k => {
      const given = Array.isArray(k && k.levels) ? k.levels : [];
      const levels = LEVELS.map(name => given.find(l => l && l.name === name)).filter(Boolean).map(l => {
        const units = okFile(l.file) ? outline(l.units) : null;
        return { name: l.name, goal: clip(l.goal, 200), file: units ? l.file : null, units };
      });
      /* the language a course teaches, when it is not Spanish: its phrases in italics are in it.
         py: a course of Python, with an editor to try code */
      const lang = /^[a-z]{2}$/.test(String((k && k.lang) || '')) ? k.lang : null;
      return { id: clip(k && k.id, 40), area: clip(k && k.area, 40), title: clip(k && k.title, 80), desc: clip(k && k.desc, 300), photo: clip(k && k.photo, 40), levels, soon: !!(k && k.soon), ...(lang ? { lang } : {}), ...(k && k.py ? { py: true } : {}) };
    }).filter(k => okId(k.id) && k.title && k.levels.length && areas.some(a => a.id === k.area));
    /* a course with no level ready yet is shown as coming soon */
    courses.forEach(k => { if (!k.levels.some(l => l.units)) k.soon = true; });
    return { areas: areas.filter(a => courses.some(k => k.area === a.id)), courses };
  }
  const levelSize = l => (l && l.units ? l.units.reduce((a, u) => a + u.sessions.length, 0) : 0);
  /* a new course from the catalog: the levels from the one you start at; those still being written come without units */
  function fromCatalog(k, start, exam, courses) {
    const from = Math.max(0, k.levels.findIndex(l => l.name === start));
    const levels = k.levels.slice(from).map(l => ({ name: l.name, goal: l.goal, units: l.units ? copy(l.units) : null }));
    const area = NICHES.find(n => n.id === k.area);
    return {
      kind: 'course', id: uid(), cat: k.id, topic: k.title, niche: k.area, nicheName: area ? area.name : 'General',
      /* the cover is the photo the catalog shows for it */
      ...(photoById(k.photo) ? { photo: k.photo } : {}),
      start: levels[0].name, length: 'media', exam, per: Math.max(0, ...k.levels.map(levelSize)) || 12,
      levels, progress: {}, weak: [], review: [], color: hueFor(courses), createdAt: Date.now()
    };
  }
  /* a course you already have gets the catalog's latest outline: corrected titles, and levels that became ready.
     Progress is kept by lesson id, so nothing done is lost. Returns true when something changed */
  function syncCourse(c, cat) {
    const k = c && c.cat && cat ? cat.courses.find(x => x.id === c.cat) : null; if (!k) return false;
    const before = JSON.stringify([c.topic, c.levels, c.photo]);
    c.topic = k.title;
    /* a course with no cover of its own chosen takes the catalog's */
    if (!c.photo && photoById(k.photo)) c.photo = k.photo;
    c.levels.forEach(lv => {
      const l = k.levels.find(x => x.name === lv.name); if (!l) return;
      if (l.goal) lv.goal = l.goal;
      if (l.units) lv.units = copy(l.units);
    });
    /* levels the catalog added after the course was started join it, in order, from the level it started at on */
    const from = LEVELS.indexOf(c.levels.length ? c.levels[0].name : c.start);
    k.levels.forEach(l => {
      if (LEVELS.indexOf(l.name) > from && !c.levels.some(lv => lv.name === l.name)) c.levels.push({ name: l.name, goal: l.goal, units: l.units ? copy(l.units) : null });
    });
    c.levels.sort((a, b) => LEVELS.indexOf(a.name) - LEVELS.indexOf(b.name));
    return JSON.stringify([c.topic, c.levels, c.photo]) !== before;
  }
  /* a lesson in one of its two sets of exercises: the same cards, with the exercises of "alt" in place of the first ones.
     A lesson done before opens with the set you did not do last time */
  function lessonSet(les, set, code) {
    const alt = set && les && Array.isArray(les.alt) ? les.alt : []; let j = 0;
    return (les && Array.isArray(les.steps) ? les.steps : []).map(r => {
      if (!r || r.type === 'learn') return r;
      const a = alt[j++]; return a && typeof a === 'object' ? a : r;
    }).map(r => cleanStep(r, code)).filter(Boolean);
  }

  /* ---------- lesson steps: each one checked before it is shown, so a broken step is left out instead of breaking the lesson ---------- */
  const str = (v, n) => String(v == null ? '' : v).trim().slice(0, n);
  const BLANK = /_{3,}/;
  /* a small sheet to show with a card or an exercise: up to 14 rows and 8 columns (A to H) of numbers, texts, dates ({d:'2027-03-15'}),
     logicals and formulas ('=SUMA(B2:B5)'), with the format of some columns, named ranges and the date that counts as today */
  const CELL = /^[A-H](?:1[0-4]|[1-9])$/;
  const SHEET_FMTS = ['$', '%', 'fecha', '0,00', '0'];
  const cleanCell = x => (typeof x === 'number' ? (Number.isFinite(x) ? x : null) : typeof x === 'boolean' ? x
    : typeof x === 'string' ? x.slice(0, 120) || null : x && typeof x === 'object' && typeof x.d === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(x.d) ? { d: x.d } : null);
  function cleanSheet(r) {
    if (!Array.isArray(r.grid)) return {};
    const grid = r.grid.slice(0, 14).map(row => (Array.isArray(row) ? row.slice(0, 8) : []).map(cleanCell));
    if (!grid.some(row => row.some(x => x !== null))) return {};
    const out = { grid };
    const fmt = {};
    if (r.fmt && typeof r.fmt === 'object') for (const [k, v] of Object.entries(r.fmt)) if (/^[A-H]$/.test(k) && SHEET_FMTS.includes(v)) fmt[k] = v;
    if (Object.keys(fmt).length) out.fmt = fmt;
    const names = {};
    if (r.names && typeof r.names === 'object') for (const [k, v] of Object.entries(r.names).slice(0, 6)) {
      if (/^[A-Za-zÁÉÍÓÚÑáéíóúñ_][\wÁÉÍÓÚÑáéíóúñ.]{0,30}$/.test(k) && !/^[A-Za-z]{1,3}\d+$/.test(k) && typeof v === 'string' && /^\$?[A-H]\$?\d{1,2}(:\$?[A-H]\$?\d{1,2})?$/.test(v)) names[k] = v;
    }
    if (Object.keys(names).length) out.names = names;
    if (typeof r.hoy === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(r.hoy)) out.hoy = r.hoy;
    for (const k of ['sel', 'ask']) if (typeof r[k] === 'string' && CELL.test(r[k])) out[k] = r[k];
    return out;
  }
  const holes = s => String(s || '').split(BLANK).length - 1;
  function cleanStep(r, code) {
    if (!r || typeof r !== 'object') return null;
    const type = String(r.type || '').toLowerCase();
    const snippet = typeof r.code === 'string' ? r.code.replace(/\r/g, '').replace(/^\n+|\s+$/g, '').slice(0, 1400) : '';
    if (type === 'learn') {
      const text = str(r.text, 900); if (!text) return null;
      return { type, title: str(r.title, 90), text, ...(snippet ? { code: snippet } : {}), ...cleanSheet(r) };
    }
    const q = str(r.q || r.question, 320); if (!q) return null;
    const base = { why: str(r.why, 500), hint: str(r.hint, 240), topic: str(r.topic, 60), ...cleanSheet(r) };
    if (type === 'choice') {
      const options = (Array.isArray(r.options) ? r.options : []).map(o => str(o, 200)).filter(Boolean).slice(0, 4);
      const a = +r.answer;
      if (options.length < 2 || new Set(options).size !== options.length || !Number.isInteger(a) || a < 0 || a >= options.length) return null;
      return { type, q, ...(snippet ? { code: snippet } : {}), options, answer: a, ...base };
    }
    if (type === 'tf') {
      const v = typeof r.answer === 'string' ? fold(r.answer).trim() : r.answer;
      const answer = [true, 'true', 'verdadero', 1].includes(v) ? true : [false, 'false', 'falso', 0].includes(v) ? false : null;
      if (answer == null) return null;
      return { type, q, ...(snippet ? { code: snippet } : {}), answer, ...base };
    }
    if (type === 'fill') {
      const inCode = !!snippet && holes(snippet) > 0;
      const src = inCode ? snippet : str(r.text, 600);
      const blanks = (Array.isArray(r.blanks) ? r.blanks : []).map(b => str(b, 60));
      const n = holes(src);
      if (!n || n > 4 || n !== blanks.length || blanks.some(b => !b)) return null;
      const extra = [...new Set((Array.isArray(r.extra) ? r.extra : []).map(x => str(x, 60)).filter(x => x && !blanks.includes(x)))].slice(0, 4);
      return { type, q, ...(inCode ? { code: src } : { text: src }), blanks, extra, ...base };
    }
    if (type === 'order') {
      const items = (Array.isArray(r.items) ? r.items : []).map(x => String(x == null ? '' : x).replace(/\r/g, '').replace(/\s+$/, '').slice(0, 200)).filter(x => x.trim()).slice(0, 7);
      if (items.length < 3 || new Set(items).size < 2) return null;
      const mono = r.code === true || (code && items.some(x => /^\s|[(){};=]/.test(x)));
      return { type, q, items, ...(mono ? { mono: true } : {}), ...base };
    }
    const choices = () => {
      const options = (Array.isArray(r.options) ? r.options : []).map(o => str(o, 200)).filter(Boolean).slice(0, 4);
      const a = +r.answer;
      return options.length < 2 || new Set(options).size !== options.length || !Number.isInteger(a) || a < 0 || a >= options.length ? null : { options, answer: a };
    };
    /* write code that runs: it is right when it shows what is expected and passes the checks of the exercise */
    if (type === 'code') {
      const solution = typeof r.solution === 'string' ? r.solution.replace(/\r/g, '').replace(/^\n+|\s+$/g, '').slice(0, 1400) : '';
      const expect = typeof r.expect === 'string' ? r.expect.replace(/\r/g, '').slice(0, 4000) : null;
      const tests = typeof r.tests === 'string' ? r.tests.replace(/\r/g, '').trim().slice(0, 4000) : '';
      if (!solution || (expect == null && !tests)) return null;
      const stdin = (Array.isArray(r.stdin) ? r.stdin : []).map(x => String(x == null ? '' : x).slice(0, 200)).slice(0, 20);
      const must = (Array.isArray(r.must) ? r.must : []).filter(m => m && typeof m.re === 'string' && m.re.length <= 120 && reOk(m.re))
        .map(m => ({ re: m.re, msg: str(m.msg, 160) || 'Seguí lo que pide la consigna.' })).slice(0, 4);
      /* files the program finds when it starts: a few short texts with plain names */
      const files = {}; let nf = 0;
      if (r.files && typeof r.files === 'object' && !Array.isArray(r.files)) for (const [k, v] of Object.entries(r.files)) {
        if (nf < 3 && /^[\w-]{1,30}\.(txt|csv)$/.test(k) && typeof v === 'string' && v.length <= 3000) { files[k] = v.replace(/\r/g, ''); nf++; }
      }
      return { type, q, code: snippet, solution, ...(expect != null ? { expect } : {}), ...(tests ? { tests } : {}), ...(stdin.length ? { stdin } : {}), ...(nf ? { files } : {}), ...(must.length ? { must } : {}), ...base };
    }
    /* write a formula in a sheet: it is right when it gives what the solution gives, also with other data and when it is copied */
    if (type === 'formula') {
      if (!base.grid) return null;
      const cell = typeof r.cell === 'string' && CELL.test(r.cell) ? r.cell : '';
      const solution = str(r.solution, 300);
      if (!cell || !/^=/.test(solution)) return null;
      const fill = typeof r.fill === 'string' && /^[A-H](?:1[0-4]|[1-9]):[A-H](?:1[0-4]|[1-9])$/.test(r.fill) ? r.fill : '';
      const must = (Array.isArray(r.must) ? r.must : []).filter(m => m && typeof m.re === 'string' && m.re.length <= 120 && reOk(m.re))
        .map(m => ({ re: m.re, msg: str(m.msg, 160) || 'Seguí lo que pide la consigna.' })).slice(0, 4);
      return { type, q, cell, ...(fill ? { fill } : {}), solution, ...(must.length ? { must } : {}), ...(r.noref === true ? { noref: true } : {}), ...(r.vary === false ? { vary: false } : {}), ...base };
    }
    /* hear a phrase and pick what it says or means */
    if (type === 'listen') {
      const say = str(r.say, 200); const c = choices(); if (!say || !c) return null;
      return { type, q, say, ...c, ...base };
    }
    /* a short dialog with one line missing */
    if (type === 'dialog') {
      const chat = (Array.isArray(r.chat) ? r.chat : []).map(l => (Array.isArray(l) ? [str(l[0], 30), str(l[1], 200)] : null)).filter(l => l && l[1]).slice(0, 8);
      const c = choices();
      if (chat.length < 2 || chat.filter(l => BLANK.test(l[1])).length !== 1 || !c) return null;
      return { type, q, chat, ...c, ...base };
    }
    /* write the answer: a phrase, a word or what a program shows */
    if (type === 'type') {
      const accept = [...new Set((Array.isArray(r.accept) ? r.accept : []).map(a => str(a, 200)).filter(Boolean))].slice(0, 12);
      if (!accept.length) return null;
      const say = str(r.say, 200), text = str(r.text, 300);
      return { type, q, ...(snippet ? { code: snippet } : {}), ...(say ? { say } : {}), ...(text ? { text } : {}), accept, ...(r.exact ? { exact: true } : {}), ...base };
    }
    /* do the sum and write the number */
    if (type === 'number') {
      const answer = Number(r.answer); if (!Number.isFinite(answer)) return null;
      const tol = Number.isFinite(+r.tol) && +r.tol >= 0 && r.tol !== null && r.tol !== '' ? +r.tol : Math.max(0.005, Math.abs(answer) * 0.001);
      const unit = str(r.unit, 12); const text = str(r.text, 300);
      return { type, q, ...(snippet ? { code: snippet } : {}), ...(text ? { text } : {}), answer, tol, ...(unit ? { unit } : {}), ...base };
    }
    /* put each thing in its group */
    if (type === 'classify') {
      const cats = (Array.isArray(r.cats) ? r.cats : []).map(c => str(c, 30)).filter(Boolean).slice(0, 3);
      if (cats.length < 2 || new Set(cats).size !== cats.length) return null;
      const items = (Array.isArray(r.items) ? r.items : []).map(x => (Array.isArray(x) ? [str(x[0], 80), +x[1]] : null))
        .filter(x => x && x[0] && Number.isInteger(x[1]) && x[1] >= 0 && x[1] < cats.length).slice(0, 6);
      if (items.length < 3 || new Set(items.map(x => x[0])).size !== items.length) return null;
      return { type, q, cats, items, ...base };
    }
    if (type === 'match') {
      const L = new Set(), R = new Set();
      const pairs = (Array.isArray(r.pairs) ? r.pairs : [])
        .map(p => (Array.isArray(p) ? [str(p[0], 80), str(p[1], 80)] : p && typeof p === 'object' ? [str(p.a ?? p.left, 80), str(p.b ?? p.right, 80)] : null))
        .filter(p => p && p[0] && p[1] && !L.has(p[0]) && !R.has(p[1]) && L.add(p[0]) && R.add(p[1])).slice(0, 5);
      if (pairs.length < 3) return null;
      return { type, q, pairs, ...base };
    }
    return null;
  }
  const reOk = s => { try { new RegExp(s); return true; } catch { return false; } };
  /* ---------- checking what was written ----------
     a phrase: without caring about capitals, accents, punctuation or contractions (I'm and I am are the same).
     exact: what a program shows, as it is, only without spaces at the ends */
  const CONTR = { "i'm": 'i am', "you're": 'you are', "we're": 'we are', "they're": 'they are', "it's": 'it is', "he's": 'he is', "she's": 'she is', "that's": 'that is',
    "what's": 'what is', "where's": 'where is', "there's": 'there is', "here's": 'here is', "how's": 'how is', "who's": 'who is', "isn't": 'is not', "aren't": 'are not', "wasn't": 'was not',
    "weren't": 'were not', "don't": 'do not', "doesn't": 'does not', "didn't": 'did not', "can't": 'cannot', "couldn't": 'could not', "won't": 'will not', "wouldn't": 'would not',
    "shouldn't": 'should not', "haven't": 'have not', "hasn't": 'has not', "i'd": 'i would', "you'd": 'you would', "i'll": 'i will', "you'll": 'you will', "we'll": 'we will',
    "it'll": 'it will', "i've": 'i have', "you've": 'you have', "we've": 'we have', "they've": 'they have', "let's": 'let us', 'can not': 'cannot' };
  const NOAP = { im: 'i am', youre: 'you are', theyre: 'they are', whats: 'what is', wheres: 'where is', thats: 'that is', theres: 'there is', isnt: 'is not', arent: 'are not',
    wasnt: 'was not', dont: 'do not', doesnt: 'does not', didnt: 'did not', cant: 'cannot', couldnt: 'could not', wouldnt: 'would not', shouldnt: 'should not', havent: 'have not',
    hasnt: 'has not', ive: 'i have', youve: 'you have' };
  function said(s) {
    let t = fold(String(s == null ? '' : s)).toLowerCase().replace(/[’‘`´]/g, "'").replace(/[“”"«»]/g, ' ').replace(/[.,!?¿¡;:()]/g, ' ').replace(/\s+/g, ' ').trim();
    t = t.replace(/[a-z]+'[a-z]+|can not/g, w => CONTR[w] || w);
    /* on a phone the apostrophe is often left out: im, dont, whats */
    t = t.replace(/\b[a-z]+\b/g, w => NOAP[w] || w);
    return t.replace(/\s+/g, ' ').trim();
  }
  const typedOk = (st, v) => {
    const got = String(v == null ? '' : v).trim(); if (!got) return false;
    return st.exact ? st.accept.some(a => a.trim() === got) : st.accept.some(a => said(a) === said(got));
  };
  /* a number as people write it here (12.500,50), or with a point for decimals (12500.5): any reading that fits counts */
  function numReads(v) {
    const s = String(v == null ? '' : v).replace(/\s/g, '').replace(/^(us\$|u\$s|\$)/i, '').replace(/%$/, '').replace(/^\+/, '');
    if (!/^-?[\d.,]+$/.test(s) || !/\d/.test(s)) return [];
    const out = new Set();
    const es = s.replace(/\./g, '').replace(',', '.'), en = s.replace(/,/g, '');
    for (const x of [es, en]) if (/^-?\d+(\.\d+)?$/.test(x)) out.add(Number(x));
    if (/^-?\d+(\.\d+)?$/.test(s)) out.add(Number(s));
    return [...out].filter(Number.isFinite);
  }
  const numOk = (st, v) => numReads(v).some(n => Math.abs(n - st.answer) <= st.tol + 1e-9);
  const lessonOk = steps => Array.isArray(steps) && steps.some(s => s && s.type === 'learn') && steps.filter(s => s && s.type !== 'learn').length >= 3;
  const TF = b => (b ? 'Verdadero' : 'Falso');
  /* ---------- code: a light highlighter for the editor blocks (keywords, strings, numbers, comments, calls) ---------- */
  const KW = new Set(('def return if else elif for while in import from as class function const let var new try except catch finally with lambda async await yield break continue pass raise throw switch case default do of not and or is del global True False None true false null undefined this self print len range input int str float bool list dict set tuple type echo public private static void ' +
    /* Blood */ 'fn pub priv namespace struct enum match test assert loop needs fails fail mut move u8 u16 u32 u64 i8 i16 i32 i64 f32 f64 Vec Option Result Map ' +
    'SELECT FROM WHERE JOIN LEFT RIGHT INNER OUTER ON GROUP BY ORDER INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE AND OR NOT AS LIMIT HAVING DISTINCT COUNT SUM AVG MAX MIN NULL IS IN LIKE BETWEEN').split(' '));
  function hl(src) {
    const s = String(src || ''); const re = /(^|[ \t])((?:#|\/\/|--) [^\n]*)|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)/gm;
    let out = '', last = 0, m;
    while ((m = re.exec(s))) {
      if (!m[0]) { re.lastIndex++; continue; }
      out += esc(s.slice(last, m.index));
      if (m[2]) out += esc(m[1]) + '<span class="tc">' + esc(m[2]) + '</span>';
      else if (m[3]) out += '<span class="ts">' + esc(m[3]) + '</span>';
      else if (m[4]) out += '<span class="tn">' + m[4] + '</span>';
      else out += KW.has(m[5]) ? '<span class="tk">' + m[5] + '</span>' : /^\s*\(/.test(s.slice(re.lastIndex)) ? '<span class="tf">' + m[5] + '</span>' : m[5];
      last = re.lastIndex;
    }
    return out + esc(s.slice(last));
  }

  return { PHOTOS, photoOf, photoById, autoPhoto, photoChoices, HUES, hueFor, norm, nicheIcon, exKey, reviewAdd, reviewCount, reviewGrade, reviewDue, reviewTotal, reviewNext, whenIs, BOX_DAYS, QUESTS, questsOf, questTrack, questMonth, Q_PTS, Q_BONUS, ACH, achOf, newAch, MILESTONES, certsOf, levelDate, fullDate, streakOf, addDay, weekOf, todayCount, longDate, stonesOf, courseDone, upgrade, covered, pileOf, todayDone, hoursLeft, wobbly, useCuna, autoCunas, plantWeeks, monday, shift, CUNA_MAX, WARDROBE, NICK_MAX, nickClean, nickOf, nameFull, nameFirst, avatarOf, AVATARS, avatarPics, avatarOk, progressOf, owned, newItems, wearItem, esc, fold, today, pdate, daysUntil, num, uid, plural, LEVELS, NICHES, LENGTHS, lenOf, GRADE_WORDS, need, accOf, sessionsOf, walk, markGone, levelDone, stats, curLevel, md, inline, hl, dbStore, localStore, cleanCatalog, fromCatalog, syncCourse, lessonSet, levelSize, cleanStep, lessonOk, TF, typedOk, numOk, numReads, said, PTS, lessonPts, reviewPts, REVIEW_BYTES, utf8Len };
})();
