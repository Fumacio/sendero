'use strict';
/* Entrar con un código por correo: no hay contraseñas. La cuenta se crea la primera vez que alguien entra. */
const crypto = require('node:crypto');
const { HttpError } = require('./http');
const { codeMail } = require('./mail');
const { tx } = require('./db');

const CODE_MINUTES = 10;
const COOLDOWN_S = 60;
const SENDS_PER_HOUR = 5;
const START_PER_15MIN = 20;
const START_PER_DAY = 120;
const MAX_ATTEMPTS = 5;
const EMAIL = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[^\s@<>()[\]\\,;:"]{2,}$/;

function normEmail(v) {
  const e = String(v == null ? '' : v).trim().toLowerCase();
  if (e.length > 254 || !EMAIL.test(e)) throw new HttpError(400, 'email', 'Revisá el correo: no parece una dirección válida.');
  return e;
}
const hmac = (secret, s) => crypto.createHmac('sha256', secret).update(s).digest();
const sha = s => crypto.createHash('sha256').update(s).digest();
const plural = (n, a, b) => `${n} ${n === 1 ? a : b}`;

function auth(ctx) {
  const { pool, cfg, mail, limits } = ctx;

  async function start(body, ip) {
    const email = normEmail(body.email);
    /* la cuenta de revisión de las tiendas: el código es fijo y no se manda ningún correo */
    const review = !!cfg.review && email === cfg.review.email;
    if (!review && !mail.ready) throw new HttpError(503, 'mail_off', 'Todavía no se pueden crear cuentas. Mientras tanto, tu progreso se guarda en este dispositivo.');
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

  async function verify(body, ip) {
    const email = normEmail(body.email);
    const code = String(body.code == null ? '' : body.code).replace(/\D/g, '');
    const t = limits.take(`verify:${ip}`, 30, 15 * 60000);
    if (!t.ok) throw new HttpError(429, 'busy', 'Probaste muchas veces. Esperá un rato y volvé a intentar.', { retryAfter: t.retryAfter });
    if (code.length !== 6) throw new HttpError(400, 'code', 'El código tiene 6 números.');
    const device = /^(android|ios|web)$/.test(body.device) ? body.device : 'web';
    /* la versión de los términos que la persona aceptó al marcar la casilla; sin aceptar la vigente no se crea una cuenta */
    const legal = Number.isInteger(body.legal) && body.legal > 0 && body.legal <= 1000 ? body.legal : 0;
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
         returning id, email, created_at, (xmax = 0) as created, legal_version`, [email, legal || null]);
      const user = u.rows[0];
      const token = crypto.randomBytes(32).toString('base64url');
      await c.query(
        `insert into sessions (token_hash, user_id, expires_at, device) values ($1, $2, now() + make_interval(days => $3), $4)`,
        [sha(token), user.id, cfg.sessionDays, device]);
      return { token, created: user.created, user: { email: user.email, createdAt: user.created_at, legal: user.legal_version || 0 } };
    });
  }

  function tokenOf(req) {
    const h = String(req.headers.authorization || '');
    const m = /^Bearer ([A-Za-z0-9_-]{20,100})$/.exec(h);
    return m ? m[1] : null;
  }

  /* quién pide: la sesión del token. Cada tanto se renueva, así una sesión en uso no vence */
  async function who(req) {
    const token = tokenOf(req);
    if (!token) throw new HttpError(401, 'auth', 'Tu sesión terminó. Volvé a entrar con tu correo.');
    const h = sha(token);
    const q = await pool.query(
      `select s.user_id, u.email, u.created_at, s.last_seen < now() - interval '1 hour' as stale
         from sessions s join users u on u.id = s.user_id
        where s.token_hash = $1 and s.expires_at > now()`, [h]);
    const row = q.rows[0];
    if (!row) throw new HttpError(401, 'auth', 'Tu sesión terminó. Volvé a entrar con tu correo.');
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

  return { start, verify, who, logout, removeAccount, cleanup };
}

module.exports = { auth, normEmail, CODE_MINUTES, COOLDOWN_S, MAX_ATTEMPTS };
