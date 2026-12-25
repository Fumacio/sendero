/* Lo que cambia según dónde corre Sendero.
   - Dentro de Claude (la versión de prueba): no hay config.js y todo sigue como antes.
   - En el sitio propio y en las apps de Android e iOS: config.js define window.SENDERO_CONFIG.
     El progreso se guarda primero en el dispositivo, y con una cuenta se sincroniza con el servidor.
   Las apps usan complementos nativos de Capacitor: guardado, voz, vibración, avisos y compartir. */
window.PLAT = (() => {
  const CFG = window.SENDERO_CONFIG && window.SENDERO_CONFIG.own ? window.SENDERO_CONFIG : null;
  const own = !!CFG;
  const Cap = window.Capacitor;
  const native = !!(own && Cap && typeof Cap.isNativePlatform === 'function' && Cap.isNativePlatform());
  const platform = native ? Cap.getPlatform() : 'web';
  const plugins = {};
  const plugin = name => {
    if (!native || typeof Cap.registerPlugin !== 'function') return null;
    if (!(name in plugins)) { try { plugins[name] = Cap.registerPlugin(name); } catch { plugins[name] = null; } }
    return plugins[name];
  };
  const copy = v => (v == null ? null : JSON.parse(JSON.stringify(v)));
  const P = 'sendero:';

  /* ---------- el guardado del dispositivo ----------
     En la web, localStorage. En las apps, Preferences (el sistema no lo borra para hacer lugar),
     con una copia en memoria que se carga al abrir. Las claves que empiezan con _ son del dispositivo:
     la cuenta y el estado de la sincronización, que nunca viajan al servidor. */
  function webData() {
    const mem = {};
    const r = k => { try { const v = localStorage.getItem(P + k); return v != null ? JSON.parse(v) : (k in mem ? mem[k] : null); } catch { return k in mem ? mem[k] : null; } };
    const keys = () => {
      const out = new Set(Object.keys(mem));
      try { for (let j = 0; j < localStorage.length; j++) { const k = localStorage.key(j); if (k && k.startsWith(P)) out.add(k.slice(P.length)); } } catch {}
      return [...out].filter(k => k !== 'tema');
    };
    return {
      async get(k) { return copy(r(k)); },
      async set(k, v) { mem[k] = copy(v); try { localStorage.setItem(P + k, JSON.stringify(v)); } catch {} },
      async del(k) { delete mem[k]; try { localStorage.removeItem(P + k); } catch {} },
      async keys() { return keys(); },
      async list(kind) { return keys().filter(k => k[0] !== '_').map(r).filter(v => v && v.kind === kind).map(copy); },
      async clear() { for (const k of keys()) await this.del(k); }
    };
  }
  async function prefData() {
    const Pref = plugin('Preferences');
    const mem = new Map();
    const { keys } = await Pref.keys();
    await Promise.all(keys.filter(k => k.startsWith(P)).map(async k => {
      const { value } = await Pref.get({ key: k });
      try { if (value != null) mem.set(k.slice(P.length), JSON.parse(value)); } catch {}
    }));
    return {
      async get(k) { return mem.has(k) ? copy(mem.get(k)) : null; },
      async set(k, v) { mem.set(k, copy(v)); await Pref.set({ key: P + k, value: JSON.stringify(v) }); },
      async del(k) { mem.delete(k); await Pref.remove({ key: P + k }); },
      async keys() { return [...mem.keys()]; },
      async list(kind) { return [...mem.entries()].filter(([k, v]) => k[0] !== '_' && v && v.kind === kind).map(([, v]) => copy(v)); },
      async clear() { for (const k of [...mem.keys()]) await this.del(k); }
    };
  }

  /* ---------- la API del servidor ---------- */
  const API = own ? String(CFG.api || '').replace(/\/+$/, '') : '';
  class ApiError extends Error { constructor(status, code, message, extra) { super(message); this.status = status; this.code = code; Object.assign(this, extra || {}); } }
  /* el servidor gratis de Render se duerme sin uso y tarda hasta un minuto en despertar: lo que la persona espera tiene más margen */
  const SLOW = 65000;
  async function call(method, path, body, token, ms = 20000) {
    /* una app armada sin la dirección del servidor (solo para probar) no tiene adónde mandar nada */
    if (native && !API) throw new ApiError(503, 'mail_off', 'Todavía no se pueden crear cuentas. Mientras tanto, tu progreso se guarda en este dispositivo.');
    const ctrl = new AbortController(); const timer = setTimeout(() => ctrl.abort(), ms);
    let r;
    try {
      r = await fetch(API + path, {
        method, signal: ctrl.signal, cache: 'no-store',
        headers: { ...(body !== undefined ? { 'Content-Type': 'application/json' } : {}), ...(token ? { Authorization: 'Bearer ' + token } : {}) },
        body: body !== undefined ? JSON.stringify(body) : undefined
      });
    } catch {
      if (ctrl.signal.aborted) throw new ApiError(0, 'slow', 'El servidor tardó demasiado en responder. Probá de nuevo en un momento.');
      throw new ApiError(0, 'offline', 'No hay conexión. Probá de nuevo cuando vuelva.');
    } finally { clearTimeout(timer); }
    let data = null; try { data = await r.json(); } catch {}
    if (!r.ok) throw new ApiError(r.status, (data && data.error) || 'server', (data && data.message) || 'Algo falló. Probá de nuevo en un rato.', data);
    return data;
  }

  /* ---------- la cuenta y la sincronización ----------
     Todo se lee y se escribe en el dispositivo, así la app anda sin conexión.
     Cada escritura anota su hora; con la sesión iniciada, los cambios suben al servidor
     y bajan los de otros dispositivos. Si dos chocan, gana el más reciente. */
  const ACCT = { token: null, email: null };
  let data = null, meta = { rev: 0, at: {}, dirty: {} };
  const hooks = { remote: () => {}, busy: () => false, state: () => {}, ended: () => {} };
  let flushing = null, again = false, timer = null, lastErr = null;

  async function saveMeta() { await data.set('_sync', meta); }
  async function saveAcct() { if (ACCT.token) await data.set('_acct', { token: ACCT.token, email: ACCT.email }); else await data.del('_acct'); }
  function mark(k) { meta.at[k] = Math.max(Date.now(), (meta.at[k] || 0) + 1); meta.dirty[k] = 1; }
  function soon(ms = 2000) { if (!ACCT.token) return; clearTimeout(timer); timer = setTimeout(() => { flush().catch(() => {}); }, ms); }
  const pending = () => Object.keys(meta.dirty).length;

  const store = {
    kind: 'sendero',
    get: k => data.get(k),
    async set(k, v) { await data.set(k, v); mark(k); await saveMeta(); soon(); },
    async del(k) { await data.del(k); mark(k); await saveMeta(); soon(); },
    list: kind => data.list(kind)
  };

  /* aplicar lo que llegó del servidor; mientras hay una lección abierta se deja para después */
  async function apply(rows) {
    const touched = [];
    for (const row of rows) {
      if (!row || typeof row.k !== 'string' || row.k[0] === '_') continue;
      if (meta.dirty[row.k]) continue;
      const mine = meta.at[row.k] || 0;
      if (row.at < mine || (row.at === mine && !row.d && (await data.get(row.k)) != null)) continue;
      if (row.d) await data.del(row.k); else await data.set(row.k, row.v);
      meta.at[row.k] = row.at; touched.push(row.k);
    }
    return touched;
  }

  async function flush() {
    if (!own || !ACCT.token) return;
    if (flushing) { again = true; return flushing; }
    flushing = (async () => {
      try {
        do {
          again = false;
          const keys = Object.keys(meta.dirty).slice(0, 200);
          const sent = {};
          const changes = [];
          for (const k of keys) {
            const v = await data.get(k); sent[k] = meta.at[k];
            changes.push(v == null ? { k, d: true, at: meta.at[k] || Date.now() } : { k, v, at: meta.at[k] || Date.now() });
          }
          const busy = hooks.busy();
          const r = await call('POST', '/api/sync', { since: meta.rev, changes }, ACCT.token);
          for (const k of keys) if (meta.at[k] === sent[k]) delete meta.dirty[k];
          if (!busy) {
            const touched = await apply([...(r.rejected || []), ...(r.changes || [])]);
            meta.rev = Math.max(meta.rev, Number(r.rev) || 0);
            await saveMeta();
            if (touched.length) hooks.remote(touched);
          } else await saveMeta();
          if (pending()) again = true;
        } while (again);
        lastErr = null;
      } catch (e) {
        lastErr = e;
        if (e.status === 401) await ended();
        throw e;
      } finally {
        flushing = null;
        hooks.state();
      }
    })();
    return flushing;
  }

  /* la sesión terminó en el servidor: el progreso queda en el dispositivo, sin cuenta */
  async function ended() {
    ACCT.token = null; ACCT.email = null;
    await saveAcct();
    meta.rev = 0; await saveMeta();
    hooks.ended();
  }

  async function start(email) {
    return call('POST', '/api/auth/start', { email }, null, SLOW);
  }

  /* entrar: si la cuenta ya tiene progreso, se usa ese; los cursos que solo están en este dispositivo se suman.
     Si la cuenta está vacía, sube lo de este dispositivo. */
  async function verify(email, code, legal) {
    const r = await call('POST', '/api/auth/verify', { email, code, device: platform, legal: legal || 0 }, null, SLOW);
    const pull = await call('POST', '/api/sync', { since: 0, changes: [] }, r.token, SLOW);
    const rows = (pull.changes || []).filter(x => x && typeof x.k === 'string' && x.k[0] !== '_');
    const alive = rows.filter(x => !x.d);
    const hasProgress = alive.some(x => x.k === 'profile');
    const mine = (await data.keys()).filter(k => k[0] !== '_');
    meta = { rev: 0, at: {}, dirty: {} };
    if (!hasProgress) {
      for (const k of mine) mark(k);
    } else {
      const theirs = new Set(rows.map(x => x.k));
      const cats = new Set(alive.filter(x => x.v && x.v.kind === 'course' && x.v.cat).map(x => x.v.cat));
      const keepCourse = new Set();
      for (const k of mine) {
        const v = await data.get(k);
        if (v && v.kind === 'course' && !theirs.has(k) && !(v.cat && cats.has(v.cat))) keepCourse.add(v.id);
      }
      for (const k of mine) {
        if (theirs.has(k)) continue;
        const v = await data.get(k);
        const keep = v && ((v.kind === 'course' && keepCourse.has(v.id)) || ((v.kind === 'lesson' || v.kind === 'doc') && keepCourse.has(v.cid)));
        if (keep) mark(k); else await data.del(k);
      }
      for (const row of rows) {
        if (row.d) await data.del(row.k); else await data.set(row.k, row.v);
        meta.at[row.k] = row.at;
      }
      /* el perfil de la cuenta tiene que saber cuál es el curso activo: si era uno de este dispositivo, sigue siéndolo */
    }
    meta.rev = Number(pull.rev) || 0;
    ACCT.token = r.token; ACCT.email = r.user.email;
    await saveAcct(); await saveMeta();
    try { await flush(); } catch {}
    return { created: !!r.created, merged: hasProgress, email: ACCT.email };
  }

  /* salir: primero se intenta subir lo pendiente; en el dispositivo no queda nada de la cuenta */
  async function signOut(force) {
    if (!force) { try { await flush(); } catch {} if (pending()) return { pending: pending() }; }
    const token = ACCT.token;
    if (token) call('POST', '/api/auth/logout', {}, token).catch(() => {});
    ACCT.token = null; ACCT.email = null;
    await data.clear();
    meta = { rev: 0, at: {}, dirty: {} };
    return { ok: true };
  }

  async function removeAccount() {
    await call('DELETE', '/api/account', undefined, ACCT.token, SLOW);
    ACCT.token = null; ACCT.email = null;
    await data.clear();
    meta = { rev: 0, at: {}, dirty: {} };
    return { ok: true };
  }

  /* ---------- la voz en las apps: el motor de voz del sistema ----------
     Mismo uso que la voz del navegador: textos en castellano o piezas { t, lang }. */
  function nativeVox() {
    const TTS = plugin('TextToSpeech'); if (!TTS) return null;
    const BASE = { es: 'es-AR', en: 'en-US' };
    const FALL = { es: ['es-AR', 'es-US', 'es-MX', 'es-ES'], en: ['en-US', 'en-GB'] };
    const ok = {};
    let gen = 0;
    const pieces = t => (String(t).match(/[^.!?;:]+[.!?;:]*\s*|[.!?;:]+\s*/g) || []).reduce((a, s) => {
      if (a.length && (a[a.length - 1] + s).length <= 220) a[a.length - 1] += s; else a.push(s);
      return a;
    }, []).map(s => s.trim()).filter(Boolean);
    async function langFor(k) {
      if (k in ok) return ok[k];
      for (const l of FALL[k] || [BASE[k] || k]) {
        try { const r = await TTS.isLanguageSupported({ lang: l }); if (r && r.supported) { ok[k] = l; return l; } } catch {}
      }
      ok[k] = BASE[k] || k; return ok[k];
    }
    function stop() { gen++; try { TTS.stop().catch(() => {}); } catch {} }
    function speak(texts, rate, done) {
      stop();
      const mine = gen;
      const parts = texts.flatMap(x => {
        const seg = typeof x === 'string' ? { t: x, lang: 'es' } : x; const lang = /^[a-z]{2}$/.test(seg.lang) ? seg.lang : 'es';
        return pieces(seg.t).map(t => ({ t, lang }));
      });
      if (!parts.length) { done(false); return; }
      (async () => {
        for (const p of parts) {
          if (gen !== mine) return;
          const lang = await langFor(p.lang);
          if (gen !== mine) return;
          try { await TTS.speak({ text: p.t, lang, rate: rate || 1, pitch: 1, volume: 1, category: 'playback', queueStrategy: 0 }); }
          catch { if (gen === mine) { gen++; done(false); } return; }
        }
        if (gen === mine) done(true);
      })();
    }
    return { ok: true, speak, stop };
  }

  /* ---------- vibrar al fallar ---------- */
  function buzz(ms) {
    const H = plugin('Haptics');
    if (H) { H.notification({ type: 'ERROR' }).catch(() => {}); return; }
    try { if (navigator.vibrate) navigator.vibrate(ms); } catch {}
  }

  /* ---------- guardar un archivo: en la web se descarga; en las apps se comparte ---------- */
  const b64 = async data => {
    const blob = data instanceof Blob ? data : new Blob([data], { type: 'text/plain' });
    const url = await new Promise((ok, no) => { const fr = new FileReader(); fr.onload = () => ok(fr.result); fr.onerror = () => no(fr.error); fr.readAsDataURL(blob); });
    return String(url).split(',')[1] || '';
  };
  const files = !own ? null : native ? {
    async save({ filename, data }) {
      const FS = plugin('Filesystem'), SH = plugin('Share');
      const name = String(filename).replace(/[^A-Za-z0-9._-]/g, '-').slice(0, 80) || 'sendero';
      const w = await FS.writeFile({ path: name, data: await b64(data), directory: 'CACHE' });
      try { await SH.share({ title: 'Sendero', url: w.uri, dialogTitle: 'Guardar o compartir' }); }
      catch (e) { if (!/cancel/i.test(String(e && (e.message || e.code)))) throw e; const err = new Error('declined'); err.code = 'declined'; throw err; }
    }
  } : {
    async save({ filename, data }) {
      const blob = data instanceof Blob ? data : new Blob([data], { type: /\.ics$/.test(filename) ? 'text/calendar' : 'text/plain' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a'); a.href = url; a.download = filename; a.rel = 'noopener';
      document.body.append(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 30000);
    }
  };

  /* ---------- el aviso diario de las apps ---------- */
  const REMIND_ID = 7001;
  const reminder = native ? {
    async set(hm) {
      const LN = plugin('LocalNotifications');
      let perm = await LN.checkPermissions();
      if (perm.display !== 'granted') perm = await LN.requestPermissions();
      if (perm.display !== 'granted') return { ok: false, denied: true };
      const [hour, minute] = hm.split(':').map(Number);
      await LN.cancel({ notifications: [{ id: REMIND_ID }] }).catch(() => {});
      await LN.schedule({ notifications: [{
        id: REMIND_ID,
        title: 'Sendero: tu lección del día',
        body: 'Unos minutos alcanzan para sumar la piedra de hoy.',
        schedule: { on: { hour, minute }, allowWhileIdle: true },
        smallIcon: 'ic_stat_sendero',
        iconColor: '#D63F17'
      }] });
      return { ok: true };
    },
    async off() { const LN = plugin('LocalNotifications'); await LN.cancel({ notifications: [{ id: REMIND_ID }] }); return { ok: true }; }
  } : null;

  /* ---------- la barra de estado sigue al tema ---------- */
  let barDark = null;
  function bars(dark) {
    if (!native || dark === barDark) return; barDark = dark;
    const SB = plugin('StatusBar'); if (!SB) return;
    SB.setStyle({ style: dark ? 'DARK' : 'LIGHT' }).catch(() => {});
    if (platform === 'android') SB.setBackgroundColor({ color: dark ? '#0F1013' : '#FFFFFF' }).catch(() => {});
  }

  /* ---------- abrir ---------- */
  async function init(h) {
    Object.assign(hooks, h || {});
    if (!own) return { own: false };
    data = native ? await prefData().catch(() => webData()) : webData();
    const m = await data.get('_sync');
    if (m && typeof m === 'object') meta = { rev: Number(m.rev) || 0, at: m.at || {}, dirty: m.dirty || {} };
    const a = await data.get('_acct');
    if (a && a.token) { ACCT.token = a.token; ACCT.email = a.email || ''; }
    if (native) {
      const App = plugin('App');
      if (App) App.addListener('backButton', () => { const handled = hooks.back && hooks.back(); if (!handled) App.minimizeApp().catch(() => {}); });
      /* al volver se traen los cambios de otros dispositivos; al irse se sube lo pendiente */
      if (App) App.addListener('appStateChange', () => { flush().catch(() => {}); });
      document.documentElement.classList.add('native', 'native-' + platform);
    } else {
      document.addEventListener('visibilitychange', () => { flush().catch(() => {}); });
      if ('serviceWorker' in navigator && CFG.sw && (location.protocol === 'https:' || location.hostname === 'localhost')) {
        const reg = () => navigator.serviceWorker.register('sw.js').catch(() => {});
        if (document.readyState === 'complete') reg(); else window.addEventListener('load', reg);
      }
    }
    window.addEventListener('online', () => flush().catch(() => {}));
    return { own: true };
  }
  function ready() {
    if (!native) return;
    const SS = plugin('SplashScreen'); if (SS) SS.hide({ fadeOutDuration: 200 }).catch(() => {});
  }

  return {
    own, native, platform,
    site: own ? String(CFG.site || '').replace(/\/+$/, '') : '',
    version: own ? String(CFG.version || '') : '',
    /* la versión vigente de los términos y de la política de privacidad */
    legal: own ? Number(CFG.legal) || 1 : 0,
    init, ready, store: () => store, flush, pending, lastError: () => lastErr,
    account: () => (ACCT.token ? { email: ACCT.email } : null),
    start, verify, signOut, removeAccount,
    vox: native ? nativeVox() : null,
    buzz, files, reminder, bars,
    soon
  };
})();
