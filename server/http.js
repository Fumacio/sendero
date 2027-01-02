'use strict';
/* Lo común a todas las respuestas: cabeceras de seguridad, JSON, CORS y la IP de quien pide. */

class HttpError extends Error {
  constructor(status, code, message, extra) {
    super(message);
    this.status = status; this.code = code; this.extra = extra || null;
  }
}

/* La política de contenido del sitio: solo archivos propios. Los estilos en línea hacen falta
   porque las pantallas se arman con atributos style; no hay scripts en línea. 'wasm-unsafe-eval' deja compilar
   WebAssembly, que es como corre Python en los ejercicios de código (siempre desde archivos propios).
   La única excepción es Entrar con Google: en las pantallas de ingreso, la biblioteca de Google dibuja su botón
   (un marco de accounts.google.com). Son las direcciones que indica Google para esa biblioteca. */
const GSI = 'https://accounts.google.com/gsi/';
const CSP = [
  "default-src 'self'",
  `script-src 'self' 'wasm-unsafe-eval' ${GSI}client`,
  `style-src 'self' 'unsafe-inline' ${GSI}style`,
  "img-src 'self' data: blob:",
  "font-src 'self'",
  `connect-src 'self' ${GSI}`,
  `frame-src ${GSI}`,
  "media-src 'self' blob:",
  "worker-src 'self'",
  "manifest-src 'self'",
  "object-src 'none'",
  "base-uri 'none'",
  "form-action 'none'",
  "frame-ancestors 'none'"
].join('; ');

function baseHeaders(res, secure) {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
  res.setHeader('Permissions-Policy', 'camera=(), microphone=(), geolocation=(), payment=()');
  /* same-origin-allow-popups: la ventana de Google para entrar (en los navegadores sin FedCM) puede avisarle a la página */
  res.setHeader('Cross-Origin-Opener-Policy', 'same-origin-allow-popups');
  res.setHeader('X-Frame-Options', 'DENY');
  if (secure) res.setHeader('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
}

function sendJson(res, status, obj, headers) {
  const body = JSON.stringify(obj);
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  if (headers) for (const [k, v] of Object.entries(headers)) res.setHeader(k, v);
  res.end(body);
}

function sendError(res, err) {
  if (err instanceof HttpError) {
    const h = err.extra && err.extra.retryAfter ? { 'Retry-After': String(err.extra.retryAfter) } : null;
    sendJson(res, err.status, { error: err.code, message: err.message, ...(err.extra || {}) }, h);
    return;
  }
  console.error('[error]', err && (err.stack || err.message || err));
  sendJson(res, 500, { error: 'server', message: 'Algo falló de nuestro lado. Probá de nuevo en un rato.' });
}

/* el cuerpo de un pedido, como JSON y con un tope de tamaño */
function readJson(req, limit) {
  return new Promise((resolve, reject) => {
    const type = String(req.headers['content-type'] || '').toLowerCase();
    if (!type.startsWith('application/json')) {
      reject(new HttpError(415, 'type', 'El pedido tiene que ser JSON.'));
      req.resume();
      return;
    }
    let size = 0; const parts = []; let done = false;
    req.on('data', chunk => {
      if (done) return;
      size += chunk.length;
      if (size > limit) {
        done = true;
        reject(new HttpError(413, 'too_large', 'El pedido es demasiado grande.'));
        req.resume();
        return;
      }
      parts.push(chunk);
    });
    req.on('end', () => {
      if (done) return; done = true;
      const text = Buffer.concat(parts).toString('utf8');
      if (!text) { resolve({}); return; }
      try { resolve(JSON.parse(text)); } catch { reject(new HttpError(400, 'json', 'El pedido no es JSON válido.')); }
    });
    req.on('error', e => { if (!done) { done = true; reject(e); } });
  });
}

/* la IP real: detrás del proxy de Render, el último valor de X-Forwarded-For lo agrega el proxy */
function clientIp(req, trustProxy) {
  if (trustProxy) {
    const xff = String(req.headers['x-forwarded-for'] || '').split(',').map(s => s.trim()).filter(Boolean);
    if (xff.length) return xff[xff.length - 1];
  }
  return req.socket.remoteAddress || '';
}

function isSecure(req, trustProxy) {
  if (req.socket.encrypted) return true;
  return trustProxy && String(req.headers['x-forwarded-proto'] || '').split(',')[0].trim() === 'https';
}

/* CORS para la API: el sitio propio y las apps; nadie más puede leer las respuestas */
function cors(req, res, origins) {
  const origin = req.headers.origin;
  if (!origin) return true;
  res.setHeader('Vary', 'Origin');
  /* la propia página siempre puede (también con otro nombre del mismo servicio, como el de onrender.com) */
  let same = false; try { same = new URL(origin).host === String(req.headers.host || ''); } catch {}
  if (!same && !origins.includes(origin)) return false;
  res.setHeader('Access-Control-Allow-Origin', origin);
  res.setHeader('Access-Control-Allow-Headers', 'Authorization, Content-Type');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, DELETE, OPTIONS');
  res.setHeader('Access-Control-Max-Age', '600');
  return true;
}

module.exports = { HttpError, CSP, baseHeaders, sendJson, sendError, readJson, clientIp, isSecure, cors };
