'use strict';
const fs = require('node:fs');
const path = require('node:path');
const { Pool } = require('pg');

/* Neon da direcciones con sslmode=require y a veces channel_binding=require:
   el primero se pide como verify-full (lo mismo, sin el aviso de pg) y el segundo se traduce a la opción de pg. */
function poolConfig(url) {
  let u;
  try { u = new URL(url); } catch { throw new Error('DATABASE_URL no es una dirección válida.'); }
  const cb = u.searchParams.get('channel_binding');
  u.searchParams.delete('channel_binding');
  const mode = u.searchParams.get('sslmode');
  if (mode === 'require' || mode === 'prefer' || mode === 'verify-ca') u.searchParams.set('sslmode', 'verify-full');
  return {
    connectionString: u.toString(),
    enableChannelBinding: cb === 'require',
    max: 5,
    idleTimeoutMillis: 30000,
    connectionTimeoutMillis: 15000
  };
}

function connect(url) {
  const pool = new Pool(poolConfig(url));
  /* una conexión que se corta mientras espera (Neon suspende la base sin uso) no tiene que tirar el servidor */
  pool.on('error', err => console.error('[db] conexión cerrada:', err.code || err.message));
  return pool;
}

async function migrate(pool) {
  const sql = fs.readFileSync(path.join(__dirname, 'schema.sql'), 'utf8');
  /* en una transacción, con un candado que se suelta solo al terminar: dos servidores que arrancan juntos
     no chocan, y funciona igual con la conexión directa de Neon que con la agrupada (pooler) */
  const c = await pool.connect();
  try {
    await c.query('begin');
    await c.query('select pg_advisory_xact_lock(727001)');
    await c.query(sql);
    await c.query('commit');
  } catch (e) {
    await c.query('rollback').catch(() => {});
    throw e;
  } finally {
    c.release();
  }
}

/* una transacción: fn recibe el cliente; si algo falla, no queda nada a medias */
async function tx(pool, fn) {
  const c = await pool.connect();
  try {
    await c.query('begin');
    const out = await fn(c);
    await c.query('commit');
    return out;
  } catch (e) {
    try { await c.query('rollback'); } catch {}
    throw e;
  } finally {
    c.release();
  }
}

module.exports = { connect, migrate, tx, poolConfig };
