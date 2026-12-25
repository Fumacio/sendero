#!/usr/bin/env node
'use strict';
/* Las imágenes para las tiendas, sacadas de la app de verdad (dist/web):
     node scripts/build.js && node scripts/capturas.js
   Hace cuatro días de lecciones de Python como invitado (con el reloj del navegador adelantado un día por vez,
   así la semana y la racha son reales), saca seis pantallas y las enmarca con un título:
     tiendas/imagenes/play-1..6.png      1080 x 1920, capturas para Google Play
     tiendas/imagenes/iphone-1..6.png    1290 x 2796, capturas para el App Store (iPhone de 6,9 pulgadas)
     tiendas/imagenes/play-destacada.png 1024 x 500, la imagen destacada de Google Play
     marca/web/compartir.png             1200 x 630, la que se ve al compartir el sitio
   Usa Playwright (Chromium) y Python con Pillow, que les saca la transparencia (las tiendas no la aceptan). */
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const { spawnSync } = require('node:child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const WEB = path.join(ROOT, 'dist', 'web');
const OUT = path.join(ROOT, 'tiendas', 'imagenes');
if (!fs.existsSync(path.join(WEB, 'index.html'))) { console.error('Falta dist/web: corré antes node scripts/build.js'); process.exit(1); }
fs.mkdirSync(OUT, { recursive: true });

/* cada tienda: tamaño final, ancho y altura del teléfono dentro del marco, y tamaño del título */
const TARGETS = {
  play: { W: 1080, H: 1920, IW: 856, PT: 420, B: 12, R: 60, FS: 70 },
  iphone: { W: 1290, H: 2796, IW: 1040, PT: 560, B: 14, R: 76, FS: 86 }
};
for (const t of Object.values(TARGETS)) t.VH = Math.round(390 * (t.H - t.PT - t.B) / t.IW);

const SHOTS = [
  ['inicio', 'Unos minutos por día, a tu ritmo'],
  ['tarjeta', 'Explicaciones cortas, con ejemplos claros'],
  ['ejercicio', 'Practicá y sabé al instante si vas bien'],
  ['final', 'Hito festeja cada paso con vos'],
  ['sendero', 'Un camino claro, lección por lección'],
  ['catalogo', 'Python, inglés para viajar y finanzas personales']
];
const DAYS = ['2027-03-01', '2027-03-02', '2027-03-03', '2027-03-04'];
const at = d => new Date(`${d}T09:12:00-03:00`);

/* ---------- dist/web, servido para el navegador ---------- */
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json', '.txt': 'text/plain' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (p.endsWith('/')) p += 'index.html';
  const f = path.join(WEB, path.normalize(p).replace(/^(\.\.[/\\])+/, ''));
  if (!f.startsWith(WEB) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.statusCode = 404; res.end(); return; }
  res.setHeader('Content-Type', TYPES[path.extname(f)] || 'application/octet-stream');
  fs.createReadStream(f).pipe(res);
});

/* ---------- las lecciones, contestadas como lo haría una persona ---------- */
const CAT = JSON.parse(fs.readFileSync(path.join(ROOT, 'cursos', 'catalogo.json'), 'utf8'));
const PYK = CAT.courses.find(k => k.id === 'python');
const PY = { lessons: JSON.parse(fs.readFileSync(path.join(ROOT, PYK.levels[0].file), 'utf8')), sessions: PYK.levels[0].units.flatMap(u => u.sessions) };
const strip = s => String(s || '').replace(/`/g, '').trim();

async function waitStep(page, st) {
  await page.waitForFunction(({ q, title, type }) => {
    const tx = s => { const d = document.createElement('div'); d.innerHTML = window.SD.inline(s); return d.textContent.trim(); };
    if (type === 'learn') { const h = document.querySelector('.lsn .lcard h1'); return !!h && h.textContent.trim() === tx(title); }
    const qq = document.querySelector('.lsn .qq'); if (!qq || qq.textContent.trim() !== tx(q)) return false;
    return !document.querySelector('.fb.ok, .fb.no');
  }, { q: st.q || '', title: st.title || '', type: st.type }, { timeout: 15000 });
}
async function answer(page, st) {
  if (st.type === 'choice') {
    const opts = await page.$$eval('.qo span', els => els.map(e => e.textContent.trim()));
    const k = opts.indexOf(strip(st.options[st.answer]));
    if (k < 0) throw new Error('no está la opción: ' + st.options[st.answer]);
    await page.locator('.qo').nth(k).click();
  } else if (st.type === 'tf') {
    await page.click(`[data-act=lpick][data-k="${st.answer ? 1 : 0}"]`);
  } else if (st.type === 'fill') {
    for (const bl of st.blanks) {
      const toks = await page.$$eval('.toks .tok', els => els.map(e => (e.tagName === 'BUTTON' ? e.textContent : null)));
      await page.locator('.toks .tok').nth(toks.indexOf(bl)).click();
    }
  } else if (st.type === 'order') {
    for (const it of st.items) {
      const rows = await page.$$eval('.opool .orow', els => els.map(e => (e.tagName === 'BUTTON' ? e.textContent : null)));
      await page.locator('.opool .orow').nth(rows.findIndex(t => t != null && t.trim() === strip(it))).click();
    }
  } else if (st.type === 'match') {
    for (const [a, b] of st.pairs) {
      const L = await page.$$eval('.mcol:nth-child(1) .mi', els => els.map(e => e.textContent.trim()));
      const R = await page.$$eval('.mcol:nth-child(2) .mi', els => els.map(e => e.textContent.trim()));
      await page.locator('.mcol:nth-child(1) .mi').nth(L.indexOf(strip(a))).click();
      await page.locator('.mcol:nth-child(2) .mi').nth(R.indexOf(strip(b))).click();
    }
  }
  if (st.type !== 'match') await page.click('.fb [data-act=lcheck]');
  await page.waitForSelector('.fb.ok');
}
async function goTab(page, tab) {
  await page.waitForSelector('.tabs');
  await page.click(`.tabs [data-act=tab][data-v=${tab}]`);
  await page.waitForTimeout(300);
}
/* una lección entera; at(i, fase) puede sacar una captura antes de contestar un paso o después */
async function lesson(page, i, hook = async () => {}) {
  await goTab(page, 'course');
  await page.click(`[data-act=node][data-sid="${PY.sessions[i].id}"]`);
  await page.waitForSelector('.sheet [data-act=open], .lsn');
  const open = await page.$('.sheet [data-act=open]'); if (open) await open.click();
  const les = PY.lessons.find(l => l.id === PY.sessions[i].id);
  for (const [j, st] of les.steps.entries()) {
    await waitStep(page, st);
    await hook(j, st, 'antes');
    if (st.type !== 'learn') { await answer(page, st); await hook(j, st, 'después'); }
    await page.click('.fb [data-act=lnext]');
  }
  await page.waitForSelector('.lend', { timeout: 15000 });
  await hook(-1, null, 'final');
  await page.locator('[data-act=back]').first().click();
  await page.waitForSelector('.tabs');
}
/* Inicio sin avisos encima, para la foto */
async function calm(page) {
  for (let n = 0; n < 4; n++) {
    const x = await page.$('.note [data-act=acctlater], .note [data-act=noticex]');
    if (!x) break;
    await x.click(); await page.waitForTimeout(250);
  }
  await page.waitForFunction(() => !document.querySelector('.toast'), null, { timeout: 8000 }).catch(() => {});
}

const raw = {};
async function snap(page, name, settle = 500) {
  await page.waitForTimeout(settle);
  for (const [t, T] of Object.entries(TARGETS)) {
    await page.setViewportSize({ width: 390, height: T.VH });
    await page.waitForTimeout(450);
    raw[`${name}-${t}`] = await page.screenshot({ type: 'png' });
  }
  console.log('captura:', name);
}

/* ---------- los marcos ---------- */
const FONTS = `@font-face{font-family:Figtree;font-weight:400 800;src:url(/fonts/figtree-latin.woff2) format("woff2")}
@font-face{font-family:Figtree;font-weight:400 800;src:url(/fonts/figtree-latin-ext.woff2) format("woff2");unicode-range:U+0100-02BA,U+1E00-1EFF}`;
const frame = (T, caption, png) => `<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>${FONTS}
html,body{margin:0;width:${T.W}px;height:${T.H}px;overflow:hidden}
body{position:relative;background:linear-gradient(180deg,#fff3ec 0%,#fde3d6 100%);font-family:Figtree,sans-serif;color:#16181d}
.cap{position:absolute;left:${Math.round(T.W * 0.09)}px;right:${Math.round(T.W * 0.09)}px;top:${Math.round(T.PT * 0.2)}px;height:${Math.round(T.PT * 0.62)}px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:${T.FS}px;line-height:1.1;letter-spacing:-.015em;text-wrap:balance}
.ph{position:absolute;left:${(T.W - T.IW) / 2 - T.B}px;top:${T.PT}px;width:${T.IW}px;border:${T.B}px solid #16181d;border-bottom:0;border-radius:${T.R}px ${T.R}px 0 0;overflow:hidden;background:#fff;box-shadow:0 40px 90px rgba(160,70,30,.22)}
.ph img{display:block;width:100%}
</style></head><body><div class="cap">${caption}</div><div class="ph"><img src="data:image/png;base64,${png.toString('base64')}"></div></body></html>`;

const SVG = fs.readFileSync(path.join(ROOT, 'marca', 'sendero-icono.svg'), 'utf8').replace(/<title>[^<]*<\/title>/, '');
/* la imagen destacada y la de compartir: el logo, la frase y Hito saludando sobre las montañas de la app */
const banner = (W, H) => {
  const k = H / 500;
  return `<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>${FONTS}
html,body{margin:0;width:${W}px;height:${H}px;overflow:hidden}
body{position:relative;background:linear-gradient(180deg,#ffffff 0%,#fff3ec 55%,#fde3d6 100%);font-family:Figtree,sans-serif;color:#16181d}
.mt{position:absolute;left:0;bottom:0;width:100%;height:${Math.round(210 * k)}px}
.tx{position:absolute;left:${Math.round(W * 0.07)}px;top:0;bottom:${Math.round(40 * k)}px;width:${Math.round(W * 0.56)}px;display:flex;flex-direction:column;justify-content:center;gap:${Math.round(16 * k)}px}
.lg{display:flex;align-items:center;gap:${Math.round(20 * k)}px}
.lg svg{width:${Math.round(92 * k)}px;height:${Math.round(92 * k)}px}
.lg b{font-size:${Math.round(84 * k)}px;font-weight:800;letter-spacing:-.02em}
.tg{font-size:${Math.round(38 * k)}px;font-weight:700;line-height:1.15;letter-spacing:-.01em;margin:0}
.cs{font-size:${Math.round(22 * k)}px;font-weight:600;color:#575b63;margin:0}
.ht{position:absolute;right:${Math.round(W * 0.07)}px;bottom:${Math.round(58 * k)}px;height:${Math.round(370 * k)}px}
</style></head><body>
<svg class="mt" viewBox="0 0 1000 210" preserveAspectRatio="none" aria-hidden="true">
<path d="M0 120 L140 60 L260 110 L400 40 L540 105 L680 55 L820 100 L1000 45 L1000 210 L0 210Z" fill="#fbe6dc"/>
<path d="M0 160 L180 100 L330 150 L470 95 L640 150 L800 110 L1000 150 L1000 210 L0 210Z" fill="#f7dbcd"/>
<path d="M0 190 L250 150 L520 185 L760 155 L1000 185 L1000 210 L0 210Z" fill="#f1cdbd"/>
</svg>
<div class="tx"><div class="lg">${SVG}<b>Sendero</b></div><p class="tg">Aprendé paso a paso, unos minutos por día</p><p class="cs">Python · Inglés para viajar · Finanzas personales</p></div>
<img class="ht" id="hito" alt="">
<script src="/hito.js"></script><script>document.getElementById('hito').src = HITO.pose('saluda', { stones: 3 }).src;</script>
</body></html>`;
};

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  const errors = [];
  try {
    const ctx = await browser.newContext({ viewport: { width: 390, height: TARGETS.iphone.VH }, deviceScaleFactor: 3, locale: 'es-AR', timezoneId: 'America/Argentina/Buenos_Aires', colorScheme: 'light', serviceWorkers: 'block' });
    await ctx.clock.install({ time: at(DAYS[0]) });
    const page = await ctx.newPage();
    page.on('pageerror', e => errors.push(e.message));

    /* día 1: el curso, el nombre y la primera lección */
    await page.goto(base + '/');
    await page.click('[data-act=start]'); await page.waitForSelector('.copt');
    await page.click('[data-act=area][data-v=prog]'); await page.waitForTimeout(150);
    await page.click('#createbtn'); await page.waitForSelector(`[data-act=node][data-sid="${PY.sessions[0].id}"]`);
    await goTab(page, 'profile');
    await page.click('[data-act=nickedit]'); await page.fill('#nickq', 'Sofía'); await page.click('form[data-act=nick] button[type=submit]');
    await page.waitForTimeout(300);
    await lesson(page, 0);
    /* días 2 y 3 */
    for (const d of [1, 2]) {
      await page.clock.setSystemTime(at(DAYS[d]));
      await page.reload(); await page.waitForSelector('.tabs');
      await lesson(page, d);
    }
    /* día 4: la lección con las capturas */
    await page.clock.setSystemTime(at(DAYS[3]));
    await page.reload(); await page.waitForSelector('.tabs');
    await lesson(page, 3, async (j, st, phase) => {
      if (j === 0 && phase === 'antes') await snap(page, 'tarjeta');
      if (j === 1 && phase === 'después') await snap(page, 'ejercicio');
      if (phase === 'final') await snap(page, 'final', 1600);
    });
    await goTab(page, 'home'); await calm(page);
    await page.evaluate(() => window.scrollTo(0, 0));
    await snap(page, 'inicio', 1200);
    await goTab(page, 'course'); await calm(page);
    await snap(page, 'sendero', 900);
    await goTab(page, 'home');
    await page.locator('[data-act=new]:visible').first().click();
    await page.waitForSelector('.copt');
    await page.click('[data-act=area][data-v=idiomas]'); await page.waitForTimeout(200);
    await page.evaluate(() => window.scrollTo(0, 0));
    await snap(page, 'catalogo', 900);
    await ctx.close();

    /* los marcos */
    const fctx = await browser.newContext({ deviceScaleFactor: 1 });
    const fp = await fctx.newPage();
    const files = [];
    const render = async (html, W, H, file) => {
      await fp.route(base + '/__marco', r => r.fulfill({ contentType: 'text/html; charset=utf-8', body: html }));
      await fp.setViewportSize({ width: W, height: H });
      await fp.goto(base + '/__marco');
      await fp.evaluate(() => document.fonts.ready);
      await fp.waitForFunction(() => [...document.images].every(i => i.complete && i.naturalWidth > 0));
      await fp.waitForTimeout(150);
      await fp.screenshot({ path: file });
      await fp.unroute(base + '/__marco');
      files.push(file);
    };
    for (const [t, T] of Object.entries(TARGETS)) {
      for (const [n, [name, caption]] of SHOTS.entries()) await render(frame(T, caption, raw[`${name}-${t}`]), T.W, T.H, path.join(OUT, `${t}-${n + 1}.png`));
    }
    await render(banner(1024, 500), 1024, 500, path.join(OUT, 'play-destacada.png'));
    await render(banner(1200, 630), 1200, 630, path.join(ROOT, 'marca', 'web', 'compartir.png'));
    await fctx.close();

    /* sin transparencia */
    const py = 'import sys\nfrom PIL import Image\nfor f in sys.argv[1:]:\n    im = Image.open(f)\n    if im.mode != "RGB":\n        bg = Image.new("RGB", im.size, (255, 255, 255))\n        bg.paste(im, mask=im.getchannel("A") if "A" in im.getbands() else None)\n        bg.save(f, optimize=True)\n    print(f.split("/")[-1], im.size)';
    const r = spawnSync('python3', ['-c', py, ...files], { stdio: 'inherit' });
    if (r.status !== 0) throw new Error('Pillow no pudo guardar las imágenes');
    if (errors.length) throw new Error('errores en la app:\n' + errors.join('\n'));
  } finally {
    await browser.close();
    server.close();
  }
})().catch(e => { console.error(e); process.exit(1); });
