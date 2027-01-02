'use strict';
/* Cuentas con correo y contraseña. La contraseña se guarda con scrypt y una sal propia, nunca en texto.
   El código por correo sigue para recuperar la contraseña (y para las cuentas viejas, que entraban solo con código).
   También se puede entrar con Google (google.js comprueba el token). */
const crypto = require('node:crypto');
const { HttpError } = require('./http');
const { codeMail } = require('./mail');
const { tx } = require('./db');
const { googleKeys, verifyIdToken } = require('./google');

const CODE_MINUTES = 10;
const COOLDOWN_S = 60;
const SENDS_PER_HOUR = 5;
const START_PER_15MIN = 20;
const START_PER_DAY = 120;
const MAX_ATTEMPTS = 5;
const LOGIN_PER_15MIN_IP = 40;
const LOGIN_PER_15MIN_MAIL = 10;
const SIGNUP_PER_HOUR_IP = 30;
const GOOGLE_PER_15MIN_IP = 40;
const EMAIL = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[^\s@<>()[\]\\,;:"]{2,}$/;

function normEmail(v) {
  const e = String(v == null ? '' : v).trim().toLowerCase();
  if (e.length > 254 || !EMAIL.test(e)) throw new HttpError(400, 'email', 'Revisá el correo: no parece una dirección válida.');
  return e;
}
const hmac = (secret, s) => crypto.createHmac('sha256', secret).update(s).digest();
const sha = s => crypto.createHash('sha256').update(s).digest();
const plural = (n, a, b) => `${n} ${n === 1 ? a : b}`;

/* ---------- contraseñas ----------
   Al menos 8 caracteres y que no sea de las más usadas; sin otras reglas, como recomiendan las guías actuales. */
const COMMON = new Set(['12345678', '123456789', '1234567890', '87654321', '11111111', '00000000', '12341234', 'password', 'password1', 'passw0rd',
  'contraseña', 'contrasena', 'qwerty123', 'qwertyui', 'asdfghjk', 'abcd1234', 'abc12345', 'iloveyou', 'argentina', 'sendero1', 'sendero123', 'teamo123']);
function checkPw(v, email) {
  const p = typeof v === 'string' ? v : '';
  if (p.length < 8) throw new HttpError(400, 'password', 'La contraseña tiene que tener al menos 8 caracteres.');
  if (p.length > 128) throw new HttpError(400, 'password', 'La contraseña puede tener hasta 128 caracteres.');
  const low = p.toLowerCase();
  if (COMMON.has(low) || /^(.)\1+$/.test(p) || low === email || low === email.split('@')[0]) throw new HttpError(400, 'weak', 'Esa contraseña es muy fácil de adivinar. Probá con otra.');
  return p;
}
const SCRYPT = { N: 16384, r: 8, p: 1, maxmem: 64 * 1024 * 1024 };
const scrypt = (pw, salt) => new Promise((res, rej) => crypto.scrypt(pw.normalize('NFKC'), salt, 32, SCRYPT, (e, k) => (e ? rej(e) : res(k))));
async function hashPw(pw) {
  const salt = crypto.randomBytes(16);
  return `s1$${salt.toString('base64url')}$${(await scrypt(pw, salt)).toString('base64url')}`;
}
/* sin contraseña guardada se hace la misma cuenta igual: así la respuesta tarda lo mismo exista o no la cuenta */
const NO_SALT = crypto.randomBytes(16);
async function samePw(pw, stored) {
  const m = /^s1\$([\w-]+)\$([\w-]+)$/.exec(stored || '');
  const k = await scrypt(String(pw || ''), m ? Buffer.from(m[1], 'base64url') : NO_SALT);
  if (!m) return false;
  const want = Buffer.from(m[2], 'base64url');
  return k.length === want.length && crypto.timingSafeEqual(k, want);
}

function auth(ctx) {
  const { pool, cfg, mail, limits } = ctx;
  /* las claves públicas de Google; en las pruebas se usan otras */
  const googleKey = ctx.googleKey || googleKeys();

  async function start(body, ip) {
    const email = normEmail(body.email);
    /* la cuenta de revisión de las tiendas: el código es fijo y no se manda ningún correo */
    const review = !!cfg.review && email === cfg.review.email;
    if (!review && !mail.ready) throw new HttpError(503, 'mail_off', 'Todavía no podemos mandar correos desde Sendero.');
    /* por dirección IP: holgado, porque las compañías de celular comparten una misma IP entre muchas personas;
       a cada casilla la protege el límite por correo */
    for (const [key, max, ms] of [[`start15:${ip}`, START_PER_15MIN, 15 * 60000], [`startday:${ip}`, START_PER_DAY, 86400000]]) {
      const t = limits.take(key, max, ms);
      if (!t.ok) throw new HttpError(429, 'busy', 'Pediste muchos códigos seguidos. Probá de nuevo en un rato.', { retryAfter: t.retryAfter });
    }
    const code = review ? cfg.review.code : String(crypto.randomInt(0, 1000000)).padStart(6, '0');
    const hash = hmac(cfg.secret, email + '\n' + code);
    /* el límite por correo se decide en la base, en una sola sentencia: dos pedidos a la vez no lo saltean */
    const r = await pool.query(
      `insert into login_codes (email, code_hash, expires_at, attempts, sent_at, sends, window_start)
       values ($1, $2, now() + make_interval(mins => $3), 0, now(), 1, now())
       on conflict (email) do update set
         code_hash = excluded.code_hash,
         expires_at = excluded.expires_at,
         attempts = 0,
         sent_at = now(),
         sends = case when login_codes.window_start < now() - interval '1 hour' then 1 else login_codes.sends + 1 end,
         window_start = case when login_codes.window_start < now() - interval '1 hour' then now() else login_codes.window_start end
       where login_codes.sent_at < now() - make_interval(secs => $4)
         and (login_codes.window_start < now() - interval '1 hour' or login_codes.sends < $5)
       returning email`,
      [email, hash, CODE_MINUTES, COOLDOWN_S, SENDS_PER_HOUR]
    );
    if (!r.rowCount) {
      const q = await pool.query(
        `select ceil(extract(epoch from (sent_at + make_interval(secs => $2) - now())))::int as wait,
                (window_start >= now() - interval '1 hour' and sends >= $3) as full
           from login_codes where email = $1`, [email, COOLDOWN_S, SENDS_PER_HOUR]);
      const row = q.rows[0] || {};
      if (row.full) throw new HttpError(429, 'busy', 'Pediste muchos códigos para este correo. Probá de nuevo en una hora.', { retryAfter: 3600 });
      const wait = Math.max(1, row.wait || COOLDOWN_S);
      throw new HttpError(429, 'wait', `Ya te mandamos un código. Para pedir otro, esperá ${plural(wait, 'segundo', 'segundos')}.`, { retryAfter: wait, wait });
    }
    if (review) return { ok: true, wait: COOLDOWN_S, minutes: CODE_MINUTES };
    try {
      await mail.send(email, codeMail(code, CODE_MINUTES, cfg.publicUrl));
    } catch (e) {
      console.error('[correo] no se pudo enviar:', e.message);
      /* el código que no llegó no cuenta para la espera */
      await pool.query(`update login_codes set sent_at = now() - make_interval(secs => $2) where email = $1`, [email, COOLDOWN_S]).catch(() => {});
      throw new HttpError(502, 'mail_failed', 'No pudimos enviar el correo. Probá de nuevo en un rato.');
    }
    return { ok: true, wait: COOLDOWN_S, minutes: CODE_MINUTES };
  }

  const deviceOf = body => (/^(android|ios|web)$/.test(body.device) ? body.device : 'web');
  const legalOf = body => (Number.isInteger(body.legal) && body.legal > 0 && body.legal <= 1000 ? body.legal : 0);
  async function newSession(c, userId, device) {
    const token = crypto.randomBytes(32).toString('base64url');
    await c.query(
      `insert into sessions (token_hash, user_id, expires_at, device) values ($1, $2, now() + make_interval(days => $3), $4)`,
      [sha(token), userId, cfg.sessionDays, device]);
    return token;
  }
  /* pw y google: cómo puede entrar la cuenta. Sin contraseña (entró con Google), Perfil ofrece elegir una */
  const userOut = u => ({ email: u.email, createdAt: u.created_at, legal: u.legal_version || 0, pw: !!(u.has_pw ?? u.pw), google: !!(u.has_google ?? u.google_sub) });

  /* crear una cuenta: correo, contraseña y la aceptación de los términos vigentes */
  async function signup(body, ip) {
    const email = normEmail(body.email);
    const pw = checkPw(body.password, email);
    const legal = legalOf(body);
    if (legal < cfg.legalVersion) throw new HttpError(400, 'legal', 'Para crear tu cuenta, aceptá los términos y condiciones y la política de privacidad.');
    const t = limits.take(`signup:${ip}`, SIGNUP_PER_HOUR_IP, 3600000);
    if (!t.ok) throw new HttpError(429, 'busy', 'Se crearon muchas cuentas desde esta conexión. Probá de nuevo en un rato.', { retryAfter: t.retryAfter });
    if (cfg.review && email === cfg.review.email) throw new HttpError(409, 'exists', 'Ya hay una cuenta con ese correo. Entrá con tu contraseña.');
    const hash = await hashPw(pw);
    return tx(pool, async c => {
      const u = await c.query(
        `insert into users (email, last_login, legal_version, legal_at, pw) values ($1, now(), $2, now(), $3)
         on conflict (email) do nothing returning id, email, created_at, legal_version, pw is not null as has_pw, google_sub is not null as has_google`, [email, legal, hash]);
      if (!u.rowCount) throw new HttpError(409, 'exists', 'Ya hay una cuenta con ese correo. Entrá con tu contraseña.');
      await c.query('delete from login_codes where email = $1', [email]);
      const token = await newSession(c, u.rows[0].id, deviceOf(body));
      return { token, created: true, user: userOut(u.rows[0]) };
    });
  }

  /* entrar con la contraseña. El mismo mensaje si el correo no existe o la contraseña no coincide */
  async function login(body, ip) {
    const email = normEmail(body.email);
    const pw = typeof body.password === 'string' ? body.password : '';
    if (!pw) throw new HttpError(400, 'password', 'Escribí tu contraseña.');
    for (const [key, max] of [[`login:${ip}`, LOGIN_PER_15MIN_IP], [`loginmail:${email}`, LOGIN_PER_15MIN_MAIL]]) {
      const t = limits.take(key, max, 15 * 60000);
      if (!t.ok) throw new HttpError(429, 'busy', 'Probaste muchas veces. Esperá 15 minutos o recuperá tu contraseña.', { retryAfter: t.retryAfter });
    }
    const wrong = () => new HttpError(400, 'wrong', 'El correo o la contraseña no son correctos.');
    if (pw.length > 128) throw wrong();
    /* la cuenta de revisión de las tiendas: entra con la contraseña de la configuración */
    if (cfg.review && email === cfg.review.email) {
      const a = Buffer.from(sha(pw)), b = Buffer.from(sha(cfg.review.code));
      if (!crypto.timingSafeEqual(a, b)) throw wrong();
      return tx(pool, async c => {
        const u = await c.query(
          `insert into users (email, last_login, legal_version, legal_at) values ($1, now(), $2, now())
           on conflict (email) do update set last_login = now() returning id, email, created_at, legal_version, true as has_pw, false as has_google`, [email, cfg.legalVersion]);
        return { token: await newSession(c, u.rows[0].id, deviceOf(body)), created: false, user: userOut(u.rows[0]) };
      });
    }
    const q = await pool.query('select id, email, created_at, legal_version, pw, google_sub from users where email = $1', [email]);
    const row = q.rows[0];
    const ok = await samePw(pw, row && row.pw);
    if (!row || !ok) throw wrong();
    return tx(pool, async c => {
      await c.query('update users set last_login = now() where id = $1', [row.id]);
      return { token: await newSession(c, row.id, deviceOf(body)), created: false, user: userOut(row) };
    });
  }

  /* cambiar la contraseña desde la app: hace falta la actual (salvo una cuenta vieja que todavía no tiene).
     Las demás sesiones se cierran */
  async function changePassword(user, body) {
    const t = limits.take(`pwchange:${user.id}`, 10, 15 * 60000);
    if (!t.ok) throw new HttpError(429, 'busy', 'Probaste muchas veces. Esperá un rato.', { retryAfter: t.retryAfter });
    const pw = checkPw(body.password, user.email);
    const q = await pool.query('select pw from users where id = $1', [user.id]);
    const stored = q.rows[0] && q.rows[0].pw;
    if (stored && !(await samePw(typeof body.current === 'string' ? body.current : '', stored))) throw new HttpError(400, 'current', 'La contraseña actual no es correcta.');
    const hash = await hashPw(pw);
    await tx(pool, async c => {
      await c.query('update users set pw = $2 where id = $1', [user.id, hash]);
      await c.query('delete from sessions where user_id = $1 and token_hash <> $2', [user.id, user.tokenHash]);
    });
    return { ok: true };
  }

  /* con el código por correo: entrar, o elegir una contraseña nueva si se manda password */
  async function verify(body, ip) {
    const email = normEmail(body.email);
    const code = String(body.code == null ? '' : body.code).replace(/\D/g, '');
    const t = limits.take(`verify:${ip}`, 30, 15 * 60000);
    if (!t.ok) throw new HttpError(429, 'busy', 'Probaste muchas veces. Esperá un rato y volvé a intentar.', { retryAfter: t.retryAfter });
    if (code.length !== 6) throw new HttpError(400, 'code', 'El código tiene 6 números.');
    const device = deviceOf(body);
    /* la versión de los términos que la persona aceptó al marcar la casilla; sin aceptar la vigente no se crea una cuenta */
    const legal = legalOf(body);
    /* la contraseña nueva se revisa antes de usar el código, así una contraseña floja no lo gasta */
    const hash = body.password != null ? await hashPw(checkPw(body.password, email)) : null;
    return tx(pool, async c => {
      const q = await c.query('select code_hash, expires_at < now() as old, attempts from login_codes where email = $1 for update', [email]);
      const row = q.rows[0];
      if (!row || row.old) throw new HttpError(400, 'expired', 'Ese código venció o ya no sirve. Pedí uno nuevo.');
      if (row.attempts >= MAX_ATTEMPTS) throw new HttpError(429, 'attempts', 'Probaste demasiadas veces. Pedí un código nuevo.');
      const ok = crypto.timingSafeEqual(Buffer.from(row.code_hash), hmac(cfg.secret, email + '\n' + code));
      if (!ok) {
        const left = MAX_ATTEMPTS - row.attempts - 1;
        await c.query('update login_codes set attempts = attempts + 1 where email = $1', [email]);
        /* el intento fallido se guarda aunque la respuesta sea un error: por eso se confirma acá */
        await c.query('commit'); await c.query('begin');
        if (left <= 0) throw new HttpError(429, 'attempts', 'Probaste demasiadas veces. Pedí un código nuevo.');
        throw new HttpError(400, 'wrong', `El código no es correcto. Te ${left === 1 ? 'queda 1 intento' : `quedan ${left} intentos`}.`, { left });
      }
      if (legal < cfg.legalVersion) {
        const known = await c.query('select 1 from users where email = $1', [email]);
        if (!known.rowCount) throw new HttpError(400, 'legal', 'Para crear tu cuenta, aceptá los términos y condiciones y la política de privacidad.');
      }
      await c.query('delete from login_codes where email = $1', [email]);
      /* la aceptación se guarda con la hora del servidor; una versión más nueva reemplaza a la anterior */
      const u = await c.query(
        `insert into users (email, last_login, legal_version, legal_at) values ($1, now(), $2, now())
         on conflict (email) do update set last_login = now(),
           legal_version = case when excluded.legal_version > coalesce(users.legal_version, 0) then excluded.legal_version else users.legal_version end,
           legal_at = case when excluded.legal_version > coalesce(users.legal_version, 0) then now() else users.legal_at end
         returning id, email, created_at, (xmax = 0) as created, legal_version, pw is not null as has_pw, google_sub is not null as has_google`, [email, legal || null]);
      const user = u.rows[0];
      /* con el código, la persona demostró que el correo es suyo */
      await c.query('update users set verified_at = coalesce(verified_at, now()) where id = $1', [user.id]);
      /* contraseña nueva: las sesiones de antes se cierran */
      if (hash) {
        await c.query('update users set pw = $2 where id = $1', [user.id, hash]);
        await c.query('delete from sessions where user_id = $1', [user.id]);
        user.has_pw = true;
      }
      const token = await newSession(c, user.id, device);
      return { token, created: user.created, user: userOut(user) };
    });
  }

  /* entrar con Google. Con una cuenta ya unida a esa cuenta de Google, entra. Si no, busca una cuenta con el mismo correo
     (Google confirma que es de la persona) y la une. Si no hay ninguna, crea una, con la aceptación de los términos */
  async function google(body, ip) {
    if (!cfg.google.clientIds.length) throw new HttpError(404, 'google_off', 'Entrar con Google todavía no está disponible.');
    const t = limits.take(`google:${ip}`, GOOGLE_PER_15MIN_IP, 15 * 60000);
    if (!t.ok) throw new HttpError(429, 'busy', 'Probaste muchas veces. Esperá un rato y volvé a intentar.', { retryAfter: t.retryAfter });
    const g = await verifyIdToken(body.credential, cfg.google.clientIds, googleKey);
    let email;
    try { email = normEmail(g.email); } catch { throw new HttpError(400, 'google', 'Tu cuenta de Google no tiene un correo que podamos usar.'); }
    /* la cuenta de revisión de las tiendas entra solo con su contraseña */
    if (cfg.review && email === cfg.review.email) throw new HttpError(409, 'google_other', 'Esta cuenta entra con su correo y su contraseña.');
    const legal = legalOf(body);
    const device = deviceOf(body);
    try {
      return await tx(pool, async c => {
        const cols = 'id, email, created_at, legal_version, google_sub, verified_at, pw is not null as has_pw';
        let row = (await c.query(`select ${cols} from users where google_sub = $1 for update`, [g.sub])).rows[0];
        let created = false, pwOff = false;
        if (!row) {
          row = (await c.query(`select ${cols} from users where email = $1 for update`, [email])).rows[0];
          if (row && row.google_sub) throw new HttpError(409, 'google_other', 'Tu cuenta de Sendero ya está unida a otra cuenta de Google. Entrá con tu correo y tu contraseña.');
          if (row) {
            /* una cuenta que nunca demostró ser de este correo: su contraseña y sus sesiones dejan de valer */
            if (!row.verified_at) {
              const r = await c.query('update users set pw = null where id = $1 and pw is not null', [row.id]);
              pwOff = r.rowCount > 0;
              row.has_pw = false;
              await c.query('delete from sessions where user_id = $1', [row.id]);
            }
            await c.query('update users set google_sub = $2 where id = $1', [row.id, g.sub]);
            row.google_sub = g.sub;
          } else {
            if (legal < cfg.legalVersion) throw new HttpError(400, 'legal', 'Para crear tu cuenta, aceptá los términos y condiciones y la política de privacidad.');
            const u = await c.query(
              `insert into users (email, last_login, legal_version, legal_at, google_sub, verified_at) values ($1, now(), $2, now(), $3, now())
               returning ${cols}`, [email, legal, g.sub]);
            row = u.rows[0]; created = true;
          }
        }
        /* la aceptación de una versión más nueva de los términos reemplaza a la anterior, como al entrar con un código */
        await c.query(
          `update users set last_login = now(), verified_at = coalesce(verified_at, now()),
             legal_version = case when $2::int > coalesce(legal_version, 0) then $2::int else legal_version end,
             legal_at = case when $2::int > coalesce(legal_version, 0) then now() else legal_at end
           where id = $1`, [row.id, legal]);
        if (legal > (row.legal_version || 0)) row.legal_version = legal;
        const token = await newSession(c, row.id, device);
        return { token, created, user: userOut(row), ...(pwOff ? { pwOff: true } : {}) };
      });
    } catch (e) {
      /* dos pedidos a la vez con la misma cuenta nueva: el segundo choca con el índice único */
      if (e && e.code === '23505') throw new HttpError(409, 'busy', 'Probá de nuevo en un momento.');
      throw e;
    }
  }

  function tokenOf(req) {
    const h = String(req.headers.authorization || '');
    const m = /^Bearer ([A-Za-z0-9_-]{20,100})$/.exec(h);
    return m ? m[1] : null;
  }

  /* quién pide: la sesión del token. Cada tanto se renueva, así una sesión en uso no vence */
  async function who(req) {
    const token = tokenOf(req);
    if (!token) throw new HttpError(401, 'auth', 'Tu sesión terminó. Volvé a entrar con tu correo y tu contraseña.');
    const h = sha(token);
    const q = await pool.query(
      `select s.user_id, u.email, u.created_at, s.last_seen < now() - interval '1 hour' as stale
         from sessions s join users u on u.id = s.user_id
        where s.token_hash = $1 and s.expires_at > now()`, [h]);
    const row = q.rows[0];
    if (!row) throw new HttpError(401, 'auth', 'Tu sesión terminó. Volvé a entrar con tu correo y tu contraseña.');
    if (row.stale) {
      pool.query(`update sessions set last_seen = now(), expires_at = now() + make_interval(days => $2) where token_hash = $1`, [h, cfg.sessionDays])
        .catch(e => console.error('[sesión] no se pudo renovar:', e.message));
    }
    return { id: row.user_id, email: row.email, createdAt: row.created_at, tokenHash: h };
  }

  async function logout(req) {
    const token = tokenOf(req);
    if (token) await pool.query('delete from sessions where token_hash = $1', [sha(token)]);
    return { ok: true };
  }

  /* borrar la cuenta borra todo: sesiones, datos y el código pendiente si lo hay */
  async function removeAccount(user) {
    await tx(pool, async c => {
      await c.query('delete from users where id = $1', [user.id]);
      await c.query('delete from login_codes where email = $1', [user.email]);
    });
    return { ok: true };
  }

  async function cleanup() {
    await pool.query(`delete from login_codes where expires_at < now() - interval '1 day' and window_start < now() - interval '1 hour'`);
    await pool.query('delete from sessions where expires_at < now()');
  }

  return { start, verify, signup, login, google, changePassword, who, logout, removeAccount, cleanup };
}

module.exports = { auth, normEmail, checkPw, hashPw, samePw, CODE_MINUTES, COOLDOWN_S, MAX_ATTEMPTS };
