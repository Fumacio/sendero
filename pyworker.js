/* Python de verdad (Pyodide) en un hilo aparte, para que un programa largo o un bucle que no termina no congele la app.
   Recibe { id, code, stdin, tests } y contesta { id, out, err } con lo que el programa mostró y, si falló, el error.
   input() toma los renglones de stdin en orden y, como en una terminal, lo que pregunta y lo que se escribe se ven en la salida.
   tests: código que se ejecuta después, con las variables y funciones del programa, para comprobar que hace lo pedido.
   files: archivos que el programa encuentra al empezar ({ nombre: texto }). Cada programa corre en una carpeta nueva y vacía,
   así lo que escribió uno no le aparece al siguiente. */
'use strict';
const BASE = new URL('py/', self.location.href).href;
let ready = null;

const HARNESS = `
import sys, io, os, traceback, builtins, tempfile, shutil

class _Corte(Exception):
    pass

def _sd_run(code, stdin, tests, limit, files):
    out = io.StringIO()
    feed = list(stdin)
    count = [0]
    def _input(prompt=''):
        out.write(str(prompt))
        if not feed:
            raise EOFError('el programa pidió más datos de los que hay')
        v = feed.pop(0)
        out.write(v + '\\n')
        return v
    def tracer(frame, event, arg):
        if event == 'line':
            count[0] += 1
            if count[0] > limit:
                raise _Corte()
        return tracer
    ns = {'__name__': '__main__', 'input': _input, '__builtins__': builtins}
    err = None
    phase = 'code'
    old = (sys.stdout, sys.stderr)
    here = os.getcwd()
    box = tempfile.mkdtemp(prefix='sd')
    os.chdir(box)
    for name, text in dict(files or {}).items():
        with open(name, 'w', encoding='utf-8') as f:
            f.write(text)
    sys.stdout = sys.stderr = out
    try:
        compiled = compile(code, 'tu_codigo.py', 'exec')
        sys.settrace(tracer)
        try:
            exec(compiled, ns)
            if tests:
                phase = 'tests'
                count[0] = 0
                exec(compile(tests, 'pruebas.py', 'exec'), ns)
        finally:
            sys.settrace(None)
    except _Corte:
        err = {'type': 'BucleInfinito', 'msg': '', 'line': None, 'phase': phase}
    except BaseException as e:
        line = None
        if isinstance(e, SyntaxError) and e.filename == 'tu_codigo.py':
            line = e.lineno
        else:
            for fr in traceback.extract_tb(e.__traceback__):
                if fr.filename == 'tu_codigo.py':
                    line = fr.lineno
        msg = str(e.msg) if isinstance(e, SyntaxError) else str(e)
        err = {'type': type(e).__name__, 'msg': msg[:300], 'line': line, 'phase': phase}
    finally:
        sys.stdout, sys.stderr = old
        os.chdir(here)
        shutil.rmtree(box, ignore_errors=True)
    text = out.getvalue()
    if len(text) > 20000:
        text = text[:20000] + '\\n…'
    return {'out': text, 'err': err}
`;

function boot() {
  if (!ready) ready = (async () => {
    importScripts(BASE + 'pyodide.js');
    const py = await self.loadPyodide({ indexURL: BASE, stdout: () => {}, stderr: () => {} });
    py.runPython(HARNESS);
    return { py, run: py.globals.get('_sd_run') };
  })();
  return ready;
}

self.onmessage = async e => {
  const m = e.data || {};
  if (m.type === 'warm') { try { await boot(); self.postMessage({ type: 'ready' }); } catch (x) { self.postMessage({ type: 'fail', msg: String(x && x.message || x) }); } return; }
  const { id, code, stdin, tests, limit, files } = m;
  try {
    const { py, run } = await boot();
    const feed = py.toPy((stdin || []).map(String));
    const box = py.toPy(files && typeof files === 'object' ? Object.fromEntries(Object.entries(files).map(([k, v]) => [String(k), String(v)])) : {});
    let res;
    try {
      const r = run(String(code || ''), feed, tests ? String(tests) : '', limit || 200000, box);
      res = r.toJs({ dict_converter: Object.fromEntries }); r.destroy();
    } finally { feed.destroy(); box.destroy(); }
    self.postMessage({ id, out: res.out, err: res.err || null });
  } catch (x) {
    self.postMessage({ id, out: '', err: { type: 'SinPython', msg: String(x && x.message || x).slice(0, 300), line: null, phase: 'boot' } });
  }
};
