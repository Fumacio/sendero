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
    if (native && !API) throw new ApiError(503, 'no_api', 'Esta versión de prueba de la app no tiene servidor: no puede crear cuentas ni entrar.');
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
  /* pw / google: how the account enters (from the server at login); unknown on an older saved session, taken as a password */
  const ACCT = { token: null, email: null, pw: true, google: false };
  let data = null, meta = { rev: 0, at: {}, dirty: {} };
  const hooks = { remote: () => {}, busy: () => false, state: () => {}, ended: () => {} };
  let flushing = null, again = false, timer = null, lastErr = null;

  async function saveMeta() { await data.set('_sync', meta); }
  /* owner: el correo de la cuenta a la que pertenece lo que hay en este dispositivo */
  async function saveAcct() { if (ACCT.token) await data.set('_acct', { token: ACCT.token, email: ACCT.email, pw: ACCT.pw, google: ACCT.google }); else await data.del('_acct'); }
  const how = u => { ACCT.pw = !(u && u.pw === false); ACCT.google = !!(u && u.google); };
  /* the server keeps up to 400 KB per value and turns the whole batch down for one larger: such a value stays on the device
     (and counts as not saved), so it does not stop the rest from syncing. It is measured again when it changes */
  const MAX_VALUE = 400 * 1024;
  const tooBig = new Set();
  const toSend = () => Object.keys(meta.dirty).filter(k => !tooBig.has(k));
  function mark(k) { meta.at[k] = Math.max(Date.now(), (meta.at[k] || 0) + 1); meta.dirty[k] = 1; tooBig.delete(k); }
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
          const keys = toSend().slice(0, 200);
          const sent = {};
          const changes = [];
          for (const k of keys) {
            const v = await data.get(k);
            if (v != null && new TextEncoder().encode(JSON.stringify(v)).length > MAX_VALUE) { tooBig.add(k); console.warn('[sendero] no se puede guardar en la cuenta, es demasiado grande:', k); continue; }
            sent[k] = meta.at[k];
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
          if (toSend().length) again = true;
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

  /* la sesión terminó en el servidor: el progreso queda en el dispositivo hasta que la persona vuelva a entrar */
  async function ended() {
    ACCT.token = null; ACCT.email = null;
    await saveAcct();
    meta.rev = 0; await saveMeta();
    hooks.ended();
  }

  /* el código por correo: para recuperar la contraseña */
  async function start(email) {
    return call('POST', '/api/auth/start', { email }, null, SLOW);
  }
  const auth = (path, body) => call('POST', '/api/auth/' + path, { ...body, device: platform }, null, SLOW);
  async function signup(email, password, legal) { return enter(await auth('signup', { email, password, legal: legal || 0 })); }
  async function login(email, password) { return enter(await auth('login', { email, password })); }
  async function reset(email, code, password) { return enter(await auth('verify', { email, code, password })); }
  async function changePassword(current, password) {
    const r = await call('POST', '/api/account/password', { current, password }, ACCT.token, SLOW);
    if (!ACCT.pw) { ACCT.pw = true; await saveAcct(); }
    return r;
  }

  /* ---------- entrar con Google ----------
     El servidor dice si está activo y con qué cliente de Google. En la web, la biblioteca de Google dibuja su botón
     y entrega un token; en Android, el complemento propio GoogleLogin lo pide al sistema (Credential Manager).
     El token va al servidor, que lo comprueba con Google */
  let gId;
  async function googleId() {
    if (!own) return null;
    if (gId !== undefined) return gId;
    const r = await call('GET', '/api/auth/options', undefined, null, SLOW);
    gId = r && typeof r.google === 'string' && /^[\w.-]+\.apps\.googleusercontent\.com$/.test(r.google) ? r.google : null;
    return gId;
  }
  const gPlug = () => (native && platform === 'android' && typeof Cap.isPluginAvailable === 'function' && Cap.isPluginAvailable('GoogleLogin') ? plugin('GoogleLogin') : null);
  let gsiP = null;
  /* la biblioteca de Google para la web, cargada solo cuando hace falta */
  function gsiLoad() {
    if (native || !own) return Promise.resolve(null);
    if (!gsiP) gsiP = new Promise(res => {
      const s = document.createElement('script');
      s.src = 'https://accounts.google.com/gsi/client'; s.async = true;
      s.onload = () => res(window.google && window.google.accounts && window.google.accounts.id ? window.google.accounts.id : null);
      s.onerror = () => { gsiP = null; s.remove(); res(null); };
      document.head.appendChild(s);
    });
    return gsiP;
  }
  /* en Android: el token, o null si la persona cerró la ventana de Google */
  async function googleNative(clientId) {
    const p = gPlug();
    if (!p) throw new ApiError(0, 'google_off', 'Entrar con Google no está disponible en esta versión de la app.');
    try { const r = await p.signIn({ clientId }); return (r && r.idToken) || null; }
    catch (e) {
      const code = e && e.code;
      if (code === 'canceled') return null;
      if (code === 'none') throw new ApiError(0, 'google_none', 'No hay ninguna cuenta de Google en este teléfono. Agregá una en los ajustes del teléfono o entrá con tu correo.');
      throw new ApiError(0, 'google_fail', 'No pudimos entrar con Google. Probá de nuevo o entrá con tu correo.');
    }
  }
  async function google(credential, legal) {
    const r = await auth('google', { credential, legal: legal || 0 });
    const out = await enter(r);
    return r.pwOff ? { ...out, pwOff: true } : out;
  }
  /* al cerrar sesión, el sistema olvida la cuenta de Google elegida, como pide Google */
  function googleOut() {
    const p = gPlug(); if (p) { p.signOut().catch(() => {}); return; }
    try { const g = window.google && window.google.accounts && window.google.accounts.id; if (g) g.disableAutoSelect(); } catch {}
  }

  /* después de entrar. Lo que hay en este dispositivo es de esta misma cuenta: se sincroniza como siempre.
     Si no, el lado que tiene progreso queda; si los dos tienen, la persona elige con cuál se queda (choose) */
  let held = null;
  const studied = p => !!p && (Number(p.xp) > 0 || Object.keys(p.days || {}).length > 0);
  async function enter(r) {
    held = null;
    if (meta.owner && meta.owner === r.user.email) {
      ACCT.token = r.token; ACCT.email = r.user.email; how(r.user); meta.rev = 0;
      await saveAcct(); await saveMeta();
      try { await flush(); } catch {}
      return { created: !!r.created, email: ACCT.email, kept: 'same' };
    }
    const pull = await call('POST', '/api/sync', { since: 0, changes: [] }, r.token, SLOW);
    const rows = (pull.changes || []).filter(x => x && typeof x.k === 'string' && x.k[0] !== '_');
    const alive = rows.filter(x => !x.d);
    const pend = { r, rows, rev: Number(pull.rev) || 0 };
    const theirs = alive.find(x => x.k === 'profile'), mine = await data.get('profile');
    const myCourses = await data.list('course'), theirCourses = alive.filter(x => x.v && x.v.kind === 'course').map(x => x.v);
    /* algo que valga la pena: un curso o algo estudiado */
    const mineHas = studied(mine) || myCourses.length > 0, theirsHas = studied(theirs && theirs.v) || theirCourses.length > 0;
    if (mineHas && theirsHas) {
      held = pend;
      return { created: !!r.created, email: r.user.email, choose: { mine: { profile: mine, courses: myCourses }, theirs: { profile: theirs ? theirs.v : null, courses: theirCourses } } };
    }
    return settle(pend, theirsHas || !mineHas ? 'theirs' : 'mine');
  }
  async function settle(pend, which) {
    held = null;
    const { r, rows, rev } = pend;
    const keys = (await data.keys()).filter(k => k[0] !== '_');
    meta = { rev: 0, at: {}, dirty: {}, owner: r.user.email };
    for (const row of rows) meta.at[row.k] = row.at;
    if (which === 'theirs') {
      for (const k of keys) await data.del(k);
      for (const row of rows) if (!row.d) await data.set(row.k, row.v);
    } else {
      /* lo de este dispositivo pasa a la cuenta, y lo que la cuenta tenía y acá no está se borra */
      const here = new Set(keys);
      for (const row of rows) if (!row.d && !here.has(row.k)) mark(row.k);
      for (const k of keys) mark(k);
    }
    meta.rev = which === 'theirs' ? rev : 0;
    ACCT.token = r.token; ACCT.email = r.user.email; how(r.user);
    await saveAcct(); await saveMeta();
    try { await flush(); } catch {}
    return { created: !!r.created, email: ACCT.email, kept: which };
  }
  async function choose(which) {
    if (!held) throw new ApiError(0, 'gone', 'Volvé a entrar.');
    return settle(held, which === 'theirs' ? 'theirs' : 'mine');
  }
  /* no eligió: la sesión nueva se cierra y en el dispositivo no cambia nada */
  function drop() {
    if (held) call('POST', '/api/auth/logout', {}, held.r.token).catch(() => {});
    held = null;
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
    if (m && typeof m === 'object') meta = { rev: Number(m.rev) || 0, at: m.at || {}, dirty: m.dirty || {}, owner: typeof m.owner === 'string' ? m.owner : '' };
    const a = await data.get('_acct');
    if (a && a.token) { ACCT.token = a.token; ACCT.email = a.email || ''; how(a); if (!meta.owner) meta.owner = ACCT.email; }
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
    account: () => (ACCT.token ? { email: ACCT.email, pw: ACCT.pw, google: ACCT.google } : null),
    start, signup, login, reset, choose, drop, changePassword, signOut, removeAccount,
    googleId, gsiLoad, googleNative, google, googleOut, googleNativeOk: () => !!gPlug(),
    contact: own ? String(CFG.contact || '') : '',
    vox: native ? nativeVox() : null,
    buzz, files, reminder, bars,
    soon
  };
})();
