'use strict';
/* Pruebas de core.js: rachas, cuñas, la semana, el repaso espaciado, los puntos, los desafíos, los logros,
   las respuestas escritas, los niveles, los certificados, los ejercicios y el catálogo.
   El reloj está fijo en la hora de Argentina, así que no dependen del día ni del lugar donde se corren. */
process.env.TZ = 'America/Argentina/Buenos_Aires';
const { describe, test, mock, after } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

globalThis.window = {};
vm.runInThisContext(fs.readFileSync(path.join(__dirname, '..', '..', 'core.js'), 'utf8'), { filename: 'core.js' });
const SD = globalThis.window.SD;

/* el día y la hora de Argentina (UTC-3) en que pasa cada cosa */
const pad = n => String(n).padStart(2, '0');
mock.timers.enable({ apis: ['Date'], now: new Date('2026-03-11T12:00:00-03:00') });
const at = (day, h = 12, m = 0) => mock.timers.setTime(new Date(`${day}T${pad(h)}:${pad(m)}:00-03:00`).getTime());
after(() => mock.timers.reset());
/* marzo de 2026: el lunes 2 y el lunes 9 empiezan semana */
const week = from => Array.from({ length: 7 }, (_, i) => SD.shift(from, i));

describe('racha y piedras del día', () => {
  test('con meta 1, la primera lección del día pone la piedra y las siguientes no suman otra', () => {
    at('2026-03-11');
    const p = SD.upgrade({ goal: 1 });
    assert.equal(SD.addDay(p), true);
    assert.equal(SD.addDay(p), false);
    assert.equal(p.days['2026-03-11'], 2);
    assert.equal(SD.streakOf(p), 1);
    assert.deepEqual(p.streak, { last: '2026-03-11', n: 1 });
  });

  test('con meta 3, la piedra llega con la tercera lección', () => {
    at('2026-03-11');
    const p = SD.upgrade({ goal: 3 });
    assert.equal(SD.addDay(p), false);
    assert.equal(SD.addDay(p), false);
    assert.equal(SD.todayDone(p), false);
    assert.equal(SD.addDay(p), true);
    assert.equal(SD.todayDone(p), true);
    assert.equal(SD.todayCount(p), 3);
  });

  test('los días seguidos suman, y un día entero sin estudiar corta la racha', () => {
    const p = SD.upgrade({ goal: 1 });
    for (const d of ['2026-03-02', '2026-03-03', '2026-03-04']) { at(d); SD.addDay(p); }
    assert.equal(SD.streakOf(p), 3);
    assert.equal(p.best, 3);
    at('2026-03-05', 9);
    assert.equal(SD.streakOf(p), 3, 'a la mañana, antes de estudiar, la racha de ayer sigue');
    at('2026-03-06');
    assert.equal(SD.streakOf(p), 0, 'el jueves no estudió');
    SD.addDay(p);
    assert.equal(SD.streakOf(p), 1);
    assert.equal(p.best, 3, 'la mejor racha no baja');
  });

  test('una cuña sostiene la racha sin sumarle un día', () => {
    const p = SD.upgrade({ goal: 1 });
    at('2026-03-02'); SD.addDay(p);
    at('2026-03-03'); SD.addDay(p);
    at('2026-03-04', 21);
    assert.equal(p.cunas, 1);
    assert.equal(SD.useCuna(p), true);
    assert.equal(p.cunas, 0);
    assert.equal(SD.todayDone(p), true);
    assert.equal(SD.streakOf(p), 2);
    at('2026-03-05'); SD.addDay(p);
    assert.equal(SD.streakOf(p), 3);
    assert.deepEqual(SD.pileOf(p), ['s', 's', 'w', 's']);
  });

  test('si estudiás el mismo día en que usaste la cuña, la cuña vuelve', () => {
    const p = SD.upgrade({ goal: 1 });
    at('2026-03-02'); SD.addDay(p);
    at('2026-03-03', 20);
    assert.equal(SD.useCuna(p), true);
    at('2026-03-03', 22);
    assert.equal(SD.addDay(p), true);
    assert.equal(p.cunas, 1);
    assert.equal(p.wedges['2026-03-03'], undefined);
    assert.equal(SD.streakOf(p), 2);
  });

  test('no se gasta una cuña en un día que ya tiene su piedra, ni si no quedan', () => {
    const p = SD.upgrade({ goal: 1 });
    at('2026-03-02'); SD.addDay(p);
    assert.equal(SD.useCuna(p), false);
    assert.equal(p.cunas, 1);
    at('2026-03-03'); p.cunas = 0;
    assert.equal(SD.useCuna(p), false);
    assert.equal(SD.todayDone(p), false);
  });

  test('las cuñas cubren solas los días que faltaste, si alcanzan para todos', () => {
    const p = SD.upgrade({ goal: 1, cunas: 2 });
    at('2026-03-02'); SD.addDay(p);
    at('2026-03-03'); SD.addDay(p);
    at('2026-03-06', 9);
    assert.deepEqual(SD.autoCunas(p), ['2026-03-05', '2026-03-04']);
    assert.equal(p.cunas, 0);
    assert.equal(SD.streakOf(p), 2);
    SD.addDay(p);
    assert.equal(SD.streakOf(p), 3);
  });

  test('si las cuñas no alcanzan, no se gasta ninguna y la racha se corta', () => {
    const p = SD.upgrade({ goal: 1 });
    at('2026-03-02'); SD.addDay(p);
    at('2026-03-05');
    assert.deepEqual(SD.autoCunas(p), []);
    assert.equal(p.cunas, 1);
    assert.equal(SD.streakOf(p), 0);
  });

  test('sin días anteriores no hay racha que sostener', () => {
    at('2026-03-05');
    const p = SD.upgrade({});
    assert.deepEqual(SD.autoCunas(p), []);
    assert.equal(p.cunas, 1);
  });

  test('una semana con sus siete días cubiertos queda plantada y da una cuña, hasta dos', () => {
    const p = SD.upgrade({ goal: 1 });
    for (const d of week('2026-03-02')) { at(d); SD.addDay(p); }
    assert.deepEqual(SD.plantWeeks(p), [{ w: '2026-03-02', cuna: true }]);
    assert.equal(p.cunas, 2);
    assert.deepEqual(SD.plantWeeks(p), [], 'una semana se planta una sola vez');
    for (const d of week('2026-03-09')) { at(d); SD.addDay(p); }
    assert.deepEqual(SD.plantWeeks(p), [{ w: '2026-03-09', cuna: false }], 'con dos cuñas no se suma otra');
    assert.equal(p.cunas, SD.CUNA_MAX);
    assert.equal(SD.streakOf(p), 14);
  });

  test('la semana empieza el lunes y muestra piedras, cuñas, días perdidos y los que faltan', () => {
    const p = SD.upgrade({ goal: 1 });
    at('2026-03-10'); SD.addDay(p);
    at('2026-03-11', 20); SD.useCuna(p);
    at('2026-03-12');
    const w = SD.weekOf(p);
    assert.deepEqual(w.map(x => x.d), week('2026-03-09'));
    assert.deepEqual(w.map(x => x.l), ['L', 'M', 'M', 'J', 'V', 'S', 'D']);
    assert.equal(w[0].missed, true);
    assert.equal(w[1].stone, true);
    assert.equal(w[2].wedge, true);
    assert.equal(w[3].now, true);
    assert.equal(w[3].missed, false);
    assert.deepEqual(w.map(x => x.future), [false, false, false, false, true, true, true]);
    assert.deepEqual(SD.pileOf(p), ['s', 'w']);
    assert.equal(SD.monday('2026-03-15'), '2026-03-09');
    assert.equal(SD.monday('2026-03-09'), '2026-03-09');
  });

  test('a la noche, sin la piedra del día, la pila tambalea', () => {
    const p = SD.upgrade({ goal: 1 });
    at('2026-03-10'); SD.addDay(p);
    at('2026-03-11', 10);
    assert.equal(SD.wobbly(p), false);
    at('2026-03-11', 21);
    assert.equal(SD.wobbly(p), true);
    assert.equal(SD.hoursLeft(), 3);
    assert.equal(SD.wobbly(SD.upgrade({})), false, 'sin racha ni piedras no hay nada que se caiga');
    at('2026-03-11', 21, 30);
    assert.equal(SD.hoursLeft(), 2);
    SD.addDay(p);
    assert.equal(SD.wobbly(p), false);
  });

  test('los perfiles de antes de la pila conservan sus días con lección', () => {
    const p = SD.upgrade({ days: { '2026-03-01': 2, '2026-03-02': 0 } });
    assert.deepEqual(p.stones, { '2026-03-01': 1 });
    assert.equal(p.pv, 1);
    assert.equal(p.cunas, 1);
  });
});

describe('repaso espaciado', () => {
  const ex = q => ({ type: 'choice', q, options: ['sí', 'no'], answer: 0, why: '', hint: '', topic: 'tema' });
  const bank = () => SD.norm({ id: 'c1', levels: [], progress: {}, review: [] }, 0);
  const les = { id: 's1', title: 'Lección 1' };

  test('lo que fallaste entra al repaso para hoy, y una sola vez', () => {
    at('2026-03-02');
    const c = bank();
    assert.equal(SD.reviewAdd(c, [ex('¿Uno?'), ex('¿Dos?')], les), 2);
    assert.equal(SD.reviewDue(c), 2);
    assert.deepEqual(c.review.map(r => [r.box, r.due, r.sid, r.title]), [[0, '2026-03-02', 's1', 'Lección 1'], [0, '2026-03-02', 's1', 'Lección 1']]);
    const r = c.review[0]; r.box = 3; r.due = '2026-03-09';
    assert.equal(SD.reviewAdd(c, [ex('¿Uno?')], les), 0, 'el mismo ejercicio no se repite');
    assert.equal(c.review.length, 2);
    assert.deepEqual([r.box, r.due], [0, '2026-03-02'], 'fallarlo otra vez lo trae a hoy');
  });

  test('cada acierto en su día lo aleja: mañana, en 3 días, en una semana y en dos; después sale', () => {
    at('2026-03-02');
    const c = bank(); SD.reviewAdd(c, [ex('¿Uno?')], les); const r = c.review[0];
    for (const [d, box, due] of [['2026-03-02', 1, '2026-03-03'], ['2026-03-03', 2, '2026-03-06'], ['2026-03-06', 3, '2026-03-13'], ['2026-03-13', 4, '2026-03-27']]) {
      at(d);
      assert.equal(SD.reviewGrade(c, r, true), false);
      assert.deepEqual([r.box, r.due], [box, due], d);
    }
    at('2026-03-27');
    assert.equal(SD.reviewGrade(c, r, true), true);
    assert.equal(c.review.length, 0);
    assert.deepEqual(SD.BOX_DAYS, [0, 1, 3, 7, 14]);
  });

  test('responderlo antes de su día no lo mueve, y un error lo trae a hoy', () => {
    at('2026-03-02');
    const c = bank(); SD.reviewAdd(c, [ex('¿Uno?')], les); const r = c.review[0];
    SD.reviewGrade(c, r, true);
    assert.equal(SD.reviewGrade(c, r, true), false);
    assert.deepEqual([r.box, r.due], [1, '2026-03-03']);
    assert.equal(SD.reviewDue(c), 0);
    at('2026-03-04');
    assert.equal(SD.reviewDue(c), 1, 'si se pasó su día, sigue esperando');
    assert.equal(SD.reviewGrade(c, r, false), false);
    assert.deepEqual([r.box, r.due], [0, '2026-03-04']);
  });

  test('cuántos hay para hoy en todos los cursos y cuándo vuelve el próximo', () => {
    at('2026-03-02');
    const a = bank(), b = bank();
    SD.reviewAdd(a, [ex('1'), ex('2')], les); SD.reviewAdd(b, [ex('3')], les);
    assert.equal(SD.reviewCount([a, b]), 3);
    assert.equal(SD.reviewTotal([a, b]), 3);
    assert.equal(SD.reviewNext([a, b]), null);
    a.review.slice().forEach(r => SD.reviewGrade(a, r, true)); SD.reviewGrade(b, b.review[0], true);
    assert.equal(SD.reviewCount([a, b]), 0);
    assert.equal(SD.reviewTotal([a, b]), 3);
    assert.equal(SD.reviewNext([a, b]), '2026-03-03');
    assert.equal(SD.whenIs('2026-03-02'), 'hoy');
    assert.equal(SD.whenIs('2026-03-03'), 'mañana');
    assert.equal(SD.whenIs('2026-03-05'), 'el jueves');
    assert.equal(SD.whenIs('2026-03-12'), 'en 10 días');
  });

  test('guarda hasta 120, y con ejercicios de código grandes no pasa de 200 KB', () => {
    at('2026-03-02');
    const c = bank();
    SD.reviewAdd(c, Array.from({ length: 130 }, (_, i) => ex('¿' + i + '?')), les);
    assert.equal(c.review.length, 120);
    assert.deepEqual([c.review[0].ex.q, c.review[119].ex.q], ['¿10?', '¿129?'], 'se van los más viejos');
    const big = i => ({ type: 'code', q: 'Ejercicio ' + i, code: 'x'.repeat(1400), solution: 'y'.repeat(1400), expect: 'á'.repeat(4000), tests: 'z'.repeat(4000), why: '', hint: '', topic: '' });
    const d = bank();
    for (let i = 0; i < 60; i++) SD.reviewAdd(d, [big(i)], { id: 's' + i, title: 'L' + i });
    const size = d.review.reduce((a, r) => a + SD.utf8Len(JSON.stringify(r)), 0);
    assert.ok(size <= SD.REVIEW_BYTES, `el banco pesa ${size} bytes`);
    assert.ok(d.review.length > 5 && d.review.length < 60, `quedaron ${d.review.length}`);
    assert.equal(d.review[d.review.length - 1].ex.q, 'Ejercicio 59');
    assert.ok(Buffer.byteLength(JSON.stringify(d)) < 400 * 1024, 'el curso entero entra en lo que guarda el servidor');
  });

  test('los bytes se cuentan como los cuenta el servidor', () => {
    for (const s of ['abc', 'ñandú', '€100', 'hola 😀', '']) assert.equal(SD.utf8Len(s), Buffer.byteLength(s), s);
  });

  test('el banco viejo de preguntas pasa a ejercicios de opción múltiple', () => {
    at('2026-03-02');
    const c = SD.norm({ id: 'c', levels: [], progress: {}, review: [{ q: '¿Qué es?', options: ['a', 'b'], answer: 1, why: 'porque', ok: 2, sid: 's1', title: 'L' }, null, { foo: 1 }] }, 3);
    assert.equal(c.review.length, 1);
    const r = c.review[0];
    assert.deepEqual([r.ex.type, r.ex.q, r.ex.answer, r.box, r.due, 'ok' in r], ['choice', '¿Qué es?', 1, 2, '2026-03-02', false]);
    assert.equal(c.color, 3);
  });

  test('dos ejercicios con la misma consigna no se confunden', () => {
    const pairs = [
      [{ type: 'listen', q: '¿Qué dice?', say: 'Hello' }, { type: 'listen', q: '¿Qué dice?', say: 'Goodbye' }],
      [{ type: 'dialog', q: 'Completá', chat: [['A', 'Hi'], ['B', '___']] }, { type: 'dialog', q: 'Completá', chat: [['A', 'Bye'], ['B', '___']] }],
      [{ type: 'classify', q: 'Clasificá', items: [['a', 0], ['b', 1]] }, { type: 'classify', q: 'Clasificá', items: [['c', 0], ['d', 1]] }],
      [{ type: 'match', q: 'Uní cada palabra', pairs: [['dog', 'perro'], ['cat', 'gato']] }, { type: 'match', q: 'Uní cada palabra', pairs: [['bus', 'colectivo'], ['train', 'tren']] }],
      [{ type: 'order', q: 'Ordená el programa', items: ['a = 1', 'print(a)'] }, { type: 'order', q: 'Ordená el programa', items: ['b = 2', 'print(b)'] }],
      [{ type: 'code', q: 'Escribí el programa', code: '', solution: 'print(1)' }, { type: 'code', q: 'Escribí el programa', code: '', solution: 'print(2)' }]
    ];
    for (const [a, b] of pairs) assert.notEqual(SD.exKey(a), SD.exKey(b), a.type);
    assert.equal(SD.exKey({ type: 'tf', q: '¿Sí?' }), SD.exKey({ type: 'tf', q: '¿Sí?' }));
  });
});

describe('puntos, desafíos del día y logros', () => {
  test('una lección da 10, más 5 por acierto, 10 sin errores y 10 la primera vez', () => {
    assert.equal(SD.lessonPts(8, 8, true), 70);
    assert.equal(SD.lessonPts(6, 8, true), 50);
    assert.equal(SD.lessonPts(8, 8, false), 60);
    assert.equal(SD.lessonPts(0, 8, false), 10);
    assert.equal(SD.reviewPts(4), 20);
    assert.equal(SD.reviewPts(0), 0);
  });

  test('los tres desafíos salen de la fecha, son de tres tipos y no cambian en el día', () => {
    at('2026-03-11');
    const p = {};
    const first = SD.questsOf(p, 0);
    assert.equal(first.length, 3);
    assert.equal(new Set(first.map(q => q.k)).size, 3);
    assert.deepEqual(SD.questsOf(p, 9).map(q => q.id), first.map(q => q.id));
    at('2026-03-12');
    SD.questsOf(p, 0);
    assert.equal(p.q.d, '2026-03-12');
  });

  test('el desafío de repasar aparece solo los días con 5 o más ejercicios para repasar', () => {
    const ids = due => { const out = new Set(); for (let i = 0; i < 365; i++) { at(SD.shift('2026-01-01', i)); SD.questsOf({}, due).forEach(q => out.add(q.id)); } return out; };
    assert.equal(ids(0).has('rev5'), false);
    assert.equal(ids(5).has('rev5'), true);
  });

  test('cada desafío da 10 puntos y los tres juntos 20 más, una sola vez', () => {
    at('2026-03-11');
    const p = { xp: 100 };
    const ev = { lessons: 2, ok: 20, xp: 100, perfect: 1, rev: 5, run: { head: 8, tail: 8, top: 8, all: true } };
    const r = SD.questTrack(p, ev, 0);
    assert.equal(r.done.length, 3);
    assert.equal(r.all, true);
    assert.equal(r.pts, 3 * SD.Q_PTS + SD.Q_BONUS);
    assert.equal(p.xp, 150);
    assert.equal(p.qDays, 1);
    assert.deepEqual(p.qDates, ['2026-03-11']);
    assert.equal(SD.questMonth(p), 1);
    assert.deepEqual(SD.questTrack(p, ev, 0), { done: [], all: false, pts: 0 });
    assert.equal(p.xp, 150);
  });

  test('los aciertos seguidos siguen de una lección a la otra', () => {
    at('2026-03-11');
    const p = { xp: 0, q: { d: '2026-03-11', ids: ['lec1', 'run5', 'xp100'], got: {}, done: [] } };
    let r = SD.questTrack(p, { lessons: 1, ok: 3, xp: 40, run: { head: 3, tail: 3, top: 3, all: true } }, 0);
    assert.deepEqual(r, { done: ['Completá una lección'], all: false, pts: 10 });
    r = SD.questTrack(p, { lessons: 1, ok: 4, xp: 40, run: { head: 2, tail: 1, top: 2, all: false } }, 0);
    assert.deepEqual(r.done, ['Acertá 5 ejercicios seguidos'], 'tres al final de una y dos al empezar la otra');
    r = SD.questTrack(p, { ok: 4, xp: 20, rev: 4, run: { head: 0, tail: 4, top: 4, all: false } }, 0);
    assert.deepEqual(r, { done: ['Sumá 100 puntos'], all: true, pts: 10 + SD.Q_BONUS });
    assert.equal(p.xp, 50);
  });

  test('un error al final de una lección corta los aciertos seguidos', () => {
    at('2026-03-11');
    const p = { q: { d: '2026-03-11', ids: ['lec1', 'run5', 'xp100'], got: {}, done: [] } };
    SD.questTrack(p, { lessons: 1, run: { head: 3, tail: 0, top: 3, all: false } }, 0);
    const r = SD.questTrack(p, { lessons: 1, run: { head: 2, tail: 2, top: 2, all: true } }, 0);
    assert.equal(r.done.includes('Acertá 5 ejercicios seguidos'), false);
    assert.equal(p.q.got.run, 3);
  });

  test('cada paso de un logro se anuncia una vez; la primera vez solo se anota', () => {
    const p = { lessons: 1, best: 3 };
    assert.deepEqual(SD.newAch(p), []);
    assert.deepEqual([p.ach.lecc, p.ach.racha], [1, 1]);
    p.lessons = 10;
    assert.deepEqual(SD.newAch(p).map(a => [a.id, a.tier, a.text]), [['lecc', 2, '10 lecciones completadas']]);
    assert.deepEqual(SD.newAch(p), []);
    p.okTotal = 1000;
    assert.deepEqual(SD.newAch(p).map(a => [a.id, a.tier, a.text]), [['punt', 3, '1.000 ejercicios bien']]);
  });
});

describe('respuestas escritas', () => {
  test('una frase vale sin importar mayúsculas, tildes, signos ni contracciones', () => {
    const st = { accept: ["I'm from Argentina."] };
    for (const v of ['i am from argentina', 'Im from Argentina', 'I’m from Argentina!', '  I AM FROM ARGENTINA  ']) assert.equal(SD.typedOk(st, v), true, v);
    for (const v of ['I am from Brazil', '', '   ', null]) assert.equal(SD.typedOk(st, v), false, String(v));
    assert.equal(SD.typedOk({ accept: ['¿Dónde está la estación?'] }, 'donde esta la estacion'), true);
    assert.equal(SD.typedOk({ accept: ["I can't swim"] }, 'I cannot swim'), true);
    assert.equal(SD.typedOk({ accept: ["I can't swim"] }, 'I can not swim'), true);
    assert.equal(SD.typedOk({ accept: ["We're late"] }, 'were late'), false, '"were" es otra palabra');
  });

  test('lo que muestra un programa se compara tal cual, sin los espacios de las puntas', () => {
    const st = { accept: ['Hola, Ana'], exact: true };
    assert.equal(SD.typedOk(st, 'Hola, Ana  '), true);
    assert.equal(SD.typedOk(st, 'hola, ana'), false);
    assert.equal(SD.typedOk(st, 'Hola Ana'), false);
  });

  test('un número vale escrito como acá (12.500,50) o con punto decimal', () => {
    const st = { answer: 12500.5, tol: 0.01 };
    for (const v of ['12.500,50', '12500.5', '12500,5', '$ 12.500,50', '12 500,50', ' 12500.50 ']) assert.equal(SD.numOk(st, v), true, v);
    for (const v of ['12.500', 'doce mil', '', '12,5']) assert.equal(SD.numOk(st, v), false, v);
    assert.equal(SD.numOk({ answer: 15, tol: 0 }, '15%'), true);
    assert.equal(SD.numOk({ answer: -3.5, tol: 0.01 }, '-3,5'), true);
    assert.equal(SD.numOk({ answer: 1000, tol: 0 }, 'US$ 1.000'), true);
    assert.deepEqual(SD.numReads('1.500').sort((a, b) => a - b), [1.5, 1500]);
    assert.deepEqual(SD.numReads('abc'), []);
  });

  test('la tolerancia de un número es chica si el ejercicio no dice otra', () => {
    const n = r => SD.cleanStep({ type: 'number', q: '¿Cuánto?', ...r });
    assert.equal(n({ answer: 1000 }).tol, 1);
    assert.equal(n({ answer: 2 }).tol, 0.005);
    assert.equal(n({ answer: 10, tol: 0 }).tol, 0);
    assert.equal(n({ answer: 'mucho' }), null);
  });
});

describe('niveles y certificados', () => {
  const course = ({ cat = 'python', levels = ['Principiante', 'Intermedio'], per = 2 } = {}) => SD.norm({
    kind: 'course', id: 'c1', cat, topic: 'Python desde cero', niche: 'prog', start: levels[0], length: 'media', per,
    levels: levels.map((name, li) => ({ name, goal: '', units: [{ title: 'Unidad', sessions: Array.from({ length: per }, (_, i) => ({ id: `l${li}-${i}`, title: `Lección ${li}-${i}`, desc: '', points: [] })) }] })),
    progress: {}, review: []
  }, 0);
  const pass = (day = '2026-03-02', acc = 1) => ({ acc, last: acc, tries: 1, at: day, pass: true });

  test('la primera lección sin hacer es la actual y las de después quedan cerradas', () => {
    const c = course();
    assert.equal(SD.walk(c).cur.id, 'l0-0');
    assert.deepEqual(SD.walk(c).list.map(s => s.st), ['cur', 'lock', 'lock', 'lock']);
    c.progress['l0-0'] = pass();
    assert.deepEqual(SD.walk(c).list.map(s => s.st), ['done', 'cur', 'lock', 'lock']);
    c.progress['l0-1'] = pass();
    assert.equal(SD.levelDone(c, 0), true);
    assert.equal(SD.levelDone(c, 1), false);
    assert.equal(SD.curLevel(c), 1);
    assert.deepEqual([SD.walk(c).cur.id, SD.walk(c).cur.n], ['l1-0', 3]);
  });

  test('un nivel que todavía se está escribiendo cierra el camino', () => {
    const c = course(); c.levels[1].units = null;
    c.progress['l0-0'] = pass(); c.progress['l0-1'] = pass();
    assert.equal(SD.walk(c).cur, null);
    assert.equal(SD.stats(c).total, 2 + c.per);
    assert.equal(SD.courseDone(c), false);
  });

  test('los registros viejos con nota de 5 siguen valiendo', () => {
    const c = course();
    c.progress['l0-0'] = { best: 3 }; c.progress['l0-1'] = { best: 2 };
    assert.deepEqual(SD.walk(c).list.map(s => s.st).slice(0, 2), ['done', 'cur']);
    assert.equal(SD.accOf({ best: 4 }), 0.8);
  });

  test('cuenta las lecciones hechas y los aciertos a la primera', () => {
    const c = course();
    c.progress['l0-0'] = pass('2026-03-02', 1); c.progress['l0-1'] = pass('2026-03-03', 0.5);
    const s = SD.stats(c);
    assert.deepEqual([s.done, s.total, s.acc, s.grade], [2, 4, 0.75, 7.5]);
  });

  test('un certificado por nivel y, al terminar todo, el del curso primero', () => {
    const c = course();
    c.progress['l0-0'] = pass('2026-03-02', 1); c.progress['l0-1'] = pass('2026-03-04', 0.5);
    let cs = SD.certsOf([c]);
    assert.deepEqual(cs.map(x => [x.li, x.level, x.n, x.acc, x.at, x.last]), [[0, 'Principiante', 2, 0.75, '2026-03-04', false]]);
    c.progress['l1-0'] = pass('2026-03-05'); c.progress['l1-1'] = pass('2026-03-06');
    cs = SD.certsOf([c]);
    assert.deepEqual(cs.map(x => [x.li, x.level, x.at]), [[-1, 'Curso completo', '2026-03-06'], [1, 'Intermedio', '2026-03-06'], [0, 'Principiante', '2026-03-04']]);
    const whole = cs[0];
    assert.deepEqual([whole.course, whole.from, whole.to, whole.n, whole.last], [true, 'Principiante', 'Intermedio', 4, true]);
    assert.equal(whole.acc, (1 + 0.5 + 1 + 1) / 4);
  });

  test('un nivel guarda el día en que se completó, y los cursos sin catálogo no tienen certificado de curso', () => {
    const c = course({ cat: null });
    ['l0-0', 'l0-1', 'l1-0', 'l1-1'].forEach(id => { c.progress[id] = pass('2026-03-06'); });
    c.levels[0].doneAt = '2026-02-01';
    const cs = SD.certsOf([c]);
    assert.deepEqual(cs.map(x => [x.li, x.at]), [[1, '2026-03-06'], [0, '2026-02-01']]);
    assert.equal(cs.some(x => x.course), false);
  });

  test('Hito lleva una piedra por nivel, contando desde Principiante', () => {
    const c = course({ levels: ['Intermedio', 'Avanzado'] });
    assert.equal(SD.stonesOf(c), 2);
    c.progress['l0-0'] = pass(); c.progress['l0-1'] = pass();
    assert.equal(SD.stonesOf(c), 3);
    assert.equal(SD.stonesOf(null), 1);
  });
});

describe('ejercicios: se revisan antes de mostrarse', () => {
  const clean = SD.cleanStep;

  test('opción múltiple: opciones distintas y una respuesta que exista', () => {
    assert.equal(clean({ type: 'choice', q: '¿?', options: ['a', 'b'], answer: 2 }), null);
    assert.equal(clean({ type: 'choice', q: '¿?', options: ['a', 'a'], answer: 0 }), null);
    assert.equal(clean({ type: 'choice', q: '', options: ['a', 'b'], answer: 0 }), null);
    const ok = clean({ type: 'Choice', q: ' ¿Cuál? ', options: ['a', 'b', 'c', 'd', 'e'], answer: '1', why: 'Porque sí' });
    assert.deepEqual([ok.type, ok.q, ok.options, ok.answer, ok.why], ['choice', '¿Cuál?', ['a', 'b', 'c', 'd'], 1, 'Porque sí']);
  });

  test('completar: tantos huecos como respuestas', () => {
    assert.equal(clean({ type: 'fill', q: 'Completá', text: 'Hola ___ y ___', blanks: ['a'] }), null);
    const f = clean({ type: 'fill', q: 'Completá', code: 'print(___)', blanks: ['x'], extra: ['x', 'y'] });
    assert.deepEqual([f.code, f.blanks, f.extra], ['print(___)', ['x'], ['y']]);
  });

  test('diálogo: exactamente una línea con hueco', () => {
    const d = chat => clean({ type: 'dialog', q: 'Completá', chat, options: ['Hello', 'Bye'], answer: 0 });
    assert.equal(d([['A', 'Hi'], ['B', 'Hello']]), null);
    assert.equal(d([['A', '___'], ['B', '___']]), null);
    assert.ok(d([['A', 'Hi'], ['B', '___']]));
  });

  test('unir con flechas: al menos 3 pares, sin repetir lados', () => {
    assert.equal(clean({ type: 'match', q: 'Uní', pairs: [['a', '1'], ['b', '2']] }), null);
    assert.equal(clean({ type: 'match', q: 'Uní', pairs: [['a', '1'], ['a', '2'], ['b', '1'], ['c', '3']] }), null);
    assert.deepEqual(clean({ type: 'match', q: 'Uní', pairs: [['a', '1'], { a: 'b', b: '2' }, ['c', '3']] }).pairs, [['a', '1'], ['b', '2'], ['c', '3']]);
  });

  test('programar: la solución y qué tiene que mostrar o qué pruebas pasar', () => {
    assert.equal(clean({ type: 'code', q: 'Escribí', solution: '', expect: '1\n' }), null);
    assert.equal(clean({ type: 'code', q: 'Escribí', solution: 'print(1)' }), null);
    const k = clean({ type: 'code', q: 'Escribí', solution: 'print(1)\r\n', expect: '1\n', must: [{ re: 'print\\(' }, { re: '(' }], files: { 'datos.csv': 'a,b', '../x.txt': 'no', 'b.exe': 'no' }, stdin: ['3'] });
    assert.deepEqual([k.solution, k.expect, k.must.length, Object.keys(k.files), k.stdin], ['print(1)', '1\n', 1, ['datos.csv'], ['3']]);
    assert.equal(k.must[0].msg, 'Seguí lo que pide la consigna.');
  });

  test('clasificar: dos o tres grupos y cada cosa en uno que exista', () => {
    assert.equal(clean({ type: 'classify', q: 'Clasificá', cats: ['A'], items: [['x', 0], ['y', 0], ['z', 0]] }), null);
    assert.equal(clean({ type: 'classify', q: 'Clasificá', cats: ['A', 'B'], items: [['x', 0], ['y', 3], ['z', 1]] }), null);
    assert.ok(clean({ type: 'classify', q: 'Clasificá', cats: ['A', 'B'], items: [['x', 0], ['y', 1], ['z', 1]] }));
  });

  test('escribir, escuchar y verdadero o falso', () => {
    assert.equal(clean({ type: 'type', q: 'Escribí', accept: [] }), null);
    assert.equal(clean({ type: 'tf', q: '¿Sí?', answer: 'Verdadero' }).answer, true);
    assert.equal(clean({ type: 'tf', q: '¿Sí?', answer: 'quizás' }), null);
    assert.equal(clean({ type: 'listen', q: '¿Qué dice?', options: ['a', 'b'], answer: 0 }), null, 'sin nada para escuchar');
    assert.equal(clean({ type: 'video', q: '¿?' }), null);
  });

  test('una lección necesita una tarjeta y al menos 3 ejercicios', () => {
    const learn = { type: 'learn', text: 'Algo' }, q = { type: 'choice' };
    assert.equal(SD.lessonOk([learn, q, q, q]), true);
    assert.equal(SD.lessonOk([learn, q, q]), false);
    assert.equal(SD.lessonOk([q, q, q]), false);
  });
});

describe('catálogo de cursos', () => {
  const raw = () => ({
    areas: [{ id: 'prog', name: 'Programación', icon: 'code' }, { id: 'vacia', name: 'Vacía' }, { id: 'MAL', name: 'x' }],
    courses: [
      { id: 'python', area: 'prog', title: 'Python', py: true, levels: [
        { name: 'Intermedio', goal: 'g2', file: 'cursos/python/intermedio.json', units: [{ title: 'U', sessions: [{ id: 'b1', title: 'B1' }] }] },
        { name: 'Principiante', goal: 'g1', file: 'cursos/python/principiante.json', units: [{ title: 'U', sessions: [{ id: 'a1', title: 'A1' }, { id: 'MAL id', title: 'x' }] }] },
        { name: 'Avanzado', goal: 'g3' }] },
      { id: 'js', area: 'prog', title: 'JavaScript', levels: [{ name: 'Principiante', file: '../secreto.json', units: [{ title: 'U', sessions: [{ id: 'a', title: 'A' }] }] }] },
      { id: 'sin-area', area: 'nada', title: 'X', levels: [{ name: 'Principiante' }] }
    ]
  });

  test('deja afuera lo roto y marca como próximos los cursos sin un nivel listo', () => {
    const cat = SD.cleanCatalog(raw());
    assert.deepEqual(cat.areas.map(a => a.id), ['prog']);
    assert.deepEqual(cat.courses.map(k => k.id), ['python', 'js']);
    const py = cat.courses[0];
    assert.deepEqual(py.levels.map(l => [l.name, l.units ? l.units[0].sessions.map(s => s.id) : null]), [['Principiante', ['a1']], ['Intermedio', ['b1']], ['Avanzado', null]]);
    assert.deepEqual([py.py, py.soon], [true, false]);
    assert.equal(cat.courses[1].soon, true, 'su archivo apunta afuera de cursos/');
  });

  test('un curso empieza en el nivel elegido y recibe los niveles nuevos sin perder progreso', () => {
    at('2026-03-02');
    const cat = SD.cleanCatalog(raw());
    const c = SD.fromCatalog(cat.courses[0], 'Intermedio', null, []);
    assert.deepEqual(c.levels.map(l => l.name), ['Intermedio', 'Avanzado']);
    assert.deepEqual([c.start, c.cat, c.topic], ['Intermedio', 'python', 'Python']);
    c.progress.b1 = { acc: 1, pass: true, at: '2026-03-02' };
    const cat2 = JSON.parse(JSON.stringify(cat));
    cat2.courses[0].levels[1].units[0].sessions[0].title = 'B1 corregida';
    cat2.courses[0].levels.push({ name: 'Experto', goal: 'g4', file: 'cursos/python/experto.json', units: [{ title: 'U', sessions: [{ id: 'd1', title: 'D1', desc: '', points: [] }] }] });
    assert.equal(SD.syncCourse(c, cat2), true);
    assert.deepEqual(c.levels.map(l => l.name), ['Intermedio', 'Avanzado', 'Experto'], 'Principiante no se agrega: empezó en Intermedio');
    assert.equal(c.levels[0].units[0].sessions[0].title, 'B1 corregida');
    assert.equal(c.progress.b1.pass, true);
    assert.equal(SD.syncCourse(c, cat2), false, 'la segunda vez no hay nada nuevo');
  });

  test('una lección hecha antes abre con el otro juego de ejercicios', () => {
    const les = { steps: [{ type: 'learn', text: 'Idea' }, { type: 'choice', q: 'A?', options: ['1', '2'], answer: 0 }, { type: 'tf', q: 'B?', answer: true }], alt: [{ type: 'choice', q: 'A2?', options: ['1', '2'], answer: 1 }] };
    assert.deepEqual(SD.lessonSet(les, 0).map(s => s.q || s.text), ['Idea', 'A?', 'B?']);
    assert.deepEqual(SD.lessonSet(les, 1).map(s => s.q || s.text), ['Idea', 'A2?', 'B?']);
  });
});

describe('perfil', () => {
  test('el apodo no deja pasar caracteres de control ni de dirección del texto', () => {
    assert.equal(SD.nickClean('  Ana\u202e   María\u0007 '), 'Ana María');
    assert.equal(SD.nickClean('x'.repeat(40)).length, SD.NICK_MAX);
  });
});
