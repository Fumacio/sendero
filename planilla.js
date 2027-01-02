/* Sendero: una planilla chiquita para practicar fórmulas en las lecciones.
   Lee las fórmulas como Excel y Google Sheets en castellano (SUMA, SI, BUSCARV...; también acepta los nombres en inglés),
   con punto y coma entre los argumentos y coma para los decimales, como en la Argentina, y las calcula acá mismo:
   nada se ejecuta, cada fórmula pasa por este analizador. construir.py usa este mismo archivo para comprobar cada
   ejercicio antes de publicarlo. */
window.XL = (() => {
  'use strict';
  const ERR = { div0: '#¡DIV/0!', na: '#N/D', value: '#¡VALOR!', ref: '#¡REF!', name: '#¿NOMBRE?', num: '#¡NUM!', calc: '#¡CALC!', spill: '#¡DESBORDAMIENTO!' };
  class XErr { constructor(e, why) { this.e = e; this.why = why || ''; } }
  class Arr { constructor(v) { this.v = v; } get h() { return this.v.length; } get w() { return this.v.length ? this.v[0].length : 0; } }
  /* a formula that can't be read, with what to fix */
  class Fail extends Error {}
  const err = (k, why) => new XErr(ERR[k], why);
  const isErr = v => v instanceof XErr;
  const isArr = v => v instanceof Arr;
  const MAX_R = 20, MAX_C = 10;

  /* ---------- names of functions: without caring about capitals or accents (but the Ñ of AÑO stays) ---------- */
  const fname = s => String(s).toUpperCase().replace(/Ñ/g, '\u0001').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\u0001/g, 'Ñ');

  /* ---------- addresses: A1 is column 0, row 0 ---------- */
  const colOf = s => { let n = 0; for (const ch of s.toUpperCase()) n = n * 26 + (ch.charCodeAt(0) - 64); return n - 1; };
  const colName = i => { let s = ''; for (let n = i + 1; n > 0; n = Math.floor((n - 1) / 26)) s = String.fromCharCode(65 + ((n - 1) % 26)) + s; return s; };
  const A1 = (c, r) => colName(c) + (r + 1);
  function parseRef(s) {
    const m = /^(\$?)([A-Za-z]{1,3})(\$?)(\d{1,5})$/.exec(String(s == null ? '' : s).trim());
    if (!m) return null;
    const c = colOf(m[2]), r = +m[4] - 1;
    return r < 0 ? null : { c, r, ac: !!m[1], ar: !!m[3] };
  }
  function parseRange(s) {
    const [a, b, x] = String(s == null ? '' : s).split(':'); if (x !== undefined) return null;
    const p = parseRef(a), q = b === undefined ? p : parseRef(b);
    return p && q ? { c1: Math.min(p.c, q.c), r1: Math.min(p.r, q.r), c2: Math.max(p.c, q.c), r2: Math.max(p.r, q.r) } : null;
  }

  /* ---------- dates: a day is a number, 1 is 1/1/1900, as in Excel and Sheets ---------- */
  const DAY = 86400000, EPOCH = Date.UTC(1899, 11, 30);
  const serialOf = (y, m, d) => Math.round((Date.UTC(y, m - 1, d) - EPOCH) / DAY);
  const ymd = s => { const d = new Date(EPOCH + Math.floor(s) * DAY); return [d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate()]; };
  const wday = s => new Date(EPOCH + Math.floor(s) * DAY).getUTCDay();
  const isoSerial = iso => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(iso || '')); return m ? serialOf(+m[1], +m[2], +m[3]) : null; };
  const MONTHS = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
  const DAYS = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  const pad2 = n => String(n).padStart(2, '0');
  function todayOf(st) {
    const s = st && isoSerial(st.hoy); if (s != null) return s;
    const d = new Date(); return serialOf(d.getFullYear(), d.getMonth() + 1, d.getDate());
  }

  /* ---------- numbers the way they are written here: 1.234,5 ---------- */
  const group = i => i.replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  function fixed(n, d) {
    const s = Math.abs(n).toFixed(d); const [i, f] = s.split('.');
    return (n < 0 && !/^0(\.0*)?$/.test(s) ? '-' : '') + group(i) + (f ? ',' + f : '');
  }
  const loose = (n, d) => { const s = fixed(n, d); return s.includes(',') ? s.replace(/0+$/, '').replace(/,$/, '') : s; };
  /* what a number reads as inside a text: "1.234,5", "12,5 %", "$ 300", "15/03/2026" */
  function numText(s) {
    let t = String(s).trim().replace(/\s+/g, '');
    const dm = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(t);
    if (dm) return serialOf(+dm[3], +dm[2], +dm[1]);
    let pct = false;
    if (t.endsWith('%')) { pct = true; t = t.slice(0, -1); }
    t = t.replace(/^([-+]?)\$/, '$1');
    let n = null;
    if (/^[-+]?(\d{1,3}(\.\d{3})+|\d+)(,\d+)?$/.test(t)) n = Number(t.replace(/\./g, '').replace(',', '.'));
    else if (/^[-+]?\d*\.\d+$/.test(t)) n = Number(t);
    if (n == null || !Number.isFinite(n)) return null;
    return pct ? n / 100 : n;
  }
  /* a number turned into text by & or a text function: all its digits, with a comma for decimals and no thousands point */
  function genText(n) {
    if (!Number.isFinite(n)) return ERR.num;
    if (Number.isInteger(n) && Math.abs(n) < 1e15) return String(n);
    return String(parseFloat(n.toPrecision(15))).replace('.', ',');
  }
  const FMTS = ['$', '%', 'fecha', '0,00', '0'];
  /* what a cell shows */
  function show(v, fmt) {
    if (isArr(v)) v = v.v.length ? v.v[0][0] : null;
    if (v == null) return '';
    if (isErr(v)) return v.e;
    if (typeof v === 'boolean') return v ? 'VERDADERO' : 'FALSO';
    if (typeof v === 'string') return v;
    if (!Number.isFinite(v)) return ERR.num;
    if (fmt === '$') return (v < 0 && fixed(v, 2) !== '0,00' ? '-' : '') + '$ ' + fixed(Math.abs(v), 2).replace(/,00$/, '');
    if (fmt === '%') return loose(v * 100, 2) + ' %';
    if (fmt === 'fecha') { if (v < 1 || v > 2958465) return ERR.num; const [y, m, d] = ymd(v); return pad2(d) + '/' + pad2(m) + '/' + y; }
    if (fmt === '0,00') return fixed(v, 2);
    if (fmt === '0') return fixed(v, 0);
    return loose(v, 4);
  }

  /* ---------- coercions, as Excel does them ---------- */
  function toNum(v) {
    if (isArr(v)) { if (v.h === 1 && v.w === 1) v = v.v[0][0]; else return err('value', 'ahí va un solo valor, no un rango'); }
    if (v == null) return 0;
    if (typeof v === 'number') return v;
    if (typeof v === 'boolean') return v ? 1 : 0;
    if (isErr(v)) return v;
    const n = numText(v); return n == null ? err('value', `"${v}" es un texto y no un número`) : n;
  }
  function text(v) {
    if (isArr(v)) v = v.v.length ? v.v[0][0] : null;
    if (v == null) return '';
    if (typeof v === 'boolean') return v ? 'VERDADERO' : 'FALSO';
    if (typeof v === 'number') return genText(v);
    if (isErr(v)) return v.e;
    return String(v);
  }
  function truth(v) {
    if (isArr(v)) { if (v.h === 1 && v.w === 1) v = v.v[0][0]; else return err('value', 'ahí va una sola condición, no un rango'); }
    if (isErr(v)) return v;
    if (v == null) return false;
    if (typeof v === 'boolean') return v;
    if (typeof v === 'number') return v !== 0;
    const u = fname(v);
    if (u === 'VERDADERO' || u === 'TRUE') return true;
    if (u === 'FALSO' || u === 'FALSE') return false;
    return err('value', `"${v}" no es VERDADERO ni FALSO`);
  }
  const near = (a, b) => a === b || Math.abs(a - b) <= 1e-12 * Math.max(1, Math.abs(a), Math.abs(b));
  const rank = v => (typeof v === 'number' ? 1 : typeof v === 'string' ? 2 : typeof v === 'boolean' ? 3 : 0);
  const blankLike = v => (typeof v === 'string' ? '' : typeof v === 'boolean' ? false : 0);
  /* numbers before texts before logicals; texts without caring about capitals */
  function compare(a, b) {
    if (a == null && b == null) return 0;
    if (a == null) a = blankLike(b);
    if (b == null) b = blankLike(a);
    const ra = rank(a), rb = rank(b);
    if (ra !== rb) return ra < rb ? -1 : 1;
    if (ra === 1) return near(a, b) ? 0 : a < b ? -1 : 1;
    if (ra === 2) { const x = a.toLowerCase(), y = b.toLowerCase(); return x === y ? 0 : x.localeCompare(y, 'es') < 0 ? -1 : 1; }
    return a === b ? 0 : a ? 1 : -1;
  }
  const one = v => (isArr(v) ? (v.h === 1 && v.w === 1 ? v.v[0][0] : err('value', 'ahí va un solo valor, no un rango')) : v);
  const arrOf = v => (isArr(v) ? v : new Arr([[v]]));
  const flat = v => (isArr(v) ? [].concat(...v.v) : [v]);
  const zero = v => (v == null ? 0 : v);
  const int = v => { const n = toNum(one(v)); return isErr(n) ? n : Math.trunc(n); };
  const transpose = m => (m.length ? m[0].map((_, j) => m.map(r => r[j])) : []);
  /* how many decimals are rounded, in the way of Excel: 2,675 rounds to 2,68 */
  const fix15 = x => (Number.isFinite(x) ? parseFloat(x.toPrecision(15)) : x);
  function rnd(x, n, mode) {
    const sgn = x < 0 ? -1 : 1; const a = fix15(Math.abs(x)); const s = String(a);
    const up = s.includes('e') ? a * Math.pow(10, n) : Number(s + 'e' + n);
    const r = mode === 0 ? Math.round(up) : mode > 0 ? Math.ceil(up) : Math.floor(up);
    const back = String(r).includes('e') ? r / Math.pow(10, n) : Number(r + 'e' + (-n));
    return sgn * back || 0;
  }

  /* ---------- reading a formula ---------- */
  const ID0 = /[A-Za-zÁÉÍÓÚÜÑáéíóúüñ_]/, IDC = /[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ_.]/;
  function lex(src) {
    const s = String(src).replace(/[“”„«»″]/g, '"').replace(/[−–—]/g, '-').replace(/[\u00a0\u2007\u202f]/g, ' ');
    const out = []; let i = 0;
    while (i < s.length) {
      const ch = s[i], rest = s.slice(i); let m;
      if (/\s/.test(ch)) { i++; continue; }
      if ((m = /^\d+(?:[.,]\d+)?(?:[eE][+-]?\d+)?/.exec(rest))) { out.push({ k: 'num', v: Number(m[0].replace(',', '.')) }); i += m[0].length; continue; }
      if (ch === '"') {
        m = /^"((?:[^"]|"")*)"/.exec(rest);
        if (!m) throw new Fail('Falta cerrar las comillas de un texto.');
        out.push({ k: 'str', v: m[1].replace(/""/g, '"') }); i += m[0].length; continue;
      }
      if (ch === '$' || ID0.test(ch)) {
        const prev = out[out.length - 1], prev2 = out[out.length - 2];
        /* a cell, like B2 or $B$2, or a whole column after B: */
        if ((m = /^\$?[A-Za-z]{1,3}\$?\d{1,5}/.exec(rest)) && !IDC.test(s[i + m[0].length] || '') && !/^\s*\(/.test(s.slice(i + m[0].length))) {
          out.push({ k: 'ref', v: m[0] }); i += m[0].length; continue;
        }
        if ((m = /^\$?[A-Za-z]{1,3}(?=\s*:)/.exec(rest)) || (prev && prev.k === 'op' && prev.v === ':' && prev2 && prev2.k === 'col' && (m = /^\$?[A-Za-z]{1,3}(?![A-Za-z0-9_.(])/.exec(rest)))) {
          out.push({ k: 'col', v: m[0] }); i += m[0].length; continue;
        }
        if (ch === '$') throw new Fail('El signo $ va pegado a la letra o al número de una celda, como en $B$2.');
        let j = i; while (j < s.length && IDC.test(s[j])) j++;
        const name = s.slice(i, j);
        out.push({ k: /^\s*\(/.test(s.slice(j)) ? 'fn' : 'id', v: name }); i = j; continue;
      }
      const two = rest.slice(0, 2);
      if (two === '<=' || two === '>=' || two === '<>') { out.push({ k: 'op', v: two }); i += 2; continue; }
      if (ch === ';' || ch === ',') { out.push({ k: 'sep', v: ch }); i++; continue; }
      if ('+-*/^&=<>%():'.includes(ch)) { out.push({ k: 'op', v: ch }); i++; continue; }
      if (ch === '{' || ch === '}') throw new Fail('Las llaves no se usan en estas prácticas.');
      if (ch === "'") throw new Fail('Los textos van entre comillas dobles, así: "texto".');
      throw new Fail(`No se entiende el signo ${ch}.`);
    }
    return out;
  }
  const CMP = ['=', '<>', '<', '>', '<=', '>='];
  function parse(src) {
    let s = String(src == null ? '' : src).trim();
    if (!s || s === '=') throw new Fail('Escribí una fórmula.');
    if (s[0] !== '=') throw new Fail('Las fórmulas empiezan con el signo =.');
    const t = lex(s.slice(1)); let p = 0;
    const op = v => t[p] && t[p].k === 'op' && t[p].v === v;
    const binary = (next, ops) => () => {
      let a = next();
      while (t[p] && t[p].k === 'op' && ops.includes(t[p].v)) { const o = t[p++].v; a = { t: 'bin', op: o, a, b: next() }; }
      return a;
    };
    const unary = () => {
      if (op('-')) { p++; return { t: 'neg', a: unary() }; }
      if (op('+')) { p++; return unary(); }
      return range();
    };
    const post = () => { let a = unary(); while (op('%')) { p++; a = { t: 'pct', a }; } return a; };
    const pow = binary(post, ['^']), mul = binary(pow, ['*', '/']), add = binary(mul, ['+', '-']), cat = binary(add, ['&']), cmp = binary(cat, CMP);
    function range() {
      const a = primary();
      if (!op(':')) return a;
      p++;
      if (a.t !== 'ref') throw new Fail('El signo : va entre dos celdas, como en B2:B5.');
      const b = primary();
      if (b.t !== 'ref') throw new Fail('El signo : va entre dos celdas, como en B2:B5.');
      return { t: 'range', a, b };
    }
    function primary() {
      const k = t[p++];
      if (!k) throw new Fail('La fórmula quedó sin terminar.');
      if (k.k === 'num' || k.k === 'str') return { t: k.k, v: k.v };
      if (k.k === 'ref') return { t: 'ref', ...parseRef(k.v) };
      if (k.k === 'col') {
        if (!op(':')) throw new Fail('Una columna entera se escribe así: B:B.');
        p++; const e = t[p++];
        if (!e || e.k !== 'col') throw new Fail('Una columna entera se escribe así: B:B.');
        const a = colOf(k.v.replace('$', '')), b = colOf(e.v.replace('$', ''));
        return { t: 'cols', c1: Math.min(a, b), c2: Math.max(a, b), a1: k.v[0] === '$', a2: e.v[0] === '$' };
      }
      if (k.k === 'fn') {
        p++; /* the ( */
        const args = [];
        if (op(')')) { p++; return { t: 'fn', name: k.v, key: fname(k.v), args }; }
        for (;;) {
          if (t[p] && t[p].k === 'sep') { args.push({ t: 'empty' }); p++; continue; }
          if (op(')')) { args.push({ t: 'empty' }); p++; break; }
          args.push(cmp());
          if (t[p] && t[p].k === 'sep') { p++; if (op(')')) { args.push({ t: 'empty' }); p++; break; } continue; }
          if (op(')')) { p++; break; }
          if (!t[p]) throw new Fail(`Falta cerrar el paréntesis de ${k.v.toUpperCase()}.`);
          throw new Fail(`Entre los argumentos de ${k.v.toUpperCase()} va un punto y coma.`);
        }
        return { t: 'fn', name: k.v, key: fname(k.v), args };
      }
      if (k.k === 'id') {
        const u = fname(k.v);
        if (u === 'VERDADERO' || u === 'TRUE') return { t: 'bool', v: true };
        if (u === 'FALSO' || u === 'FALSE') return { t: 'bool', v: false };
        return { t: 'name', v: k.v, key: u };
      }
      if (k.k === 'op' && k.v === '(') {
        const e = cmp();
        if (!op(')')) throw new Fail('Falta cerrar un paréntesis.');
        p++; return { t: 'par', a: e };
      }
      if (k.k === 'op' && k.v === ')') throw new Fail('Sobra un paréntesis de cierre.');
      if (k.k === 'sep') throw new Fail('El punto y coma va entre los argumentos de una función.');
      throw new Fail(`Falta algo antes de ${k.v}.`);
    }
    const ast = cmp();
    if (p < t.length) {
      const k = t[p];
      if (k.k === 'op' && k.v === ')') throw new Fail('Sobra un paréntesis de cierre.');
      if (k.k === 'sep') throw new Fail('El punto y coma va entre los argumentos de una función.');
      throw new Fail('Falta un signo entre dos partes de la fórmula, como un +, un * o un &.');
    }
    return ast;
  }

  /* ---------- the sheet: data, formulas, and what each cell is worth ---------- */
  class Book {
    constructor(cells, names, today) { this.cells = cells; this.names = names || {}; this.today = today; this.memo = new Map(); this.busy = new Set(); this.rows = 0; for (const k of cells.keys()) this.rows = Math.max(this.rows, +k.split(',')[1] + 1); }
    val(c, r) {
      const k = c + ',' + r;
      if (this.memo.has(k)) return this.memo.get(k);
      const x = this.cells.get(k); let v;
      if (!x) v = null;
      else if (x.f) {
        if (this.busy.has(k)) return err('ref', 'la fórmula usa su propia celda (una referencia circular)');
        this.busy.add(k);
        try { v = ev(x.f, this, null); } finally { this.busy.delete(k); }
        if (isArr(v) && v.h === 1 && v.w === 1) v = v.v[0][0];
        if (v == null) v = 0;
      } else v = x.v;
      this.memo.set(k, v); return v;
    }
    area(c1, r1, c2, r2) {
      const out = [];
      for (let r = r1; r <= r2; r++) { const row = []; for (let c = c1; c <= c2; c++) { const v = this.val(c, r); row.push(isArr(v) ? v.v[0][0] : v); } out.push(row); }
      return new Arr(out);
    }
  }
  function ev(n, B, sc) {
    switch (n.t) {
      case 'num': case 'str': case 'bool': return n.v;
      case 'empty': return null;
      case 'err': return new XErr(n.v, 'al copiar la fórmula, una celda quedó fuera de la planilla');
      case 'par': return ev(n.a, B, sc);
      case 'ref': { const v = B.val(n.c, n.r); return isArr(v) ? v.v[0][0] : v; }
      case 'range': return B.area(Math.min(n.a.c, n.b.c), Math.min(n.a.r, n.b.r), Math.max(n.a.c, n.b.c), Math.max(n.a.r, n.b.r));
      case 'cols': return B.area(n.c1, 0, n.c2, Math.max(0, Math.min(B.rows, MAX_R) - 1));
      case 'name': return nameVal(n, B, sc);
      case 'neg': return map1(ev(n.a, B, sc), x => { const y = toNum(x); return isErr(y) ? y : -y; });
      case 'pct': return map1(ev(n.a, B, sc), x => { const y = toNum(x); return isErr(y) ? y : y / 100; });
      case 'bin': return bin(n.op, ev(n.a, B, sc), ev(n.b, B, sc));
      case 'fn': return call(n, B, sc);
    }
    return err('value');
  }
  function nameVal(n, B, sc) {
    for (let s = sc; s; s = s.up) if (s.vars.has(n.key)) return s.vars.get(n.key);
    const r = B.names[n.key];
    if (r) return B.area(r.c1, r.r1, r.c2, r.r2);
    return err('name', `no existe el nombre ${n.v}; si es un texto, va entre comillas: "${n.v}"`);
  }
  const map1 = (v, f) => (isArr(v) ? new Arr(v.v.map(row => row.map(f))) : f(v));
  /* several values or ranges at once, cell by cell: a single value goes with every cell */
  function zipN(list, f) {
    let h = 1, w = 1;
    for (const a of list) if (isArr(a)) { h = Math.max(h, a.h); w = Math.max(w, a.w); }
    const at = (a, i, j) => { if (!isArr(a)) return a; const row = a.h === 1 ? a.v[0] : a.v[i]; return row ? row[a.w === 1 ? 0 : j] : undefined; };
    return new Arr(Array.from({ length: h }, (_, i) => Array.from({ length: w }, (_, j) => {
      const xs = list.map(a => at(a, i, j));
      return xs.some((x, k) => x === undefined && isArr(list[k])) ? err('na', 'los rangos no tienen el mismo tamaño') : f(...xs);
    })));
  }
  function bin(op, a, b) {
    if (isArr(a) && a.h === 1 && a.w === 1) a = a.v[0][0];
    if (isArr(b) && b.h === 1 && b.w === 1) b = b.v[0][0];
    if (isArr(a) || isArr(b)) return zipN([a, b], (x, y) => bin(op, x, y));
    if (isErr(a)) return a;
    if (isErr(b)) return b;
    if (op === '&') return text(a) + text(b);
    if (CMP.includes(op)) {
      const c = compare(a, b);
      return op === '=' ? c === 0 : op === '<>' ? c !== 0 : op === '<' ? c < 0 : op === '>' ? c > 0 : op === '<=' ? c <= 0 : c >= 0;
    }
    const x = toNum(a); if (isErr(x)) return x;
    const y = toNum(b); if (isErr(y)) return y;
    let r;
    if (op === '+') r = x + y;
    else if (op === '-') r = x - y;
    else if (op === '*') r = x * y;
    else if (op === '/') { if (y === 0) return err('div0', 'se divide por cero, o por una celda vacía'); r = x / y; }
    else { if (x === 0 && y < 0) return err('div0', 'se divide por cero'); r = Math.pow(x, y); }
    return Number.isFinite(r) ? r : err('num', 'el resultado no existe o es demasiado grande');
  }

  /* ---------- functions ---------- */
  const F = {}, ES = [];
  const def = (names, min, max, f, o) => { const ns = names.split(' '); ES.push(ns[0]); for (const n of ns) F[n] = Object.assign({ f, min, max }, o); };
  const L = { lift: true };
  function call(n, B, sc) {
    const d = F[n.key];
    if (!d) return err('name', `no existe la función ${n.name.toUpperCase()}; revisá cómo se escribe`);
    const k = n.args.length;
    if (k < d.min || k > d.max) {
      const many = d.max > 30 ? `al menos ${d.min}` : d.min === d.max ? String(d.min) : `de ${d.min} a ${d.max}`;
      return err('value', `${n.key} lleva ${many} ${d.min === 1 && d.max === 1 ? 'argumento' : 'argumentos'}${k > d.max ? ' y tiene de más' : ''}`);
    }
    if (d.lazy) return d.f(n.args, B, sc);
    /* a single cell passed to a function counts as a range of one cell, the way Excel sees it */
    const args = n.args.map(a => { if (a.t !== 'ref') return ev(a, B, sc); const v = B.val(a.c, a.r); return new Arr([[isArr(v) ? v.v[0][0] : v]]); });
    return d.lift ? lifted(d.f, args) : d.f(args, B);
  }
  /* a function of single values given a range: one result per cell */
  function lifted(f, args) {
    if (!args.some(a => isArr(a) && (a.h > 1 || a.w > 1))) return f(args.map(a => (isArr(a) ? a.v[0][0] : a)));
    return zipN(args, (...xs) => f(xs));
  }
  /* numbers for each argument, or the first error */
  const NF = fn => xs => {
    const ns = [];
    for (const x of xs) { if (x === undefined) { ns.push(undefined); continue; } const v = toNum(x); if (isErr(v)) return v; ns.push(v); }
    const r = fn(...ns);
    return typeof r === 'number' && !Number.isFinite(r) ? err('num', 'el resultado no existe o es demasiado grande') : r;
  };
  /* values as they come, after stopping at the first error */
  const VF = fn => xs => { const e = xs.find(isErr); return e || fn(...xs); };
  /* the numbers of the arguments: in a range only numbers count; written right in the formula, numbers, logicals and numbers in text */
  function gather(args) {
    const out = [];
    for (const a of args) {
      if (a === undefined) continue;
      if (isArr(a)) { for (const x of flat(a)) { if (isErr(x)) return x; if (typeof x === 'number') out.push(x); } continue; }
      if (isErr(a)) return a;
      if (a == null) continue;
      const n = toNum(a); if (isErr(n)) return n; out.push(n);
    }
    return out;
  }
  const sum = xs => xs.reduce((a, b) => a + b, 0);
  def('SUMA SUM', 1, 255, args => { const xs = gather(args); return isErr(xs) ? xs : sum(xs); });
  def('PROMEDIO AVERAGE', 1, 255, args => { const xs = gather(args); return isErr(xs) ? xs : xs.length ? sum(xs) / xs.length : err('div0', 'no hay números para promediar'); });
  def('MAX', 1, 255, args => { const xs = gather(args); return isErr(xs) ? xs : xs.length ? Math.max(...xs) : 0; });
  def('MIN', 1, 255, args => { const xs = gather(args); return isErr(xs) ? xs : xs.length ? Math.min(...xs) : 0; });
  def('PRODUCTO PRODUCT', 1, 255, args => { const xs = gather(args); return isErr(xs) ? xs : xs.reduce((a, b) => a * b, 1); });
  def('MEDIANA MEDIAN', 1, 255, args => {
    const xs = gather(args); if (isErr(xs)) return xs; if (!xs.length) return err('num', 'no hay números');
    xs.sort((a, b) => a - b); const m = xs.length >> 1; return xs.length % 2 ? xs[m] : (xs[m - 1] + xs[m]) / 2;
  });
  const kth = big => ([a, k]) => {
    const xs = gather([a]); if (isErr(xs)) return xs; const n = int(k); if (isErr(n)) return n;
    if (n < 1 || n > xs.length) return err('num', `el rango tiene ${xs.length} números`);
    xs.sort((p, q) => (big ? q - p : p - q)); return xs[n - 1];
  };
  def('K.ESIMO.MAYOR LARGE', 2, 2, kth(true));
  def('K.ESIMO.MENOR SMALL', 2, 2, kth(false));
  def('CONTAR COUNT', 1, 255, args => {
    let n = 0;
    for (const a of args) {
      if (isArr(a)) { for (const x of flat(a)) if (typeof x === 'number') n++; }
      else if (typeof a === 'number' || typeof a === 'boolean' || (typeof a === 'string' && numText(a) != null)) n++;
    }
    return n;
  });
  def('CONTARA COUNTA', 1, 255, args => { let n = 0; for (const a of args) { if (a === undefined) continue; if (isArr(a)) { for (const x of flat(a)) if (x != null) n++; } else if (a != null) n++; } return n; });
  def('CONTAR.BLANCO COUNTBLANK', 1, 1, ([a]) => flat(a).filter(x => x == null || x === '').length);
  def('REDONDEAR ROUND', 2, 2, NF((x, n) => rnd(x, Math.trunc(n), 0)), L);
  def('REDONDEAR.MAS ROUNDUP', 2, 2, NF((x, n) => rnd(x, Math.trunc(n), 1)), L);
  def('REDONDEAR.MENOS ROUNDDOWN', 2, 2, NF((x, n) => rnd(x, Math.trunc(n), -1)), L);
  def('TRUNCAR TRUNC', 1, 2, NF((x, n) => rnd(x, Math.trunc(n || 0), -1)), L);
  def('ENTERO INT', 1, 1, NF(x => Math.floor(fix15(x))), L);
  def('ABS', 1, 1, NF(x => Math.abs(x)), L);
  def('SIGNO SIGN', 1, 1, NF(x => Math.sign(x)), L);
  def('RESIDUO MOD', 2, 2, NF((a, b) => (b === 0 ? err('div0', 'se divide por cero') : fix15(a - b * Math.floor(a / b)))), L);
  def('POTENCIA POWER', 2, 2, NF((a, b) => Math.pow(a, b)), L);
  def('RAIZ SQRT', 1, 1, NF(x => (x < 0 ? err('num', 'un número negativo no tiene raíz') : Math.sqrt(x))), L);
  def('PI', 0, 0, () => Math.PI);

  /* criteria of CONTAR.SI and the others: 5, ">100", "<>Comida", "Com*", "" */
  function wild(s, anchored) {
    let re = '';
    for (let i = 0; i < s.length; i++) {
      const ch = s[i];
      if (ch === '~' && i + 1 < s.length && '*?~'.includes(s[i + 1])) re += '\\' + s[++i];
      else if (ch === '*') re += '[\\s\\S]*';
      else if (ch === '?') re += '[\\s\\S]';
      else re += ch.replace(/[.+^${}()|[\]\\\/-]/g, '\\$&');
    }
    return new RegExp(anchored === false ? re : '^' + re + '$', 'i');
  }
  const BY = { '=': d => d === 0, '<>': d => d !== 0, '<': d => d < 0, '>': d => d > 0, '<=': d => d <= 0, '>=': d => d >= 0 };
  function crit(c) {
    c = one(c);
    if (isErr(c)) return c;
    if (typeof c === 'number') return v => typeof v === 'number' && near(v, c);
    if (typeof c === 'boolean') return v => v === c;
    let s = c == null ? '' : String(c), op = '=';
    const m = /^(<=|>=|<>|=|<|>)/.exec(s);
    if (m) { op = m[1]; s = s.slice(op.length); }
    if (s === '') return op === '<>' ? v => v != null && v !== '' : op === '=' ? v => v == null || v === '' : () => false;
    const n = numText(s);
    if (n != null) return v => (typeof v === 'number' ? BY[op](compare(v, n)) : op === '<>');
    const u = fname(s);
    if (['VERDADERO', 'TRUE', 'FALSO', 'FALSE'].includes(u)) { const b = u === 'VERDADERO' || u === 'TRUE'; return v => (op === '=' ? v === b : op === '<>' ? v !== b : false); }
    if (op === '=' || op === '<>') { const re = wild(s); return v => { const hit = typeof v === 'string' && re.test(v); return op === '=' ? hit : !hit; }; }
    return v => typeof v === 'string' && BY[op](compare(v, s));
  }
  /* pairs of range and criterion, all of the same size as the first */
  function pairs(args, shape) {
    if (args.length % 2) return err('value', 'cada rango lleva su criterio');
    const out = [];
    for (let i = 0; i < args.length; i += 2) {
      const R = arrOf(args[i]); const m = crit(args[i + 1]); if (isErr(m)) return m;
      if (shape && (R.h !== shape.h || R.w !== shape.w)) return err('value', 'los rangos tienen que tener el mismo tamaño');
      shape = shape || R; out.push([R, m]);
    }
    return out;
  }
  function ifs(S, ps) {
    const out = [];
    for (let i = 0; i < S.h; i++) for (let j = 0; j < S.w; j++) if (ps.every(([R, m]) => m(R.v[i][j]))) out.push(S.v[i][j]);
    return out;
  }
  const numsIn = xs => { const e = xs.find(isErr); return e || xs.filter(x => typeof x === 'number'); };
  def('CONTAR.SI COUNTIF', 2, 2, ([r, c]) => { const m = crit(c); return isErr(m) ? m : flat(arrOf(r)).filter(m).length; });
  def('SUMAR.SI SUMIF', 2, 3, ([r, c, s]) => {
    const R = arrOf(r), m = crit(c); if (isErr(m)) return m;
    const S = s === undefined ? R : arrOf(s); const xs = numsIn(ifs(new Arr(R.v.map((row, i) => row.map((_, j) => (S.v[i] ? S.v[i][j] : null)))), [[R, m]]));
    return isErr(xs) ? xs : sum(xs);
  });
  def('PROMEDIO.SI AVERAGEIF', 2, 3, ([r, c, s]) => {
    const R = arrOf(r), m = crit(c); if (isErr(m)) return m;
    const S = s === undefined ? R : arrOf(s); const xs = numsIn(ifs(new Arr(R.v.map((row, i) => row.map((_, j) => (S.v[i] ? S.v[i][j] : null)))), [[R, m]]));
    return isErr(xs) ? xs : xs.length ? sum(xs) / xs.length : err('div0', 'ninguna celda cumple el criterio');
  });
  def('CONTAR.SI.CONJUNTO COUNTIFS', 2, 254, args => { const ps = pairs(args); return isErr(ps) ? ps : ifs(ps[0][0], ps).length; });
  const ifsAgg = (f, none) => ([s, ...rest]) => {
    const S = arrOf(s); const ps = pairs(rest, S); if (isErr(ps)) return ps;
    const xs = numsIn(ifs(S, ps)); if (isErr(xs)) return xs;
    return xs.length ? f(xs) : none;
  };
  def('SUMAR.SI.CONJUNTO SUMIFS', 3, 255, ifsAgg(sum, 0));
  def('PROMEDIO.SI.CONJUNTO AVERAGEIFS', 3, 255, ifsAgg(xs => sum(xs) / xs.length, err('div0', 'ninguna celda cumple los criterios')));
  def('MAX.SI.CONJUNTO MAXIFS', 3, 255, ifsAgg(xs => Math.max(...xs), 0));
  def('MIN.SI.CONJUNTO MINIFS', 3, 255, ifsAgg(xs => Math.min(...xs), 0));

  /* logic */
  const branch = (node, B, sc) => (node.t === 'empty' ? 0 : ev(node, B, sc));
  def('SI IF', 2, 3, (a, B, sc) => {
    const c = ev(a[0], B, sc);
    if (isArr(c) && (c.h > 1 || c.w > 1)) {
      const yes = branch(a[1], B, sc), no = a.length > 2 ? branch(a[2], B, sc) : false;
      return zipN([c, yes, no], (cc, y, n) => { const t = truth(cc); return isErr(t) ? t : zero(t ? y : n); });
    }
    const t = truth(c); if (isErr(t)) return t;
    return t ? branch(a[1], B, sc) : a.length > 2 ? branch(a[2], B, sc) : false;
  }, { lazy: true });
  function logic(args, all) {
    let seen = false, acc = all;
    for (const a of args) {
      if (a === undefined) continue;
      const xs = isArr(a) ? flat(a).filter(x => typeof x === 'boolean' || typeof x === 'number' || isErr(x)) : [a];
      for (const x of xs) { const t = truth(x); if (isErr(t)) return t; seen = true; acc = all ? acc && t : acc || t; }
    }
    return seen ? acc : err('value', 'no hay condiciones para evaluar');
  }
  def('Y AND', 1, 255, args => logic(args, true));
  def('O OR', 1, 255, args => logic(args, false));
  def('NO NOT', 1, 1, xs => { const t = truth(xs[0]); return isErr(t) ? t : !t; }, L);
  def('SI.ERROR IFERROR', 2, 2, (a, B, sc) => {
    const v = ev(a[0], B, sc);
    if (isArr(v)) { const alt = branch(a[1], B, sc); return zipN([v, alt], (x, y) => (isErr(x) ? zero(y) : x)); }
    return isErr(v) ? branch(a[1], B, sc) : v;
  }, { lazy: true });
  def('SI.ND IFNA', 2, 2, (a, B, sc) => { const v = ev(a[0], B, sc); return isErr(v) && v.e === ERR.na ? branch(a[1], B, sc) : v; }, { lazy: true });
  def('SI.CONJUNTO IFS', 2, 254, (a, B, sc) => {
    if (a.length % 2) return err('value', 'cada condición lleva su resultado');
    for (let i = 0; i < a.length; i += 2) { const t = truth(ev(a[i], B, sc)); if (isErr(t)) return t; if (t) return branch(a[i + 1], B, sc); }
    return err('na', 'no se cumplió ninguna de las condiciones');
  }, { lazy: true });
  def('CAMBIAR SWITCH', 3, 254, (a, B, sc) => {
    const x = one(ev(a[0], B, sc)); if (isErr(x)) return x;
    let i = 1;
    for (; i + 1 < a.length; i += 2) { const v = one(ev(a[i], B, sc)); if (isErr(v)) return v; if (compare(x, v) === 0) return branch(a[i + 1], B, sc); }
    return i < a.length ? branch(a[i], B, sc) : err('na', 'ningún caso coincide');
  }, { lazy: true });
  def('VERDADERO TRUE', 0, 0, () => true);
  def('FALSO FALSE', 0, 0, () => false);
  def('ESBLANCO ISBLANK', 1, 1, xs => xs[0] == null, L);
  def('ESNUMERO ISNUMBER', 1, 1, xs => typeof xs[0] === 'number', L);
  def('ESTEXTO ISTEXT', 1, 1, xs => typeof xs[0] === 'string', L);
  def('ESERROR ISERROR', 1, 1, xs => isErr(xs[0]), L);

  /* dates */
  def('HOY TODAY', 0, 0, (xs, B) => B.today);
  def('FECHA DATE', 3, 3, NF((y, m, d) => {
    y = Math.trunc(y); if (y < 1900) y += 1900;
    const s = serialOf(y, Math.trunc(m), Math.trunc(d)); return s < 1 ? err('num', 'esa fecha no existe en la planilla') : s;
  }), L);
  def('DIA DAY', 1, 1, NF(s => ymd(s)[2]), L);
  def('MES MONTH', 1, 1, NF(s => ymd(s)[1]), L);
  def('AÑO YEAR', 1, 1, NF(s => ymd(s)[0]), L);
  def('DIAS DAYS', 2, 2, NF((a, b) => Math.trunc(a) - Math.trunc(b)), L);
  def('DIASEM WEEKDAY', 1, 2, NF((s, t) => { const d = wday(s), k = t === undefined ? 1 : t; return k === 1 ? d + 1 : k === 2 ? ((d + 6) % 7) + 1 : k === 3 ? (d + 6) % 7 : err('num', 'el tipo va de 1 a 3'); }), L);
  def('FIN.MES EOMONTH', 2, 2, NF((s, m) => { const [y, mo] = ymd(s); return serialOf(y, mo + Math.trunc(m) + 1, 0); }), L);
  def('FECHA.MES EDATE', 2, 2, NF((s, m) => {
    const [y, mo, d] = ymd(s); const k = Math.trunc(m); const last = ymd(serialOf(y, mo + k + 1, 0))[2];
    return serialOf(y, mo + k, Math.min(d, last));
  }), L);
  const holidays = h => { const xs = h === undefined ? [] : gather([h]); return isErr(xs) ? xs : new Set(xs.map(Math.trunc)); };
  const isWork = (s, hol) => { const d = wday(s); return d !== 0 && d !== 6 && !hol.has(s); };
  def('DIAS.LAB NETWORKDAYS', 2, 3, ([a, b, h]) => {
    let x = toNum(one(a)), y = toNum(one(b)); if (isErr(x)) return x; if (isErr(y)) return y;
    const hol = holidays(h); if (isErr(hol)) return hol;
    x = Math.trunc(x); y = Math.trunc(y); let sgn = 1; if (x > y) { [x, y] = [y, x]; sgn = -1; }
    let n = 0; for (let s = x; s <= y; s++) if (isWork(s, hol)) n++;
    return sgn * n;
  });
  def('DIA.LAB WORKDAY', 2, 3, ([a, b, h]) => {
    let s = toNum(one(a)), k = toNum(one(b)); if (isErr(s)) return s; if (isErr(k)) return k;
    const hol = holidays(h); if (isErr(hol)) return hol;
    s = Math.trunc(s); k = Math.trunc(k); const step = k < 0 ? -1 : 1;
    while (k !== 0) { s += step; if (isWork(s, hol)) k -= step; }
    return s;
  });
  def('SIFECHA DATEDIF', 3, 3, VF((a, b, u) => {
    const x = toNum(a), y = toNum(b); if (isErr(x)) return x; if (isErr(y)) return y;
    if (x > y) return err('num', 'la fecha de inicio es posterior a la final');
    const [y1, m1, d1] = ymd(x), [y2, m2, d2] = ymd(y); const U = fname(text(u));
    const months = (y2 - y1) * 12 + (m2 - m1) - (d2 < d1 ? 1 : 0);
    if (U === 'D') return Math.trunc(y) - Math.trunc(x);
    if (U === 'M') return months;
    if (U === 'Y') return Math.floor(months / 12);
    if (U === 'YM') return months % 12;
    if (U === 'MD') return d2 >= d1 ? d2 - d1 : d2 + ymd(serialOf(y2, m2, 0))[2] - d1;
    if (U === 'YD') { let s = serialOf(y2, m1, d1); if (s > Math.trunc(y)) s = serialOf(y2 - 1, m1, d1); return Math.trunc(y) - s; }
    return err('num', 'la unidad va entre comillas: "D", "M" o "Y"');
  }), L);

  /* text */
  const chars = v => Array.from(text(v));
  def('IZQUIERDA LEFT', 1, 2, VF((t, n) => { const k = n === undefined ? 1 : toNum(n); if (isErr(k)) return k; return k < 0 ? err('value', 'la cantidad no puede ser negativa') : chars(t).slice(0, Math.trunc(k)).join(''); }), L);
  def('DERECHA RIGHT', 1, 2, VF((t, n) => { const k = n === undefined ? 1 : toNum(n); if (isErr(k)) return k; if (k < 0) return err('value', 'la cantidad no puede ser negativa'); const c = chars(t); return c.slice(Math.max(0, c.length - Math.trunc(k))).join(''); }), L);
  def('EXTRAE MID', 3, 3, VF((t, a, n) => {
    const i = toNum(a), k = toNum(n); if (isErr(i)) return i; if (isErr(k)) return k;
    if (i < 1 || k < 0) return err('value', 'la posición empieza en 1 y la cantidad no puede ser negativa');
    return chars(t).slice(Math.trunc(i) - 1, Math.trunc(i) - 1 + Math.trunc(k)).join('');
  }), L);
  def('LARGO LEN', 1, 1, VF(t => chars(t).length), L);
  def('MAYUSC UPPER', 1, 1, VF(t => text(t).toLocaleUpperCase('es')), L);
  def('MINUSC LOWER', 1, 1, VF(t => text(t).toLocaleLowerCase('es')), L);
  def('NOMPROPIO PROPER', 1, 1, VF(t => text(t).toLocaleLowerCase('es').replace(/(^|[^\p{L}])(\p{L})/gu, (m, a, b) => a + b.toLocaleUpperCase('es'))), L);
  def('ESPACIOS TRIM', 1, 1, VF(t => text(t).replace(/ {2,}/g, ' ').replace(/^ +| +$/g, '')), L);
  def('ENCONTRAR FIND', 2, 3, VF((b, t, i) => {
    const k = i === undefined ? 1 : toNum(i); if (isErr(k)) return k;
    const q = text(b), p = k < 1 ? -1 : text(t).indexOf(q, Math.trunc(k) - 1);
    return p < 0 ? err('value', `"${q}" no aparece en el texto`) : p + 1;
  }), L);
  def('HALLAR SEARCH', 2, 3, VF((b, t, i) => {
    const k = i === undefined ? 1 : toNum(i); if (isErr(k)) return k;
    const q = text(b), s = text(t); if (k < 1) return err('value', 'la posición empieza en 1');
    const m = wild(q, false).exec(s.slice(Math.trunc(k) - 1));
    return m ? m.index + Math.trunc(k) : err('value', `"${q}" no aparece en el texto`);
  }), L);
  def('SUSTITUIR SUBSTITUTE', 3, 4, VF((t, a, b, n) => {
    const s = text(t), x = text(a), y = text(b); if (!x) return s;
    if (n === undefined) return s.split(x).join(y);
    const k = toNum(n); if (isErr(k)) return k; if (k < 1) return err('value', 'la vez va desde 1');
    let p = -1; for (let i = 0; i < Math.trunc(k); i++) { p = s.indexOf(x, p + 1); if (p < 0) return s; }
    return s.slice(0, p) + y + s.slice(p + x.length);
  }), L);
  def('REEMPLAZAR REPLACE', 4, 4, VF((t, a, n, y) => {
    const i = toNum(a), k = toNum(n); if (isErr(i)) return i; if (isErr(k)) return k;
    if (i < 1 || k < 0) return err('value', 'la posición empieza en 1');
    const c = chars(t); c.splice(Math.trunc(i) - 1, Math.trunc(k), text(y)); return c.join('');
  }), L);
  def('REPETIR REPT', 2, 2, VF((t, n) => { const k = toNum(n); if (isErr(k)) return k; return k < 0 || k > 500 ? err('value', 'la cantidad va de 0 a 500') : text(t).repeat(Math.trunc(k)); }), L);
  const joinAll = args => { let s = ''; for (const a of args) for (const x of flat(a)) { if (isErr(x)) return x; s += text(x); } return s; };
  def('CONCAT', 1, 255, joinAll);
  def('CONCATENAR CONCATENATE', 1, 255, joinAll);
  def('UNIRCADENAS TEXTJOIN', 3, 255, ([d, ig, ...rest]) => {
    const dd = one(d); if (isErr(dd)) return dd; const g = truth(one(ig)); if (isErr(g)) return g;
    const parts = [];
    for (const a of rest) for (const x of flat(a)) { if (isErr(x)) return x; const s = text(x); if (g && s === '') continue; parts.push(s); }
    return parts.join(text(dd));
  });
  def('VALOR VALUE', 1, 1, VF(t => { if (typeof t === 'number') return t; const n = numText(text(t)); return n == null ? err('value', `"${text(t)}" no se puede leer como un número`) : n; }), L);
  def('IGUAL EXACT', 2, 2, VF((a, b) => text(a) === text(b)), L);
  function fmtText(v, f) {
    const n = toNum(v); if (isErr(n)) return typeof v === 'string' ? v : n;
    const lf = f.toLowerCase();
    if (/[dmay]/.test(lf) && !/[0#]/.test(lf)) {
      const [y, m, d] = ymd(n); const w = wday(n);
      return f.replace(/dddd|ddd|dd|d|mmmm|mmm|mm|m|aaaa|yyyy|aa|yy/gi, tok => {
        switch (tok.toLowerCase()) {
          case 'dddd': return DAYS[w]; case 'ddd': return DAYS[w].slice(0, 3); case 'dd': return pad2(d); case 'd': return String(d);
          case 'mmmm': return MONTHS[m - 1]; case 'mmm': return MONTHS[m - 1].slice(0, 3); case 'mm': return pad2(m); case 'm': return String(m);
          case 'aaaa': case 'yyyy': return String(y); default: return String(y).slice(-2);
        }
      });
    }
    const m = /^(\$ ?)?(#\.##)?0(,(0+))?( ?%)?$/.exec(f.trim());
    if (!m) return err('value', 'ese formato no se usa en estas prácticas');
    const x = m[5] ? n * 100 : n, dec = m[4] ? m[4].length : 0;
    const s = m[2] ? fixed(x, dec) : fixed(x, dec).replace(/\./g, '');
    return (m[1] || '') + s + (m[5] || '');
  }
  def('TEXTO TEXT', 2, 2, VF((v, f) => fmtText(v, text(f))), L);

  /* looking things up */
  function exactIdx(list, x, wc, dir) {
    const re = wc && typeof x === 'string' && /[*?]/.test(x) ? wild(x) : null;
    for (let k = 0; k < list.length; k++) {
      const i = dir < 0 ? list.length - 1 - k : k; const v = list[i];
      if (re ? typeof v === 'string' && re.test(v) : v != null && !isErr(v) && compare(v, x) === 0) return i;
    }
    return -1;
  }
  /* the last value that is not bigger, in a list from small to big */
  function approxIdx(list, x, desc) {
    let best = -1;
    for (let i = 0; i < list.length; i++) {
      const v = list[i]; if (v == null || isErr(v) || rank(v) !== rank(x)) continue;
      const c = compare(v, x);
      if (desc ? c >= 0 : c <= 0) best = i; else break;
    }
    return best;
  }
  const showQ = x => (typeof x === 'string' ? `"${x}"` : show(x));
  def('BUSCARV VLOOKUP', 3, 4, ([x, t, c, m]) => {
    x = one(x); if (isErr(x)) return x; const T = arrOf(t); const col = int(c); if (isErr(col)) return col;
    if (col < 1) return err('value', 'las columnas se cuentan desde 1');
    if (col > T.w) return err('ref', `la tabla tiene ${T.w} ${T.w === 1 ? 'columna' : 'columnas'} y pediste la ${col}`);
    let exact = false; if (m !== undefined) { const b = truth(one(m)); if (isErr(b)) return b; exact = !b; }
    const keys = T.v.map(r => r[0]); const i = exact ? exactIdx(keys, x, true, 1) : approxIdx(keys, x);
    return i < 0 ? err('na', `no se encontró ${showQ(x)} en la primera columna`) : zero(T.v[i][col - 1]);
  });
  def('BUSCARH HLOOKUP', 3, 4, ([x, t, r, m]) => {
    x = one(x); if (isErr(x)) return x; const T = arrOf(t); const row = int(r); if (isErr(row)) return row;
    if (row < 1) return err('value', 'las filas se cuentan desde 1');
    if (row > T.h) return err('ref', `la tabla tiene ${T.h} filas y pediste la ${row}`);
    let exact = false; if (m !== undefined) { const b = truth(one(m)); if (isErr(b)) return b; exact = !b; }
    const i = exact ? exactIdx(T.v[0], x, true, 1) : approxIdx(T.v[0], x);
    return i < 0 ? err('na', `no se encontró ${showQ(x)} en la primera fila`) : zero(T.v[row - 1][i]);
  });
  def('BUSCARX XLOOKUP', 3, 6, ([x, l, r, nf, mm, sm]) => {
    x = one(x); if (isErr(x)) return x; const Lk = arrOf(l), R = arrOf(r);
    const vert = Lk.w === 1; if (!vert && Lk.h !== 1) return err('value', 'lo que se busca va en una sola fila o columna');
    const list = vert ? Lk.v.map(q => q[0]) : Lk.v[0];
    if ((vert ? R.h : R.w) !== list.length) return err('value', 'los dos rangos tienen que tener el mismo largo');
    const mode = mm == null ? 0 : int(mm), dir = sm == null ? 1 : int(sm);
    if (isErr(mode)) return mode; if (isErr(dir)) return dir;
    let i = exactIdx(list, x, mode === 2, dir);
    if (i < 0 && (mode === -1 || mode === 1)) {
      for (let k = 0; k < list.length; k++) {
        const v = list[k]; if (v == null || isErr(v) || rank(v) !== rank(x)) continue;
        const c = compare(v, x);
        if (mode === -1 ? c < 0 && (i < 0 || compare(v, list[i]) > 0) : c > 0 && (i < 0 || compare(v, list[i]) < 0)) i = k;
      }
    }
    if (i < 0) return nf === undefined || nf === null ? err('na', `no se encontró ${showQ(x)}`) : zero(one(nf));
    if (vert) { const row = R.v[i]; return row.length === 1 ? zero(row[0]) : new Arr([row.map(zero)]); }
    const col = R.v.map(q => q[i]); return col.length === 1 ? zero(col[0]) : new Arr(col.map(v => [zero(v)]));
  });
  def('INDICE INDEX', 2, 3, ([a, r, c]) => {
    const A = arrOf(a); let i = int(r); if (isErr(i)) return i;
    let j = c === undefined ? null : int(c); if (isErr(j)) return j;
    if (j == null) { if (A.h === 1) { j = i; i = 1; } else if (A.w === 1) j = 1; else j = 0; }
    if (i < 0 || j < 0 || i > A.h || j > A.w) return err('ref', 'la posición pedida está fuera del rango');
    if (i === 0 && j === 0) return A;
    if (i === 0) return new Arr(A.v.map(q => [zero(q[j - 1])]));
    if (j === 0) return new Arr([A.v[i - 1].map(zero)]);
    return zero(A.v[i - 1][j - 1]);
  });
  def('COINCIDIR MATCH', 2, 3, ([x, a, t]) => {
    x = one(x); if (isErr(x)) return x; const A = arrOf(a);
    if (A.h !== 1 && A.w !== 1) return err('na', 'se busca en una sola fila o columna');
    const list = A.w === 1 ? A.v.map(q => q[0]) : A.v[0];
    const ty = t === undefined ? 1 : int(t); if (isErr(ty)) return ty;
    const i = ty === 0 ? exactIdx(list, x, true, 1) : approxIdx(list, x, ty < 0);
    return i < 0 ? err('na', `no se encontró ${showQ(x)}`) : i + 1;
  });
  def('ELEGIR CHOOSE', 2, 255, ([n, ...xs]) => { const k = int(n); if (isErr(k)) return k; return k < 1 || k > xs.length ? err('value', `el número va de 1 a ${xs.length}`) : zero(xs[k - 1]); });
  def('FILAS ROWS', 1, 1, ([a]) => arrOf(a).h);
  def('COLUMNAS COLUMNS', 1, 1, ([a]) => arrOf(a).w);
  def('SUMAPRODUCTO SUMPRODUCT', 1, 255, args => {
    const As = args.map(arrOf); const h = As[0].h, w = As[0].w;
    if (As.some(A => A.h !== h || A.w !== w)) return err('value', 'los rangos tienen que tener el mismo tamaño');
    let t = 0;
    for (let i = 0; i < h; i++) for (let j = 0; j < w; j++) {
      let p = 1; for (const A of As) { const v = A.v[i][j]; if (isErr(v)) return v; p *= typeof v === 'number' ? v : 0; }
      t += p;
    }
    return t;
  });
  /* dynamic arrays: the result fills the cells below and to the right */
  const rowKey = row => JSON.stringify(row.map(v => (typeof v === 'string' ? v.toLowerCase() : v == null ? 0 : isErr(v) ? v.e : v)));
  const flag = v => (v == null ? false : truth(one(v)));
  def('UNICOS UNIQUE', 1, 3, ([a, bc, once]) => {
    const byCol = flag(bc), only = flag(once); if (isErr(byCol)) return byCol; if (isErr(only)) return only;
    const A = arrOf(a); const rows = byCol ? transpose(A.v) : A.v;
    const count = new Map(); for (const r of rows) { const k = rowKey(r); count.set(k, (count.get(k) || 0) + 1); }
    const seen = new Set(), out = [];
    for (const r of rows) { const k = rowKey(r); if (seen.has(k)) continue; seen.add(k); if (only && count.get(k) > 1) continue; out.push(r.map(zero)); }
    return out.length ? new Arr(byCol ? transpose(out) : out) : err('calc', 'no quedó ningún valor');
  });
  def('ORDENAR SORT', 1, 4, ([a, idx, ord, bc]) => {
    const k = idx == null ? 1 : int(idx), o = ord == null ? 1 : int(ord), byCol = flag(bc);
    for (const x of [k, o, byCol]) if (isErr(x)) return x;
    const A = arrOf(a); const rows = (byCol ? transpose(A.v) : A.v).map(r => r.slice());
    if (k < 1 || k > (rows[0] || []).length) return err('value', 'la columna para ordenar está fuera del rango');
    if (o !== 1 && o !== -1) return err('value', 'el orden es 1 (de menor a mayor) o -1 (de mayor a menor)');
    const key = r => r[k - 1];
    const sorted = rows.map((r, i) => [r, i]).sort((p, q) => {
      const x = key(p[0]), y = key(q[0]);
      if (x == null || y == null) return x == null && y == null ? p[1] - q[1] : x == null ? 1 : -1;
      return compare(x, y) * o || p[1] - q[1];
    }).map(p => p[0].map(zero));
    return new Arr(byCol ? transpose(sorted) : sorted);
  });
  def('FILTRAR FILTER', 2, 3, ([a, inc, empty]) => {
    const A = arrOf(a), I = arrOf(inc); let byRow;
    if (I.w === 1 && I.h === A.h) byRow = true; else if (I.h === 1 && I.w === A.w) byRow = false;
    else return err('value', 'la condición tiene que tener el mismo largo que el rango');
    const ts = (byRow ? I.v.map(r => r[0]) : I.v[0]).map(truth); const e = ts.find(isErr); if (e) return e;
    const out = byRow ? A.v.filter((_, i) => ts[i]) : A.v.map(r => r.filter((_, j) => ts[j]));
    if (!out.length || !out[0].length) return empty === undefined ? err('calc', 'ninguna fila cumple la condición') : zero(one(empty));
    return new Arr(out.map(r => r.map(zero)));
  });
  def('SECUENCIA SEQUENCE', 1, 4, NF((r, c, s, st) => {
    const h = Math.trunc(r), w = c === undefined ? 1 : Math.trunc(c), a = s === undefined ? 1 : s, d = st === undefined ? 1 : st;
    if (h < 1 || w < 1 || h * w > 200) return err('value', 'la cantidad de filas y columnas va de 1 a 200 celdas');
    return new Arr(Array.from({ length: h }, (_, i) => Array.from({ length: w }, (_, j) => a + (i * w + j) * d)));
  }));
  /* money: the payment of a loan, what savings become, what a future amount is worth today */
  def('PAGO PMT', 3, 5, NF((r, n, pv, fv, ty) => {
    fv = fv || 0; const t = ty ? 1 : 0; if (n === 0) return err('num', 'la cantidad de cuotas no puede ser cero');
    if (r === 0) return -(pv + fv) / n; const q = Math.pow(1 + r, n); return -(pv * q + fv) * r / ((1 + r * t) * (q - 1));
  }));
  def('VF FV', 3, 5, NF((r, n, pmt, pv, ty) => {
    pv = pv || 0; const t = ty ? 1 : 0;
    if (r === 0) return -(pv + pmt * n); const q = Math.pow(1 + r, n); return -(pv * q + pmt * (1 + r * t) * (q - 1) / r);
  }));
  def('VA PV', 3, 5, NF((r, n, pmt, fv, ty) => {
    fv = fv || 0; const t = ty ? 1 : 0;
    if (r === 0) return -(fv + pmt * n); const q = Math.pow(1 + r, n); return -(fv + pmt * (1 + r * t) * (q - 1) / r) / q;
  }));
  def('LET', 3, 253, (a, B, sc) => {
    if (a.length % 2 === 0) return err('value', 'LET lleva pares de nombre y valor, y al final el cálculo');
    const scope = { vars: new Map(), up: sc };
    for (let i = 0; i + 1 < a.length; i += 2) {
      if (a[i].t !== 'name') return err('value', 'en LET cada nombre va sin comillas y no puede parecerse a una celda, como B2');
      scope.vars.set(a[i].key, ev(a[i + 1], B, scope));
    }
    return ev(a[a.length - 1], B, scope);
  }, { lazy: true });

  /* ---------- an exercise: its sheet, the cells that get the formula, the formula copied to each ---------- */
  function cellsFrom(grid) {
    const cells = new Map(); let rows = 0, cols = 0;
    (Array.isArray(grid) ? grid : []).forEach((row, r) => (Array.isArray(row) ? row : []).forEach((x, c) => {
      let cell = null;
      if (typeof x === 'number' && Number.isFinite(x)) cell = { v: x };
      else if (typeof x === 'boolean') cell = { v: x };
      else if (typeof x === 'string' && x !== '') {
        if (x[0] === '=') { try { cell = { f: parse(x), src: x }; } catch (e) { cell = { v: err('name', e.message), src: x }; } }
        else cell = { v: x };
      } else if (x && typeof x === 'object' && typeof x.d === 'string') { const s = isoSerial(x.d); if (s != null) cell = { v: s, date: true }; }
      if (cell) { cells.set(c + ',' + r, cell); rows = Math.max(rows, r + 1); cols = Math.max(cols, c + 1); }
    }));
    return { cells, rows, cols };
  }
  function namesOf(st) {
    const out = {};
    for (const [k, v] of Object.entries((st && st.names) || {})) { const r = parseRange(v); if (r) out[fname(k)] = r; }
    return out;
  }
  function targets(st) {
    const t = parseRef(st && st.cell); if (!t) return [];
    const R = st.fill ? parseRange(st.fill) : null;
    if (!R) return [{ c: t.c, r: t.r }];
    const out = [];
    for (let r = R.r1; r <= R.r2; r++) for (let c = R.c1; c <= R.c2; c++) out.push({ c, r });
    return out;
  }
  /* a formula copied to another cell: what has no $ moves with it */
  function shift(n, dc, dr) {
    if (!n || typeof n !== 'object') return n;
    if (n.t === 'ref') { const c = n.ac ? n.c : n.c + dc, r = n.ar ? n.r : n.r + dr; return c < 0 || r < 0 ? { t: 'err', v: ERR.ref } : { ...n, c, r }; }
    if (n.t === 'range') { const a = shift(n.a, dc, dr), b = shift(n.b, dc, dr); return a.t === 'err' ? a : b.t === 'err' ? b : { ...n, a, b }; }
    if (n.t === 'cols') { const c1 = n.a1 ? n.c1 : n.c1 + dc, c2 = n.a2 ? n.c2 : n.c2 + dc; return c1 < 0 || c2 < 0 ? { t: 'err', v: ERR.ref } : { ...n, c1: Math.min(c1, c2), c2: Math.max(c1, c2) }; }
    const m = { ...n };
    if (n.a) m.a = shift(n.a, dc, dr);
    if (n.b) m.b = shift(n.b, dc, dr);
    if (n.args) m.args = n.args.map(x => shift(x, dc, dr));
    return m;
  }
  function book(st, cells, ast) {
    const B = new Book(new Map(cells), namesOf(st), todayOf(st));
    const ts = targets(st);
    if (ast && ts.length) { const o = ts[0]; for (const t of ts) B.cells.set(t.c + ',' + t.r, { f: shift(ast, t.c - o.c, t.r - o.r), mine: true }); }
    return B;
  }
  /* the same data with other numbers and texts: a formula that follows the cells still gives the same as the solution.
     A text or a number that the solution itself writes, like "Comida" in SUMAR.SI or the 7 of ">=7", stays as it is:
     a formula that points to a cell holding it is as right as the solution */
  function literals(n, out) {
    if (!n || typeof n !== 'object') return out;
    if (n.t === 'str') { const v = n.v.replace(/^(<=|>=|<>|=|<|>)/, ''); out.s.add(v.toLowerCase()); const x = numText(v); if (x != null) out.n.add(x); }
    if (n.t === 'num') out.n.add(n.v);
    for (const c of [n.a, n.b, ...(n.args || [])]) literals(c, out);
    return out;
  }
  function vary(cells, kind, keep) {
    const out = new Map(); let k = 0;
    const keys = [...cells.keys()].sort((a, b) => { const [ca, ra] = a.split(',').map(Number), [cb, rb] = b.split(',').map(Number); return ra - rb || ca - cb; });
    for (const key of keys) {
      const x = cells.get(key); k++;
      if (x.f || isErr(x.v)) { out.set(key, x); continue; }
      let v = x.v;
      if (typeof v === 'number' && !(keep && keep.n.has(v))) v = kind === 1 ? v * 2 + 3 : v + k;
      else if (typeof v === 'string' && !(keep && keep.s.has(v.toLowerCase()))) v = kind === 1 ? 'q' + v + 'z' : v + k;
      out.set(key, { ...x, v });
    }
    return out;
  }
  /* the texts of each column change places (below the first row, where the titles usually are):
     a formula that picks the rows by hand, like =B2+B4 instead of SUMAR.SI, stops giving the same */
  /* the rows change places: in each column, below the titles, the texts move one place among the texts and the
     numbers among the numbers. A column of numbers already in order (the steps of a lookup table) stays as it is */
  function rotate(cells) {
    const out = new Map(cells), cols = new Map();
    for (const [key, x] of cells) {
      const [c, r] = key.split(',').map(Number);
      if (r === 0 || x.f) continue;
      const kind = typeof x.v === 'string' ? 's' : typeof x.v === 'number' ? 'n' : '';
      if (!kind) continue;
      const k = kind + c; if (!cols.has(k)) cols.set(k, { c, rows: [] }); cols.get(k).rows.push(r);
    }
    for (const [k, { c, rows }] of cols) {
      rows.sort((a, b) => a - b);
      if (k[0] === 'n') {
        const v = rows.map(r => cells.get(c + ',' + r).v);
        if (v.every((x, i) => !i || x >= v[i - 1]) || v.every((x, i) => !i || x <= v[i - 1])) continue;
      }
      rows.forEach((r, i) => { const from = cells.get(c + ',' + rows[(i + 1) % rows.length]); out.set(c + ',' + r, { ...cells.get(c + ',' + r), v: from.v }); });
    }
    return out;
  }
  function usesCells(n, names) {
    if (!n || typeof n !== 'object') return false;
    if (n.t === 'ref' || n.t === 'range' || n.t === 'cols') return true;
    if (n.t === 'name' && names[n.key]) return true;
    return !!((n.a && usesCells(n.a, names)) || (n.b && usesCells(n.b, names)) || (n.args && n.args.some(x => usesCells(x, names))));
  }
  function same(a, b) {
    if (isArr(a) && a.h === 1 && a.w === 1) a = a.v[0][0];
    if (isArr(b) && b.h === 1 && b.w === 1) b = b.v[0][0];
    if (isArr(a) || isArr(b)) return isArr(a) && isArr(b) && a.h === b.h && a.w === b.w && a.v.every((row, i) => row.every((x, j) => same(x, b.v[i][j])));
    if (a == null) a = 0;
    if (b == null) b = 0;
    if (isErr(a) || isErr(b)) return isErr(a) && isErr(b) && a.e === b.e;
    if (typeof a === 'number' && typeof b === 'number') return a === b || Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a), Math.abs(b));
    return a === b;
  }
  const colFmt = (st, c) => (st && st.fmt && st.fmt[colName(c)]) || '';
  const why = v => (v && v.why ? ': ' + v.why : '');
  /* what the formula written gives, cell by cell, in the data of the exercise */
  function preview(st, src) {
    let ast; try { ast = parse(src); } catch (e) { return { msg: e.message, vals: null }; }
    const base = cellsFrom(st.grid).cells; const B = book(st, base, ast);
    const vals = targets(st).map(t => B.val(t.c, t.r));
    const e = vals.find(isErr);
    return { vals, msg: e ? `Da ${e.e}${why(e)}.` : '' };
  }
  /* is the formula right: the same result as the solution in every cell it is copied to, also with other data */
  function check(st, src) {
    let ast; try { ast = parse(src); } catch (e) { return { ok: false, kind: 'syntax', msg: e.message }; }
    const names = namesOf(st);
    if (!st.noref && !usesCells(ast, names)) return { ok: false, kind: 'noref', msg: 'Usá las celdas de la tabla en la fórmula, y no los números escritos a mano: así sigue sirviendo si cambian los datos.' };
    let sol; try { sol = parse(st.solution); } catch (e) { return { ok: false, kind: 'bad', msg: 'Este ejercicio tiene un problema.' }; }
    const ts = targets(st), base = cellsFrom(st.grid).cells;
    const keep = literals(sol, { s: new Set(), n: new Set() });
    const tries = st.vary === false ? [base] : [base, vary(base, 1, keep), vary(base, 2, keep), rotate(base)];
    for (let k = 0; k < tries.length; k++) {
      const mine = book(st, tries[k], ast), want = book(st, tries[k], sol);
      for (const t of ts) {
        const a = mine.val(t.c, t.r), b = want.val(t.c, t.r);
        if (same(a, b)) continue;
        if (k === 3) return { ok: false, kind: 'fragile', msg: 'Con estos datos da bien, pero si las filas cambian de lugar deja de dar. ¿Elegiste a mano alguna celda, como la del valor más alto o las que cumplen una condición? Dejá que la fórmula las encuentre sola.' };
        if (k > 0) return { ok: false, kind: 'fragile', msg: 'Con estos datos da bien, pero si cambian los números o los textos de la tabla deja de dar. ¿Escribiste a mano algo que está en una celda? Usá la referencia a esa celda.' };
        const where = ts.length > 1 ? `En ${A1(t.c, t.r)} tu fórmula` : 'Tu fórmula';
        const f = colFmt(st, t.c);
        if (isErr(a)) return { ok: false, kind: 'value', msg: `${where} da ${a.e}${why(a)}.` };
        if (isArr(a) && !isArr(b)) return { ok: false, kind: 'value', msg: `${where} devuelve varios valores y tenía que dar uno solo.` };
        const sa = show(a, f), sb = show(b, f);
        return { ok: false, kind: 'value', msg: sa === sb ? `${where} da un valor parecido, pero no igual: ${genText(+a)} en vez de ${genText(+b)}.` : `${where} da ${sa || 'una celda vacía'} y tenía que dar ${sb || 'una celda vacía'}.` };
      }
    }
    for (const m of st.must || []) {
      let re; try { re = new RegExp(m.re, 'i'); } catch { continue; }
      if (!re.test(src)) return { ok: false, kind: 'must', msg: m.msg };
    }
    return { ok: true, kind: 'ok', msg: '' };
  }
  /* the value of a formula in the data of an exercise (for the checks of construir.py and to show results) */
  function value(st, src) {
    const ast = parse(src); const B = book(st, cellsFrom(st.grid).cells, null);
    const v = ev(ast, B, null);
    return isArr(v) && v.h === 1 && v.w === 1 ? v.v[0][0] : v;
  }

  /* ---------- the table on screen ---------- */
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  /* o: { vals: results of the formula being written, cells: tap to write an address (fx), sel: the cell whose formula shows, done: checked } */
  function html(st, o) {
    o = o || {};
    const { cells, rows: r0, cols: c0 } = cellsFrom(st.grid);
    const B = new Book(cells, namesOf(st), todayOf(st));
    let rows = r0, cols = c0;
    const ts = st.type === 'formula' ? targets(st) : [];
    const put = new Map();
    const place = (c, r, v, cls) => { if (c < MAX_C && r < MAX_R) { put.set(c + ',' + r, { v, cls }); rows = Math.max(rows, r + 1); cols = Math.max(cols, c + 1); } };
    ts.forEach((t, i) => {
      const v = o.vals ? o.vals[i] : undefined;
      if (isArr(v) && (v.h > 1 || v.w > 1)) {
        const clash = v.v.some((row, a) => row.some((_, b) => (a || b) && (cells.has((t.c + b) + ',' + (t.r + a)) || ts.some(u => u.c === t.c + b && u.r === t.r + a)))) || t.r + v.h > MAX_R || t.c + v.w > MAX_C;
        if (clash) { place(t.c, t.r, err('spill', 'el resultado no entra: hay datos en las celdas donde se desparrama'), 'x'); return; }
        v.v.forEach((row, a) => row.forEach((x, b) => place(t.c + b, t.r + a, x, a || b ? 'sp' : 'x')));
      } else place(t.c, t.r, v === undefined ? '?' : v, v === undefined ? 'x q' : 'x');
    });
    const ask = st.ask ? parseRef(st.ask) : null;
    if (ask) { rows = Math.max(rows, ask.r + 1); cols = Math.max(cols, ask.c + 1); }
    let bar = '';
    if (st.type !== 'formula') {
      const pick = parseRef(o.sel) || ask || parseRef(st.sel) || (() => { for (const [k, x] of [...cells].sort((p, q) => { const [pc, pr] = p[0].split(',').map(Number), [qc, qr] = q[0].split(',').map(Number); return pr - qr || pc - qc; })) if (x.f) { const [c, r] = k.split(',').map(Number); return { c, r }; } return null; })();
      if (pick) {
        const x = cells.get(pick.c + ',' + pick.r);
        const shownF = x && x.src ? x.src : x ? show(x.v, x.date ? 'fecha' : colFmt(st, pick.c)) : '';
        bar = `<div class="xfb"><span class="xfa">${A1(pick.c, pick.r)}</span><span class="xfx" aria-hidden="true">fx</span><code>${esc(shownF)}</code></div>`;
      }
      o.pick = pick;
    }
    const head = `<tr><th class="xk" aria-hidden="true"></th>${Array.from({ length: cols }, (_, c) => `<th scope="col">${colName(c)}</th>`).join('')}</tr>`;
    let body = '';
    for (let r = 0; r < rows; r++) {
      body += `<tr><th scope="row">${r + 1}</th>`;
      for (let c = 0; c < cols; c++) {
        const k = c + ',' + r, x = cells.get(k), p = put.get(k), a = A1(c, r);
        let v, cls = '';
        if (p) { v = p.v; cls = p.cls; }
        else if (ask && ask.c === c && ask.r === r && !o.done) { v = '?'; cls = 'q'; }
        else if (x) { v = x.f ? B.val(c, r) : x.v; if (x.f) cls = 'f'; }
        else v = null;
        const fmt = x && x.date ? 'fecha' : colFmt(st, c);
        const txt = v === '?' && cls === 'q' ? '?' : show(isArr(v) ? v.v[0][0] : v, fmt);
        const kind = isErr(v) ? 'e' : typeof v === 'number' && cls !== 'q' ? 'n' : typeof v === 'boolean' ? 'l' : 't';
        const on = o.pick && o.pick.c === c && o.pick.r === r ? ' on' : '';
        const classes = `${kind}${cls ? ' ' + cls : ''}${on}`;
        const label = `${a}: ${txt || 'vacía'}`;
        const inner = o.cells && !o.done ? `<button class="xc" data-act="xcell" data-a="${a}" tabindex="-1" aria-label="${esc(label)}. Escribir ${a}">${esc(txt)}</button>`
          : o.tap ? `<button class="xc" data-act="xsel" data-a="${a}" aria-label="${esc(label)}${x && x.src ? '. Ver la fórmula' : ''}" aria-pressed="${on ? 'true' : 'false'}">${esc(txt)}</button>`
          : `<span class="xc">${esc(txt)}</span>`;
        body += `<td class="${classes}">${inner}</td>`;
      }
      body += '</tr>';
    }
    return `<div class="xg" data-key="xg">${bar}<div class="xsc"><table class="xt"><thead>${head}</thead><tbody>${body}</tbody></table></div></div>`;
  }

  /* functions whose name starts with what is being typed, the most used first */
  const POP = ['SUMA', 'SI', 'PROMEDIO', 'CONTAR.SI', 'BUSCARV', 'BUSCARX', 'MAX', 'MIN', 'CONTAR', 'CONTARA', 'SUMAR.SI', 'REDONDEAR', 'SI.ERROR', 'HOY', 'Y', 'O', 'FECHA', 'TEXTO', 'CONTAR.SI.CONJUNTO', 'SUMAR.SI.CONJUNTO', 'INDICE', 'COINCIDIR'];
  const rankOf = n => { const i = POP.indexOf(n); return i < 0 ? 100 + ES.indexOf(n) : i; };
  function suggest(prefix, n) {
    const p = fname(prefix); if (!p) return [];
    return ES.filter(x => x.startsWith(p) && x !== p).sort((a, b) => rankOf(a) - rankOf(b)).slice(0, n || 4);
  }
  return { ERR, XErr, Arr, Fail, parse, check, preview, value, html, show, same, targets, cellsFrom, parseRef, parseRange, colName, A1, FMTS, isErr, isArr, text, numText, suggest, NAMES: ES, FUNCS: Object.keys(F) };
})();
