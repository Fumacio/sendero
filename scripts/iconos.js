#!/usr/bin/env node
'use strict';
/* Dibuja los íconos de la web y de las apps a partir de marca/sendero-icono.svg.
   Solo hace falta correrlo de nuevo si cambia el logo. Usa Playwright (Chromium) y Python con Pillow:
     node scripts/iconos.js
   Escribe marca/web/*.png, mobile/assets/*.png (de ahí salen los íconos y las pantallas de inicio de las apps
   con `npx capacitor-assets generate`) y, si ya existe mobile/android, el ícono de las notificaciones. */
const fs = require('node:fs');
const path = require('node:path');
const { spawnSync } = require('node:child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const SRC = fs.readFileSync(path.join(ROOT, 'marca', 'sendero-icono.svg'), 'utf8');
const SQUIRCLE = SRC.match(/<path d="(M64[^"]+)"/)[1];
const ORANGE = '#F2542D';
const LINE = 'd="M16.5 46H38.5A7.5 7.5 0 0 0 38.5 31H25.5A7.5 7.5 0 0 1 25.5 16H47.5" fill="none" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"';

/* el sendero blanco con la piedra; k lo achica alrededor de su centro (32, 31) */
function glyph(k, mono) {
  const inner = mono
    ? `<mask id="h" maskUnits="userSpaceOnUse" x="0" y="0" width="64" height="64"><rect width="64" height="64" fill="#fff"/><circle cx="32" cy="31" r="2.7" fill="#000"/></mask><g mask="url(#h)"><path ${LINE} stroke="#fff"/><circle cx="32" cy="31" r="6.6" fill="#fff"/></g>`
    : `<path ${LINE} stroke="#fff"/><circle cx="32" cy="31" r="6.6" fill="#fff"/><circle cx="32" cy="31" r="2.7" fill="${ORANGE}"/>`;
  return `<g transform="translate(32 31) scale(${k}) translate(-32 -31)">${inner}</g>`;
}
const svg = (body, { box = 64 } = {}) => `<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" viewBox="0 0 ${box} ${box}">${body}</svg>`;
const squircle = `<path d="${SQUIRCLE}" fill="${ORANGE}"/>`;
const square = `<rect width="64" height="64" fill="${ORANGE}"/>`;

/* pantalla de inicio: el ícono redondeado chico en el centro, sobre el fondo de la app */
const splash = bg => svg(`<rect width="640" height="640" fill="${bg}"/><g transform="translate(260 260) scale(1.875)">${squircle}${glyph(1)}</g>`, { box: 640 });

const JOBS = [
  ['marca/web/icono-192.png', 192, svg(squircle + glyph(1)), { alpha: true }],
  ['marca/web/icono-512.png', 512, svg(squircle + glyph(1)), { alpha: true }],
  /* "maskable": el sistema lo recorta en círculo o en gota, así que el dibujo queda dentro del 80 % central */
  ['marca/web/icono-maskable-512.png', 512, svg(square + glyph(0.84)), { alpha: false }],
  /* App Store y la base del ícono de iOS: cuadrado lleno y sin transparencia; iOS redondea las esquinas */
  ['mobile/assets/icon-only.png', 1024, svg(square + glyph(1)), { alpha: false }],
  /* ícono adaptable de Android: capacitor-assets ya lo achica al 66 % central (la zona segura), así que va a tamaño normal */
  ['mobile/assets/icon-foreground.png', 1024, svg(glyph(1)), { alpha: true }],
  ['mobile/assets/icon-background.png', 1024, svg(square), { alpha: false }],
  ['mobile/assets/splash.png', 2732, splash('#FFFFFF'), { alpha: false }],
  ['mobile/assets/splash-dark.png', 2732, splash('#0F1013'), { alpha: false }],
  /* ficha de Google Play: 512 × 512 */
  ['tiendas/imagenes/play-icono-512.png', 512, svg(square + glyph(1)), { alpha: false }]
];

/* ícono de las notificaciones de Android: blanco sobre transparente, 24 dp con 2 dp de margen */
const RES = path.join(ROOT, 'mobile', 'android', 'app', 'src', 'main', 'res');
if (fs.existsSync(RES)) {
  for (const [dpi, px] of [['mdpi', 24], ['hdpi', 36], ['xhdpi', 48], ['xxhdpi', 72], ['xxxhdpi', 96]]) {
    JOBS.push([path.relative(ROOT, path.join(RES, `drawable-${dpi}`, 'ic_stat_sendero.png')), px, svg(glyph(1.4, true)), { alpha: true }]);
  }
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  const flat = [];
  for (const [rel, size, body, opt] of JOBS) {
    await page.setViewportSize({ width: size, height: size });
    await page.setContent(`<!DOCTYPE html><html><body style="margin:0;background:transparent;width:${size}px;height:${size}px">${body}</body></html>`);
    const out = path.join(ROOT, rel);
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await page.screenshot({ path: out, omitBackground: !!opt.alpha, clip: { x: 0, y: 0, width: size, height: size } });
    if (!opt.alpha) flat.push(out);
    console.log(`${rel} (${size})`);
  }
  await browser.close();
  /* sin canal alfa donde las tiendas no lo aceptan */
  const py = 'import sys\nfrom PIL import Image\nfor p in sys.argv[1:]:\n    Image.open(p).convert("RGB").save(p, optimize=True)\n';
  const r = spawnSync('python3', ['-c', py, ...flat], { stdio: 'inherit' });
  if (r.status !== 0) process.exit(1);
})().catch(e => { console.error(e); process.exit(1); });
