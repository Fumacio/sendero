#!/usr/bin/env node
'use strict';
/* Arma la app para publicar, a partir de los archivos de la raíz:
     node scripts/build.js            → dist/web, lo que sirve el servidor (sitio, legales, service worker)
     node scripts/build.js --native   → mobile/www, lo que llevan las apps de Android e iOS
   Solo copia lo que la app usa: nunca contenido/, server/, pruebas ni notas.
   app.config.json tiene el nombre, la dirección del sitio y los datos de contacto;
   PUBLIC_URL (o, en Render, RENDER_EXTERNAL_URL), si está, reemplaza la dirección del sitio. Con --release, un dato PENDIENTE es un error. */
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const zlib = require('node:zlib');

const ROOT = path.resolve(__dirname, '..');
const args = new Set(process.argv.slice(2));
const NATIVE = args.has('--native');
const RELEASE = args.has('--release');
const OUT = NATIVE ? path.join(ROOT, 'mobile', 'www') : path.join(ROOT, 'dist', 'web');

const pkg = JSON.parse(fs.readFileSync(path.join(ROOT, 'package.json'), 'utf8'));
/* APP_CONFIG: otro archivo de configuración, solo para probar (por ejemplo, con datos de ejemplo completos) */
const conf = JSON.parse(fs.readFileSync(process.env.APP_CONFIG ? path.resolve(process.env.APP_CONFIG) : path.join(ROOT, 'app.config.json'), 'utf8'));
const SITE = String(process.env.PUBLIC_URL || process.env.RENDER_EXTERNAL_URL || conf.site || '').replace(/\/+$/, '');

/* una dirección de verdad: las apps solo le hablan a esa; sin ella (al probar) quedan sin cuentas, nunca con una inventada */
const SITE_OK = /^https?:\/\/[^\s/]+$/.test(SITE) && !/PENDIENTE/i.test(SITE);

const problems = [];
/* los datos de quien responde por la app: van en los términos y en la política de privacidad */
for (const [k, v] of Object.entries({ site: SITE, contact: conf.contact, owner: conf.owner, taxId: conf.taxId, address: conf.address })) {
  if (!v || /PENDIENTE/i.test(v)) problems.push(`app.config.json: falta "${k}"`);
}
if (conf.contact && !/PENDIENTE/i.test(conf.contact) && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(conf.contact)) problems.push('app.config.json: "contact" tiene que ser un correo.');
const LEGAL_V = Number(conf.legalVersion) || 0;
if (!Number.isInteger(LEGAL_V) || LEGAL_V < 1) problems.push('app.config.json: "legalVersion" tiene que ser un número entero, desde 1.');
if (NATIVE && !/^https:\/\//.test(SITE)) problems.push('Las apps necesitan la dirección https del sitio (app.config.json "site" o PUBLIC_URL).');
/* el identificador de la app: Google Play no deja cambiarlo después de la primera subida, y el de ahora es provisorio
   (senderoestudio.com es de otra persona). Para probar en el teléfono sirve; para la tienda, no. */
const PROVISIONAL_ID = 'com.senderoestudio.app';
if (NATIVE && RELEASE) {
  let appId = '';
  try { appId = JSON.parse(fs.readFileSync(path.join(ROOT, 'mobile', 'capacitor.config.json'), 'utf8')).appId || ''; } catch {}
  if (!appId || appId === PROVISIONAL_ID) problems.push(`El identificador de la app (${appId || 'sin definir'}) es provisorio: definilo antes de la primera subida a Google Play (PUBLICAR.md, paso 1).`);
}
if (problems.length) {
  if (RELEASE) { console.error('No se puede armar para publicar:\n- ' + problems.join('\n- ')); process.exit(1); }
  console.warn('Aviso (sirve para probar, no para publicar):\n- ' + problems.join('\n- '));
}

/* los archivos de la app */
const SCRIPTS = ['theme.js', 'plat.js', 'core.js', 'icons.js', 'hito.js', 'pyrun.js', 'planilla.js', 'views1.js', 'views2.js', 'app.js'];
/* Python para los ejercicios de código (Pyodide, de node_modules): se descarga recién la primera vez que hace falta */
const PYODIDE = ['pyodide.js', 'pyodide.asm.js', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json'];
const STYLES = ['styles.css', 'screens.css', 'hito.css'];
const DIRS = { fonts: /\.(woff2|txt)$/, fotos: /\.webp$/, marca: /\.(svg|png)$/, cursos: /\.json$/ };
const LEGAL = ['privacidad.html', 'terminos.html', 'licencias.html', 'borrar-cuenta.html', '404.html'];
/* las apps llevan su propia copia de las páginas legales y de los textos de las licencias */
const LEGAL_NATIVE = ['privacidad.html', 'terminos.html', 'licencias.html', 'borrar-cuenta.html'];

function walk(dir, re, base = dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(p, re, base));
    else if (re.test(e.name)) out.push(path.relative(base, p));
  }
  return out;
}

fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });
const written = [];
function put(rel, data) {
  const p = path.join(OUT, rel);
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, data);
  written.push(rel.split(path.sep).join('/'));
}
const read = rel => fs.readFileSync(path.join(ROOT, rel));

for (const f of [...SCRIPTS, ...STYLES, 'pyworker.js']) put(f, read(f));
const PYDIR = path.join(ROOT, 'node_modules', 'pyodide');
for (const f of PYODIDE) {
  if (!fs.existsSync(path.join(PYDIR, f))) { console.error(`Falta node_modules/pyodide/${f}: corré npm install.`); process.exit(1); }
  put(path.join('py', f), fs.readFileSync(path.join(PYDIR, f)));
}
for (const [dir, re] of Object.entries(DIRS)) {
  if (dir === 'fotos') continue;
  for (const f of walk(path.join(ROOT, dir), re)) put(path.join(dir, f), read(path.join(dir, f)));
}

/* el catálogo dice qué niveles están listos: cada archivo que nombra tiene que estar */
const cat = JSON.parse(read('cursos/catalogo.json'));
for (const k of cat.courses || []) for (const l of k.levels || []) if (l.file && !fs.existsSync(path.join(ROOT, l.file))) problems.push(`Falta ${l.file}`);

/* las fotos: solo las de las áreas del catálogo y los paisajes, que son las que la app puede mostrar.
   Las demás quedan en fotos/ para cuando lleguen esas áreas (antes de sumarlas, revisá que no muestren personas reconocibles ni marcas). */
const coreSrc = read('core.js').toString('utf8');
const photoBlock = (/const PHOTOS = \[([\s\S]*?)\]\.map\(/.exec(coreSrc) || [])[1] || '';
const PHOTO_NICHE = new Map([...photoBlock.matchAll(/\[\s*'([a-z0-9]+)',\s*'([a-z]+)'/g)].map(m => [m[1], m[2]]));
if (!PHOTO_NICHE.size) { console.error('No se pudo leer la lista de fotos de core.js'); process.exit(1); }
const areas = new Set([...(cat.areas || []).map(a => a.id), ...(cat.courses || []).map(k => k.area), 'paisaje']);
const photos = [...PHOTO_NICHE].filter(([, n]) => areas.has(n)).map(([id]) => id);
for (const k of cat.courses || []) {
  if (k.photo && !PHOTO_NICHE.has(k.photo)) problems.push(`Falta cursos/catalogo.json → la foto "${k.photo}" no está en core.js`);
  else if (k.photo && !photos.includes(k.photo)) photos.push(k.photo);
}
for (const id of photos) {
  for (const f of [`fotos/${id}.webp`, `fotos/m/${id}.webp`]) {
    if (!fs.existsSync(path.join(ROOT, f))) { console.error(`Falta ${f}`); process.exit(1); }
    put(f, read(f));
  }
}

if (NATIVE) {
  const cap = path.join(ROOT, 'mobile', 'node_modules', '@capacitor', 'core', 'dist', 'capacitor.js');
  if (!fs.existsSync(cap)) { console.error('Falta @capacitor/core: corré npm install en mobile/.'); process.exit(1); }
  put('capacitor.js', fs.readFileSync(cap));
  /* la versión de iOS sigue a package.json, como la de Android (que la lee en app/build.gradle): 1.2.3 → 1.2.3 (10203) */
  const pbx = path.join(ROOT, 'mobile', 'ios', 'App', 'App.xcodeproj', 'project.pbxproj');
  if (fs.existsSync(pbx)) {
    const [a, b, c] = pkg.version.split('.').map(Number);
    const src = fs.readFileSync(pbx, 'utf8');
    const next = src.replace(/MARKETING_VERSION = [^;]+;/g, `MARKETING_VERSION = ${pkg.version};`)
      .replace(/CURRENT_PROJECT_VERSION = [^;]+;/g, `CURRENT_PROJECT_VERSION = ${a * 10000 + b * 100 + c};`);
    if (next !== src) fs.writeFileSync(pbx, next);
  }
} else {
  put('manifest.webmanifest', JSON.stringify({
    name: 'Sendero: aprendé paso a paso',
    short_name: conf.name || 'Sendero',
    description: 'Cursos de lecciones cortas por niveles: Python, inglés para viajar y finanzas personales.',
    lang: 'es',
    start_url: '/',
    scope: '/',
    display: 'standalone',
    orientation: 'portrait',
    background_color: '#ffffff',
    theme_color: '#ffffff',
    icons: [
      { src: 'marca/web/icono-192.png', sizes: '192x192', type: 'image/png', purpose: 'any' },
      { src: 'marca/web/icono-512.png', sizes: '512x512', type: 'image/png', purpose: 'any' },
      { src: 'marca/web/icono-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' }
    ]
  }, null, 2));
}

/* las páginas legales, con los datos de app.config.json. Un bloque <!--si-aaip-->…<!--/si-aaip--> se deja solo
   si hay número de inscripción en el registro de bases de datos; <!--no-aaip-->…<!--/no-aaip-->, solo si no lo hay */
const AAIP = String(conf.aaip || '').trim();
const htmlEsc = v => String(v == null ? '' : v).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const fill = s => s
  .replace(/<!--si-aaip-->([\s\S]*?)<!--\/si-aaip-->/g, (_, b) => (AAIP ? b : ''))
  .replace(/<!--no-aaip-->([\s\S]*?)<!--\/no-aaip-->/g, (_, b) => (AAIP ? '' : b))
  .replaceAll('{{SITIO}}', htmlEsc(SITE)).replaceAll('{{CONTACTO}}', htmlEsc(conf.contact)).replaceAll('{{RESPONSABLE}}', htmlEsc(conf.owner))
  .replaceAll('{{CUIT}}', htmlEsc(conf.taxId)).replaceAll('{{DOMICILIO}}', htmlEsc(conf.address)).replaceAll('{{AAIP}}', htmlEsc(AAIP))
  .replaceAll('{{PAIS}}', htmlEsc(conf.country || '')).replaceAll('{{ACTUALIZADO}}', htmlEsc(conf.updated || '')).replaceAll('{{VERSION_LEGAL}}', String(LEGAL_V))
  .replaceAll('{{NOMBRE}}', htmlEsc(conf.name || 'Sendero'));
for (const f of NATIVE ? LEGAL_NATIVE : LEGAL) {
  const page = fill(read(path.join('legal', f)).toString('utf8'));
  const left = /\{\{[A-Z_]+\}\}/.exec(page);
  if (left) { console.error(`legal/${f}: quedó sin completar ${left[0]}`); process.exit(1); }
  put(f, page);
}
put('legal.css', read('legal/legal.css'));
for (const f of walk(path.join(ROOT, 'legal', 'licencias'), /\.txt$/)) put(path.join('licencias', f), read(path.join('legal', 'licencias', f)));

/* index.html: sin la descripción para Claude; con la configuración y, en la web, el manifiesto */
let html = read('index.html').toString('utf8');
html = html.replace(/\n?<meta name="claude:search"[^>]*>/, '');
const head = NATIVE
  ? '<meta name="color-scheme" content="light dark">'
  : ['<meta name="description" content="Aprendé paso a paso, unos minutos por día: cursos de Python, inglés para viajar y finanzas personales en lecciones cortas, con ejercicios y repaso.">',
     '<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">',
     '<meta name="theme-color" content="#0f1013" media="(prefers-color-scheme: dark)">',
     '<link rel="manifest" href="manifest.webmanifest">',
     '<meta property="og:title" content="Sendero: aprendé paso a paso">',
     '<meta property="og:description" content="Lecciones cortas, ejercicios y repaso. Python, inglés para viajar y finanzas personales.">',
     ...(SITE_OK ? [`<meta property="og:image" content="${SITE}/marca/web/compartir.png">`,
       '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">'] : []),
     '<meta name="twitter:card" content="summary_large_image">'].join('\n');
html = html.replace('<title>Sendero de estudio</title>', `<title>${NATIVE ? 'Sendero' : 'Sendero: aprendé paso a paso'}</title>\n${head}`);
const boot = (NATIVE ? '<script src="capacitor.js"></script>\n' : '') + '<script src="config.js"></script>\n<script src="plat.js"></script>';
if (!html.includes('<script src="plat.js"></script>')) { console.error('index.html no carga plat.js'); process.exit(1); }
html = html.replace('<script src="plat.js"></script>', boot);

/* un número de versión que cambia con cualquier archivo: el service worker lo usa para renovar su copia */
const hash = crypto.createHash('sha256');
for (const f of [...written].sort()) hash.update(f).update(fs.readFileSync(path.join(OUT, f)));
hash.update(html);
const build = hash.digest('hex').slice(0, 10);
const config = {
  own: true,
  api: NATIVE && SITE_OK ? SITE : '',
  site: NATIVE && SITE_OK ? SITE : '',
  version: pkg.version,
  legal: LEGAL_V,
  /* para pedir ayuda si no llega el correo de recuperación */
  contact: conf.contact && !/PENDIENTE/i.test(conf.contact) ? conf.contact : '',
  photos: [...photos].sort(),
  build,
  sw: !NATIVE
};
put('config.js', `/* lo arma scripts/build.js */\nwindow.SENDERO_CONFIG = ${JSON.stringify(config)};\n`);
put('index.html', html);

if (!NATIVE) {
  /* lo que el service worker guarda al instalarse; las fotos se guardan a medida que se ven */
  const core = ['./', ...written.filter(f => !/^fotos\//.test(f) && !/^py\//.test(f) && !/\.txt$/.test(f) && !LEGAL.includes(f) && f !== 'legal.css' && !/^licencias\//.test(f) && f !== 'marca/web/compartir.png')].filter(f => f !== 'index.html').concat('index.html');
  const sw = `/* lo arma scripts/build.js: la app abre sin conexión una vez que se visitó */
const V = 'sendero-${build}';
/* Python se guarda aparte la primera vez que se usa y sobrevive a las versiones nuevas de la app */
const PY = 'py-${require(path.join(ROOT, 'node_modules', 'pyodide', 'package.json')).version}';
const CORE = ${JSON.stringify(core)};
self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(CORE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => (k.startsWith('sendero-') && k !== V) || (k.startsWith('py-') && k !== PY)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request; const u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname === '/healthz') return;
  if (r.mode === 'navigate') {
    if (u.pathname !== '/' && u.pathname !== '/index.html') return;
    e.respondWith(caches.match('index.html').then(m => m || fetch(r)));
    return;
  }
  if (u.pathname.startsWith('/py/')) {
    e.respondWith(caches.open(PY).then(c => c.match(r, { ignoreSearch: true }).then(m => m || fetch(r).then(res => { if (res.ok) c.put(r, res.clone()); return res; }))));
    return;
  }
  e.respondWith(caches.match(r, { ignoreSearch: true }).then(m => m || fetch(r).then(res => {
    if (res.ok && u.pathname.startsWith('/fotos/')) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); }
    return res;
  })));
});
`;
  put('sw.js', sw);
  /* las versiones comprimidas de cada texto */
  let packed = 0;
  for (const f of written) {
    if (!/\.(html|js|css|json|svg|webmanifest|txt|wasm)$/.test(f)) continue;
    const p = path.join(OUT, f); const buf = fs.readFileSync(p);
    if (buf.length < 1024) continue;
    fs.writeFileSync(p + '.br', zlib.brotliCompressSync(buf, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 11 } }));
    fs.writeFileSync(p + '.gz', zlib.gzipSync(buf, { level: 9 }));
    packed++;
  }
  console.log(`comprimidos: ${packed}`);
}

if (problems.some(p => /^Falta cursos/.test(p))) { console.error(problems.join('\n')); process.exit(1); }
const size = written.reduce((a, f) => a + fs.statSync(path.join(OUT, f)).size, 0);
console.log(`${NATIVE ? 'apps' : 'web'}: ${written.length} archivos, ${(size / 1048576).toFixed(1)} MB, versión ${pkg.version} (${build}) → ${path.relative(ROOT, OUT)}`);
