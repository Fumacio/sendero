'use strict';
/* Sincronizar: el dispositivo manda lo que cambió y recibe lo que cambió en otros.
   Cada clave guarda la hora en que se escribió en el dispositivo; si dos chocan, gana la más reciente. */
const { HttpError } = require('./http');
const { tx } = require('./db');

const KEY = /^[A-Za-z0-9][A-Za-z0-9_:.\-/]{0,127}$/;
const MAX_CHANGES = 300;

function sync(ctx) {
  const { pool, cfg } = ctx;

  function clean(body) {
    const since = Number.isSafeInteger(body.since) && body.since >= 0 ? body.since : 0;
    const raw = body.changes == null ? [] : body.changes;
    if (!Array.isArray(raw)) throw new HttpError(400, 'changes', 'Los cambios tienen que venir en una lista.');
    if (raw.length > MAX_CHANGES) throw new HttpError(413, 'too_many', 'Son demasiados cambios juntos.');
    const now = Date.now();
    const seen = new Map();
    for (const ch of raw) {
      if (!ch || typeof ch !== 'object' || !KEY.test(String(ch.k))) throw new HttpError(400, 'key', 'Hay una clave que no es válida.');
      const del = ch.d === true;
      const json = del ? null : JSON.stringify(ch.v === undefined ? null : ch.v);
      const size = json ? Buffer.byteLength(json) : 0;
      if (size > cfg.maxValueBytes) throw new HttpError(413, 'value_large', 'Hay un dato demasiado grande para guardar.');
      /* una hora en el futuro no puede ganarle a todo lo que venga después: se toma como mucho la del servidor */
      const at = Number.isSafeInteger(ch.at) && ch.at > 0 ? Math.min(ch.at, now) : now;
      seen.set(ch.k, { k: ch.k, json, at, size, del });
    }
    return { since, changes: [...seen.values()] };
  }

  async function run(user, body) {
    const { since, changes } = clean(body);
    return tx(pool, async c => {
      /* un solo pedido por persona a la vez, para que el tope de espacio se cuente bien */
      await c.query('select pg_advisory_xact_lock(727002, $1::int)', [Number(user.id) % 2147483647]);
      const rejected = [];
      if (changes.length) {
        const cur = await c.query('select coalesce(sum(size), 0)::bigint as total from kv where user_id = $1', [user.id]);
        const old = await c.query('select k, size from kv where user_id = $1 and k = any($2)', [user.id, changes.map(x => x.k)]);
        const before = new Map(old.rows.map(r => [r.k, r.size]));
        let total = Number(cur.rows[0].total);
        for (const ch of changes) total += ch.size - (before.get(ch.k) || 0);
        if (total > cfg.maxUserBytes) throw new HttpError(413, 'quota', 'Tu cuenta llegó al límite de espacio. Borrá algún curso que no uses.');
        for (const ch of changes) {
          const w = await c.query(
            `insert into kv (user_id, k, v, at, rev, size, deleted)
             values ($1, $2, $3::jsonb, $4, nextval('kv_rev'), $5, $6)
             on conflict (user_id, k) do update set
               v = excluded.v, at = excluded.at, rev = nextval('kv_rev'), size = excluded.size, deleted = excluded.deleted
             where kv.at <= excluded.at
             returning rev`,
            [user.id, ch.k, ch.json, ch.at, ch.size, ch.del]);
          if (!w.rowCount) rejected.push(ch.k);
        }
      }
      const out = await c.query(
        `select k, v, at, rev, deleted from kv where user_id = $1 and rev > $2 order by rev`, [user.id, since]);
      let rej = [];
      if (rejected.length) {
        const r = await c.query('select k, v, at, rev, deleted from kv where user_id = $1 and k = any($2)', [user.id, rejected]);
        rej = r.rows.map(row);
      }
      const top = await c.query('select coalesce(max(rev), 0)::bigint as rev from kv where user_id = $1', [user.id]);
      return { rev: Number(top.rows[0].rev), changes: out.rows.map(row), rejected: rej };
    });
  }

  return { run };
}

const row = r => (r.deleted ? { k: r.k, d: true, at: Number(r.at), rev: Number(r.rev) } : { k: r.k, v: r.v, at: Number(r.at), rev: Number(r.rev) });

module.exports = { sync, KEY };
