'use strict';
/* Pruebas del servidor contra un Postgres de verdad.
   TEST_DATABASE_URL apunta a una base vacía de pruebas: estas pruebas borran sus tablas. */
const test = require('node:test');
const assert = require('node:assert/strict');
const http = require('node:http');
const crypto = require('node:crypto');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const zlib = require('node:zlib');
const config = require('../../server/config');
const db = require('../../server/db');
const { mailer } = require('../../server/mail');
const { createApp } = require('../../server/index');

const DB = process.env.TEST_DATABASE_URL || 'postgres://sendero:sendero@127.0.0.1:5432/sendero_test';
const tmp = fs.mkdtempSync(path.join(process.env.TEST_TMP || os.tmpdir(), 'sendero-test-'));
const mailDir = path.join(tmp, 'mail');
const webDir = path.join(tmp, 'web');

let server, base, pool, app;

/* Entrar con Google, sin Google: un par de claves propio hace de Google, y estos tokens se firman con él */
const GID = '123456789012-abcdefghijklmnopqrstuvwxyz012345.apps.googleusercontent.com';
const gKeys = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
const otherKeys = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
const googleKey = async kid => (kid === 'k1' ? gKeys.publicKey : null);
function gToken(claims = {}, { kid = 'k1', key = gKeys.privateKey, alg = 'RS256' } = {}) {
  const now = Math.floor(Date.now() / 1000);
  const body = { iss: 'https://accounts.google.com', aud: GID, azp: GID, sub: '1100220033004400', email: 'gente@gmail.com', email_verified: true, iat: now, exp: now + 3600, ...claims };
  const enc = o => Buffer.from(JSON.stringify(o)).toString('base64url');
  const data = enc({ alg, kid, typ: 'JWT' }) + '.' + enc(body);
  return data + '.' + crypto.sign('RSA-SHA256', Buffer.from(data), key).toString('base64url');
}

function mkWeb() {
  fs.mkdirSync(path.join(webDir, 'fotos'), { recursive: true });
  const html = '<!DOCTYPE html><title>Sendero</title><p>' + 'hola '.repeat(200) + '</p>';
  fs.writeFileSync(path.join(webDir, 'index.html'), html);
  fs.writeFileSync(path.join(webDir, 'index.html.gz'), zlib.gzipSync(html));
  fs.writeFileSync(path.join(webDir, 'privacidad.html'), '<!DOCTYPE html><title>Privacidad</title>');
  fs.writeFileSync(path.join(webDir, 'fotos', 'a.webp'), Buffer.from('RIFF0000WEBP'));
  fs.writeFileSync(path.join(tmp, 'secreto.txt'), 'no se sirve');
}

async function req(method, p, { body, token, origin, headers = {}, raw } = {}) {
  const h = { ...headers };
  if (body !== undefined && !raw) h['content-type'] = 'application/json';
  if (token) h.authorization = 'Bearer ' + token;
  if (origin) h.origin = origin;
  const r = await fetch(base + p, { method, headers: h, body: body === undefined ? undefined : raw ? body : JSON.stringify(body) });
  const text = await r.text();
  let json = null; try { json = JSON.parse(text); } catch {}
  return { status: r.status, headers: r.headers, json, text };
}

function lastCode(email) {
  const files = fs.existsSync(mailDir) ? fs.readdirSync(mailDir).sort() : [];
  for (const f of files.reverse()) {
    const m = JSON.parse(fs.readFileSync(path.join(mailDir, f), 'utf8'));
    if (m.to === email) return { code: /(\d{6}) es tu código/.exec(m.subject)[1], mail: m };
  }
  return null;
}

async function login(email, device = 'web') {
  app.limits.clear();
  const s = await req('POST', '/api/auth/start', { body: { email } });
  assert.equal(s.status, 200, s.text);
  const { code } = lastCode(email);
  const v = await req('POST', '/api/auth/verify', { body: { email, code, device, legal: 1 } });
  assert.equal(v.status, 200, v.text);
  return v.json.token;
}

test.before(async () => {
  mkWeb();
  const cfg = config.load({ DATABASE_URL: DB, MAIL_PROVIDER: 'file', MAIL_DIR: mailDir, STATIC_DIR: webDir, PUBLIC_URL: 'https://sendero.example', REVIEW_LOGIN: 'revision@sendero.example:Cumbre-4182', GOOGLE_CLIENT_IDS: GID, LEGAL_VERSION: '1' });
  assert.deepEqual(cfg.problems, []);
  pool = db.connect(cfg.databaseUrl);
  await pool.query('drop table if exists kv, sessions, login_codes, users cascade; drop sequence if exists kv_rev');
  await db.migrate(pool);
  await db.migrate(pool); /* se puede aplicar dos veces */
  app = createApp(cfg, pool, mailer(cfg), { googleKey });
  server = http.createServer(app.handle);
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  base = `http://127.0.0.1:${server.address().port}`;
});

test.after(async () => {
  await new Promise(r => server.close(r));
  app.limits.stop();
  await pool.end();
  fs.rmSync(tmp, { recursive: true, force: true });
});

test('salud y cabeceras de seguridad', async () => {
  const r = await req('GET', '/healthz');
  assert.equal(r.status, 200);
  assert.equal(r.text, 'ok');
  assert.equal(r.headers.get('x-content-type-options'), 'nosniff');
  assert.equal(r.headers.get('x-frame-options'), 'DENY');
});

test('archivos de la app web', async () => {
  const home = await req('GET', '/', { headers: { 'accept-encoding': 'gzip' } });
  assert.equal(home.status, 200);
  assert.match(home.text, /Sendero/);
  assert.equal(home.headers.get('content-encoding'), 'gzip');
  assert.match(home.headers.get('content-security-policy'), /default-src 'self'/);
  assert.equal(home.headers.get('cache-control'), 'no-cache');
  const plain = await req('GET', '/index.html', { headers: { 'accept-encoding': 'identity' } });
  assert.equal(plain.headers.get('content-encoding'), null);
  const again = await req('GET', '/index.html', { headers: { 'accept-encoding': 'identity', 'if-none-match': plain.headers.get('etag') } });
  assert.equal(again.status, 304);
  const priv = await req('GET', '/privacidad');
  assert.equal(priv.status, 200);
  assert.match(priv.text, /Privacidad/);
  const foto = await req('GET', '/fotos/a.webp');
  assert.equal(foto.headers.get('content-type'), 'image/webp');
  assert.match(foto.headers.get('cache-control'), /max-age=604800/);
  for (const bad of ['/../secreto.txt', '/%2e%2e/secreto.txt', '/fotos/../../secreto.txt', '/nada.html']) {
    const r = await req('GET', bad);
    assert.equal(r.status, 404, bad);
    assert.doesNotMatch(r.text, /no se sirve/);
  }
});

test('CORS: las apps y el sitio sí, otros orígenes no', async () => {
  for (const o of ['capacitor://localhost', 'https://localhost', 'https://sendero.example']) {
    const r = await req('OPTIONS', '/api/sync', { origin: o, headers: { 'access-control-request-method': 'POST' } });
    assert.equal(r.status, 204, o);
    assert.equal(r.headers.get('access-control-allow-origin'), o);
    assert.match(r.headers.get('access-control-allow-headers'), /Authorization/);
  }
  const bad = await req('POST', '/api/auth/start', { origin: 'https://otro.example', body: { email: 'a@b.com' } });
  assert.equal(bad.status, 403);
  assert.equal(bad.headers.get('access-control-allow-origin'), null);
  /* la página servida por el mismo servidor, con cualquiera de sus nombres */
  const same = await req('OPTIONS', '/api/sync', { origin: base, headers: { 'access-control-request-method': 'POST' } });
  assert.equal(same.status, 204);
  assert.equal(same.headers.get('access-control-allow-origin'), base);
});

test('el pedido tiene que ser JSON', async () => {
  const r = await req('POST', '/api/auth/start', { body: 'email=a@b.com', raw: true, headers: { 'content-type': 'text/plain' } });
  assert.equal(r.status, 415);
  const big = await req('POST', '/api/auth/start', { body: { email: 'a'.repeat(5000) + '@b.com' } });
  assert.equal(big.status, 413);
  const broken = await req('POST', '/api/auth/start', { body: '{', raw: true, headers: { 'content-type': 'application/json' } });
  assert.equal(broken.status, 400);
});

test('entrar con un código por correo', async () => {
  app.limits.clear();
  const email = 'Ana.Perez@Example.com';
  const bad = await req('POST', '/api/auth/start', { body: { email: 'no-es-un-correo' } });
  assert.equal(bad.status, 400);
  assert.equal(bad.json.error, 'email');

  const s = await req('POST', '/api/auth/start', { body: { email } });
  assert.equal(s.status, 200, s.text);
  assert.equal(s.json.wait, 60);
  const got = lastCode('ana.perez@example.com');
  assert.ok(got, 'llegó el correo, a la dirección en minúsculas');
  assert.match(got.mail.text, /Vence en 10 minutos/);
  assert.doesNotMatch(got.mail.text + got.mail.subject, /!|¡/);
  /* el correo lleva los enlaces a los términos y a la política de privacidad */
  assert.match(got.mail.text, /https:\/\/sendero\.example\/terminos/);
  assert.match(got.mail.html, /href="https:\/\/sendero\.example\/privacidad"/);

  const again = await req('POST', '/api/auth/start', { body: { email } });
  assert.equal(again.status, 429);
  assert.equal(again.json.error, 'wait');
  assert.ok(again.json.wait > 0 && again.json.wait <= 60);
  assert.ok(Number(again.headers.get('retry-after')) > 0);

  const wrong = got.code === '000000' ? '111111' : '000000';
  const w = await req('POST', '/api/auth/verify', { body: { email, code: wrong } });
  assert.equal(w.status, 400);
  assert.equal(w.json.error, 'wrong');
  assert.equal(w.json.left, 4);
  const short = await req('POST', '/api/auth/verify', { body: { email, code: '12' } });
  assert.equal(short.status, 400);

  /* sin aceptar los términos no se crea la cuenta, y el código sigue sirviendo */
  const noLegal = await req('POST', '/api/auth/verify', { body: { email, code: got.code, device: 'android' } });
  assert.equal(noLegal.status, 400);
  assert.equal(noLegal.json.error, 'legal');
  assert.equal((await pool.query("select 1 from users where email = 'ana.perez@example.com'")).rowCount, 0);

  const ok = await req('POST', '/api/auth/verify', { body: { email, code: got.code.slice(0, 3) + ' ' + got.code.slice(3), device: 'android', legal: 1 } });
  assert.equal(ok.status, 200, ok.text);
  assert.ok(ok.json.token.length >= 40);
  assert.equal(ok.json.user.email, 'ana.perez@example.com');
  assert.equal(ok.json.created, true);

  const reuse = await req('POST', '/api/auth/verify', { body: { email, code: got.code } });
  assert.equal(reuse.status, 400);
  assert.equal(reuse.json.error, 'expired');

  const me = await req('GET', '/api/me', { token: ok.json.token });
  assert.equal(me.status, 200);
  assert.equal(me.json.user.email, 'ana.perez@example.com');
  const sess = await pool.query("select device from sessions s join users u on u.id = s.user_id where u.email = 'ana.perez@example.com'");
  assert.equal(sess.rows[0].device, 'android');
  const stored = await pool.query('select token_hash from sessions');
  assert.ok(stored.rows.every(r => !r.token_hash.toString('base64url').includes(ok.json.token)), 'el token no se guarda');
});

test('la aceptación de los términos queda registrada con su versión y su fecha', async () => {
  app.limits.clear();
  const email = 'acepta@example.com';
  const codeFor = async () => { app.limits.clear(); await pool.query('delete from login_codes where email = $1', [email]); await req('POST', '/api/auth/start', { body: { email } }); return lastCode(email).code; };
  const row = async () => (await pool.query('select legal_version, legal_at from users where email = $1', [email])).rows[0];

  /* valores que no son una versión no cuentan como aceptación */
  for (const legal of ['1', 1.5, -1, 0, 5000, null, true]) {
    const r = await req('POST', '/api/auth/verify', { body: { email, code: await codeFor(), legal } });
    assert.equal(r.status, 400, `legal=${JSON.stringify(legal)}`);
    assert.equal(r.json.error, 'legal');
  }
  assert.equal(await row(), undefined);

  const first = await req('POST', '/api/auth/verify', { body: { email, code: await codeFor(), legal: 1 } });
  assert.equal(first.status, 200, first.text);
  assert.equal(first.json.user.legal, 1);
  const r1 = await row();
  assert.equal(r1.legal_version, 1);
  assert.ok(Math.abs(new Date(r1.legal_at) - Date.now()) < 60000, 'con la hora del servidor');

  /* una cuenta que ya existe entra aunque el pedido no traiga la aceptación (una app vieja), y no cambia el registro */
  const again = await req('POST', '/api/auth/verify', { body: { email, code: await codeFor() } });
  assert.equal(again.status, 200, again.text);
  assert.deepEqual(await row(), r1);

  /* una versión más nueva reemplaza a la anterior; una más vieja, no */
  await new Promise(r => setTimeout(r, 20));
  const v2 = await req('POST', '/api/auth/verify', { body: { email, code: await codeFor(), legal: 2 } });
  assert.equal(v2.status, 200, v2.text);
  const r2 = await row();
  assert.equal(r2.legal_version, 2);
  assert.ok(new Date(r2.legal_at) > new Date(r1.legal_at));
  const v1 = await req('POST', '/api/auth/verify', { body: { email, code: await codeFor(), legal: 1 } });
  assert.equal(v1.status, 200, v1.text);
  assert.deepEqual(await row(), r2);

  /* la versión vigente sale de app.config.json, y se puede fijar con LEGAL_VERSION */
  const conf = JSON.parse(fs.readFileSync(path.join(__dirname, '..', '..', 'app.config.json'), 'utf8'));
  assert.equal(config.load({ DATABASE_URL: DB }).legalVersion, conf.legalVersion);
  assert.equal(config.load({ DATABASE_URL: DB, LEGAL_VERSION: '3' }).legalVersion, 3);

  /* borrar la cuenta borra también el registro */
  const token = again.json.token;
  assert.equal((await req('DELETE', '/api/account', { token })).status, 200);
  assert.equal(await row(), undefined);
});

test('cinco intentos fallidos agotan el código', async () => {
  app.limits.clear();
  const email = 'intentos@example.com';
  await req('POST', '/api/auth/start', { body: { email } });
  const { code } = lastCode(email);
  const wrong = code === '000000' ? '111111' : '000000';
  for (let i = 0; i < 4; i++) assert.equal((await req('POST', '/api/auth/verify', { body: { email, code: wrong } })).status, 400);
  const fifth = await req('POST', '/api/auth/verify', { body: { email, code: wrong } });
  assert.equal(fifth.status, 429);
  const right = await req('POST', '/api/auth/verify', { body: { email, code } });
  assert.equal(right.status, 429, 'ni el código correcto sirve después de agotar los intentos');
});

test('sin sesión no hay datos', async () => {
  assert.equal((await req('GET', '/api/me')).status, 401);
  assert.equal((await req('POST', '/api/sync', { body: {} })).status, 401);
  assert.equal((await req('POST', '/api/sync', { body: {}, token: 'x'.repeat(43) })).status, 401);
  assert.equal((await req('DELETE', '/api/account')).status, 401);
  assert.equal((await req('GET', '/api/nada')).status, 404);
});

test('sincronizar entre dos dispositivos', async () => {
  const email = 'dos@example.com';
  const phone = await login(email, 'android');
  const web = await login(email, 'web');
  const t = Date.now() - 10000;

  const a = await req('POST', '/api/sync', { token: phone, body: { since: 0, changes: [
    { k: 'profile', v: { kind: 'profile', xp: 10 }, at: t },
    { k: 'c_python', v: { kind: 'course', id: 'python', done: 3 }, at: t }
  ] } });
  assert.equal(a.status, 200, a.text);
  assert.equal(a.json.changes.length, 2);
  assert.deepEqual(a.json.rejected, []);
  const rev1 = a.json.rev;

  const b = await req('POST', '/api/sync', { token: web, body: { since: 0, changes: [] } });
  assert.equal(b.json.changes.length, 2);
  assert.deepEqual(b.json.changes.find(x => x.k === 'profile').v, { kind: 'profile', xp: 10 });

  /* la web escribe después: gana */
  const c = await req('POST', '/api/sync', { token: web, body: { since: b.json.rev, changes: [{ k: 'profile', v: { kind: 'profile', xp: 25 }, at: t + 5000 }] } });
  assert.equal(c.json.changes.length, 1);
  /* el teléfono manda un cambio más viejo: pierde y recibe el valor que quedó */
  const d = await req('POST', '/api/sync', { token: phone, body: { since: rev1, changes: [{ k: 'profile', v: { kind: 'profile', xp: 12 }, at: t + 1000 }] } });
  assert.equal(d.status, 200);
  assert.equal(d.json.rejected.length, 1);
  assert.deepEqual(d.json.rejected[0].v, { kind: 'profile', xp: 25 });
  assert.ok(d.json.changes.some(x => x.k === 'profile' && x.v.xp === 25));

  /* borrar una clave llega como borrada al otro */
  const e = await req('POST', '/api/sync', { token: web, body: { since: c.json.rev, changes: [{ k: 'c_python', d: true, at: t + 6000 }] } });
  assert.equal(e.status, 200);
  const f = await req('POST', '/api/sync', { token: phone, body: { since: d.json.rev, changes: [] } });
  assert.deepEqual(f.json.changes.map(x => [x.k, !!x.d]), [['c_python', true]]);

  /* una hora en el futuro se toma como la del servidor: no bloquea los cambios que vienen */
  const g = await req('POST', '/api/sync', { token: phone, body: { since: f.json.rev, changes: [{ k: 'futuro', v: 1, at: Date.now() + 86400000 * 365 }] } });
  const stored = await pool.query("select at from kv where k = 'futuro'");
  assert.ok(Number(stored.rows[0].at) <= Date.now());
  const h = await req('POST', '/api/sync', { token: web, body: { since: g.json.rev, changes: [{ k: 'futuro', v: 2, at: Date.now() }] } });
  assert.deepEqual(h.json.rejected, []);
});

test('los datos de cada uno son solo suyos', async () => {
  const ana = await login('ana2@example.com');
  const beto = await login('beto@example.com');
  await req('POST', '/api/sync', { token: ana, body: { changes: [{ k: 'profile', v: { secreto: 'de ana' }, at: Date.now() }] } });
  const r = await req('POST', '/api/sync', { token: beto, body: { since: 0, changes: [] } });
  assert.equal(r.json.changes.length, 0);
  assert.doesNotMatch(r.text, /de ana/);
});

test('límites de los datos', async () => {
  const tok = await login('limites@example.com');
  const badKey = await req('POST', '/api/sync', { token: tok, body: { changes: [{ k: '../x', v: 1 }] } });
  assert.equal(badKey.status, 400);
  const under = await req('POST', '/api/sync', { token: tok, body: { changes: [{ k: '_local', v: 1 }] } });
  assert.equal(under.status, 400, 'las claves que empiezan con _ son solo del dispositivo');
  const notList = await req('POST', '/api/sync', { token: tok, body: { changes: 'x' } });
  assert.equal(notList.status, 400);
  const many = await req('POST', '/api/sync', { token: tok, body: { changes: Array.from({ length: 301 }, (_, i) => ({ k: 'k' + i, v: i })) } });
  assert.equal(many.status, 413);
  const huge = await req('POST', '/api/sync', { token: tok, body: { changes: [{ k: 'grande', v: 'x'.repeat(410 * 1024) }] } });
  assert.equal(huge.status, 413);
  assert.equal(huge.json.error, 'value_large');
  /* 21 claves de 390 KB pasan las 8 MB de la cuenta */
  const chunk = 'y'.repeat(390 * 1024);
  let quota = null;
  for (let i = 0; i < 22 && !quota; i++) {
    const r = await req('POST', '/api/sync', { token: tok, body: { changes: [{ k: 'q' + i, v: chunk, at: Date.now() }] } });
    if (r.status === 413) quota = r;
    else assert.equal(r.status, 200, r.text);
  }
  assert.ok(quota, 'se llega al límite de la cuenta');
  assert.equal(quota.json.error, 'quota');
  /* reemplazar una clave que ya existe no suma espacio */
  const replace = await req('POST', '/api/sync', { token: tok, body: { changes: [{ k: 'q0', v: chunk, at: Date.now() }] } });
  assert.equal(replace.status, 200);
});

test('cerrar sesión y borrar la cuenta', async () => {
  const email = 'chau@example.com';
  const a = await login(email);
  const b = await login(email);
  await req('POST', '/api/sync', { token: a, body: { changes: [{ k: 'profile', v: { xp: 1 }, at: Date.now() }] } });

  const out = await req('POST', '/api/auth/logout', { token: a, body: {} });
  assert.equal(out.status, 200);
  assert.equal((await req('GET', '/api/me', { token: a })).status, 401);
  assert.equal((await req('GET', '/api/me', { token: b })).status, 200, 'el otro dispositivo sigue');

  const del = await req('DELETE', '/api/account', { token: b });
  assert.equal(del.status, 200);
  assert.equal((await req('GET', '/api/me', { token: b })).status, 401);
  const left = await pool.query(`select (select count(*) from users where email = $1)::int as u,
    (select count(*) from kv k join users u on u.id = k.user_id where u.email = $1)::int as d`, [email]);
  assert.deepEqual(left.rows[0], { u: 0, d: 0 });

  /* volver a entrar crea una cuenta nueva y vacía */
  const c = await login(email);
  const r = await req('POST', '/api/sync', { token: c, body: { since: 0 } });
  assert.equal(r.json.changes.length, 0);
});

test('límite de pedidos de código por IP', async () => {
  app.limits.clear();
  let last;
  for (let i = 0; i < 21; i++) last = await req('POST', '/api/auth/start', { body: { email: `ip${i}@example.com` } });
  assert.equal(last.status, 429);
  assert.equal(last.json.error, 'busy');
  app.limits.clear();
});

test('la cuenta de revisión de las tiendas entra con su contraseña fija, sin correo', async () => {
  app.limits.clear();
  const email = 'Revision@Sendero.example';
  const before = fs.existsSync(mailDir) ? fs.readdirSync(mailDir).length : 0;
  assert.equal((await req('POST', '/api/auth/login', { body: { email, password: 'otra-cosa-123' } })).status, 400);
  const v = await req('POST', '/api/auth/login', { body: { email, password: 'Cumbre-4182', device: 'android' } });
  assert.equal(v.status, 200, v.text);
  assert.equal(v.json.user.email, 'revision@sendero.example');
  assert.equal(v.json.user.legal, 1, 'la cuenta de revisión ya aceptó los términos');
  assert.equal(fs.existsSync(mailDir) ? fs.readdirSync(mailDir).length : 0, before, 'no se manda ningún correo');
  /* nadie puede crear una cuenta con ese correo */
  assert.equal((await req('POST', '/api/auth/signup', { body: { email, password: 'Cumbre-4182', legal: 1 } })).status, 409);
  /* la contraseña fija es solo de esa cuenta */
  assert.equal((await req('POST', '/api/auth/login', { body: { email: 'otra@example.com', password: 'Cumbre-4182' } })).status, 400);
  assert.equal(config.load({ DATABASE_URL: DB, REVIEW_LOGIN: 'revision@x.com:corta' }).problems.length, 1);
  assert.equal(config.load({ DATABASE_URL: DB }).review, null);
});

test('crear una cuenta con correo y contraseña, y entrar', async () => {
  app.limits.clear();
  const email = 'nueva@example.com';
  /* contraseñas que no sirven */
  for (const [password, error] of [['corta', 'password'], ['12345678', 'weak'], ['aaaaaaaaaa', 'weak'], ['nueva@example.com', 'weak'], ['x'.repeat(129), 'password']]) {
    const r = await req('POST', '/api/auth/signup', { body: { email, password, legal: 1 } });
    assert.equal(r.status, 400, password); assert.equal(r.json.error, error, password);
  }
  /* sin aceptar los términos no hay cuenta */
  assert.equal((await req('POST', '/api/auth/signup', { body: { email, password: 'Montaña-alta-7' } })).json.error, 'legal');
  const s = await req('POST', '/api/auth/signup', { body: { email: ' Nueva@Example.com ', password: 'Montaña-alta-7', legal: 1, device: 'android' } });
  assert.equal(s.status, 200, s.text);
  assert.equal(s.json.created, true);
  assert.equal(s.json.user.email, email);
  assert.equal(s.json.user.pw, true); assert.equal(s.json.user.google, false);
  assert.equal((await req('GET', '/api/me', { token: s.json.token })).status, 200);
  /* la contraseña no se guarda en texto */
  const row = (await pool.query('select pw, legal_version from users where email = $1', [email])).rows[0];
  assert.match(row.pw, /^s1\$[\w-]{22}\$[\w-]{43}$/);
  assert.ok(!row.pw.includes('Montaña'));
  assert.equal(row.legal_version, 1);
  /* el mismo correo no se puede registrar dos veces */
  const again = await req('POST', '/api/auth/signup', { body: { email, password: 'Otra-clave-99', legal: 1 } });
  assert.equal(again.status, 409); assert.equal(again.json.error, 'exists');
  /* entrar: el mismo mensaje si el correo no existe o la contraseña está mal */
  const bad1 = await req('POST', '/api/auth/login', { body: { email, password: 'Montaña-alta-8' } });
  const bad2 = await req('POST', '/api/auth/login', { body: { email: 'nadie@example.com', password: 'Montaña-alta-7' } });
  assert.equal(bad1.status, 400); assert.equal(bad2.status, 400);
  assert.equal(bad1.json.message, bad2.json.message);
  assert.equal((await req('POST', '/api/auth/login', { body: { email } })).json.error, 'password');
  const l = await req('POST', '/api/auth/login', { body: { email: 'NUEVA@example.com', password: 'Montaña-alta-7', device: 'web' } });
  assert.equal(l.status, 200, l.text);
  assert.equal(l.json.created, false);
  assert.notEqual(l.json.token, s.json.token);
});

test('entrar con Google: crea la cuenta, vuelve a entrar y rechaza tokens que no son para Sendero', async () => {
  app.limits.clear();
  assert.deepEqual((await req('GET', '/api/auth/options')).json, { google: GID });
  const post = body => req('POST', '/api/auth/google', { body });
  /* tokens que no sirven */
  const now = Math.floor(Date.now() / 1000);
  for (const [name, credential, error] of [
    ['vacío', '', 'google'],
    ['no es un token', 'a.b', 'google'],
    ['otra firma', gToken({}, { key: otherKeys.privateKey }), 'google'],
    ['clave desconocida', gToken({}, { kid: 'k9' }), 'google'],
    ['otro algoritmo', gToken({}, { alg: 'HS256' }), 'google'],
    ['para otra app', gToken({ aud: '999999999999-zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.apps.googleusercontent.com' }), 'google'],
    ['otro emisor', gToken({ iss: 'https://evil.example' }), 'google'],
    ['vencido', gToken({ exp: now - 3600, iat: now - 7200 }), 'google_expired'],
    ['del futuro', gToken({ iat: now + 3600 }), 'google'],
    ['correo sin verificar', gToken({ email_verified: false }), 'google_unverified']
  ]) {
    const r = await post({ credential, legal: 1 });
    assert.equal(r.status, 400, name); assert.equal(r.json.error, error, name);
  }
  assert.equal((await pool.query(`select count(*)::int as n from users where email = 'gente@gmail.com'`)).rows[0].n, 0);

  /* una cuenta nueva necesita la aceptación de los términos */
  assert.equal((await post({ credential: gToken() })).json.error, 'legal');
  const a = await post({ credential: gToken({ email: 'Gente@Gmail.com' }), legal: 1, device: 'android' });
  assert.equal(a.status, 200, a.text);
  assert.equal(a.json.created, true);
  assert.equal(a.json.user.email, 'gente@gmail.com');
  assert.equal(a.json.user.legal, 1);
  const row = (await pool.query(`select google_sub, pw, verified_at, legal_version from users where email = 'gente@gmail.com'`)).rows[0];
  assert.equal(row.google_sub, '1100220033004400');
  assert.equal(row.pw, null);
  assert.ok(row.verified_at);
  assert.equal((await req('GET', '/api/me', { token: a.json.token })).json.user.email, 'gente@gmail.com');
  /* la app sabe que esta cuenta entra solo con Google; puede elegir una contraseña sin escribir una actual */
  assert.equal(a.json.user.pw, false); assert.equal(a.json.user.google, true);
  const setPw = await req('POST', '/api/account/password', { token: a.json.token, body: { password: 'Cerro-San-Javier-9' } });
  assert.equal(setPw.status, 200, setPw.text);
  const withPw = await req('POST', '/api/auth/login', { body: { email: 'gente@gmail.com', password: 'Cerro-San-Javier-9' } });
  assert.equal(withPw.status, 200, withPw.text);
  assert.equal(withPw.json.user.pw, true); assert.equal(withPw.json.user.google, true);
  /* la próxima vez entra a la misma cuenta, aunque el correo de Google haya cambiado */
  const b = await post({ credential: gToken({ email: 'otro.correo@gmail.com' }) });
  assert.equal(b.status, 200, b.text);
  assert.equal(b.json.created, false);
  assert.equal(b.json.user.email, 'gente@gmail.com');
  assert.equal(b.json.user.pw, true);
  /* la cuenta de revisión de las tiendas no entra con Google */
  assert.equal((await post({ credential: gToken({ sub: '77', email: 'revision@sendero.example' }), legal: 1 })).json.error, 'google_other');
  /* borrar la cuenta borra también la unión con Google */
  assert.equal((await req('DELETE', '/api/account', { token: b.json.token })).status, 200);
  assert.equal((await post({ credential: gToken() })).json.error, 'legal');
});

test('entrar con Google une la cuenta del mismo correo; si nunca demostró ser de ese correo, su contraseña deja de valer', async () => {
  app.limits.clear();
  const post = body => req('POST', '/api/auth/google', { body });
  /* alguien creó una cuenta con el correo de otra persona, sin código: al entrar la dueña con Google, queda afuera */
  const intruso = await req('POST', '/api/auth/signup', { body: { email: 'duena@gmail.com', password: 'Clave-del-intruso-1', legal: 1 } });
  assert.equal(intruso.status, 200, intruso.text);
  const d = await post({ credential: gToken({ sub: '5001', email: 'duena@gmail.com' }) });
  assert.equal(d.status, 200, d.text);
  assert.equal(d.json.created, false);
  assert.equal(d.json.pwOff, true);
  assert.equal(d.json.user.pw, false); assert.equal(d.json.user.google, true);
  assert.equal((await req('GET', '/api/me', { token: intruso.json.token })).status, 401);
  assert.equal((await req('POST', '/api/auth/login', { body: { email: 'duena@gmail.com', password: 'Clave-del-intruso-1' } })).json.error, 'wrong');
  assert.equal((await req('GET', '/api/me', { token: d.json.token })).status, 200);

  /* una cuenta que sí demostró su correo (con un código) se une y conserva su contraseña y sus sesiones */
  app.limits.clear();
  const email = 'probada@gmail.com';
  const s = await req('POST', '/api/auth/signup', { body: { email, password: 'Montaña-alta-7', legal: 1 } });
  assert.equal(s.status, 200, s.text);
  await req('POST', '/api/auth/start', { body: { email } });
  const v = await req('POST', '/api/auth/verify', { body: { email, code: lastCode(email).code, password: 'Montaña-alta-8' } });
  assert.equal(v.status, 200, v.text);
  const g = await post({ credential: gToken({ sub: '5002', email }) });
  assert.equal(g.status, 200, g.text);
  assert.equal(g.json.pwOff, undefined);
  assert.equal((await req('GET', '/api/me', { token: v.json.token })).status, 200);
  assert.equal((await req('POST', '/api/auth/login', { body: { email, password: 'Montaña-alta-8' } })).status, 200);

  /* una cuenta ya unida a otra cuenta de Google no se une a una segunda */
  const other = await post({ credential: gToken({ sub: '5003', email }) });
  assert.equal(other.status, 409); assert.equal(other.json.error, 'google_other');
});

test('sin GOOGLE_CLIENT_IDS no se puede entrar con Google', async () => {
  const cfg = config.load({ DATABASE_URL: DB, MAIL_PROVIDER: 'file', MAIL_DIR: mailDir, STATIC_DIR: webDir, LEGAL_VERSION: '1' });
  const app2 = createApp(cfg, pool, mailer(cfg), { googleKey });
  const s2 = http.createServer(app2.handle);
  await new Promise(r => s2.listen(0, '127.0.0.1', r));
  const b2 = `http://127.0.0.1:${s2.address().port}`;
  try {
    assert.deepEqual(await (await fetch(b2 + '/api/auth/options')).json(), { google: null });
    const r = await fetch(b2 + '/api/auth/google', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ credential: gToken(), legal: 1 }) });
    assert.equal(r.status, 404); assert.equal((await r.json()).error, 'google_off');
  } finally {
    await new Promise(r => s2.close(r));
    app2.limits.stop();
  }
});

test('muchos intentos de contraseña se frenan', async () => {
  app.limits.clear();
  const email = 'frena@example.com';
  assert.equal((await req('POST', '/api/auth/signup', { body: { email, password: 'Sendero-largo-1', legal: 1 } })).status, 200);
  let last;
  for (let i = 0; i < 11; i++) last = await req('POST', '/api/auth/login', { body: { email, password: 'mal-' + i + '-xxxx' } });
  assert.equal(last.status, 429); assert.equal(last.json.error, 'busy');
  /* ni con la contraseña correcta, hasta que pase el rato */
  assert.equal((await req('POST', '/api/auth/login', { body: { email, password: 'Sendero-largo-1' } })).status, 429);
  app.limits.clear();
  assert.equal((await req('POST', '/api/auth/login', { body: { email, password: 'Sendero-largo-1' } })).status, 200);
});

test('recuperar la contraseña con un código por correo cierra las otras sesiones', async () => {
  app.limits.clear();
  const email = 'olvido@example.com';
  const s = await req('POST', '/api/auth/signup', { body: { email, password: 'Primera-clave-1', legal: 1 } });
  assert.equal(s.status, 200);
  assert.equal((await req('POST', '/api/auth/start', { body: { email } })).status, 200);
  const { code } = lastCode(email);
  /* una contraseña floja no gasta el código */
  assert.equal((await req('POST', '/api/auth/verify', { body: { email, code, password: '123' } })).json.error, 'password');
  const v = await req('POST', '/api/auth/verify', { body: { email, code, password: 'Segunda-clave-2', device: 'web' } });
  assert.equal(v.status, 200, v.text);
  assert.equal((await req('GET', '/api/me', { token: s.json.token })).status, 401, 'la sesión de antes se cerró');
  assert.equal((await req('GET', '/api/me', { token: v.json.token })).status, 200);
  assert.equal((await req('POST', '/api/auth/login', { body: { email, password: 'Primera-clave-1' } })).status, 400);
  assert.equal((await req('POST', '/api/auth/login', { body: { email, password: 'Segunda-clave-2' } })).status, 200);
});

test('cambiar la contraseña desde la app', async () => {
  app.limits.clear();
  const email = 'cambio@example.com';
  const a = await req('POST', '/api/auth/signup', { body: { email, password: 'Vieja-clave-11', legal: 1 } });
  const b = await req('POST', '/api/auth/login', { body: { email, password: 'Vieja-clave-11' } });
  assert.equal((await req('POST', '/api/account/password', { body: { current: 'Vieja-clave-11', password: 'Nueva-clave-22' } })).status, 401);
  assert.equal((await req('POST', '/api/account/password', { token: a.json.token, body: { current: 'no-es-esta', password: 'Nueva-clave-22' } })).json.error, 'current');
  const c = await req('POST', '/api/account/password', { token: a.json.token, body: { current: 'Vieja-clave-11', password: 'Nueva-clave-22' } });
  assert.equal(c.status, 200, c.text);
  assert.equal((await req('GET', '/api/me', { token: a.json.token })).status, 200, 'esta sesión sigue');
  assert.equal((await req('GET', '/api/me', { token: b.json.token })).status, 401, 'las otras se cierran');
  assert.equal((await req('POST', '/api/auth/login', { body: { email, password: 'Nueva-clave-22' } })).status, 200);
});

test('sin correo configurado, la app avisa que todavía no hay cuentas', async () => {
  const cfg = config.load({ DATABASE_URL: DB, MAIL_PROVIDER: 'none', STATIC_DIR: webDir });
  const app2 = createApp(cfg, pool, mailer(cfg));
  const s2 = http.createServer(app2.handle);
  await new Promise(r => s2.listen(0, '127.0.0.1', r));
  try {
    const r = await fetch(`http://127.0.0.1:${s2.address().port}/api/auth/start`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ email: 'x@example.com' }) });
    assert.equal(r.status, 503);
    assert.equal((await r.json()).error, 'mail_off');
  } finally {
    await new Promise(r => s2.close(r));
    app2.limits.stop();
  }
});

test('NOINDEX: mientras el sitio está en prueba, los buscadores no lo muestran', async () => {
  const plain = await req('GET', '/privacidad');
  assert.equal(plain.status, 200);
  assert.equal(plain.headers.get('x-robots-tag'), null);
  assert.equal(config.load({ DATABASE_URL: DB, NOINDEX: '0' }).noindex, false);
  const cfg = config.load({ DATABASE_URL: DB, MAIL_PROVIDER: 'none', STATIC_DIR: webDir, NOINDEX: '1' });
  assert.equal(cfg.noindex, true);
  const app2 = createApp(cfg, pool, mailer(cfg));
  const s2 = http.createServer(app2.handle);
  await new Promise(r => s2.listen(0, '127.0.0.1', r));
  try {
    const b2 = `http://127.0.0.1:${s2.address().port}`;
    for (const p of ['/', '/privacidad', '/healthz', '/no-existe', '/api/auth/start']) {
      const r = await fetch(b2 + p);
      await r.arrayBuffer();
      assert.equal(r.headers.get('x-robots-tag'), 'noindex, nofollow', p);
    }
  } finally {
    await new Promise(r => s2.close(r));
    app2.limits.stop();
  }
});

test('la configuración de producción exige lo necesario', () => {
  const bad = config.load({ NODE_ENV: 'production', DATABASE_URL: 'postgres://x', SESSION_SECRET: 'corto', MAIL_PROVIDER: 'log' });
  assert.ok(bad.problems.some(p => /SESSION_SECRET/.test(p)));
  assert.ok(bad.problems.some(p => /PUBLIC_URL/.test(p)));
  assert.ok(bad.problems.some(p => /registro/.test(p)));
  const ok = config.load({ NODE_ENV: 'production', DATABASE_URL: 'postgres://x', SESSION_SECRET: 's'.repeat(40), PUBLIC_URL: 'https://sendero.example/', RESEND_API_KEY: 're_x', MAIL_FROM: 'Sendero <hola@sendero.example>' });
  assert.deepEqual(ok.problems, []);
  assert.equal(ok.mail.provider, 'resend');
  assert.equal(ok.publicUrl, 'https://sendero.example');
  assert.ok(ok.origins.includes('capacitor://localhost'));
  const neon = db.poolConfig('postgresql://u:p@ep-x.neon.tech/neondb?sslmode=require&channel_binding=require');
  assert.equal(neon.enableChannelBinding, true);
  assert.match(neon.connectionString, /sslmode=verify-full/);
  assert.doesNotMatch(neon.connectionString, /channel_binding/);
});
