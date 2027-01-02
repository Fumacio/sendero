{
  const SD = window.SD, V1 = window.V1, V2 = window.V2;
  const { today, uid, walk, levelDone, md, inline, esc, stats } = SD;
  const app = document.getElementById('app');
  const $ = id => document.getElementById(id);
  const FALLBACK = 'sendero:sin-cuenta';
  /* where Sendero runs: inside Claude (the test version), or as its own site and apps with an optional account */
  const PL = window.PLAT || { own: false, native: false, platform: 'web' };
  const newProfile = () => SD.upgrade({ kind: 'profile', active: null, streak: { last: '', n: 0 }, xp: 0, days: {}, best: 0, goal: 1, rate: 1, cmode: 'map' });
  const S = {
    view: 'boot', tab: 'home', cmode: 'map', mode: 'navegador', me: null, voice: false, ttsState: null, cat: null, catErr: false, loaded: false,
    store: SD.localStore(), own: !!PL.own, native: !!PL.native, platform: PL.platform || 'web', acct: null, site: PL.site || '', version: PL.version || '',
    profile: newProfile(),
    courses: [], course: null, sheet: null, sheetFrom: null, ls: null, res: null, lv: 0, edit: null, swq: '', scrollCur: false,
    notice: null, dark: false, fresh: false, trailFrom: null, dl: null, afterNick: null,
    form: { niche: 'prog', course: 'python', start: 'Principiante', goal: 1, examOn: false, date: '', target: 8 }
  };
  const TABS = { home: V1.home, course: V1.course, review: V2.review, profile: V2.profile };

  /* ---------- toast ---------- */
  let toastT;
  function toast(msg, ms = 3600) {
    let t = document.querySelector('.toast');
    if (!t) { t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); document.body.append(t); }
    t.textContent = msg; clearTimeout(toastT); toastT = setTimeout(() => t.remove(), ms);
  }

  /* ---------- sounds and a short buzz when you answer, like in a game; they can be turned off in the profile ---------- */
  const SFX = (() => {
    let ctx = null;
    const ac = () => {
      if (!ctx) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; ctx = new C(); }
      if (ctx.state === 'suspended') ctx.resume().catch(() => {});
      return ctx;
    };
    function tone(c, t0, fq, d, type, g, f2) {
      const o = c.createOscillator(), v = c.createGain();
      o.type = type; o.frequency.setValueAtTime(fq, t0); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t0 + d);
      v.gain.setValueAtTime(.0001, t0); v.gain.exponentialRampToValueAtTime(g, t0 + .015); v.gain.exponentialRampToValueAtTime(.0001, t0 + d);
      o.connect(v); v.connect(c.destination); o.start(t0); o.stop(t0 + d + .03);
    }
    /* a stone set on another: a short knock of filtered noise over a low thud */
    function knock(c, t0, g) {
      const len = Math.floor(c.sampleRate * .07), b = c.createBuffer(1, len, c.sampleRate), d = b.getChannelData(0);
      for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 5);
      const src = c.createBufferSource(), bp = c.createBiquadFilter(), v = c.createGain();
      src.buffer = b; bp.type = 'bandpass'; bp.frequency.value = 1400; bp.Q.value = 1.2; v.gain.value = g;
      src.connect(bp); bp.connect(v); v.connect(c.destination); src.start(t0);
      tone(c, t0, 150, .12, 'sine', g * .6, 70);
    }
    const SOUNDS = {
      ok: (c, t) => { tone(c, t, 659, .11, 'triangle', .09); tone(c, t + .08, 988, .2, 'triangle', .09); },
      no: (c, t) => { tone(c, t, 233, .16, 'sine', .1, 196); tone(c, t + .11, 185, .24, 'sine', .08, 147); },
      done: (c, t) => [523, 659, 784, 1047].forEach((fq, i) => tone(c, t + i * .1, fq, .26, 'triangle', .08)),
      stone: (c, t) => { knock(c, t, .35); knock(c, t + .13, .16); },
      level: (c, t) => { knock(c, t, .3); [659, 784, 988, 1319].forEach((fq, i) => tone(c, t + .18 + i * .09, fq, .3, 'triangle', .08)); }
    };
    return (name, delay = 0) => {
      if (!S.profile.sound) return;
      try { const c = ac(); if (c) SOUNDS[name](c, c.currentTime + .01 + delay); } catch {}
    };
  })();
  const buzz = ms => { if (!S.profile.sound) return; if (PL.buzz) { PL.buzz(ms); return; } try { if (navigator.vibrate) navigator.vibrate(ms); } catch {} };
  const feel = ok => { SFX(ok ? 'ok' : 'no'); if (!ok) buzz(40); };

  /* ---------- theme: light, dark or the system's; theme.js applies the saved one before the first paint ---------- */
  const mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  const darkNow = () => S.profile.theme === 'dark' || (S.profile.theme !== 'light' && !!(mq && mq.matches));
  function applyTheme() {
    const t = S.profile.theme, r = document.documentElement;
    if (t === 'light' || t === 'dark') r.dataset.theme = t; else delete r.dataset.theme;
    try { localStorage.setItem('sendero:tema', t); } catch {}
  }
  if (mq && mq.addEventListener) mq.addEventListener('change', () => { if (S.profile.theme === 'system' && S.view !== 'lesson') render(); });

  /* ---------- opening the app: cuñas for the days you missed, weeks that got planted, Hito's clothes ---------- */
  function settle() {
    const p = SD.upgrade(S.profile); let changed = false;
    if (typeof p.okTotal !== 'number') {
      p.okTotal = S.courses.reduce((a, c) => a + walk(c).list.filter(x => x.st === 'done').reduce((b, x) => b + Math.round(SD.accOf(x.p) * SD.lenOf(c).ex), 0), 0);
      changed = true;
    }
    if (!p.summit && S.courses.some(SD.courseDone)) { p.summit = true; changed = true; }
    if (typeof p.lessons !== 'number') { p.lessons = S.courses.reduce((a, c) => a + walk(c).list.filter(x => x.st === 'done').length, 0); changed = true; }
    if (typeof p.perfect !== 'number') { p.perfect = S.courses.reduce((a, c) => a + Object.values(c.progress || {}).filter(x => x && SD.accOf(x) >= 1).length, 0); changed = true; }
    if (typeof p.lvls !== 'number') { p.lvls = SD.certsOf(S.courses).filter(x => !x.course).length; changed = true; }
    if (typeof p.mastered !== 'number') { p.mastered = 0; changed = true; }
    if (typeof p.qDays !== 'number') { p.qDays = 0; changed = true; }
    /* a profile picture at random the first time; it stays until the person picks another */
    if (!SD.avatarOk(p)) { p.avatar = Math.floor(Math.random() * SD.AVATARS.length); changed = true; }
    /* achievements already reached are marked the first time, without announcing them */
    const hadAch = !!p.ach; if (SD.newAch(p).length || !hadAch) changed = true;
    const qd = p.q && p.q.d; SD.questsOf(p, SD.reviewCount(S.courses)); if (p.q.d !== qd) changed = true;
    const held = SD.autoCunas(p), planted = SD.plantWeeks(p), items = SD.newItems(p);
    if (held.length || planted.length || items.length) changed = true;
    /* the new features are announced once to people who already studied; someone new finds them as they go */
    /* the news is for people who used Sendero before; the second one tells them about the catalog */
    if (!(p.news >= 2) && (S.own || !(p.lessons > 0 || Object.keys(p.days || {}).length))) { p.news = 2; changed = true; }
    S.notice = held.length ? { type: 'held', n: held.length } : planted.length ? { type: 'planted' } : items.length ? { type: 'items', ids: items.map(x => x.id) } : !(p.news >= 2) ? { type: 'news' } : null;
    window.HITO.setWear(p.wear); applyTheme();
    /* without an account and with nothing studied, nothing is written on the device */
    if (changed && !(S.own && !S.acct && !S.courses.length)) saveProfile();
  }
  /* what the day's stone left: this week's pile, the streak, and the week planted if it was the seventh */
  const stoneRes = planted => ({ kinds: SD.pileOf(S.profile), streak: SD.streakOf(S.profile), plant: planted[0] || null, cunas: S.profile.cunas, weeks: S.profile.planted.length });

  /* ---------- render ---------- */
  function focusKey(el) {
    if (!el || el === document.body || !app.contains(el)) return null;
    if (el.id) return '#' + CSS.escape(el.id);
    const a = el.dataset && el.dataset.act; if (!a) return null;
    let s = `[data-act="${CSS.escape(a)}"]`;
    for (const k of ['v', 'k', 'cid', 'sid', 'li', 'ui']) if (el.dataset[k] != null) s += `[data-${k}="${CSS.escape(el.dataset[k])}"]`;
    return s;
  }
  function refocus(key) {
    if (!key) return false;
    const el = [...app.querySelectorAll(key)].find(x => x.getClientRects().length && !x.disabled);
    if (el) el.focus({ preventScroll: true });
    return !!el;
  }
  /* ---------- drawing a screen again: only what changed is touched, so pictures don't reload,
     animations don't start over and scroll positions stay. A different data-key means a different thing: it is replaced. ---------- */
  const keyOf = n => (n.nodeType === 1 ? n.getAttribute('data-key') : null);
  const alike = (a, b) => a.nodeType === b.nodeType && (a.nodeType !== 1 || (a.nodeName === b.nodeName && keyOf(a) === keyOf(b) && a.id === b.id));
  function patchAttrs(a, b) {
    for (let i = a.attributes.length - 1; i >= 0; i--) { const t = a.attributes[i]; if (!b.hasAttributeNS(t.namespaceURI, t.localName)) a.removeAttributeNS(t.namespaceURI, t.localName); }
    for (const t of b.attributes) if (a.getAttributeNS(t.namespaceURI, t.localName) !== t.value) a.setAttributeNS(t.namespaceURI, t.name, t.value);
  }
  function patchNode(a, b) {
    if (a.nodeType !== 1) { if (a.nodeValue !== b.nodeValue) a.nodeValue = b.nodeValue; return; }
    /* what is inside is drawn by someone else (Google's button): only these two switch */
    if (a.hasAttribute('data-keep')) { for (const k of ['inert', 'hidden']) if (a.hasAttribute(k) !== b.hasAttribute(k)) a.toggleAttribute(k, b.hasAttribute(k)); return; }
    patchAttrs(a, b);
    const tag = a.nodeName;
    if (tag === 'TEXTAREA') { if (a !== document.activeElement && a.value !== b.value) a.value = b.value; return; }
    if (tag === 'INPUT') {
      if (a.type === 'checkbox' || a.type === 'radio') a.checked = b.hasAttribute('checked');
      else { const v = b.getAttribute('value') ?? ''; if (a !== document.activeElement && a.value !== v) a.value = v; }
    }
    patchKids(a, b);
    if (tag === 'SELECT') { const o = b.querySelector('option[selected]'); if (o && a.value !== o.value) a.value = o.value; }
  }
  function patchKids(a, b) {
    let ao = a.firstChild, bo = b.firstChild;
    while (bo) {
      const next = bo.nextSibling;
      if (ao && alike(ao, bo)) { patchNode(ao, bo); ao = ao.nextSibling; }
      else {
        /* an old node a few places further on is the same thing: the ones before it went away */
        let m = ao, k = 0; while (m && k < 4 && !alike(m, bo)) { m = m.nextSibling; k++; }
        if (m && k < 4) {
          while (ao !== m) { const x = ao.nextSibling; a.removeChild(ao); ao = x; }
          patchNode(ao, bo); ao = ao.nextSibling;
        } else a.insertBefore(bo, ao);
      }
      bo = next;
    }
    while (ao) { const x = ao.nextSibling; a.removeChild(ao); ao = x; }
  }
  function patchHTML(el, html) {
    const t = document.createElement('template'); t.innerHTML = html;
    patchKids(el, t.content);
  }
  /* a new screen is drawn from scratch; the same screen drawn again is patched */
  function screenKey() {
    if (S.view === 'auth') return 'auth:' + (S.au ? S.au.mode : '');
    if (S.view === 'ob') return 'ob:' + (S.ob ? S.ob.step : '');
    if (S.view !== 'lesson') return S.view;
    const L = S.ls; if (!L) return 'lesson';
    return 'lesson:' + (L.loading ? 'load' : L.err ? 'err' : L.back != null ? 'b' + L.back : 'k' + L.k);
  }
  let lastScreen = null, lastVisit = null, seer = null;
  /* a picture that idles starts moving when at least half of it is in view, once per visit */
  function lookOut() {
    const els = app.querySelectorAll('img[data-live]'); if (!els.length) return;
    if (!('IntersectionObserver' in window)) { els.forEach(el => window.HITO.wake(el)); return; }
    if (!seer) seer = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { seer.unobserve(e.target); window.HITO.wake(e.target); } }), { threshold: .5 });
    els.forEach(el => { if (el._look !== el.dataset.visit) { el._look = el.dataset.visit; seer.observe(el); } });
  }

  function page() {
    if (S.view === 'boot' || S.view === 'welcome') return V1.welcome(S);
    if (S.view === 'setup') return V1.setup(S);
    if (S.view === 'ob') return V1.onboard(S);
    if (S.view === 'auth') return V1.auth(S);
    if (S.view === 'shell') return V1.shell(S, TABS[S.tab](S));
    return V2[S.view](S);
  }
  let shType = null;
  function render() {
    const fk = focusKey(document.activeElement);
    const old = app.querySelector('.sheet'); const shTop = old ? old.scrollTop : 0; const prevType = shType;
    S.dark = darkNow(); if (PL.bars) PL.bars(S.dark);
    /* a visit: a screen, or a tab, or another course, newly shown; pictures that idle start moving again on each */
    const sk = screenKey(), vk = sk + '|' + (S.view === 'shell' ? S.tab + ':' + (S.course ? S.course.id : '') : '');
    if (vk !== lastVisit) { S.visit = (S.visit || 0) + 1; lastVisit = vk; if (seer) { seer.disconnect(); seer = null; } }
    const html = page() + V2.sheet(S);
    const fresh = sk !== lastScreen || !app.firstChild;
    /* a password being typed is never in the HTML: it is carried over by hand */
    const pws = !fresh && S.view === 'auth' ? [...app.querySelectorAll('#aupw, #aucode')].map(i => [i.id, i.value]) : [];
    if (fresh) app.innerHTML = html; else patchHTML(app, html);
    for (const [id, v] of pws) { const n = $(id); if (n && !n.value && v) n.value = v; }
    lastScreen = sk;
    S.fresh = false;
    /* a trail starts at its newest end; once there, it stays where you scrolled it */
    app.querySelectorAll('.trail').forEach(tr => { if (!tr._end) { tr.scrollLeft = tr.scrollWidth; tr._end = true; } });
    lookOut(); markLang();
    if (S.view === 'auth') gPaint();
    shType = S.sheet ? S.sheet.type : null;
    document.body.style.overflow = S.sheet ? 'hidden' : '';
    if (S.view === 'lesson') afterLesson();
    if (S.scrollCur && S.view === 'shell' && S.tab === 'course') {
      S.scrollCur = false;
      const n = app.querySelector('.nd.cur, .lr.cur') || app.querySelector('.ms.ready');
      const r = n && n.getBoundingClientRect();
      if (r && (r.top < 70 || r.bottom > innerHeight - 80)) n.scrollIntoView({ block: 'center' });
    }
    const sh = app.querySelector('.sheet');
    if (sh && prevType === shType) sh.scrollTop = shTop;
    if (sh && prevType !== shType) { (sh.querySelector('[data-autofocus]') || sh.querySelector('button:not([disabled])'))?.focus({ preventScroll: true }); return; }
    /* a form newly shown: its first box is ready to type in */
    if (fresh && !sh && S.view === 'auth') { const af = app.querySelector('[data-autofocus]'); if (af) { af.focus({ preventScroll: true }); return; } }
    /* once an answer is checked, Continue takes the focus unless something still on screen has it */
    if (refocus(fk)) return;
    const L = S.ls; if (sh || S.view !== 'lesson' || !L) return;
    if (L.back != null) app.querySelector('.fb [data-act="llive"]')?.focus({ preventScroll: true });
    else if (L.cur && L.cur.checked) app.querySelector('.fb [data-act="lnext"]')?.focus({ preventScroll: true });
    /* an answer to write: the box is ready to type in as soon as the exercise appears */
    else if (L.cur && !L.cur.fx && app.querySelector('.lsn input[data-f="typed"]')) { L.cur.fx = true; app.querySelector('.lsn input[data-f="typed"]').focus({ preventScroll: true }); }
    else if (L.cur && !L.cur.fx && $('xfx') && matchMedia('(hover:hover) and (pointer:fine)').matches) { L.cur.fx = true; const x = $('xfx'); x.focus({ preventScroll: true }); x.setSelectionRange(x.value.length, x.value.length); }
  }
  function go(view) {
    if ((S.view === 'lesson' || S.view === 'read') && view !== S.view) stopTTS();
    S.view = view; S.sheet = null; S.fresh = true; render(); window.scrollTo(0, 0);
  }
  function toTab(tab) {
    if (S.view === 'lesson' || S.view === 'read') stopTTS();
    S.view = 'shell'; S.tab = TABS[tab] ? tab : 'home'; S.sheet = null;
    if (S.tab === 'course') S.scrollCur = true;
    window.scrollTo(0, 0); render(); idleAgain();
  }
  function openSheet(sheet) { S.sheetFrom = focusKey(document.activeElement); S.sheet = sheet; render(); }
  function closeSheet() {
    if (S.sheet && S.sheet.type === 'keep') { PL.drop(); if (S.au) { S.au.busy = false; S.au.note = 'No entraste: en este dispositivo no cambió nada.'; } }
    S.sheet = null; S.afterNick = null; render(); refocus(S.sheetFrom); S.sheetFrom = null; idleAgain();
  }

  /* the feedback panel is fixed at the bottom: keep room for it, and once an answer is checked bring the answer into view */
  function afterLesson() {
    drawLines();
    const U0 = S.ls && S.ls.back == null && S.ls.cur;
    if (U0 && U0.sayAuto && !S.sheet) { U0.sayAuto = false; setTimeout(() => { if (S.ls && S.ls.cur === U0 && !U0.checked) sayStep(false); }, 350); }
    app.querySelectorAll('.edta').forEach(ta => syncScroll(ta));
    const fb = app.querySelector('.fb'), m = app.querySelector('.lsn'); if (!fb || !m) return;
    m.style.paddingBottom = fb.offsetHeight + 28 + 'px';
    if (S.ls) S.ls.anim = false;
    const U = S.ls && S.ls.back == null && S.ls.cur; if (!U || !U.checked || U.seen) return;
    U.seen = true;
    const a = app.querySelector('.lsn .ia'); if (!a) return;
    const r = a.getBoundingClientRect(); const lim = innerHeight - fb.offsetHeight - 12;
    if (r.bottom > lim) window.scrollBy({ top: Math.min(r.bottom - lim, r.top - 76), behavior: 'smooth' });
  }
  function paintBar() {
    const L = S.ls; const b = app.querySelector('.lbar'); if (!L || !b) return;
    const p = V2.lessonPct(L); b.firstElementChild.style.width = p + '%'; b.setAttribute('aria-valuenow', p);
  }

  /* ---------- saving: the Claude account, or this browser if the account can't be written ---------- */
  async function save(key, val) {
    const st = S.store;
    try { await st.set(key, val); return; } catch {}
    if (st.kind !== 'cuenta') { toast('No se pudo guardar el progreso.'); return; }
    await new Promise(r => setTimeout(r, 1500));
    if (S.store === st) { try { await st.set(key, val); return; } catch {} }
    if (S.store === st) {
      S.mode = 'navegador'; S.store = SD.localStore();
      try { if (S.me && S.me.id) localStorage.setItem(FALLBACK, S.me.id); } catch {}
      await S.store.set('profile', S.profile);
      for (const c of S.courses) await S.store.set('c_' + c.id, c);
      toast('No se pudo guardar en tu cuenta. Por ahora tu progreso se guarda en este navegador.');
      if (S.view === 'shell') render();
    }
    await S.store.set(key, val);
  }
  const saveCourse = c => save('c_' + c.id, c);
  const saveProfile = () => save('profile', S.profile);
  /* the optional nickname: when set, the app shows it instead of the account name */
  function setNick(v) {
    const n = SD.nickClean(v);
    if (n !== SD.nickOf(S.profile)) { S.profile.nick = n; saveProfile(); }
    const a = S.afterNick; S.afterNick = null;
    if (a && SD.nameFull(S.profile, S.me)) { openCert(a.cid, a.li); return; }
    closeSheet(); /* no toast: the new name shows right where the sheet was opened, and a toast would cover it */
  }
  let profT;
  const saveProfileSoon = () => { clearTimeout(profT); profT = setTimeout(saveProfile, 800); };
  const lessonKey = (cid, sid) => 'l_' + cid + '_' + sid;
  const docKey = (cid, sid) => 'd_' + cid + '_' + sid;

  /* ---------- the catalog: courses and lessons are files of the app, fetched once and kept ---------- */
  const getJSON = url => fetch(url, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  const CAT = { p: null, files: new Map() };
  function loadCatalog() {
    if (S.cat) return Promise.resolve(S.cat);
    if (!CAT.p) {
      S.catErr = false;
      const p = CAT.p = getJSON('cursos/catalogo.json').then(v => {
        const cat = SD.cleanCatalog(v); if (!cat.courses.length) throw new Error('empty');
        S.cat = cat; syncAll(); return cat;
      });
      p.catch(() => { if (CAT.p !== p) return; CAT.p = null; S.catErr = true; if (S.view === 'setup') render(); });
    }
    return CAT.p;
  }
  /* the courses you have take the catalog's latest outline; the form points at a course of the catalog */
  function syncAll() {
    if (!S.cat) return;
    fixForm();
    if (S.loaded) S.courses.forEach(c => { if (SD.syncCourse(c, S.cat)) saveCourse(c); });
    if (S.view === 'setup' || S.view === 'shell') render();
    if (S.loaded && S.course) warm(S.course);
  }
  /* the form always names a course of the chosen area, and a level of it that is ready */
  function fixForm() {
    const F = S.form, cat = S.cat; if (!cat || !cat.areas.length) return;
    if (!cat.areas.some(a => a.id === F.niche)) F.niche = cat.areas[0].id;
    const list = cat.courses.filter(k => k.area === F.niche);
    let k = list.find(x => x.id === F.course);
    if (!k) { k = list.find(x => !x.soon) || list[0]; F.course = k.id; }
    const l = k.levels.find(x => x.name === F.start);
    if (!l || !l.units) { const r = k.levels.find(x => x.units); F.start = r ? r.name : k.levels[0].name; }
  }
  function newCourse() {
    Object.assign(S.form, { examOn: false, date: '', goal: S.profile.goal || 1 });
    fixForm(); go('setup');
    if (!S.cat) loadCatalog().catch(() => {});
  }
  function levelData(path) {
    if (!CAT.files.has(path)) {
      const p = getJSON(path).then(arr => new Map((Array.isArray(arr) ? arr : []).filter(l => l && typeof l.id === 'string').map(l => [l.id, l])));
      p.catch(() => { if (CAT.files.get(path) === p) CAT.files.delete(path); });
      CAT.files.set(path, p);
    }
    return CAT.files.get(path);
  }
  /* the file that holds a lesson: the one of its level, in the catalog */
  function fileOf(c, sid) {
    const k = S.cat && S.cat.courses.find(x => x.id === c.cat); if (!k) return null;
    const s = walk(c).list.find(x => x.id === sid); if (!s) return null;
    const l = k.levels.find(x => x.name === c.levels[s.li].name);
    return (l && l.file) || null;
  }
  async function catLesson(c, sid) {
    await loadCatalog();
    const f = fileOf(c, sid); if (!f) return null;
    return (await levelData(f)).get(sid) || null;
  }
  /* the file of the next lesson is fetched ahead, so it opens at once */
  function warm(c) {
    const nx = c && c.cat && S.cat ? walk(c).cur : null; const f = nx && fileOf(c, nx.id);
    if (f) levelData(f).catch(() => {});
  }
  /* a lesson's steps in one of its two sets of exercises; a course from before the catalog only has the lessons it saved */
  async function stepsOf(c, sid, set) {
    if (c.cat) { const les = await catLesson(c, sid); return les ? SD.lessonSet(les, set, c.niche === 'prog') : null; }
    const rec = await S.store.get(lessonKey(c.id, sid));
    return rec && SD.lessonOk(rec.steps) ? rec.steps : null;
  }
  /* a course from before the catalog opens only the lessons it saved: the next one is looked up ahead, so no screen offers a lesson that is gone */
  const asked = new Set();
  async function checkSaved(c, sid) {
    const key = c.id + '/' + sid; if (c.cat || asked.has(key)) return false; asked.add(key);
    let rec = null; try { rec = await S.store.get(lessonKey(c.id, sid)); } catch { asked.delete(key); return false; }
    if (rec && SD.lessonOk(rec.steps)) return false;
    SD.markGone(c.id, sid); return true;
  }
  const checkGone = c => { const cur = c && !c.cat ? walk(c).cur : null; return cur ? checkSaved(c, cur.id) : Promise.resolve(false); };
  const newRun = o => ({ steps: [], i: 0, k: -1, from: null, retry: [], first: {}, okd: {}, run: 0, cur: null, err: null, t0: Date.now(), hist: [], back: null, ...o });
  async function openLesson(sid, cid) {
    if (cid && !pickCourse(cid)) return;
    const c = S.course; if (!c) return;
    const s = walk(c).list.find(x => x.id === sid); if (!s) return;
    if (s.st === 'lock') { openSheet({ type: 'session', sid }); return; }
    stopTTS();
    /* a lesson done before comes back with the other set of exercises */
    const set = c.cat && s.p ? 1 - (s.p.set | 0) : 0;
    const L = S.ls = newRun({ s, cid: c.id, cat: !!c.cat, set, color: c.color, stones: SD.stonesOf(c, s.li), loading: true, py: V1.isPy(S, c) });
    go('lesson');
    let steps = null, failed = false;
    try { steps = await stepsOf(c, sid, set); } catch { failed = true; }
    if (S.ls !== L) return;
    L.loading = false;
    if (steps && SD.lessonOk(steps)) {
      L.steps = steps; advance(L);
      /* the lesson after this one, looked up while this one is done, so the end knows whether it exists */
      if (!c.cat) { const w = walk(c).list; const i = w.findIndex(x => x.id === sid); const nx = i >= 0 ? w[i + 1] : null; if (nx && nx.st !== 'done') checkSaved(c, nx.id); }
      return;
    }
    L.net = failed; if (!failed && !c.cat) SD.markGone(c.id, sid);
    L.err = failed ? 'No pudimos abrir la lección. Revisá tu conexión y probá de nuevo.'
      : c.cat ? 'Esta lección todavía no está lista. Probá de nuevo más tarde.'
      : 'Este curso es de la versión de prueba y ya no suma lecciones nuevas. Podés seguir con un curso del catálogo.';
    render();
  }
  /* main steps in order, then the exercises you missed, until each one is right */
  function advance(L) {
    if (L.i < L.steps.length) { L.k = L.i; L.from = 'main'; }
    else if (L.err) { L.k = -1; L.from = null; }
    else if (L.retry.length) { L.k = L.retry[0]; L.from = 'retry'; }
    else { L.k = null; L.cur = null; finishLesson(L); return; }
    L.cur = L.k >= 0 ? prep(L.steps[L.k]) : null; L.anim = true;
    if (S.view === 'lesson' && S.ls === L) { if (L.back != null) paintBar(); else { render(); window.scrollTo(0, 0); } }
  }
  const shuffle = a => { for (let k = a.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [a[k], a[j]] = [a[j], a[k]]; } return a; };
  const perm = n => shuffle([...Array(n).keys()]);
  function prep(st) {
    const U = { checked: false, ok: null, hint: false, pick: null, seen: false };
    if (st.type === 'choice') U.view = perm(st.options.length);
    if (st.type === 'fill') { U.toks = shuffle([...st.blanks, ...(st.extra || [])].map(t => ({ t }))); U.fills = st.blanks.map(() => null); }
    if (st.type === 'order') { let p, n = 0; do { p = perm(st.items.length); } while (n++ < 8 && p.every((v, i) => st.items[v] === st.items[i])); U.pool = p; U.seq = []; }
    if (st.type === 'match') Object.assign(U, { lv: perm(st.pairs.length), rv: perm(st.pairs.length), matched: [], selL: null, selR: null, bad: null, miss: 0 });
    if (st.type === 'listen' || st.type === 'dialog') U.view = perm(st.options.length);
    if (st.type === 'type' || st.type === 'number') U.val = '';
    if (st.type === 'classify') { U.cls = st.items.map(() => null); U.order = perm(st.items.length); }
    /* a code exercise you get back to starts with what you wrote last time */
    if (st.type === 'code') { const L = S.ls; const kept = L && L.mem && L.k != null ? L.mem[L.k] : null; Object.assign(U, { code: kept != null ? kept : st.code, out: null, running: false, verdict: null }); }
    /* a formula starts with its = already written; one you get back to, with what you wrote last time */
    if (st.type === 'formula') {
      const L = S.ls; const kept = L && L.mem && L.k != null ? L.mem[L.k] : null;
      U.val = kept != null ? kept : '='; U.caret = U.val.length; U.verdict = null; U.syn = null;
      U.pv = kept != null && window.XL ? window.XL.preview(st, U.val) : null;
    }
    if (st.say) U.sayAuto = true;
    return U;
  }
  function judge(st, U) {
    if (st.type === 'choice') return U.pick === st.answer;
    if (st.type === 'tf') return U.pick === (st.answer ? 1 : 0);
    if (st.type === 'fill') return U.fills.every((t, b) => U.toks[t].t === st.blanks[b]);
    if (st.type === 'order') return U.seq.every((v, i) => st.items[v] === st.items[i]);
    if (st.type === 'listen' || st.type === 'dialog') return U.pick === st.answer;
    if (st.type === 'type') return SD.typedOk(st, U.val);
    if (st.type === 'number') return SD.numOk(st, U.val);
    if (st.type === 'classify') return U.cls.every((c, i) => c === st.items[i][1]);
    return false;
  }
  /* the first try of each exercise is what counts for accuracy and review; a run of clean answers gets a cheer */
  function score(L, ok, clean) {
    if (!(L.k in L.first)) L.first[L.k] = clean;
    if (ok) L.okd[L.k] = 1;
    if (clean) L.run++; else { if (L.head == null) L.head = L.run; L.run = 0; }
    L.top = Math.max(L.top || 0, L.run);
    L.miss = ok ? 0 : (L.miss || 0) + 1;
  }
  /* the clean answers in a row at the start of a run, at its end and at most: a run can carry on into the next lesson of the day */
  const runOf = L => ({ head: L.head == null ? L.run : L.head, tail: L.run, top: L.top || 0, all: L.head == null });
  /* the day's challenges and the achievements after a lesson or a review */
  function rewards(ev) {
    const P = S.profile;
    const quests = SD.questTrack(P, ev, SD.reviewCount(S.courses));
    return { quests, ach: SD.newAch(P) };
  }
  const curStep = () => { const L = S.ls; return L && L.back == null && L.k != null && L.k >= 0 ? [L, L.steps[L.k], L.cur] : [L, null, null]; };
  /* the step on screen: the one you are on, or one you already did when you go back */
  const shown = () => {
    const L = S.ls; if (!L) return [null, null, null, null];
    const e = L.back != null ? L.hist[L.back] : null;
    if (e) return [L, L.steps[e.k], e.U, e];
    return L.k != null && L.k >= 0 ? [L, L.steps[L.k], L.cur, null] : [L, null, null, null];
  };
  function check() {
    const [L, st, U] = curStep();
    if (!st || st.type === 'learn' || st.type === 'match' || U.checked || !V2.ready(st, U)) return;
    if (st.type === 'code') { checkCode(L, st, U); return; }
    if (st.type === 'formula') { checkFormula(L, st, U); return; }
    U.checked = true; U.ok = judge(st, U); score(L, U.ok, U.ok); feel(U.ok); render();
  }
  /* ---------- a formula: the sheet calculates it and compares it with the solution ---------- */
  function checkFormula(L, st, U) {
    const X = window.XL;
    /* without the sheet the exercise can't be checked: it is shown solved and does not count against you */
    if (!X) { U.checked = true; U.ok = true; U.verdict = { ok: true, kind: 'nosheet', msg: '' }; score(L, true, true); render(); return; }
    const v = X.check(st, U.val);
    /* a formula the sheet can't read is not an answer yet: the sheet says what to fix, like Excel does */
    if (v.kind === 'syntax') { U.syn = v.msg; render(); return; }
    U.checked = true; U.ok = v.ok || v.kind === 'bad'; U.verdict = v;
    U.res = X.preview(st, U.val).vals;
    if (!U.ok) { L.mem = L.mem || {}; L.mem[L.k] = U.val; } else if (L.mem) delete L.mem[L.k];
    score(L, U.ok, U.ok); feel(U.ok); render();
  }
  /* writing in the formula: a symbol, a cell address or the name of a function, where the caret is */
  function fxInsert(text, back) {
    const el = $('xfx'); if (!el || el.readOnly) return;
    const [, st, U] = curStep(); if (!st || !U || U.checked) return;
    if (document.activeElement !== el) { el.focus({ preventScroll: true }); const c = U.caret == null ? el.value.length : U.caret; el.setSelectionRange(c, c); }
    /* nothing goes before the = that starts the formula */
    const lo = el.value.startsWith('=') ? 1 : 0;
    const a = Math.max(lo, el.selectionStart == null ? el.value.length : el.selectionStart), b = Math.max(a, el.selectionEnd == null ? a : el.selectionEnd);
    el.setRangeText(text, Math.max(lo, a - (back || 0)), b, 'end');
    fxTyped(el);
  }
  function fxTyped(el) {
    const [, st, U] = curStep(); if (!st || !U || U.checked || st.type !== 'formula') return;
    U.val = el.value; U.caret = el.selectionStart; U.syn = null;
    U.pv = window.XL ? window.XL.preview(st, U.val) : null;
    render();
  }
  /* ---------- code: run it, and check it against what the exercise asks ---------- */
  async function runCode(L, st, U) {
    if (U.running) return null;
    U.running = true; render();
    const res = await window.PY.run(U.code, { stdin: st.stdin, tests: '', files: st.files });
    U.running = false;
    if (S.ls !== L || L.cur !== U) return null;
    U.out = res; render(); return res;
  }
  async function checkCode(L, st, U) {
    if (U.running) return;
    U.running = true; render();
    const res = await window.PY.run(U.code, { stdin: st.stdin, tests: st.tests, files: st.files });
    U.running = false;
    if (S.ls !== L || L.cur !== U || U.checked) return;
    const v = window.PY.verdict(st, res, U.code);
    U.out = res;
    /* without Python on this device the exercise can't be checked: it is shown solved and does not count against you */
    if (v.kind === 'nopy') { U.checked = true; U.ok = true; U.verdict = v; U.nopy = true; score(L, true, true); toast(v.msg, 5200); render(); return; }
    if (v.kind === 'empty') { toast(v.msg); render(); return; }
    U.checked = true; U.ok = v.ok; U.verdict = v;
    if (!v.ok) { L.mem = L.mem || {}; L.mem[L.k] = U.code; } else if (L.mem) delete L.mem[L.k];
    score(L, U.ok, U.ok); feel(U.ok); render();
  }
  /* typing in the editor: the colours follow at once, without drawing the screen again */
  function paintEditor(ta) {
    const w = ta.closest('.edw'); const pre = w && w.querySelector('.edhl code'); if (pre) pre.innerHTML = SD.hl(ta.value) + '\n';
    const n = ta.value.split('\n').length + 1; if (+ta.rows !== Math.max(5, n)) ta.rows = Math.max(5, n);
    syncScroll(ta);
  }
  function syncScroll(ta) { const pre = ta.closest('.edw') && ta.closest('.edw').querySelector('.edhl'); if (pre) { pre.scrollTop = ta.scrollTop; pre.scrollLeft = ta.scrollLeft; } }
  function editorInsert(ta, text) {
    const a = ta.selectionStart, b = ta.selectionEnd;
    ta.setRangeText(text, a, b, 'end');
    ta.dispatchEvent(new Event('input', { bubbles: true }));
  }
  /* the lines between matched pairs: from the middle of the right edge of one to the middle of the left edge of the other */
  function drawLines() {
    app.querySelectorAll('.mgrid').forEach(g => {
      const svg = g.querySelector('.mlines'); if (!svg) return;
      const box = g.getBoundingClientRect(); let h = '';
      g.querySelectorAll('.mcol:first-of-type .mi.ok').forEach(l => {
        const r = g.querySelector(`.mcol:last-of-type .mi.ok[data-k="${l.dataset.k}"]`); if (!r) return;
        const a = l.getBoundingClientRect(), b = r.getBoundingClientRect(); const c = l.dataset.c || 0;
        const x1 = a.right - box.left, y1 = a.top + a.height / 2 - box.top, x2 = b.left - box.left, y2 = b.top + b.height / 2 - box.top;
        h += `<line class="ml c${c}" x1="${x1}" y1="${y1}" x2="${x2 - 6}" y2="${y2}"/><circle class="mc c${c}" cx="${x1}" cy="${y1}" r="4"/><path class="ma c${c}" d="M${x2 - 9} ${y2 - 5} L${x2} ${y2} L${x2 - 9} ${y2 + 5}Z"/>`;
      });
      svg.setAttribute('width', box.width); svg.setAttribute('height', box.height); svg.setAttribute('viewBox', `0 0 ${box.width} ${box.height}`);
      if (svg.innerHTML !== h) svg.innerHTML = h;
    });
  }
  /* ---------- the editor to try Python: from a card with code (with its code) or from the course (with what was left there) ---------- */
  function openPlay(code) {
    const pg = { code: code != null ? code : S.pgLast || '', stdin: '', out: null, running: false };
    openSheet({ type: 'play', pg });
    if (window.PY) window.PY.warm();
  }
  async function runPlay() {
    const H = S.sheet; if (!H || H.type !== 'play') return; const P = H.pg; if (P.running) return;
    if (!P.code.trim()) { toast('Escribí algo de código primero.'); return; }
    P.running = true; render();
    const stdin = String(P.stdin || '').replace(/\r/g, '').split('\n'); while (stdin.length && stdin[stdin.length - 1] === '') stdin.pop();
    const res = await window.PY.run(P.code, { stdin, tests: '' });
    P.running = false; if (S.sheet !== H) return;
    P.out = res; render();
  }
  /* a phrase to hear is said once when its exercise appears; then with the buttons, at normal speed or slower */
  function sayStep(slow) {
    const [, st] = shown(); if (!st || !st.say || !VOX.ok) return;
    stopTTS(); VOX.speak([{ t: st.say, lang: 'en' }], (slow ? 0.65 : 0.95) * (S.profile.rate || 1), () => {});
  }
  function next() {
    const [L, st, U] = curStep(); if (!st) return;
    if (st.type !== 'learn' && !U.checked) return;
    stopTTS();
    if (st.type === 'learn') L.okd[L.k] = 1;
    L.hist.push({ k: L.k, from: L.from, U });
    if (L.from === 'main') L.i++; else L.retry.shift();
    if (st.type !== 'learn' && !U.ok) L.retry.push(L.k);
    advance(L);
  }
  /* going back: answered steps are shown as you left them, and you can always jump back to where you were */
  function showPast(L, at) {
    stopTTS(); L.back = at; L.anim = true;
    render(); window.scrollTo(0, 0);
  }
  function goBack() {
    const L = S.ls; if (!L || L.loading) return;
    const at = L.back != null ? L.back - 1 : L.hist.length - 1;
    if (at >= 0) showPast(L, at);
  }
  function goFwd() {
    const L = S.ls; if (!L || L.back == null) return;
    showPast(L, L.back + 1 < L.hist.length ? L.back + 1 : null);
  }
  function goLive() { const L = S.ls; if (L && L.back != null) showPast(L, null); }
  function fillTok(t) {
    const [, st, U] = curStep();
    if (!st || st.type !== 'fill' || U.checked || !U.toks[t] || U.fills.includes(t)) return;
    const b = U.fills.indexOf(null); if (b < 0) return;
    U.fills[b] = t; render();
  }
  function fillSlot(b) {
    const [, st, U] = curStep();
    if (!st || st.type !== 'fill' || U.checked || U.fills[b] == null) return;
    U.fills[b] = null; render();
  }
  function orderAdd(v) {
    const [, st, U] = curStep();
    if (!st || st.type !== 'order' || U.checked || U.seq.includes(v) || st.items[v] == null) return;
    U.seq.push(v); render();
  }
  function orderDel(p) {
    const [, st, U] = curStep();
    if (!st || st.type !== 'order' || U.checked || U.seq[p] == null) return;
    U.seq.splice(p, 1); render();
  }
  /* pairs are checked as you go: a right pair stays green, a wrong one flashes and counts as a miss */
  function matchTap(side, pi) {
    const [L, st, U] = curStep();
    if (!st || st.type !== 'match' || U.checked || U.matched.includes(pi)) return;
    if (side === 'l') U.selL = U.selL === pi ? null : pi; else U.selR = U.selR === pi ? null : pi;
    if (U.selL != null && U.selR != null) {
      if (U.selL === U.selR) U.matched.push(U.selL);
      else {
        U.miss++; buzz(25); const bad = U.bad = [U.selL, U.selR];
        setTimeout(() => { if (L.cur === U && U.bad === bad) { U.bad = null; if (S.view === 'lesson' && !S.sheet) render(); } }, 700);
      }
      U.selL = U.selR = null;
      if (U.matched.length === st.pairs.length) { U.checked = true; U.ok = true; score(L, true, U.miss === 0); feel(true); }
    }
    render();
  }
  async function finishLesson(L) {
    if (L.review) return finishReview(L);
    const c = S.courses.find(x => x.id === L.cid); if (!c) { toTab('home'); return; }
    const s = L.s; const exs = Object.keys(L.first).map(Number);
    const right = exs.filter(k => L.first[k]).length; const acc = exs.length ? right / exs.length : 1;
    const p = c.progress[s.id]; const lvWas = levelDone(c, s.li); const firstTime = !(p && (p.pass || p.best >= SD.need(c)));
    /* a level done before keeps the day it was completed, for its certificate */
    const lvo = c.levels[s.li]; if (lvWas && !lvo.doneAt) lvo.doneAt = SD.levelDate(c, s.li);
    c.progress[s.id] = { acc: Math.max(p ? SD.accOf(p) : 0, acc), last: acc, tries: ((p && p.tries) || 0) + 1, at: today(), pass: true, set: L.set | 0 };
    const missed = exs.filter(k => !L.first[k]).map(k => L.steps[k]);
    c.weak = [...new Set([...(c.weak || []), ...missed.map(x => x.topic).filter(Boolean)])].slice(-20);
    const added = SD.reviewAdd(c, missed, s);
    const xp = SD.lessonPts(right, exs.length, firstTime);
    const P = S.profile;
    P.xp = (P.xp || 0) + xp;
    const got = SD.addDay(P); const planted = got ? SD.plantWeeks(P) : [];
    P.okTotal = (P.okTotal || 0) + right;
    const hr = new Date().getHours(); if (hr >= 22 || hr < 4) P.night = true;
    const levelUp = !lvWas && levelDone(c, s.li);
    if (levelUp) { lvo.doneAt = today(); P.lvls = (P.lvls || 0) + 1; }
    if (levelUp && SD.courseDone(c)) P.summit = true;
    const perfect = exs.length > 0 && acc === 1;
    P.lessons = (P.lessons || 0) + 1; if (perfect) P.perfect = (P.perfect || 0) + 1;
    const { quests, ach } = rewards({ lessons: 1, ok: right, xp, perfect: perfect ? 1 : 0, run: runOf(L) });
    const wear = SD.newItems(P).map(x => x.id);
    const { cur } = walk(c);
    S.course = c;
    S.res = { cid: c.id, sid: s.id, title: s.title, li: s.li, acc, right, n: exs.length, xp, added, missed, mins: Math.max(1, Math.round((Date.now() - L.t0) / 60000)), next: cur && cur.id !== s.id ? cur : null, levelUp, stone: got ? stoneRes(planted) : null, wear, quests, ach };
    S.ls = null; go('done'); SFX('done');
    await saveCourse(c); await saveProfile();
    warm(c);
  }
  /* review: the missed exercises due today, from every course, in the same player */
  function startReview(cid) {
    const pool = []; const t = today(); let later = 0;
    S.courses.forEach(c => { if (!cid || c.id === cid) c.review.forEach(r => { if (r.due <= t) pool.push([c, r]); else later++; }); });
    if (!pool.length) { toast(later ? 'Por hoy no hay nada para repasar. Lo próximo vuelve ' + SD.whenIs(SD.reviewNext(S.courses)) + '.' : 'No tenés ejercicios para repasar.'); return; }
    const steps = shuffle(pool).slice(0, 10).map(([c, r]) => ({ ...r.ex, rk: r.k, rc: c.id, rs: r.sid || '', rt: r.title || '', rcourse: c.topic }));
    const c = cid && S.courses.find(x => x.id === cid);
    stopTTS();
    const L = S.ls = newRun({ review: true, cid: c ? c.id : null, color: c ? c.color : 0, steps, stones: SD.stonesOf(c || S.course) });
    advance(L); go('lesson');
  }
  /* a short practice to save the day: five exercises from what you already did, the ones to review first */
  async function startPractice() {
    const c = S.course; const pool = []; const seen = new Set();
    const add = x => { const k = SD.exKey(x); if (seen.has(k)) return; seen.add(k); pool.push(x); };
    S.courses.forEach(k => k.review.forEach(r => add({ ...r.ex, rk: r.k, rdue: r.due, rc: k.id, rs: r.sid || '', rt: r.title || '', rcourse: k.topic })));
    if (pool.length < 5 && c) {
      for (const x of walk(c).list.filter(y => y.st === 'done').slice(-6).reverse()) {
        if (pool.length >= 15) break;
        /* the set of exercises not done last time */
        let steps = null; try { steps = await stepsOf(c, x.id, c.cat && x.p ? 1 - (x.p.set | 0) : 0); } catch {}
        if (steps) steps.filter(y => y && y.type !== 'learn').forEach(y => add({ ...y, rc: c.id, rs: x.id, rt: x.title, rcourse: c.topic }));
      }
    }
    if (pool.length < 3) {
      /* not enough saved exercises: the next lesson, or the last one done again, also counts for the day */
      const w = c && walk(c); const last = w && w.list.filter(y => y.st === 'done').pop();
      if (w && w.cur) openLesson(w.cur.id, c.id); else if (last) openLesson(last.id, c.id); else toast('Todavía no hay ejercicios para practicar.');
      return;
    }
    const t = today();
    const steps = [...shuffle(pool.filter(x => x.rk && x.rdue <= t)), ...shuffle(pool.filter(x => x.rk && !(x.rdue <= t))), ...shuffle(pool.filter(x => !x.rk))].slice(0, 5);
    stopTTS();
    const L = S.ls = newRun({ review: true, practice: true, cid: c ? c.id : null, color: c ? c.color : 0, steps, stones: SD.stonesOf(c) });
    advance(L); go('lesson');
  }
  async function finishReview(L) {
    const touched = new Set(); let mastered = 0;
    const ks = Object.keys(L.first).map(Number);
    ks.forEach(k => {
      const st = L.steps[k]; const c = S.courses.find(x => x.id === st.rc); const r = c && c.review.find(x => x.k === st.rk); if (!r) return;
      touched.add(c);
      if (SD.reviewGrade(c, r, !!L.first[k])) mastered++;
    });
    const right = ks.filter(k => L.first[k]).length;
    const P = S.profile;
    const xp = SD.reviewPts(right);
    P.xp = (P.xp || 0) + xp; P.okTotal = (P.okTotal || 0) + right; P.mastered = (P.mastered || 0) + mastered;
    /* a practice, or a review of five or more, counts as a lesson for the day's goal */
    const got = L.practice || ks.length >= 5 ? SD.addDay(P) : false; const planted = got ? SD.plantWeeks(P) : [];
    const { quests, ach } = rewards({ ok: right, xp, rev: ks.filter(k => L.steps[k].rk).length, run: runOf(L) });
    const wear = SD.newItems(P).map(x => x.id);
    S.res = { review: true, practice: !!L.practice, cid: L.cid, right, n: ks.length, xp, mastered, items: ks.map(k => ({ st: L.steps[k], ok: L.first[k] })), stone: got ? stoneRes(planted) : null, wear, quests, ach };
    S.ls = null; go('done'); SFX('done');
    for (const c of touched) await saveCourse(c);
    await saveProfile();
  }
  function quitLesson(force) {
    const L = S.ls;
    if (!force && L && L.k !== null && Object.keys(L.okd).length) { openSheet({ type: 'quit' }); return; }
    stopTTS();
    const back = L && L.practice ? 'home' : L && L.review ? 'review' : 'course';
    S.ls = null; toTab(back);
  }

  /* ---------- reading again: the concept cards of a lesson, or the reading of a lesson done before the change ---------- */
  async function loadReading(cid, sid) {
    const c = S.courses.find(x => x.id === cid);
    let sets = [], doc = null, failed = false;
    if (c && c.cat) {
      try { const les = await catLesson(c, sid); if (les) sets = [0, 1].map(k => SD.lessonSet(les, k, c.niche === 'prog')); } catch { failed = true; }
    } else {
      let rec = null;
      try { rec = await S.store.get(lessonKey(cid, sid)); } catch {}
      try { doc = await S.store.get(docKey(cid, sid)); } catch {}
      if (rec && Array.isArray(rec.steps)) sets = [rec.steps];
    }
    const steps = sets[0] || [];
    return { sets, cards: steps.filter(x => x && x.type === 'learn'), doc: doc && doc.md ? doc.md : null, note: (doc && doc.note) || '', failed };
  }
  const before = (steps, k) => { for (let j = k - 1; j >= 0; j--) if (steps[j].type === 'learn') return j; return -1; };
  async function reread() {
    const [L, st, , e] = shown(); if (!L || !st || st.type === 'learn') return;
    stopTTS();
    if (L.review) {
      if (!st.rc || !st.rs) return;
      const r = await loadReading(st.rc, st.rs); if (S.ls !== L) return;
      if (!r.cards.length && !r.doc) { toast(r.failed ? 'No pudimos cargar las tarjetas. Revisá tu conexión.' : 'No encontramos la lectura de esa lección.'); return; }
      /* the card just before the exercise, in whichever of the two sets it came from */
      let at = 0; const key = SD.exKey(st);
      for (const set of r.sets) {
        const i = set.findIndex(x => x && x.type !== 'learn' && SD.exKey(x) === key);
        if (i > 0) { at = Math.max(0, set.slice(0, i).filter(x => x.type === 'learn').length - 1); break; }
      }
      openSheet({ type: 'card', title: st.rt || '', cards: r.cards, at, doc: r.cards.length ? null : r.doc });
      return;
    }
    const k = e ? e.k : L.k; const j = before(L.steps, k); if (j < 0) return;
    const seen = L.steps.filter((x, i) => x.type === 'learn' && i < L.i);
    openSheet({ type: 'card', title: L.s ? L.s.title : '', cards: seen, at: Math.max(0, seen.indexOf(L.steps[j])), doc: null });
  }
  async function openRead(sid, cid) {
    if (cid && !pickCourse(cid)) return;
    const c = S.course; if (!c) return;
    const s = walk(c).list.find(x => x.id === sid); if (!s) return;
    stopTTS();
    const R = S.rd = { cid: c.id, s, from: S.view === 'done' ? 'done' : 'course', loading: true, cards: [], doc: null, note: '', failed: false };
    go('read');
    const r = await loadReading(c.id, sid); if (S.rd !== R) return;
    Object.assign(R, { loading: false, cards: r.cards, doc: r.doc, note: r.note, failed: r.failed });
    if (S.view === 'read') render();
  }
  function closeRead() {
    const R = S.rd; S.rd = null;
    if (R && R.from === 'done' && S.res) go('done'); else toTab('course');
  }

  /* ---------- listening to a concept card: the browser's own voice, a Spanish one when it has it;
     in a course of English, its phrases in an English one ---------- */
  const VOX = PL.vox || (() => {
    const synth = typeof window.speechSynthesis !== 'undefined' && typeof window.SpeechSynthesisUtterance === 'function' ? window.speechSynthesis : null;
    const PREF = { es: ['es-ar', 'es-419', 'es-us', 'es-mx', 'es-es'], en: ['en-us', 'en-gb', 'en-au', 'en-ca'] };
    const BASE = { es: 'es-AR', en: 'en-US' };
    let all = [], voices = {}, live = [];
    /* the voices come late in some browsers: each language finds its own again when they change */
    function pick() { try { all = synth.getVoices() || []; } catch { all = []; } voices = {}; }
    function voiceOf(k) {
      if (!(k in voices)) {
        const lang = v => String(v.lang || '').replace('_', '-').toLowerCase();
        const of = all.filter(v => lang(v) === k || lang(v).startsWith(k + '-'));
        voices[k] = (PREF[k] || []).map(l => of.find(v => lang(v) === l)).find(Boolean) || of.find(v => v.localService) || of[0] || null;
      }
      return voices[k];
    }
    if (synth) { pick(); try { synth.addEventListener('voiceschanged', pick); } catch {} }
    /* sentences in pieces of up to 200 characters: some browsers cut a long one short */
    const pieces = t => (String(t).match(/[^.!?;:]+[.!?;:]*\s*|[.!?;:]+\s*/g) || []).reduce((a, s) => {
      if (a.length && (a[a.length - 1] + s).length <= 200) a[a.length - 1] += s; else a.push(s);
      return a;
    }, []).map(s => s.trim()).filter(Boolean);
    function stop() { live = []; try { if (synth && (synth.speaking || synth.pending)) synth.cancel(); } catch {} }
    /* what to read: texts in Spanish, or pieces { t, lang } in a language of their own.
       done(true) once everything was read, done(false) when it stopped before */
    function speak(texts, rate, done) {
      stop();
      const parts = texts.flatMap(x => {
        const seg = typeof x === 'string' ? { t: x, lang: 'es' } : x; const lang = /^[a-z]{2}$/.test(seg.lang) ? seg.lang : 'es';
        return pieces(seg.t).map(t => ({ t, lang }));
      });
      if (!parts.length) { done(false); return; }
      /* kept in a list until they end: some browsers drop the end of an utterance nobody holds */
      const mine = live = parts.map(p => {
        const u = new SpeechSynthesisUtterance(p.t); const v = voiceOf(p.lang);
        /* with no voice of that language, the language alone: the browser reads it with the one it has */
        u.lang = v ? v.lang : BASE[p.lang] || p.lang; if (v) u.voice = v; u.rate = rate || 1;
        return u;
      });
      let left = mine.length, over = false;
      const end = ok => { if (over) return; over = true; if (live === mine) live = []; done(ok); };
      mine.forEach(u => {
        u.onend = () => { if (--left <= 0) end(true); };
        u.onerror = () => end(false);
        try { synth.speak(u); } catch { end(false); }
      });
    }
    return { ok: !!synth, speak, stop };
  })();
  window.SDVOX = VOX;
  function paintSpeak() {
    const b = app.querySelector('[data-act="lspeak"]'); if (!b) return;
    b.setAttribute('aria-pressed', String(!!S.ttsState));
    const t = b.querySelector('.t'); if (t) t.textContent = S.ttsState ? 'Detener' : 'Escuchar';
  }
  function stopTTS() {
    if (!S.ttsState) return;
    S.ttsState = null; VOX.stop(); paintSpeak();
  }
  /* the language a course of the catalog teaches, when it is not Spanish */
  function langOf(cid) {
    const c = cid && S.courses.find(x => x.id === cid);
    const k = c && c.cat && S.cat ? S.cat.courses.find(x => x.id === c.cat) : null;
    return (k && k.lang) || null;
  }
  /* the one of what is on screen: in a review, each exercise comes from its own course */
  function shownLang() {
    if (S.view === 'read') return langOf(S.rd && S.rd.cid);
    if (S.view !== 'lesson') return null;
    const [L, st] = shown(); return L ? langOf((st && st.rc) || L.cid) : null;
  }
  /* screen readers say the phrases in italics of a course of English in English */
  function markLang() {
    const lang = shownLang(); if (!lang) return;
    app.querySelectorAll('.lsn em, .fb em, .rd em').forEach(e => { if (e.getAttribute('lang') !== lang) e.setAttribute('lang', lang); });
  }
  /* what a card says, in pieces by language, up to cap characters: in a course of English, its phrases in italics
     are read in English. A heading, a paragraph or an item of a list ends in a stop, so the voice pauses there */
  const BLOCKS = new Set(['H1', 'H2', 'H3', 'H4', 'P', 'LI', 'B', 'PRE', 'TR', 'BLOCKQUOTE', 'ASIDE', 'UL', 'OL', 'TABLE', 'DIV']);
  const SAYS = /[\p{L}\p{N}]/u;
  function voiced(html, lang, cap) {
    const tmp = document.createElement('div'); tmp.innerHTML = html;
    const out = []; let n = 0;
    const add = (t, lg) => {
      t = t.replace(/\s+/g, ' '); if (!t || n >= cap) return;
      t = t.slice(0, cap - n); n += t.length;
      const last = out[out.length - 1];
      if (last && last.lang !== lg) {
        /* the punctuation that closes a phrase goes with it */
        const m = t.match(/^[\s.,;:!?…)\]"'”’»]+/);
        if (m) { last.t += m[0]; t = t.slice(m[0].length); }
        if (!SAYS.test(t)) { last.t += t; return; }
      }
      if (last && last.lang === lg) last.t += t; else if (SAYS.test(t)) out.push({ t, lang: lg });
    };
    /* a block ends in a stop and a cell of a table in a comma, unless it already ends in a stop of its own */
    const stop = mark => {
      const last = out[out.length - 1]; if (!last) return;
      const t = last.t.replace(/[\s,]+$/, '');
      last.t = /[.!?;:…][)\]"'”’»]*$/.test(t) ? t + ' ' : t + mark;
    };
    (function walk(el, lg) {
      for (const k of el.childNodes) {
        if (k.nodeType === 3) add(k.nodeValue, lg);
        else if (k.nodeType === 1) {
          walk(k, lang && k.nodeName === 'EM' ? lang : lg);
          if (BLOCKS.has(k.nodeName)) stop('. '); else if (k.nodeName === 'TD' || k.nodeName === 'TH') stop(', ');
        }
      }
    })(tmp, 'es');
    return out.map(x => ({ t: x.t.replace(/\s+/g, ' ').trim(), lang: x.lang })).filter(x => SAYS.test(x.t));
  }
  const cardSays = (cd, lang) => voiced((cd.title ? '<h1>' + inline(cd.title) + '</h1>' : '') + md(cd.text), lang, 2000);
  function readLines() {
    if (S.view === 'read') {
      const R = S.rd; if (!R || R.loading) return [];
      const lang = langOf(R.cid);
      if (R.cards.length) return R.cards.flatMap(x => cardSays(x, lang));
      return String(R.doc || '').split(/\n\s*\n/).slice(0, 80).flatMap(p => voiced(md(p), lang, 2000));
    }
    const [L, st] = shown(); if (!st || st.type !== 'learn') return [];
    return cardSays(st, langOf(st.rc || L.cid));
  }
  /* called from the click, so the browser lets it speak */
  function speakCard() {
    if (!VOX.ok) return;
    if (S.ttsState) { stopTTS(); return; }
    const lines = readLines(); if (!lines.length) return;
    const T = S.ttsState = {}; paintSpeak();
    VOX.speak(lines, S.profile.rate || 1, done => {
      if (S.ttsState !== T) return;
      S.ttsState = null; paintSpeak();
      if (!done) return;
      S.profile.listens = (S.profile.listens || 0) + 1;
      const it = SD.newItems(S.profile); if (it.length) toast('Nuevo en el armario: ' + it.map(x => x.name.toLowerCase()).join(', ') + '. Lo encontrás en tu perfil.');
      saveProfileSoon();
    });
  }

  /* ---------- files for the viewer: the reminder for the calendar, and certificates ---------- */
  async function saveFile(filename, data, okMsg) {
    if (!S.dl) return false;
    try { await S.dl.save({ filename, data }); if (okMsg) toast(okMsg, 5200); return true; }
    catch (e) {
      const c = e && e.code;
      if (c === 'declined') return false;
      if (c === 'rate_limited') toast('Ya hay una descarga esperando tu respuesta. Probá en un momento.');
      else if (c === 'extension_not_enabled') toast('Ese tipo de archivo no se puede descargar desde acá.');
      else if (c === 'host_unavailable') toast('Esta app no puede guardar archivos. Abrí Sendero en un navegador o en una computadora para descargarlo.', 5200);
      else if (c === 'too_large') toast('El archivo es demasiado grande para descargarlo acá.');
      else if (['unavailable', 'not_granted', 'capability_disabled', 'capability_removed'].includes(c)) { S.dl = null; toast('Desde acá no se pueden descargar archivos.'); render(); }
      else toast('No se pudo descargar el archivo.');
      return false;
    }
  }
  const slug = t => SD.fold(t).replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'curso';
  const REMIND = '19:00';
  const remindOf = () => (/^([01]\d|2[0-3]):[0-5]\d$/.test(S.profile.remind || '') ? S.profile.remind : REMIND);
  /* an event every day at the chosen time, with an alert: the calendar app does the reminding, even with Sendero closed */
  function icsFor(hm) {
    const [h, m] = hm.split(':'); const d = new Date(); const pad = n => String(n).padStart(2, '0');
    const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
    return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Sendero//Recordatorio//ES', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
      'BEGIN:VEVENT', 'UID:' + uid() + '@sendero', 'DTSTAMP:' + stamp, `DTSTART:${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}T${h}${m}00`, 'DURATION:PT10M', 'RRULE:FREQ=DAILY',
      'SUMMARY:Sendero: tu lección del día', 'DESCRIPTION:Unos minutos alcanzan para sumar la piedra de hoy.', 'TRANSP:TRANSPARENT',
      'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Sendero: tu lección del día', 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n') + '\r\n';
  }
  function remind() {
    const hm = remindOf(); S.profile.remind = hm; saveProfileSoon();
    if (PL.reminder) { remindNative(hm); return; }
    saveFile('sendero-recordatorio.ics', icsFor(hm), `Abrí el archivo para sumar el recordatorio de las ${hm} a tu calendario.`);
  }
  /* in the apps the phone itself reminds, with a notification every day at that time */
  async function remindNative(hm) {
    try {
      const r = await PL.reminder.set(hm);
      if (r && r.denied) { toast('Para recibir el aviso, permití las notificaciones de Sendero en los ajustes del teléfono.', 5200); return; }
      S.profile.remindOn = true; saveProfile(); render();
      toast(`Listo: te avisamos todos los días a las ${hm}.`);
    } catch { toast('No se pudo programar el aviso. Probá de nuevo.'); }
  }
  async function remindOff() {
    try { await PL.reminder.off(); } catch {}
    S.profile.remindOn = false; saveProfile(); render();
    toast('Ya no te vamos a avisar.');
  }
  /* the certificate is drawn on a canvas with the app's fonts, shown as that same picture and saved as it is */
  const HEX = [['#f2542d', '#d63f17'], ['#2f6fed', '#2f6fed'], ['#13a06b', '#0b8457'], ['#7c4ddb', '#7c4ddb'], ['#e0457b', '#d0306a'], ['#0e98a5', '#0a7f8a'], ['#c07e00', '#9e6700'], ['#4b5563', '#4b5563']];
  const loadImg = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('img')); i.src = src; });
  const rrect = (g, x, y, w, h, r) => { g.beginPath(); if (g.roundRect) g.roundRect(x, y, w, h, r); else { g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); } };
  /* words into at most n lines of width w; what does not fit ends in an ellipsis */
  function lines(g, text, w, n) {
    const cut = t => { let x = t; while (x && g.measureText(x + '…').width > w) x = x.slice(0, -1); return x.trimEnd() + '…'; };
    const out = []; let cur = '';
    for (const word of String(text).split(/\s+/).filter(Boolean)) {
      const t = cur ? cur + ' ' + word : word;
      if (!cur || g.measureText(t).width <= w) cur = t; else { out.push(cur); cur = word; }
    }
    if (cur) out.push(cur);
    const keep = out.slice(0, n).map(l => (g.measureText(l).width > w ? cut(l) : l));
    if (out.length > n) keep[n - 1] = cut(keep[n - 1] + ' ' + out[n]);
    return keep;
  }
  async function certBlob(ce, who) {
    const W = 1600, HT = 1131, X = 120, TW = 860;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = HT; const g = cv.getContext('2d');
    const [vivid, deep] = HEX[(ce.color | 0) % HEX.length]; const INK = '#16181d', INK2 = '#5b5f68';
    const SANS = 'Figtree, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif', SERIF = 'Literata, Georgia, "Times New Roman", serif';
    try { await Promise.race([Promise.all(['800 60px Figtree', '700 40px Figtree', '500 30px Figtree', '600 90px Literata'].map(f => document.fonts.load(f))), new Promise(r => setTimeout(r, 2500))]); } catch {}
    const c = S.courses.find(k => k.id === ce.cid);
    const pic = ce.last ? window.HITO.pose('cumbre') : window.HITO.pose('festeja', { stones: Math.min(4, SD.stonesOf(c, ce.li) + 1) });
    const lk = window.IC.lockup(60).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ').replace('currentColor', INK);
    const [hito, logo] = await Promise.all([loadImg(pic.src), loadImg('data:image/svg+xml,' + encodeURIComponent(lk))]);
    g.fillStyle = '#fffdf9'; g.fillRect(0, 0, W, HT);
    g.lineWidth = 5; g.strokeStyle = vivid; rrect(g, 36, 36, W - 72, HT - 72, 30); g.stroke();
    g.lineWidth = 1.5; g.strokeStyle = '#e9e0d6'; rrect(g, 56, 56, W - 112, HT - 112, 20); g.stroke();
    g.drawImage(logo, X, 102, 251, 60);
    g.textBaseline = 'alphabetic'; g.textAlign = 'right'; g.fillStyle = deep; g.font = `800 24px ${SANS}`;
    if ('letterSpacing' in g) g.letterSpacing = '3px';
    g.fillText(ce.course ? 'CERTIFICADO DE CURSO' : 'CERTIFICADO DE NIVEL', W - X, 144);
    if ('letterSpacing' in g) g.letterSpacing = '0px';
    g.textAlign = 'left';
    /* Hito on a disc in the course colour */
    const hx = 1250, hy = 560;
    g.globalAlpha = .13; g.fillStyle = vivid; g.beginPath(); g.arc(hx, hy, 250, 0, Math.PI * 2); g.fill(); g.globalAlpha = 1;
    const hh = 450, hw = hh * pic.w / pic.h; g.drawImage(hito, hx - hw / 2 - 10, hy + 205 - hh, hw, hh);
    let y = 300;
    g.fillStyle = INK2; g.font = `500 32px ${SANS}`; g.fillText('Otorgado a', X, y);
    let fs = 96; g.font = `600 ${fs}px ${SERIF}`;
    while (fs > 56 && g.measureText(who).width > TW) { fs -= 4; g.font = `600 ${fs}px ${SERIF}`; }
    y += 24 + fs * .9; g.fillStyle = INK; g.fillText(lines(g, who, TW, 1)[0], X, y);
    y += 72; g.fillStyle = INK2; g.font = `500 32px ${SANS}`; g.fillText(ce.course ? 'por completar el curso' : 'por completar el nivel', X, y);
    if (ce.course) {
      g.fillStyle = deep; g.font = `800 64px ${SANS}`;
      lines(g, ce.topic, TW, 2).forEach(l => { y += 76; g.fillText(l, X, y); });
      y += 60; g.fillStyle = INK; g.font = `700 38px ${SANS}`;
      g.fillText(lines(g, ce.from === ce.to ? 'Nivel ' + ce.to : `Niveles ${ce.from} a ${ce.to}`, TW, 1)[0], X, y); y += 54;
    } else {
      y += 78; g.fillStyle = deep; g.font = `800 68px ${SANS}`; g.fillText(lines(g, ce.level, TW, 1)[0], X, y);
      y += 64; g.fillStyle = INK; g.font = `700 42px ${SANS}`;
      lines(g, 'de ' + ce.topic, TW, 2).forEach(l => { g.fillText(l, X, y); y += 54; });
    }
    y += 30; g.fillStyle = INK2; g.font = `600 30px ${SANS}`;
    g.fillText(`${SD.plural(ce.n, 'lección', 'lecciones')}  ·  ${Math.round(ce.acc * 100)}% de aciertos`, X, y);
    y += 46; g.fillText(SD.fullDate(ce.at), X, y);
    g.strokeStyle = '#ece4dc'; g.lineWidth = 2; g.beginPath(); g.moveTo(X, 916); g.lineTo(W - X, 916); g.stroke();
    g.fillStyle = INK2; g.font = `500 24px ${SANS}`;
    g.fillText('No es un título oficial: muestra lo que completaste en Sendero.', X, 972);
    g.textAlign = 'right'; g.font = `700 24px ${SANS}`; g.fillText('Sendero de estudio', W - X, 972);
    return new Promise((ok, no) => cv.toBlob(b => (b ? ok(b) : no(new Error('blob'))), 'image/png'));
  }
  let certURL = null;
  function openCert(cid, li) {
    const ce = SD.certsOf(S.courses).find(x => x.cid === cid && x.li === +li); if (!ce) return;
    if (certURL) { URL.revokeObjectURL(certURL); certURL = null; }
    const C = { type: 'cert', cid, li: +li, src: null, blob: null, err: false };
    if (S.sheet) { S.sheet = C; render(); } else openSheet(C);
    const who = SD.nameFull(S.profile, S.me); if (!who) return;
    certBlob(ce, who).then(b => { if (S.sheet !== C) return; C.blob = b; C.src = certURL = URL.createObjectURL(b); render(); })
      .catch(() => { if (S.sheet !== C) return; C.err = true; render(); });
  }
  function certSave() {
    const C = S.sheet; if (!C || C.type !== 'cert' || !C.blob) return;
    const ce = SD.certsOf(S.courses).find(x => x.cid === C.cid && x.li === C.li); if (!ce) return;
    saveFile(`sendero-certificado-${slug(ce.topic)}-${slug(ce.level)}.png`, C.blob);
  }

  /* ---------- courses ---------- */
  function createCourse() {
    const F = S.form; const k = V1.setupCourse(S); if (!k || !V1.setupOk(S)) return;
    const own = S.courses.find(c => c.cat === k.id);
    if (own) { if (pickCourse(own.id)) toTab('course'); return; }
    const exam = F.examOn && F.date ? { date: F.date, target: +F.target } : null;
    const c = SD.fromCatalog(k, F.start, exam, S.courses);
    S.courses.push(c); S.course = c; S.profile.active = c.id;
    if ([1, 2, 3, 5].includes(F.goal)) S.profile.goal = F.goal;
    toTab('course'); warm(c);
    saveCourse(c); saveProfile();
  }
  function editCourse(cid) {
    const c = S.courses.find(x => x.id === (cid || (S.course && S.course.id))); if (!c) return;
    S.edit = { cid: c.id, examOn: !!c.exam, date: c.exam ? c.exam.date : '', target: c.exam ? c.exam.target : 8, photo: c.photo || '', allph: false };
    openSheet({ type: 'csettings' });
  }
  async function saveSettings() {
    const E = S.edit; const c = S.courses.find(x => x.id === E.cid); if (!c) return;
    if (E.examOn && (!E.date || SD.daysUntil(E.date) < 0)) { toast('Elegí una fecha de examen de hoy en adelante.'); return; }
    /* lessons passed under the old goal stay passed under the new one */
    walk(c).list.forEach(s => { if (s.st === 'done') s.p.pass = true; });
    const exam = E.examOn ? { date: E.date, target: +E.target } : null;
    const sameExam = JSON.stringify(exam) === JSON.stringify(c.exam || null);
    const newCover = !!E.photo && E.photo !== (c.photo || '');
    if (E.photo) c.photo = E.photo;
    c.exam = exam;
    S.sheet = null; render(); refocus(S.sheetFrom);
    toast(sameExam && newCover ? 'Cambiamos la portada.' : 'Guardamos los cambios.');
    await saveCourse(c);
  }
  async function deleteCourse(cid) {
    const c = S.courses.find(x => x.id === cid); if (!c) return;
    S.courses = S.courses.filter(x => x !== c);
    if (S.course === c) { S.course = S.courses[S.courses.length - 1] || null; S.profile.active = S.course ? S.course.id : null; }
    toTab(S.view === 'shell' && S.tab === 'profile' ? 'profile' : 'home');
    toast('Borraste ' + c.topic + '.');
    try {
      await S.store.del('c_' + cid); await saveProfile();
      for (const [kind, key] of [['lesson', lessonKey], ['doc', docKey]]) {
        const recs = await S.store.list(kind);
        for (const d of recs.filter(d => d.cid === cid)) await S.store.del(key(cid, d.sid));
      }
    } catch { toast('No se pudo borrar todo. Probá de nuevo más tarde.'); }
  }
  function pickCourse(cid) {
    const k = S.courses.find(x => x.id === cid); if (!k) return null;
    if (S.course !== k) { S.course = k; S.profile.active = k.id; saveProfileSoon(); }
    return k;
  }

  /* ---------- partial updates that keep focus ---------- */
  function refreshSetup() {
    const F = S.form;
    const sum = $('sum'); if (sum) sum.innerHTML = V1.summaryHTML(S);
    const calc = $('calc'); if (calc) calc.outerHTML = V1.calcLine(S) || '<div id="calc"></div>';
    const b = $('createbtn'); if (b) b.disabled = !V1.setupOk(S);
    const gv = $('gv'); if (gv) { gv.textContent = F.target; const gw = $('gw'); if (gw) gw.textContent = SD.GRADE_WORDS[F.target]; }
  }
  function refreshSwitcher() {
    const l = $('swlist'); if (!l) return;
    const tmp = document.createElement('div'); tmp.innerHTML = V2.sheet(S);
    const n = tmp.querySelector('#swlist'); if (n) l.innerHTML = n.innerHTML;
  }
  app.addEventListener('input', e => {
    const el = e.target; const f = el.dataset && el.dataset.f; if (!f) return;
    if (f === 'date' || f === 'target') { S.form[f] = f === 'target' ? +el.value : el.value; refreshSetup(); }
    else if (f === 'swq') { S.swq = el.value; refreshSwitcher(); }
    else if (f === 'edate' && S.edit) S.edit.date = el.value;
    else if (f === 'etarget' && S.edit) { S.edit.target = +el.value; const g = $('egv'); if (g) g.textContent = el.value; }
    else if (f === 'remind' && /^([01]\d|2[0-3]):[0-5]\d$/.test(el.value)) { S.profile.remind = el.value; saveProfileSoon(); }
    else if (f === 'fx') fxTyped(el);
    else if (f === 'typed' || f === 'code') {
      const [, st, U] = curStep(); if (!st || !U || U.checked) return;
      if (f === 'code') { U.code = el.value; paintEditor(el); } else U.val = el.value;
      const b = app.querySelector('.fb [data-act="lcheck"]'); if (b) b.disabled = !V2.ready(st, U);
      const r = app.querySelector('[data-act="creset"]'); if (f === 'code' && !r !== (U.code === st.code)) render();
    }
    else if ((f === 'pcode' || f === 'pin') && S.sheet && S.sheet.type === 'play') {
      const P = S.sheet.pg;
      if (f === 'pin') { P.stdin = el.value; return; }
      const had = !!P.code; P.code = S.pgLast = el.value; paintEditor(el);
      if (had !== !!P.code) render();
    }
    else if (f === 'aulegal' && S.au) {
      /* without drawing the screen again, so what is being typed stays */
      S.au.legal = el.checked;
      if (el.checked && S.au.err === LEGAL_ERR) { S.au.err = ''; const fe = app.querySelector('.au .ferr'); if (fe) fe.remove(); }
      const cv = app.querySelector('.gcover'); if (cv) cv.hidden = el.checked;
      const gb = $('gbtn'); if (gb && S.au.mode === 'signup') gb.toggleAttribute('inert', !el.checked);
    }
    else if (f === 'obremind' && S.ob && /^([01]\d|2[0-3]):[0-5]\d$/.test(el.value)) S.ob.remind = el.value;
  });
  app.addEventListener('submit', e => {
    e.preventDefault();
    if (e.target.dataset.act === 'nick') { const n = $('nickq'); setNick(n && n.value); }
    if (e.target.dataset.act === 'auform') authSubmit();
    if (e.target.dataset.act === 'pwform') pwSave();
  });

  /* ---------- clicks ---------- */
  const ACT = {
    start: () => (S.courses.length ? toTab('home') : S.own && !S.acct ? startOb() : newCourse()),
    signup: () => openAuth('signup', 'legacy'),
    obnext: () => obNext(),
    obback: () => obBack(),
    obremind: () => obRemind(),
    obskip: () => { S.ob.remindOn = false; obNext(); },
    aumode: b => { const A = S.au; if (!A || A.busy) return; keepTyped(); A.mode = b.dataset.v; A.err = ''; A.note = ''; render(); },
    gnative: () => gNative(),
    gneed: () => { const A = S.au; if (A && !A.busy) fail(A, LEGAL_ERR, 'aulegal'); },
    aunew: () => { if (S.au && S.au.busy) return; keepTyped(); if (S.courses.length) openAuth('signup', 'legacy'); else startOb(); },
    aushow: () => { const A = S.au; if (!A) return; keepTyped(); A.show = !A.show; render(); const p = $('aupw'); if (p) p.focus(); },
    auback: () => authBack(),
    auresend: () => { const A = S.au; if (A && !A.busy) sendCode(A.email, true); },
    keepmine: () => keepPick('mine'),
    keeptheirs: () => keepPick('theirs'),
    tab: b => toTab(b.dataset.v),
    switch: b => { if (pickCourse(b.dataset.cid)) toTab('course'); },
    switcher: () => { S.swq = ''; openSheet({ type: 'switcher' }); },
    new: () => newCourse(),
    area: b => { S.form.niche = b.dataset.v; S.form.course = ''; fixForm(); render(); },
    /* the first screen lists every course, so choosing one also chooses its area */
    pickc: b => { const k = S.cat && S.cat.courses.find(x => x.id === b.dataset.v); if (k) S.form.niche = k.area; S.form.course = b.dataset.v; fixForm(); render(); },
    lvl: b => { const k = V1.setupCourse(S); const l = k && k.levels.find(x => x.name === b.dataset.v); if (l && l.units) { S.form.start = l.name; render(); } },
    fgoal: b => { S.form.goal = +b.dataset.v; render(); },
    exam: () => { S.form.examOn = !S.form.examOn; render(); },
    create: () => createCourse(),
    catretry: () => { loadCatalog().catch(() => {}); render(); },
    node: b => openSheet({ type: 'session', sid: b.dataset.sid }),
    unit: b => openSheet({ type: 'unit', li: +b.dataset.li, ui: +b.dataset.ui }),
    open: b => { S.sheet = null; openLesson(b.dataset.sid, b.dataset.cid); },
    flag: b => { const li = +b.dataset.li; if (!S.course || !levelDone(S.course, li)) return; S.lv = li; go('levelup'); SFX('level', .58); },
    levelnext: () => toTab('course'),
    mode: b => { S.cmode = S.profile.cmode = b.dataset.v === 'list' ? 'list' : 'map'; S.scrollCur = true; render(); saveProfileSoon(); },
    csettings: b => editCourse(b.dataset.cid),
    eexam: () => { S.edit.examOn = !S.edit.examOn; render(); },
    ephoto: b => { S.edit.photo = b.dataset.v; render(); },
    eallph: () => { S.edit.allph = true; render(); },
    esave: () => saveSettings(),
    del: b => { S.sheet = { type: 'del', cid: b.dataset.cid }; render(); },
    delyes: b => deleteCourse(b.dataset.cid),
    close: () => closeSheet(),
    scrim: (b, e) => { if (e.target === b) closeSheet(); },
    back: () => toTab('course'),
    lnext: () => next(),
    lprev: () => goBack(),
    lfwd: () => goFwd(),
    llive: () => goLive(),
    lread: () => reread(),
    rdcard: b => { const H = S.sheet; if (!H || H.type !== 'card') return; H.at = Math.min(H.cards.length - 1, Math.max(0, (H.at || 0) + (b.dataset.k === 'next' ? 1 : -1))); render(); app.querySelector('.sheet')?.scrollTo(0, 0); },
    read: b => { S.sheet = null; openRead(b.dataset.sid, b.dataset.cid); },
    rdback: () => closeRead(),
    lcheck: () => check(),
    lpick: b => { const [, st, U] = curStep(); if (!st || U.checked) return; U.pick = +b.dataset.k; render(); },
    lsay: () => sayStep(false),
    ltry: () => { const [, st] = shown(); if (st) openPlay(V2.cardCode(st)); },
    play: () => openPlay(null),
    prun: () => runPlay(),
    pclear: () => { const H = S.sheet; if (!H || H.type !== 'play') return; H.pg.code = ''; H.pg.out = null; S.pgLast = ''; render(); const ta = app.querySelector('.sheet .edta'); if (ta) ta.focus(); },
    lsayslow: () => sayStep(true),
    lcls: b => { const [, st, U] = curStep(); if (!st || st.type !== 'classify' || U.checked) return; const i = +b.dataset.k, v = +b.dataset.v; if (st.items[i] && st.cats[v] != null) { U.cls[i] = U.cls[i] === v ? null : v; render(); } },
    crun: () => { const [L, st, U] = curStep(); if (st && st.type === 'code' && !U.checked) runCode(L, st, U); },
    creset: () => { const [, st, U] = curStep(); if (!st || st.type !== 'code' || U.checked) return; U.code = st.code; U.out = null; const ta = app.querySelector('.lsn .edta'); if (ta) { ta.value = st.code; paintEditor(ta); } render(); },
    xkey: b => fxInsert(b.dataset.v),
    xcell: b => fxInsert(b.dataset.a),
    xfn: b => fxInsert(b.dataset.v + '(', +b.dataset.n || 0),
    /* a cell of a card or an exercise tapped: the formula bar shows what it has */
    xsel: b => { const [L, st, , e] = shown(); if (!L || !st) return; const k = e ? e.k : L.k; L.xsel = L.xsel && L.xsel.k === k && L.xsel.a === b.dataset.a ? null : { k, a: b.dataset.a }; render(); },
    ckey: b => { const ta = app.querySelector('.edta:not([readonly])'); if (!ta) return; if (document.activeElement !== ta) { ta.focus({ preventScroll: true }); } editorInsert(ta, b.dataset.v); },
    ltok: b => fillTok(+b.dataset.k),
    lslot: b => fillSlot(+b.dataset.k),
    lseq: b => orderAdd(+b.dataset.k),
    lunseq: b => orderDel(+b.dataset.k),
    lml: b => matchTap('l', +b.dataset.k),
    lmr: b => matchTap('r', +b.dataset.k),
    lhint: () => { const [, st, U] = curStep(); if (st && !U.checked) { U.hint = true; render(); } },
    lspeak: () => speakCard(),
    lquit: () => quitLesson(false),
    lquityes: () => quitLesson(true),
    lretry: () => { const L = S.ls; if (L && L.s) openLesson(L.s.id, L.cid); },
    lagain: () => { const R = S.res; if (R && R.sid) openLesson(R.sid, R.cid); },
    rvgo: b => startReview(b.dataset.cid),
    goal: b => { S.profile.goal = +b.dataset.v; render(); saveProfile(); },
    sumar: () => { const c = S.course; const nx = c && walk(c).cur; if (nx) openLesson(nx.id, c.id); else startPractice(); },
    practice: () => startPractice(),
    /* the exercises of the end screen, folded or open */
    missx: () => { if (S.res) { S.res.open = !S.res.open; render(); } },
    cuna: () => {
      if (!SD.useCuna(S.profile)) return;
      SFX('stone'); render(); saveProfile();
      toast('Usaste una cuña: tu pila aguanta hasta mañana. Si estudiás hoy igual, te la devolvemos.');
    },
    stone: () => { if (!S.res || !S.res.stone) return; go('stone'); SFX('stone', .38); },
    afterstone: () => {
      const R = S.res; if (!R || R.review) { toTab('home'); return; }
      if (R.levelUp) { S.lv = R.li; go('levelup'); SFX('level', .58); return; }
      if (R.next) { openLesson(R.next.id, R.cid); return; }
      toTab('course');
    },
    wear: b => { if (!SD.wearItem(S.profile, b.dataset.v)) return; window.HITO.setWear(S.profile.wear); render(); saveProfileSoon(); },
    theme: b => { S.profile.theme = b.dataset.v; applyTheme(); render(); saveProfile(); },
    sound: () => { S.profile.sound = !S.profile.sound; render(); saveProfile(); SFX('ok'); },
    trail: () => { S.trailFrom = S.view === 'shell' ? S.tab : S.view; go('trail'); },
    trailback: () => {
      const f = S.trailFrom; S.trailFrom = null;
      /* back to the stone screen without dropping the stone again */
      if (f === 'stone' && S.res && S.res.stone) { S.view = 'stone'; S.sheet = null; render(); window.scrollTo(0, 0); }
      else toTab(TABS[f] ? f : 'profile');
    },
    noticex: () => { if (S.notice && S.notice.type === 'news') { S.profile.news = 2; saveProfile(); } S.notice = null; render(); },
    news: () => { S.profile.news = 2; saveProfile(); S.notice = null; newCourse(); },
    nickedit: b => {
      const C = S.sheet; const a = b.dataset.from === 'cert' && C && C.type === 'cert' ? { cid: C.cid, li: C.li } : null;
      if (C) { S.sheet = { type: 'nick' }; render(); } else openSheet({ type: 'nick' });
      S.afterNick = a;
    },
    remind: () => remind(),
    cert: b => openCert(b.dataset.cid, b.dataset.li),
    certdl: () => certSave(),
    nickclear: () => setNick(''),
    avedit: () => openSheet({ type: 'avatar' }),
    avpick: b => {
      const i = +b.dataset.v; if (!(Number.isInteger(i) && i >= 0 && i < SD.AVATARS.length)) return;
      if (S.profile.avatar !== i) { S.profile.avatar = i; saveProfile(); }
      closeSheet(); /* the new picture shows right where the sheet was opened */
    },
    armario: () => { S.notice = null; toTab('profile'); const a = document.getElementById('armario'); if (a) a.scrollIntoView({ block: 'start' }); },
    rateset: b => { S.profile.rate = +b.dataset.v; render(); saveProfile(); },
    login: () => openAuth('login'),
    logout: () => openSheet({ type: 'logout' }),
    logoutyes: () => logout(false),
    logoutforce: () => logout(true),
    delacct: () => openSheet({ type: 'delacct' }),
    pwedit: () => openSheet({ type: 'pw', busy: false, err: '' }),
    delacctyes: () => deleteAccount(),
    remindoff: () => remindOff(),
    syncnow: () => { PL.flush().then(() => toast('Tu progreso está guardado en tu cuenta.')).catch(e => toast(e.message || 'No se pudo guardar ahora. Probá más tarde.')); }
  };
  app.addEventListener('click', e => {
    const b = e.target.closest('[data-act]'); if (!b || b.tagName === 'FORM' || b.disabled) return;
    const f = ACT[b.dataset.act]; if (!f) return;
    if (b.dataset.act !== 'scrim') e.preventDefault();
    f(b, e);
  });
  /* keys in the code editor: Tab indents, Enter keeps the indentation (and adds one after a colon), Ctrl+Enter runs, Esc leaves */
  app.addEventListener('keydown', e => {
    const ta = e.target.closest && e.target.closest('.edta'); if (!ta || ta.readOnly) return;
    /* Esc leaves the editor first (Tab writes spaces in it); a second Esc closes what is open */
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); ta.blur(); return; }
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); if (S.sheet && S.sheet.type === 'play') ACT.prun(); else ACT.crun(); return; }
    if (e.key === 'Tab' && !e.shiftKey) { e.preventDefault(); editorInsert(ta, '    '); return; }
    if (e.key === 'Tab' && e.shiftKey) {
      e.preventDefault(); const a = ta.selectionStart; const ls = ta.value.lastIndexOf('\n', a - 1) + 1; const lead = /^ {1,4}/.exec(ta.value.slice(ls));
      if (lead) { ta.setRangeText('', ls, ls + lead[0].length, 'end'); ta.dispatchEvent(new Event('input', { bubbles: true })); }
      return;
    }
    if (e.key === 'Enter' && !e.shiftKey && !e.altKey) {
      e.preventDefault(); const a = ta.selectionStart; const ls = ta.value.lastIndexOf('\n', a - 1) + 1; const line = ta.value.slice(ls, a);
      const ind = /^ */.exec(line)[0] + (/:\s*$/.test(line) ? '    ' : '');
      editorInsert(ta, '\n' + ind);
    }
  });
  app.addEventListener('keydown', e => {
    if (e.key !== 'Enter' || !(e.target.matches && e.target.matches('input[data-f="typed"], input[data-f="fx"]'))) return;
    e.preventDefault(); const [, st, U] = curStep(); if (!st) return;
    if (U.checked) next(); else check();
  });
  app.addEventListener('scroll', e => { if (e.target.classList && e.target.classList.contains('edta')) syncScroll(e.target); }, true);
  /* the symbols under the editor write without taking the focus away from it, so the phone keyboard stays open */
  app.addEventListener('mousedown', e => { if (e.target.closest && e.target.closest('.edkb, .xsug, [data-act="xcell"]')) e.preventDefault(); });
  /* moving the caret in the formula changes which functions are suggested */
  const caretMoved = e => { if (e.target.id !== 'xfx') return; const [, st, U] = curStep(); if (!U || U.checked || U.caret === e.target.selectionStart) return; U.caret = e.target.selectionStart; render(); };
  app.addEventListener('keyup', caretMoved);
  app.addEventListener('click', caretMoved);
  /* entering the formula with the caret before its = puts the caret at the end; a selection is left as it is */
  app.addEventListener('focusin', e => {
    const el = e.target; if (el.id !== 'xfx') return;
    setTimeout(() => {
      if (document.activeElement !== el || !el.value.startsWith('=') || el.selectionStart !== 0 || el.selectionEnd !== 0) return;
      el.setSelectionRange(el.value.length, el.value.length); caretMoved({ target: el });
    }, 0);
  });
  window.addEventListener('resize', () => { if (S.view === 'lesson') drawLines(); });
  /* keys in a lesson: 1 to 9 (or a to d) pick, Backspace takes back a piece, Enter checks and continues */
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && S.sheet) { closeSheet(); return; }
    if (S.view !== 'lesson' || S.sheet || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target.closest && e.target.closest('input,textarea')) return;
    const L = S.ls;
    if (L && L.back != null) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); goBack(); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); goFwd(); }
      else if (e.key === 'Enter' && !(e.target.closest && e.target.closest('button'))) { e.preventDefault(); goLive(); }
      return;
    }
    if (e.key === 'ArrowLeft') { e.preventDefault(); goBack(); return; }
    const [, st, U] = curStep(); if (!st) return;
    const key = e.key.toLowerCase();
    if (e.key === 'Enter') {
      if (e.target.closest && e.target.closest('button')) return;
      e.preventDefault();
      if (st.type === 'learn' || U.checked) next(); else check();
      return;
    }
    if (U.checked || (key.length !== 1 && e.key !== 'Backspace')) return;
    const d = '123456789'.indexOf(key);
    if (st.type === 'listen' && key === 'e') { e.preventDefault(); sayStep(false); return; }
    if (st.type === 'choice' || st.type === 'listen' || st.type === 'dialog') { const i = d >= 0 ? d : 'abcd'.indexOf(key); if (i >= 0 && i < U.view.length) { e.preventDefault(); U.pick = U.view[i]; render(); } }
    else if (st.type === 'tf') { const v = key === '1' || key === 'v' ? 1 : key === '2' || key === 'f' ? 0 : null; if (v != null) { e.preventDefault(); U.pick = v; render(); } }
    else if (st.type === 'fill') {
      if (e.key === 'Backspace') { e.preventDefault(); let b = -1; U.fills.forEach((x, i) => { if (x != null) b = i; }); if (b >= 0) fillSlot(b); }
      else if (d >= 0 && d < U.toks.length) { e.preventDefault(); fillTok(d); }
    } else if (st.type === 'order') {
      if (e.key === 'Backspace') { e.preventDefault(); if (U.seq.length) orderDel(U.seq.length - 1); }
      else if (d >= 0 && d < U.pool.length) { e.preventDefault(); orderAdd(U.pool[d]); }
    }
  });
  let narrow = innerWidth < 420, rsT;
  window.addEventListener('resize', () => {
    clearTimeout(rsT);
    rsT = setTimeout(() => { const n = innerWidth < 420; if (n === narrow) return; narrow = n; if (S.view === 'shell' && S.tab === 'course' && !S.sheet) render(); }, 150);
  });

  /* ---------- the account of the own app: an email and a code, no passwords ----------
     Without an account everything stays on this device. With one, it is kept in sync with the server:
     data from other devices arrives in the background and is shown once nothing is open. */
  const cleanCourses = courses => courses.filter(c => c && Array.isArray(c.levels) && c.levels.length).sort((a, b) => (a.createdAt || 0) - (b.createdAt || 0)).map((c, i) => SD.norm(c, i));
  const BUSY = new Set(['boot', 'lesson', 'done', 'stone', 'levelup', 'read']);
  function busyNow() { const b = BUSY.has(S.view) || !!S.sheet; if (b) S.pullLater = true; return b; }
  function idleAgain() {
    if (S.own && !S.acct && S.reauth != null && !busyNow()) { const e = S.reauth; S.reauth = null; openAuth('login', '', e); S.au.note = 'Tu sesión terminó. Entrá de nuevo: lo que hiciste en este dispositivo se guarda en tu cuenta.'; render(); return; }
    if (!S.own || !S.acct || busyNow()) return;
    if (S.stale) { refresh(); return; }
    if (S.pullLater) { S.pullLater = false; PL.flush().catch(() => {}); }
  }
  async function refresh() {
    S.stale = false;
    let profile, courses;
    try { [profile, courses] = await Promise.all([S.store.get('profile'), S.store.list('course')]); } catch { return; }
    if (busyNow()) { S.stale = true; return; }
    S.profile = profile ? SD.upgrade({ ...newProfile(), pv: 0, stones: {}, wedges: {}, ...profile }) : newProfile();
    S.courses = cleanCourses(courses);
    S.course = S.courses.find(c => c.id === S.profile.active) || S.courses[S.courses.length - 1] || null;
    S.cmode = S.profile.cmode === 'list' ? 'list' : 'map';
    if (S.cat) S.courses.forEach(c => { if (SD.syncCourse(c, S.cat)) saveCourse(c); });
    settle();
    if (S.view === 'welcome' && S.courses.length) toTab('home'); else render();
  }
  function onRemote() { if (busyNow()) S.stale = true; else refresh(); }
  function onSyncState() { if (S.view === 'shell' && S.tab === 'profile' && !S.sheet) render(); }
  /* the session ended on the server (closed from another device, or after months without use): enter again.
     What is on this device stays and goes up to the account on entering */
  function onEnded() {
    const was = S.acct && S.acct.email;
    S.acct = null; S.mode = 'local';
    if (S.view === 'lesson' || S.view === 'done' || S.sheet) { S.reauth = was || ''; toast('Tu sesión terminó. Al terminar, volvé a entrar para guardar tu progreso.', 6500); return; }
    openAuth('login', '', was || '');
    S.au.note = 'Tu sesión terminó. Entrá de nuevo: lo que hiciste en este dispositivo se guarda en tu cuenta.';
    render();
  }
  /* Android's back button: closes what is open, steps back, and at the start leaves the app */
  function onBack() {
    if (S.sheet) { if (!S.sheet.busy) closeSheet(); return true; }
    if (S.view === 'ob') { obBack(); return true; }
    if (S.view === 'auth') { authBack(); return true; }
    if (S.view === 'lesson') { quitLesson(false); return true; }
    if (S.view === 'read') { closeRead(); return true; }
    if (S.view === 'trail') { ACT.trailback(); return true; }
    if (S.view === 'done' || S.view === 'stone' || S.view === 'levelup') { toTab('course'); return true; }
    if (S.view === 'setup') { if (S.courses.length) toTab('home'); else go('welcome'); return true; }
    if (S.view === 'shell' && S.tab !== 'home') { toTab('home'); return true; }
    return false;
  }
  async function bootOwn() {
    S.voice = VOX.ok;
    loadCatalog().catch(() => {});
    await PL.init({ remote: onRemote, busy: busyNow, state: onSyncState, ended: onEnded, back: onBack });
    S.store = PL.store(); S.dl = PL.files || null;
    S.acct = PL.account(); S.mode = S.acct ? 'sendero' : 'local';
    S.me = { name: '' };
    await load();
    PL.ready();
    if (S.acct) PL.flush().catch(() => {});
    /* without an account: ask the server now whether Google is on (it also wakes it up). Google's own library loads
       only with the screens to enter or create the account */
    else PL.googleId().catch(() => {});
  }
  const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const LEGAL_ERR = 'Para crear tu cuenta, marcá la casilla: aceptás los términos y la política de privacidad.';
  /* ---------- the first time: course, level, goal, reminder, account ---------- */
  function startOb() {
    Object.assign(S.form, { examOn: false, date: '', goal: S.form.goal || 1 });
    S.ob = { step: 'course', remind: (S.ob && S.ob.remind) || REMIND, remindOn: false };
    fixForm(); go('ob');
    if (!S.cat) loadCatalog().catch(() => {});
  }
  function obNext() {
    const O = S.ob; if (!O) return;
    const k = V1.setupCourse(S);
    if (O.step === 'course' && (!k || k.soon)) return;
    if (O.step === 'level') { const l = k && k.levels.find(x => x.name === S.form.start); if (!l || !l.units) return; }
    const i = V1.OB_STEPS.indexOf(O.step);
    if (V1.OB_STEPS[i + 1] === 'signup') { openAuth('signup', 'ob'); return; }
    O.step = V1.OB_STEPS[i + 1]; O.denied = false; render(); window.scrollTo(0, 0);
  }
  function obBack() {
    const O = S.ob; if (!O || O.busy) return;
    const i = V1.OB_STEPS.indexOf(O.step);
    if (i <= 0) { S.ob = null; go('welcome'); return; }
    O.step = V1.OB_STEPS[i - 1]; render();
  }
  /* the reminder is set now, on the phone: the system asks for permission right after the person chose to have it */
  async function obRemind() {
    const O = S.ob; if (!O || O.busy) return;
    const hm = O.remind || REMIND;
    if (PL.reminder) {
      O.busy = true; render();
      let r = null; try { r = await PL.reminder.set(hm); } catch {}
      O.busy = false;
      if (r && r.denied) { O.denied = true; O.remindOn = false; render(); return; }
      O.remindOn = !!(r && r.ok);
      if (!O.remindOn) toast('No se pudo programar el aviso. Lo podés activar después en Perfil.');
      else toast(`Listo: te avisamos todos los días a las ${hm}.`);
    } else if (S.dl) {
      await saveFile('sendero-recordatorio.ics', icsFor(hm), `Abrí el archivo para sumar el recordatorio de las ${hm} a tu calendario.`);
    }
    obNext();
  }

  /* ---------- the account: create it, enter, or choose a new password ---------- */
  function openAuth(mode, from, email) {
    S.sheet = null;
    const prev = S.au || {};
    S.au = { mode, from: from || (prev.mode === 'signup' ? prev.from : ''), email: email != null ? email : prev.email || S.loginEmail || '', legal: !!prev.legal, busy: false, err: '', note: '', show: false };
    go('auth');
    gPrep();
  }
  /* ---------- entrar con Google ----------
     S.g: whether the server has it on, and its Google client. On the web, Google's library draws the button and hands
     over a token; on Android, the app's own plugin asks the system for it. Either way the token goes to the server */
  let gLib = null, pwOffNote = false;
  async function gPrep() {
    if (!S.own || (S.g && (S.g.ready || S.g.busy))) return;
    S.g = { busy: true, ready: false };
    let id = null, ready = false;
    try { id = await PL.googleId(); } catch {}
    if (id && S.native) ready = PL.googleNativeOk();
    else if (id) {
      gLib = await PL.gsiLoad();
      if (gLib) { try { gLib.initialize({ client_id: id, callback: r => gSend(r && r.credential), ux_mode: 'popup', auto_select: false }); ready = true; } catch {} }
    }
    S.g = { id, ready, busy: false };
    if (ready && S.view === 'auth') render();
  }
  /* Google's button, drawn again only when the screen is new, the theme changed or it has another width */
  function gPaint() {
    const el = $('gbtn'); if (!el || !gLib || !S.g || !S.g.ready) return;
    const w = Math.max(200, Math.min(400, Math.round(el.getBoundingClientRect().width || 320)));
    const theme = S.dark ? 'filled_black' : 'outline', k = theme + '|' + w;
    if (el._gk === k && el.firstChild) return;
    el._gk = k; el.textContent = '';
    try { gLib.renderButton(el, { type: 'standard', theme, size: 'large', text: 'continue_with', shape: 'pill', logo_alignment: 'center', width: w, locale: 'es-419' }); } catch {}
  }
  async function gNative() {
    const A = S.au; if (!A || A.busy || !S.g || !S.g.ready) return;
    if (A.mode === 'signup' && !A.legal) { fail(A, LEGAL_ERR, 'aulegal'); return; }
    keepTyped();
    A.busy = true; A.err = ''; A.note = ''; A.errAt = ''; render();
    let tok;
    try { tok = await PL.googleNative(S.g.id); }
    catch (err) { if (S.au === A) fail(A, err.message, null, 'g'); return; }
    if (S.au !== A) return;
    A.busy = false;
    if (tok) gSend(tok); else render();
  }
  async function gSend(cred) {
    const A = S.au; if (!A || A.busy || !cred || S.view !== 'auth') return;
    /* the box is ticked by the person: without it there is no new account, with Google either */
    if (A.mode === 'signup' && !A.legal) { fail(A, LEGAL_ERR, 'aulegal'); return; }
    A.busy = true; A.err = ''; A.note = ''; A.errAt = ''; render();
    clearTimeout(profT);
    try { if (S.loaded && S.courses.length) await S.store.set('profile', S.profile); } catch {}
    let r;
    try { r = await PL.google(cred, A.legal ? PL.legal : 0); }
    catch (err) {
      if (S.au !== A) return;
      if (err.code === 'legal') {
        A.mode = 'signup'; A.busy = false; A.err = ''; A.errAt = 'g';
        A.note = 'Todavía no tenés una cuenta en Sendero. Para crearla con Google, marcá la casilla y tocá de nuevo Continuar con Google.';
        render(); return;
      }
      fail(A, err.message, null, 'g');
      return;
    }
    if (S.au !== A) return;
    pwOffNote = !!r.pwOff;
    if (r.choose) { openSheet({ type: 'keep', mine: sumUp(r.choose.mine), theirs: sumUp(r.choose.theirs), email: r.email }); return; }
    await entered(r);
  }
  /* what is typed survives the screen being drawn again */
  function keepTyped() { const A = S.au; if (!A) return; const m = $('aumail'); if (m) A.email = m.value.trim(); }
  function authBack() {
    const A = S.au; if (!A || A.busy) return;
    if (A.mode === 'code') { A.mode = 'reset'; A.err = ''; A.note = ''; render(); return; }
    if (A.mode === 'reset') { A.mode = 'login'; A.err = ''; A.note = ''; render(); return; }
    if (A.mode === 'signup' && A.from === 'ob' && S.ob) { S.ob.step = 'remind'; S.au = null; go('ob'); return; }
    S.au = null; go('welcome');
  }
  const pwErr = p => (p.length < 8 ? 'La contraseña tiene que tener al menos 8 caracteres.' : p.length > 128 ? 'La contraseña puede tener hasta 128 caracteres.' : '');
  /* at: where the message goes when Google is on the screen too ('g': next to Google's button) */
  function fail(A, msg, focusId, at) { A.busy = false; A.err = msg; A.errAt = at || (focusId === 'aulegal' ? 'aulegal' : ''); render(); const n = focusId && $(focusId); if (n) n.focus(); }
  const helpLine = () => (PL.contact ? ` Si no te llega, escribinos a <a href="mailto:${esc(PL.contact)}">${esc(PL.contact)}</a> desde ese correo y te ayudamos.` : '');
  async function sendCode(email, again) {
    const A = S.au; if (!A) return;
    A.busy = true; A.err = ''; A.note = ''; A.errAt = ''; render();
    try { await PL.start(email); if (S.au !== A) return; A.mode = 'code'; A.busy = false; A.note = again ? 'Te mandamos un código nuevo.' : ''; render(); }
    catch (err) {
      if (S.au !== A) return;
      if (err.code === 'wait') { A.mode = 'code'; A.busy = false; A.note = esc(err.message); render(); return; }
      if (err.code === 'mail_off') { A.busy = false; A.note = 'Todavía no podemos mandar correos desde Sendero.' + (helpLine() || ' Probá de nuevo más adelante.'); render(); return; }
      fail(A, err.message);
    }
  }
  async function authSubmit() {
    const A = S.au; if (!A || A.busy) return;
    keepTyped();
    const email = A.email; const pwN = $('aupw'); const pw = pwN ? pwN.value : '';
    if (A.mode !== 'code' && (!EMAIL.test(email) || email.length > 254)) { fail(A, 'Revisá el correo: no parece una dirección válida.', 'aumail'); return; }
    S.loginEmail = email;
    if (A.mode === 'reset') { sendCode(email, false); return; }
    let code = '';
    if (A.mode === 'code') { const c = $('aucode'); code = String(c ? c.value : '').replace(/\D/g, ''); if (code.length !== 6) { fail(A, 'El código tiene 6 números.', 'aucode'); return; } }
    if (A.mode === 'login' && !pw) { fail(A, 'Escribí tu contraseña.', 'aupw'); return; }
    if (A.mode !== 'login') { const e = pwErr(pw); if (e) { fail(A, e, 'aupw'); return; } }
    /* the box is ticked by the person, never by the app: it is their consent */
    if (A.mode === 'signup' && !A.legal) { fail(A, LEGAL_ERR, 'aulegal'); return; }
    A.busy = true; A.err = ''; A.note = ''; A.errAt = ''; render();
    clearTimeout(profT);
    try { if (S.loaded && S.courses.length) await S.store.set('profile', S.profile); } catch {}
    let r;
    try {
      r = A.mode === 'signup' ? await PL.signup(email, pw, PL.legal) : A.mode === 'login' ? await PL.login(email, pw) : await PL.reset(email, code, pw);
    } catch (err) {
      if (S.au !== A) return;
      if (err.code === 'exists') { A.mode = 'login'; fail(A, 'Ya hay una cuenta con ese correo. Entrá con tu contraseña.', 'aupw'); return; }
      if (err.code === 'legal' && A.mode === 'code') { fail(A, 'No encontramos una cuenta con ese correo. Creá una nueva desde el principio.'); return; }
      if (err.code === 'wrong' && A.mode === 'login') { fail(A, err.message + ' Si tu cuenta es de antes y nunca elegiste una contraseña, tocá ¿Olvidaste tu contraseña?', 'aupw'); return; }
      fail(A, err.message, err.code === 'password' || err.code === 'weak' ? 'aupw' : err.code === 'code' || err.code === 'expired' ? 'aucode' : null);
      return;
    }
    if (S.au !== A) return;
    if (r.choose) { openSheet({ type: 'keep', mine: sumUp(r.choose.mine), theirs: sumUp(r.choose.theirs), email: r.email }); return; }
    await entered(r);
  }
  async function pwSave() {
    const H = S.sheet; if (!H || H.type !== 'pw' || H.busy) return;
    const cur = ($('pwcur') || {}).value || '', nw = ($('pwnew') || {}).value || '';
    const e = pwErr(nw); if (e) { H.err = e; render(); const n = $('pwnew'); if (n) n.focus(); return; }
    H.busy = true; H.err = ''; render();
    try { await PL.changePassword(cur, nw); }
    catch (err) { if (S.sheet === H) { H.busy = false; H.err = err.message; render(); } return; }
    const had = !S.acct || S.acct.pw !== false;
    S.acct = PL.account();
    closeSheet(); toast(had ? 'Cambiaste tu contraseña.' : 'Listo: ahora también podés entrar con tu correo y esa contraseña.');
  }
  /* what each side has, for choosing which one stays */
  function sumUp(side) {
    const p = side.profile || {}; const cs = cleanCourses(side.courses || []);
    return { xp: p.xp || 0, days: Object.keys(p.days || {}).length, done: cs.reduce((a, c) => a + stats(c).done, 0), topics: cs.map(c => c.topic) };
  }
  async function keepPick(which) {
    const H = S.sheet; if (!H || H.type !== 'keep' || H.busy) return;
    H.busy = true; render();
    let r;
    try { r = await PL.choose(which); }
    catch (err) { H.busy = false; H.err = err.message; render(); return; }
    S.sheet = null;
    await entered(r);
  }
  async function entered(r) {
    const A = S.au; const fromOb = !!(A && A.mode === 'signup' && A.from === 'ob' && S.ob);
    S.acct = PL.account(); S.mode = 'sendero'; S.sheet = null; S.notice = null; S.reauth = null;
    S.profile = newProfile(); S.courses = []; S.course = null;
    await load(fromOb ? obFinish : null);
    S.au = null;
    /* an account that never proved its address: entering with Google left its password and other sessions behind */
    if (pwOffNote) { pwOffNote = false; toast('Entraste con Google. Por seguridad, la contraseña que tenía esta cuenta dejó de valer y se cerraron las otras sesiones. Si querés una, elegila en Perfil.', 10000); return; }
    toast(r.created ? (fromOb ? 'Listo: tu cuenta está creada. Empezá por la primera lección.' : 'Listo: tu cuenta está creada y tu progreso quedó guardado.')
      : r.kept === 'mine' ? 'Listo: tu cuenta ahora tiene el progreso de este dispositivo.' : 'Listo: entraste a tu cuenta.', 5200);
  }
  /* after the account: the course chosen at the start, the goal, and the reminder */
  function obFinish() {
    const O = S.ob || {}; const F = S.form;
    if ([1, 2, 3, 5].includes(F.goal)) S.profile.goal = F.goal;
    if (O.remind) S.profile.remind = O.remind;
    if (O.remindOn) S.profile.remindOn = true;
    S.ob = null;
    const k = V1.setupCourse(S);
    if (k && V1.setupOk(S)) createCourse(); else { saveProfile(); newCourse(); }
  }
  /* closing the session or deleting the account leaves this device as new */
  async function resetAll(msg) {
    stopTTS(); clearTimeout(profT);
    Object.assign(S, { acct: null, mode: 'local', profile: newProfile(), courses: [], course: null, ls: null, res: null, notice: null, sheet: null, rd: null });
    await load();
    if (msg) toast(msg, 5200);
  }
  async function logout(force) {
    const H = S.sheet; if (H && H.busy) return;
    if (H) { H.busy = true; H.err = ''; render(); }
    clearTimeout(profT);
    try { await S.store.set('profile', S.profile); } catch {}
    const r = await PL.signOut(force);
    if (r.pending) { if (S.sheet === H) { H.busy = false; H.pending = r.pending; render(); } return; }
    if (PL.googleOut) PL.googleOut();
    await resetAll('Cerraste sesión. Tu progreso quedó guardado en tu cuenta.');
  }
  async function deleteAccount() {
    const H = S.sheet; if (!H || H.busy) return;
    H.busy = true; H.err = ''; render();
    try { await PL.removeAccount(); }
    catch (err) { if (S.sheet === H) { H.busy = false; H.err = err.message; render(); } return; }
    if (PL.googleOut) PL.googleOut();
    await resetAll('Borramos tu cuenta y todo tu progreso.');
  }

  /* ---------- boot: account, data ---------- */
  async function load(after) {
    const timer = setTimeout(() => toast('Tus datos tardan en llegar. Seguimos intentando.'), 10000);
    try {
      const [profile, courses] = await Promise.all([S.store.get('profile'), S.store.list('course')]);
      clearTimeout(timer);
      /* the defaults carry the pile's version mark: a profile saved before the pile still needs its days turned into stones */
      if (profile) S.profile = SD.upgrade({ ...S.profile, pv: 0, stones: {}, wedges: {}, ...profile });
      S.courses = cleanCourses(courses);
      S.course = S.courses.find(c => c.id === S.profile.active) || S.courses[S.courses.length - 1] || null;
      S.cmode = S.profile.cmode === 'list' ? 'list' : 'map';
      S.loaded = true;
      if (S.cat) S.courses.forEach(c => { if (SD.syncCourse(c, S.cat)) saveCourse(c); });
      settle();
      /* in the own app nothing opens without an account */
      if (after) after();
      else if (S.own && !S.acct) go('welcome');
      else if (S.courses.length) toTab('home');
      else if (S.own) newCourse();
      else go('welcome');
      if (S.course) warm(S.course);
      Promise.all(S.courses.map(checkGone)).then(r => { if (r.some(Boolean) && S.view !== 'lesson' && S.view !== 'done') render(); });
    } catch (e) {
      clearTimeout(timer);
      if (S.mode === 'cuenta') { S.mode = 'navegador'; S.store = SD.localStore(); toast('No pudimos leer tu cuenta. Usamos este navegador por ahora.'); return load(); }
      go('welcome');
    }
  }
  async function boot(hot) {
    if (hot && hot.form) S.form = { ...S.form, ...hot.form };
    render();
    if (S.own) { await bootOwn(); return; }
    const cl = window.claude;
    const use = n => (cl && typeof cl.use === 'function'
      ? Promise.race([Promise.resolve(cl.use(n)).catch(() => null), new Promise(r => setTimeout(() => r(null), 15000))])
      : Promise.resolve(null));
    S.voice = VOX.ok;
    loadCatalog().catch(() => {});
    const [db, user, dl] = await Promise.all([use('db'), use('user'), use('downloads')]);
    S.dl = dl || null;
    let id = null;
    if (user) { try { S.me = await user.me(); id = S.me && S.me.id; } catch {} }
    if (!S.me) S.me = { name: '' };
    let flag = null; try { flag = localStorage.getItem(FALLBACK); } catch {}
    if (db && id && flag !== id) { S.store = SD.dbStore(db, id); S.mode = 'cuenta'; }
    await load();
  }
  window.claude?.hot?.snapshot?.(() => ({ form: S.form }));
  const hot = window.claude?.hot;
  if (hot && hot.ready) hot.ready(boot); else boot(hot && hot.data ? hot.data : {});
}
