'use strict';
/* Límites de pedidos en memoria, por ventana de tiempo. Alcanza con una sola instancia del servidor;
   los límites por correo, que importan más, viven en la base. */

function limiter() {
  const hits = new Map();
  /* true si el pedido entra; si no, cuántos segundos faltan */
  function take(key, max, windowMs) {
    const now = Date.now();
    let h = hits.get(key);
    if (!h || now - h.start >= windowMs) { h = { start: now, n: 0, windowMs }; hits.set(key, h); }
    if (h.n >= max) return { ok: false, retryAfter: Math.max(1, Math.ceil((h.start + windowMs - now) / 1000)) };
    h.n++;
    return { ok: true };
  }
  const timer = setInterval(() => {
    const now = Date.now();
    for (const [k, h] of hits) if (now - h.start >= h.windowMs) hits.delete(k);
  }, 60000);
  timer.unref();
  return { take, clear: () => hits.clear(), stop: () => clearInterval(timer) };
}

module.exports = { limiter };
