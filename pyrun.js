/* Ejecutar Python desde la app: un hilo aparte (pyworker.js) con Pyodide, que se abre la primera vez que hace falta.
   PY.run(código, { stdin, tests, files }) devuelve { out, err }. Un programa que tarda demasiado se corta y el hilo se vuelve a abrir.
   PY.verdict(ejercicio, resultado, código) dice si un ejercicio de escribir código quedó bien y, si no, por qué. */
window.PY = (() => {
  let w = null, seq = 0, state = 'idle', bootTimer = null;
  const wait = new Map(), subs = new Set();
  const LOAD_MS = 120000, RUN_MS = 10000;
  const tell = () => subs.forEach(f => { try { f(state); } catch {} });
  function setState(s) { if (state !== s) { state = s; tell(); } }
  function fail(id, type, msg) { const p = wait.get(id); if (!p) return; wait.delete(id); clearTimeout(p.t); p.res({ out: p.partial || '', err: { type, msg: msg || '', line: null, phase: 'run' } }); }
  function kill(why) {
    if (w) { try { w.terminate(); } catch {} w = null; }
    clearTimeout(bootTimer);
    for (const id of [...wait.keys()]) fail(id, why || 'Tiempo');
    setState('idle');
  }
  function worker() {
    if (w) return w;
    if (typeof Worker !== 'function') { setState('fail'); return null; }
    try { w = new Worker('pyworker.js'); } catch { setState('fail'); return null; }
    setState('loading');
    w.onmessage = e => {
      const m = e.data || {};
      if (m.type === 'ready') { clearTimeout(bootTimer); setState('ready'); for (const p of wait.values()) arm(p); return; }
      if (m.type === 'fail') { kill('SinPython'); setState('fail'); return; }
      const p = wait.get(m.id); if (!p) return;
      wait.delete(m.id); clearTimeout(p.t);
      if (m.err && m.err.type === 'SinPython') { kill('SinPython'); setState('fail'); }
      else setState('ready');
      p.res({ out: m.out || '', err: m.err || null });
    };
    w.onerror = () => { kill('SinPython'); setState('fail'); };
    w.postMessage({ type: 'warm' });
    /* the first time it downloads Python (about 6 MB): without connection it can take long or not arrive */
    bootTimer = setTimeout(() => { if (state === 'loading') { kill('SinPython'); setState('fail'); } }, LOAD_MS);
    return w;
  }
  /* a program gets its time once Python is ready; while it loads, it waits */
  function arm(p) { clearTimeout(p.t); p.t = setTimeout(() => { if (wait.has(p.id)) kill('Tiempo'); }, RUN_MS); }
  function run(code, opt) {
    const o = opt || {};
    return new Promise(res => {
      if (state === 'fail') setState('idle');
      const wk = worker();
      if (!wk) { res({ out: '', err: { type: 'SinPython', msg: '', line: null, phase: 'boot' } }); return; }
      const id = ++seq; const p = { id, res, t: null };
      wait.set(id, p);
      if (state === 'ready') arm(p);
      wk.postMessage({ id, code: String(code || ''), stdin: o.stdin || [], tests: o.tests || '', files: o.files || null, limit: o.limit || 200000 });
    });
  }
  const warm = () => { if (state === 'idle' || state === 'fail') worker(); };

  /* ---------- what an error means, said simply ---------- */
  const SAY = {
    SyntaxError: 'Python no entiende cómo está escrita una línea: revisá paréntesis, comillas y los dos puntos.',
    IndentationError: 'La sangría no es la que corresponde: revisá los espacios al principio de la línea.',
    TabError: 'Se mezclaron espacios y tabulaciones en la sangría: usá solo espacios.',
    NameError: 'Usaste un nombre que Python no conoce: revisá cómo está escrito y que tenga un valor antes de usarlo.',
    TypeError: 'Juntaste tipos de datos que no van juntos, como un texto y un número.',
    ValueError: 'El valor no sirve para esa operación, como convertir en número un texto que no lo es.',
    ZeroDivisionError: 'Hay una división por cero.',
    IndexError: 'Pediste una posición que no existe.',
    KeyError: 'Pediste una clave que el diccionario no tiene.',
    AttributeError: 'Ese dato no tiene el método o el atributo que usaste.',
    EOFError: 'El programa pidió con input() más datos de los que hay.',
    RecursionError: 'La función se llama a sí misma sin parar: le falta un caso que corte.',
    FileNotFoundError: 'El archivo que querés abrir no existe.',
    UnboundLocalError: 'Usaste una variable de la función antes de darle un valor.',
    AssertionError: 'Una comprobación no se cumplió.',
    ModuleNotFoundError: 'Ese módulo no está disponible acá.',
    ImportError: 'No se pudo importar lo que pediste.',
    OverflowError: 'El número quedó demasiado grande.',
    BucleInfinito: 'El programa no termina: puede que un bucle nunca corte.',
    Tiempo: 'El programa tardó demasiado y se cortó: puede que un bucle nunca corte.',
    SinPython: 'No se pudo abrir Python en este dispositivo. La primera vez hace falta conexión a internet.'
  };
  function explain(err) {
    if (!err) return '';
    return SAY[err.type] || 'El programa se cortó por un error.';
  }
  /* the error as Python says it, with the line */
  function errLine(err) {
    if (!err || /^(BucleInfinito|Tiempo|SinPython)$/.test(err.type)) return '';
    return err.type + (err.msg ? ': ' + err.msg : '') + (err.line ? ` (línea ${err.line})` : '');
  }

  /* ---------- checking an exercise ---------- */
  const tidy = s => String(s == null ? '' : s).replace(/\r/g, '').split('\n').map(l => l.replace(/\s+$/, '')).join('\n').replace(/\n+$/, '');
  const noComments = src => String(src || '').split('\n').map(l => l.replace(/(^|\s)#.*$/, '')).join('\n');
  /* { ok, kind: 'error' | 'tests' | 'output' | 'must' | 'empty', msg } */
  function verdict(st, res, src) {
    if (!String(src || '').trim()) return { ok: false, kind: 'empty', msg: 'Escribí tu código antes de comprobar.' };
    const err = res && res.err;
    if (err && err.type === 'SinPython') return { ok: false, kind: 'nopy', msg: explain(err) };
    if (err && (err.phase !== 'tests' || err.type !== 'AssertionError')) return { ok: false, kind: 'error', msg: explain(err), line: errLine(err) };
    if (err) return { ok: false, kind: 'tests', msg: err.msg || 'Tu código no hace lo que pide la consigna.' };
    if (st.expect != null && tidy(res.out) !== tidy(st.expect)) return { ok: false, kind: 'output', msg: 'Tu programa no muestra lo que pide la consigna.' };
    const clean = noComments(src);
    for (const m of st.must || []) {
      let re = null; try { re = new RegExp(m.re); } catch {}
      if (re && !re.test(clean)) return { ok: false, kind: 'must', msg: m.msg };
    }
    return { ok: true, kind: 'ok', msg: '' };
  }

  return { run, warm, kill, verdict, explain, errLine, tidy, state: () => state, on: f => { subs.add(f); return () => subs.delete(f); } };
})();
