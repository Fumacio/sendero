'use strict';
/* Las claves públicas de Google: se guardan el tiempo que indica Google y una clave nueva hace buscarlas de nuevo,
   sin pedirle a Google más de una vez por minuto. */
const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const { googleKeys, verifyIdToken } = require('../../server/google');

const jwk = (kid, pub) => ({ kid, ...pub.export({ format: 'jwk' }), alg: 'RS256', use: 'sig' });

test('las claves se guardan y una desconocida hace buscarlas de nuevo, con un límite', async () => {
  const a = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
  const b = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
  let calls = 0, keys = [jwk('a', a.publicKey)];
  const get = async () => { calls++; return { body: { keys }, maxAge: 3600 }; };
  const keyOf = googleKeys(get);
  assert.ok(await keyOf('a'));
  assert.ok(await keyOf('a'));
  assert.equal(calls, 1);
  /* una clave desconocida no vuelve a pedir la lista antes de un minuto */
  assert.equal(await keyOf('b'), null);
  assert.equal(calls, 1);
  /* Google rota sus claves: pasado el minuto, se buscan de nuevo */
  keys = [jwk('a', a.publicKey), jwk('b', b.publicKey)];
  const realNow = Date.now;
  try {
    Date.now = () => realNow() + 61000;
    assert.ok(await keyOf('b'));
    assert.equal(calls, 2);
  } finally { Date.now = realNow; }
});

test('si Google no responde, se siguen usando las claves que ya había', async () => {
  const a = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
  let fail = false, calls = 0;
  const get = async () => { calls++; if (fail) throw new Error('sin conexión'); return { body: { keys: [jwk('a', a.publicKey)] }, maxAge: 300 }; };
  const keyOf = googleKeys(get);
  assert.ok(await keyOf('a'));
  fail = true;
  const realNow = Date.now, realErr = console.error;
  try {
    Date.now = () => realNow() + 301000;
    console.error = () => {};
    assert.ok(await keyOf('a'));
    assert.equal(calls, 2);
  } finally { Date.now = realNow; console.error = realErr; }
  /* sin ninguna clave, el error llega a quien pide, como un 503 */
  const none = googleKeys(async () => { throw new Error('sin conexión'); });
  await assert.rejects(verifyIdToken('eyJhbGciOiJSUzI1NiIsImtpZCI6ImEifQ.eyJ4IjoxfQ.c2ln', ['x'], none), e => e.status === 503);
});
