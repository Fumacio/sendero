'use strict';
/* Entrar con Google. La app recibe de Google un token de identidad (un JWT firmado por Google) y lo manda acá.
   El servidor lo comprueba sin bibliotecas extra, como pide Google: la firma RS256 con sus claves públicas,
   el emisor, que sea para nuestra app (aud), que no esté vencido y que el correo esté verificado.
   https://developers.google.com/identity/gsi/web/guides/verify-google-id-token */
const crypto = require('node:crypto');
const { HttpError } = require('./http');

const CERTS = 'https://www.googleapis.com/oauth2/v3/certs';
const ISSUERS = new Set(['accounts.google.com', 'https://accounts.google.com']);
/* diferencia de reloj que se tolera entre Google y este servidor */
const SKEW_S = 300;
/* un identificador de cliente web de Google */
const CLIENT_ID = /^[0-9]{6,30}-[0-9a-z]{10,64}\.apps\.googleusercontent\.com$/;

async function fetchCerts(url) {
  const r = await fetch(url, { signal: AbortSignal.timeout(8000), headers: { accept: 'application/json' } });
  if (!r.ok) throw new Error(`Google respondió ${r.status}`);
  const m = /max-age=(\d+)/.exec(r.headers.get('cache-control') || '');
  return { body: await r.json(), maxAge: m ? Number(m[1]) : 0 };
}

/* las claves públicas de Google, guardadas el tiempo que Google indica (Cache-Control). Cambian cada tanto:
   una clave que no conocemos hace buscar la lista de nuevo, como mucho una vez por minuto */
function googleKeys(get = fetchCerts, url = CERTS) {
  let keys = new Map(), until = 0, last = 0, pending = null;
  async function refresh() {
    last = Date.now();
    const { body, maxAge } = await get(url);
    const next = new Map();
    for (const k of (body && Array.isArray(body.keys) ? body.keys : [])) {
      if (!k || k.kty !== 'RSA' || typeof k.kid !== 'string' || typeof k.n !== 'string' || typeof k.e !== 'string') continue;
      try { next.set(k.kid, crypto.createPublicKey({ key: { kty: 'RSA', n: k.n, e: k.e }, format: 'jwk' })); } catch {}
    }
    if (!next.size) throw new Error('Google no mandó claves');
    keys = next;
    until = Date.now() + Math.min(Math.max(maxAge || 3600, 300), 86400) * 1000;
  }
  return async function keyOf(kid) {
    const old = Date.now() > until;
    if (old || (!keys.has(kid) && Date.now() - last > 60000)) {
      if (!pending) pending = refresh().finally(() => { pending = null; });
      try { await pending; } catch (e) { if (!keys.size) throw e; console.error('[google] no se pudieron renovar las claves:', e.message); }
    }
    return keys.get(kid) || null;
  };
}

const part = s => JSON.parse(Buffer.from(s, 'base64url').toString('utf8'));

/* { sub, email } si el token es válido y es para uno de nuestros clientes; si no, un error que la app muestra */
async function verifyIdToken(token, clientIds, keyOf, now = Date.now()) {
  const bad = () => new HttpError(400, 'google', 'No pudimos comprobar tu cuenta de Google. Probá de nuevo.');
  if (typeof token !== 'string' || token.length > 4096) throw bad();
  const p = token.split('.');
  if (p.length !== 3 || !p.every(x => /^[A-Za-z0-9_-]+$/.test(x))) throw bad();
  let head, claims;
  try { head = part(p[0]); claims = part(p[1]); } catch { throw bad(); }
  if (!head || head.alg !== 'RS256' || typeof head.kid !== 'string' || !claims || typeof claims !== 'object') throw bad();
  let key;
  try { key = await keyOf(head.kid); } catch { throw new HttpError(503, 'google_keys', 'No pudimos comunicarnos con Google. Probá de nuevo en un rato.'); }
  if (!key) throw bad();
  if (!crypto.verify('RSA-SHA256', Buffer.from(p[0] + '.' + p[1]), key, Buffer.from(p[2], 'base64url'))) throw bad();
  const t = Math.floor(now / 1000);
  if (!ISSUERS.has(claims.iss)) throw bad();
  if (typeof claims.aud !== 'string' || !clientIds.includes(claims.aud)) throw bad();
  if (!(Number(claims.exp) > t - 60)) throw new HttpError(400, 'google_expired', 'Se venció el ingreso con Google. Probá de nuevo.');
  if (!(Number(claims.iat) <= t + SKEW_S)) throw bad();
  if (typeof claims.sub !== 'string' || !/^[0-9A-Za-z_-]{1,255}$/.test(claims.sub)) throw bad();
  if (typeof claims.email !== 'string' || !claims.email) throw bad();
  if (claims.email_verified !== true && claims.email_verified !== 'true') {
    throw new HttpError(400, 'google_unverified', 'Google no confirma que ese correo sea tuyo. Entrá con tu correo y una contraseña.');
  }
  return { sub: claims.sub, email: claims.email };
}

module.exports = { googleKeys, verifyIdToken, CLIENT_ID, CERTS };
