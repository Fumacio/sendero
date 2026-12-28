'use strict';
/* El correo con el código para elegir una contraseña nueva. En producción sale por Resend; para probar, al registro o a archivos. */
const fs = require('node:fs');
const path = require('node:path');

const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

/* site: la dirección del sitio; con ella, el correo lleva los enlaces a los términos y a la política de privacidad */
function codeMail(code, minutes, site = '') {
  const spaced = code.slice(0, 3) + ' ' + code.slice(3);
  const subject = `${code} es tu código de Sendero`;
  const web = /^https?:\/\/[^\s"'<>]+$/.test(site) ? site.replace(/\/+$/, '') : '';
  const text = [
    'Hola.',
    '',
    `Tu código para elegir una contraseña nueva en Sendero es: ${spaced}`,
    '',
    `Vence en ${minutes} minutos. Si no lo pediste vos, ignorá este correo: tu contraseña no cambia y sin el código nadie puede cambiarla.`,
    ...(web ? ['', `Términos y condiciones: ${web}/terminos`, `Política de privacidad: ${web}/privacidad`] : []),
    '',
    'Sendero'
  ].join('\n');
  const html = `<!DOCTYPE html><html lang="es"><body style="margin:0;padding:24px;background:#f6f1e9;font-family:Helvetica,Arial,sans-serif;color:#1f2328">
<table role="presentation" width="100%" cellspacing="0" cellpadding="0"><tr><td align="center">
<table role="presentation" width="100%" style="max-width:480px;background:#ffffff;border-radius:16px;padding:28px" cellspacing="0" cellpadding="0"><tr><td>
<p style="margin:0 0 6px;font-size:15px;color:#5b6168">Sendero</p>
<h1 style="margin:0 0 18px;font-size:22px;line-height:1.3">Tu código para elegir una contraseña nueva</h1>
<p style="margin:0 0 22px;font-size:34px;letter-spacing:6px;font-weight:700;color:#b13a12">${esc(spaced)}</p>
<p style="margin:0 0 12px;font-size:15px;line-height:1.5">Escribilo en la app, junto con tu contraseña nueva. Vence en ${esc(minutes)} minutos.</p>
<p style="margin:0;font-size:14px;line-height:1.5;color:#5b6168">Si no lo pediste vos, ignorá este correo: tu contraseña no cambia y sin el código nadie puede cambiarla.</p>${web ? `
<p style="margin:18px 0 0;font-size:13px;line-height:1.5;color:#5b6168"><a href="${esc(web)}/terminos" style="color:#5b6168">Términos y condiciones</a> · <a href="${esc(web)}/privacidad" style="color:#5b6168">Política de privacidad</a></p>` : ''}
</td></tr></table></td></tr></table></body></html>`;
  return { subject, text, html };
}

function mailer(cfg) {
  const m = cfg.mail;
  const ready = m.provider === 'resend' || m.provider === 'log' || m.provider === 'file';
  async function send(to, msg) {
    if (m.provider === 'resend') {
      const ctrl = new AbortController();
      const timer = setTimeout(() => ctrl.abort(), 15000);
      try {
        const r = await fetch('https://api.resend.com/emails', {
          method: 'POST',
          headers: { Authorization: `Bearer ${m.resendKey}`, 'Content-Type': 'application/json' },
          body: JSON.stringify({ from: m.from, to: [to], subject: msg.subject, text: msg.text, html: msg.html }),
          signal: ctrl.signal
        });
        if (!r.ok) {
          /* sin direcciones de correo en los registros del servidor */
          let detail = ''; try { detail = (await r.text()).slice(0, 300).replace(/[^\s"'<>,;:]+@[^\s"'<>,;:]+/g, '[correo]'); } catch {}
          throw new Error(`Resend respondió ${r.status} ${detail}`);
        }
      } finally { clearTimeout(timer); }
      return;
    }
    if (m.provider === 'file') {
      fs.mkdirSync(m.dir, { recursive: true });
      const name = `${Date.now()}-${Math.random().toString(36).slice(2, 8)}.json`;
      fs.writeFileSync(path.join(m.dir, name), JSON.stringify({ to, ...msg }));
      return;
    }
    if (m.provider === 'log') {
      /* solo en desarrollo: config.js no deja usarlo en producción */
      console.log(`[correo] ${msg.subject}`);
      return;
    }
    throw new Error('El correo no está configurado.');
  }
  return { ready, send };
}

module.exports = { mailer, codeMail };
