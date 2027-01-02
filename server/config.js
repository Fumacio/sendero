'use strict';
/* La configuración sale de variables de entorno (en Render se cargan en Environment).
   En producción faltar algo importante es un error al arrancar, no una sorpresa más tarde. */
const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');

/* la versión vigente de los términos y de la política de privacidad: la misma que lleva la app (app.config.json) */
function legalVersion() {
  try { const v = JSON.parse(fs.readFileSync(path.join(ROOT, 'app.config.json'), 'utf8')).legalVersion; return Number.isInteger(v) && v > 0 ? v : 0; } catch { return 0; }
}

/* orígenes de las apps de Android e iOS hechas con Capacitor */
const APP_ORIGINS = ['capacitor://localhost', 'https://localhost', 'http://localhost'];

function list(v) {
  return String(v || '').split(',').map(s => s.trim()).filter(Boolean);
}

/* REVIEW_LOGIN=correo:contraseña (de 6 a 128 caracteres, sin espacios; mejor una larga). code es esa contraseña */
function review(v) {
  const m = /^\s*([^\s:@]+@[^\s:@]+\.[^\s:@]+):(\S{6,128})\s*$/.exec(String(v || ''));
  return m ? { email: m[1].toLowerCase(), code: m[2] } : null;
}

function load(env = process.env) {
  const prod = env.NODE_ENV === 'production';
  /* en Render, si no se define PUBLIC_URL, se usa la dirección que Render le da al servicio */
  const publicUrl = String(env.PUBLIC_URL || env.RENDER_EXTERNAL_URL || '').replace(/\/+$/, '');
  const mail = String(env.MAIL_PROVIDER || (env.RESEND_API_KEY ? 'resend' : prod ? 'none' : 'log')).toLowerCase();
  const cfg = {
    prod,
    port: Number(env.PORT) || 8080,
    host: env.HOST || '0.0.0.0',
    databaseUrl: env.DATABASE_URL || '',
    secret: env.SESSION_SECRET || '',
    publicUrl,
    staticDir: path.resolve(ROOT, env.STATIC_DIR || 'dist/web'),
    trustProxy: env.TRUST_PROXY ? env.TRUST_PROXY === '1' || env.TRUST_PROXY === 'true' : prod,
    origins: [...new Set([publicUrl, ...APP_ORIGINS, ...list(env.APP_ORIGINS)].filter(Boolean))],
    mail: {
      provider: mail,
      resendKey: env.RESEND_API_KEY || '',
      from: env.MAIL_FROM || '',
      dir: env.MAIL_DIR ? path.resolve(env.MAIL_DIR) : ''
    },
    /* una cuenta para quienes revisan la app en Google Play y en el App Store: entra con una contraseña fija.
       REVIEW_LOGIN=correo:contraseña; sin la variable, no existe */
    review: review(env.REVIEW_LOGIN),
    /* Entrar con Google: GOOGLE_CLIENT_IDS, los identificadores de cliente de OAuth de Google separados por comas.
       El primero es el cliente web: lo usan la web y la app de Android. Sin la variable, el botón no aparece */
    google: { clientIds: list(env.GOOGLE_CLIENT_IDS) },
    /* NOINDEX=1 mientras el sitio está en prueba: los buscadores no lo muestran (las páginas legales tienen el domicilio del responsable) */
    noindex: /^(1|true)$/i.test(String(env.NOINDEX || '')),
    /* para crear una cuenta hay que aceptar esta versión de los términos (o una más nueva) */
    legalVersion: Number(env.LEGAL_VERSION) || legalVersion(),
    /* duración de una sesión sin usar la app; cada uso la renueva */
    sessionDays: Number(env.SESSION_DAYS) || 180,
    /* límite de datos por persona */
    maxValueBytes: 400 * 1024,
    maxUserBytes: 8 * 1024 * 1024
  };

  const problems = [];
  if (!cfg.databaseUrl) problems.push('Falta DATABASE_URL (la dirección de la base de datos de Neon).');
  if (prod && cfg.secret.length < 32) problems.push('SESSION_SECRET tiene que tener al menos 32 caracteres.');
  if (!prod && !cfg.secret) cfg.secret = 'desarrollo-solamente-no-usar-en-produccion-0000';
  if (prod && !cfg.publicUrl) problems.push('Falta PUBLIC_URL (por ejemplo https://tu-dominio.com).');
  if (!['resend', 'log', 'file', 'none'].includes(mail)) problems.push('MAIL_PROVIDER tiene que ser resend, log, file o none.');
  if (prod && (mail === 'log' || mail === 'file')) problems.push('En producción el correo no puede ir al registro ni a archivos: usá MAIL_PROVIDER=resend.');
  if (mail === 'resend' && (!cfg.mail.resendKey || !cfg.mail.from)) problems.push('Para enviar correos con Resend faltan RESEND_API_KEY y MAIL_FROM.');
  if (mail === 'file' && !cfg.mail.dir) problems.push('MAIL_PROVIDER=file necesita MAIL_DIR.');
  if (!Number.isInteger(cfg.legalVersion) || cfg.legalVersion < 1) problems.push('Falta legalVersion en app.config.json (la versión de los términos, desde 1).');
  const { CLIENT_ID } = require('./google');
  const badIds = cfg.google.clientIds.filter(id => !CLIENT_ID.test(id));
  if (badIds.length) problems.push(`GOOGLE_CLIENT_IDS tiene identificadores que no son de Google: ${badIds.join(', ')}. Cada uno termina en .apps.googleusercontent.com.`);
  if (env.REVIEW_LOGIN && !cfg.review) problems.push('REVIEW_LOGIN tiene que ser correo:contraseña, con una contraseña de 6 a 128 caracteres sin espacios (por ejemplo revision@tu-dominio.com:Cumbre-4182).');
  cfg.problems = problems;
  return cfg;
}

module.exports = { load, ROOT, APP_ORIGINS };
