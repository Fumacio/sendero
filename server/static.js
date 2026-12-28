'use strict';
/* Los archivos de la app web, desde dist/web. scripts/build.js deja al lado de cada texto
   su versión comprimida (.br y .gz), que se manda si el navegador la acepta. */
const fs = require('node:fs');
const path = require('node:path');
const { CSP } = require('./http');

const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.webp': 'image/webp',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
  '.wasm': 'application/wasm',
  '.zip': 'application/zip'
};
/* lo que cambia con cada versión se revalida siempre; fotos, letras, íconos y Python se guardan una semana */
const LONG = /^\/(fonts|fotos|marca|icons|py)\//;

function serveStatic(dir) {
  const root = path.resolve(dir);
  const stat = p => { try { const s = fs.statSync(p); return s.isFile() ? s : null; } catch { return null; } };

  function resolve(urlPath) {
    let p;
    try { p = decodeURIComponent(urlPath); } catch { return null; }
    if (p.includes('\0') || p.includes('\\')) return null;
    if (p.endsWith('/')) p += 'index.html';
    const full = path.resolve(root, '.' + path.posix.normalize(p));
    if (full !== root && !full.startsWith(root + path.sep)) return null;
    /* /privacidad sirve privacidad.html */
    if (!path.extname(full) && stat(full + '.html')) return full + '.html';
    return full;
  }

  return function handle(req, res, urlPath) {
    if (req.method !== 'GET' && req.method !== 'HEAD') return false;
    const file = resolve(urlPath);
    if (!file) return false;
    const st = stat(file);
    if (!st) return false;
    const ext = path.extname(file).toLowerCase();
    const type = TYPES[ext];
    if (!type) return false;
    const rel = '/' + path.relative(root, file).split(path.sep).join('/');

    let body = file, enc = null, size = st.size;
    const acc = String(req.headers['accept-encoding'] || '');
    if (/^(text|application)\//.test(type) || ext === '.svg') {
      res.setHeader('Vary', 'Accept-Encoding');
      for (const [tag, suffix] of [['br', '.br'], ['gzip', '.gz']]) {
        if (!new RegExp('\\b' + tag + '\\b').test(acc)) continue;
        const s = stat(file + suffix);
        if (s) { body = file + suffix; enc = tag; size = s.size; break; }
      }
    }
    const etag = `W/"${st.size.toString(36)}-${Math.floor(st.mtimeMs).toString(36)}${enc ? '-' + enc : ''}"`;
    res.setHeader('ETag', etag);
    res.setHeader('Cache-Control', LONG.test(rel) ? 'public, max-age=604800' : 'no-cache');
    res.setHeader('Content-Type', type);
    if (ext === '.html') res.setHeader('Content-Security-Policy', CSP);
    if (rel === '/sw.js') res.setHeader('Service-Worker-Allowed', '/');
    if (enc) res.setHeader('Content-Encoding', enc);
    if (req.headers['if-none-match'] === etag) { res.statusCode = 304; res.end(); return true; }
    res.statusCode = 200;
    res.setHeader('Content-Length', size);
    if (req.method === 'HEAD') { res.end(); return true; }
    const s = fs.createReadStream(body);
    s.on('error', () => res.destroy());
    s.pipe(res);
    return true;
  };
}

module.exports = { serveStatic };
