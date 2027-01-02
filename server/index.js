'use strict';
/* El servidor de Sendero: la app web y la API de cuentas y progreso, en un solo servicio. */
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const config = require('./config');
const db = require('./db');
const { mailer } = require('./mail');
const { limiter } = require('./limits');
const { auth } = require('./auth');
const { sync } = require('./sync');
const { serveStatic } = require('./static');
const { HttpError, CSP, baseHeaders, sendJson, sendError, readJson, clientIp, isSecure, cors } = require('./http');

const VERSION = (() => { try { return require('../package.json').version; } catch { return '0'; } })();

function createApp(cfg, pool, mail, opts = {}) {
  const limits = limiter();
  /* opts.googleKey: las claves de Google, en las pruebas */
  const ctx = { pool, cfg, mail, limits, googleKey: opts.googleKey };
  const A = auth(ctx);
  const S = sync(ctx);
  const files = fs.existsSync(cfg.staticDir) ? serveStatic(cfg.staticDir) : null;
  if (!files) console.warn(`[web] no está ${cfg.staticDir}: corré npm run build para servir la app.`);
  let health = { at: 0, ok: false };

  const routes = {
    'POST /api/auth/start': async (req, ip) => A.start(await readJson(req, 4096), ip),
    'POST /api/auth/verify': async (req, ip) => A.verify(await readJson(req, 4096), ip),
    'POST /api/auth/signup': async (req, ip) => A.signup(await readJson(req, 4096), ip),
    'POST /api/auth/login': async (req, ip) => A.login(await readJson(req, 4096), ip),
    'POST /api/auth/google': async (req, ip) => A.google(await readJson(req, 8192), ip),
    /* cómo se puede entrar: la app muestra el botón de Google solo si hay un cliente configurado */
    'GET /api/auth/options': async () => ({ google: cfg.google.clientIds[0] || null }),
    'POST /api/account/password': async req => { const u = await A.who(req); return A.changePassword(u, await readJson(req, 4096)); },
    'POST /api/auth/logout': async req => A.logout(req),
    'GET /api/me': async req => { const u = await A.who(req); return { user: { email: u.email, createdAt: u.createdAt } }; },
    'POST /api/sync': async (req, ip) => {
      const u = await A.who(req);
      const t = limits.take(`sync:${u.id}`, 120, 60000);
      if (!t.ok) throw new HttpError(429, 'busy', 'Demasiados pedidos seguidos. Esperá un momento.', { retryAfter: t.retryAfter });
      return S.run(u, await readJson(req, 6 * 1024 * 1024));
    },
    'DELETE /api/account': async req => A.removeAccount(await A.who(req))
  };

  async function handle(req, res) {
    const t0 = Date.now();
    const ip = clientIp(req, cfg.trustProxy);
    baseHeaders(res, isSecure(req, cfg.trustProxy));
    if (cfg.noindex) res.setHeader('X-Robots-Tag', 'noindex, nofollow');
    let url;
    try { url = new URL(req.url, 'http://x'); } catch { sendJson(res, 400, { error: 'url' }); return; }
    const p = url.pathname;
    res.on('finish', () => {
      if (p.startsWith('/api/') || res.statusCode >= 500) console.log(`${req.method} ${p} ${res.statusCode} ${Date.now() - t0}ms`);
    });
    try {
      if (p === '/healthz') {
        if (Date.now() - health.at > 10000) {
          try { await pool.query('select 1'); health = { at: Date.now(), ok: true }; } catch { health = { at: Date.now(), ok: false }; }
        }
        res.statusCode = health.ok ? 200 : 503;
        res.setHeader('Content-Type', 'text/plain; charset=utf-8');
        res.setHeader('Cache-Control', 'no-store');
        res.end(health.ok ? 'ok' : 'sin base de datos');
        return;
      }
      if (p.startsWith('/api/')) {
        if (!cors(req, res, cfg.origins)) throw new HttpError(403, 'origin', 'Este origen no puede usar la API.');
        if (req.method === 'OPTIONS') { res.statusCode = 204; res.end(); return; }
        const g = limits.take(`api:${ip}`, 300, 60000);
        if (!g.ok) throw new HttpError(429, 'busy', 'Demasiados pedidos seguidos. Esperá un momento.', { retryAfter: g.retryAfter });
        const fn = routes[`${req.method} ${p}`];
        if (!fn) throw new HttpError(404, 'not_found', 'Esa dirección de la API no existe.');
        sendJson(res, 200, await fn(req, ip));
        return;
      }
      if (files && files(req, res, p)) return;
      res.statusCode = 404;
      res.setHeader('Content-Type', 'text/html; charset=utf-8');
      res.setHeader('Cache-Control', 'no-cache');
      res.setHeader('Content-Security-Policy', CSP);
      const page = files && path.join(cfg.staticDir, '404.html');
      if (page && fs.existsSync(page)) fs.createReadStream(page).pipe(res);
      else res.end('<!DOCTYPE html><meta charset="utf-8"><title>No encontrado</title><p>Esta página no existe. <a href="/">Volver a Sendero</a></p>');
    } catch (e) {
      if (!res.headersSent) sendError(res, e); else res.destroy();
    }
  }

  return { handle, auth: A, limits };
}

async function main() {
  const cfg = config.load();
  if (cfg.problems.length) {
    console.error('No puedo arrancar:\n- ' + cfg.problems.join('\n- '));
    process.exit(1);
  }
  const pool = db.connect(cfg.databaseUrl);
  await db.migrate(pool);
  const mail = mailer(cfg);
  if (!mail.ready) console.warn('[correo] sin configurar: las cuentas se crean y entran con contraseña, pero no se pueden mandar los códigos para recuperarla.');
  const app = createApp(cfg, pool, mail);
  const server = http.createServer(app.handle);
  server.keepAliveTimeout = 65000;
  server.headersTimeout = 66000;
  server.requestTimeout = 30000;
  /* los códigos y las sesiones vencidas se borran al arrancar (en el plan gratis de Render, el servidor se duerme y se despierta) y después cada hora */
  const clean = () => app.auth.cleanup().catch(e => console.error('[limpieza]', e.message));
  clean();
  const cleanup = setInterval(clean, 3600000);
  cleanup.unref();
  server.listen(cfg.port, cfg.host, () => console.log(`Sendero ${VERSION} en el puerto ${cfg.port}`));
  const stop = sig => {
    console.log(`${sig}: cerrando`);
    server.close(() => pool.end().finally(() => process.exit(0)));
    setTimeout(() => process.exit(0), 10000).unref();
  };
  process.on('SIGTERM', () => stop('SIGTERM'));
  process.on('SIGINT', () => stop('SIGINT'));
}

if (require.main === module) main().catch(e => { console.error(e); process.exit(1); });

module.exports = { createApp, main };
