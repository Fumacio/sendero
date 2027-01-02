"""Piezas para escribir lecciones y el verificador que las prueba.

Cada ejercicio se escribe con una de estas funciones. Los argumentos que empiezan con
una palabra de control (out, last, tests, inputs, verify, calc...) no van a la app: los usa
construir.py para ejecutar el código o rehacer las cuentas y confirmar que la respuesta
marcada es correcta y que ninguna otra opción también lo es.

calc, en los cursos con números: en una opción múltiple o un completar, la cuenta que da la
respuesta; en un verdadero o falso, (cuenta, número que afirma la consigna); en unir pares,
una cuenta por par que tiene que dar el número de la derecha.
order_ok: en inglés, deja pasar un ordenar que a propósito no empieza con mayúscula o no
termina con punto.
Planillas: grid es una tabla chica (filas de celdas: números, textos, fórmulas como '=SUMA(B2:B4)' o fechas
como {'d': '2027-03-15'}); fmt da el formato de columnas ('$', '%', 'fecha', '0,00', '0'); names, rangos con
nombre; hoy, la fecha que cuenta como hoy; sel, la celda cuya fórmula se muestra; ask, la celda que se tapa
con un ? hasta responder. xl: (fórmula, lo que muestra) que la planilla tiene que confirmar; xlpick: en una
opción múltiple cuyas opciones son fórmulas, lo que tiene que mostrar solo la correcta; xlfill: en un completar
cuyo code es una fórmula, lo que tiene que mostrar con las piezas correctas, y con ninguna otra combinación.
"""
import contextlib, io, itertools, os, sys, tempfile, warnings

BT = lambda s: s[1:-1] if len(s) > 1 and s[0] == '`' and s[-1] == '`' else s


SHEET = ('grid', 'fmt', 'names', 'hoy', 'sel', 'ask')


def C(title, text, code=None, run=True, out=None, inputs=None, facts=None, inf=False, xl=None, bl=None, **sheet):
    """tarjeta: una idea, con un ejemplo de código opcional. facts: cuentas que el texto afirma, como (expresión, resultado).
    Con grid, una planilla que se muestra debajo del texto"""
    d = {'type': 'learn', 'title': title, 'text': text}
    if code: d['code'] = code.strip('\n')
    for k, v in sheet.items():
        if k not in SHEET: raise TypeError(f'C() no lleva {k}')
        if v is not None: d[k] = v
    d['_chk'] = {'run': run if code else False, 'out': out, 'inputs': inputs, 'facts': facts or [], 'inf': inf, 'xl': xl or [], 'bl': bl}
    return d


def _ex(kind, q, why, hint, topic, **kw):
    d = {'type': kind, 'q': q}
    chk = {k: kw.pop(k) for k in list(kw) if k in CHECKS}
    d.update({k: v for k, v in kw.items() if v is not None})
    d.update({'why': why, 'hint': hint, 'topic': topic, '_chk': chk})
    if 'code' in d and isinstance(d['code'], str): d['code'] = d['code'].strip('\n')
    return d


CHECKS = {'mode', 'claims', 'opt', 'target', 'var', 'claim', 'claim_last', 'err', 'inputs', 'out', 'last', 'tests', 'vcode', 'pre_tests', 'verify', 'pairs_ok', 'facts',
          'calc', 'order_ok', 'xl', 'xlpick', 'xlfill', 'ok', 'no', 'bl'}


# Blood: what the compiler has to confirm about the code of a card or an exercise (bl=...). The app does not run
# Blood; construir.py does, with the official compiler. wrap: 'main' or 'test' puts the code inside a main or a test;
# head, hidden lines at its start; pre and post, hidden code around it; tpl, in a multiple choice, code with ___ where each option goes (only the
# marked one may work); show, an expression whose value a hidden main prints (in a multiple choice, the marked option).
# In a multiple choice with RUN and no out, the marked option is what the program shows; in a write-the-answer
# with RUN, the first accepted answer; in a true or false, the answer says whether the code does what bl says;
# in a classify, the first group is what works and the second what does not.
def _bl(mode, **kw):
    return {'mode': mode, **{k: v for k, v in kw.items() if v not in (None, '')}}


def RUN(out=None, wrap=None, pre='', post='', tpl=None, show=None, head=''):
    return _bl('run', out=out, wrap=wrap, pre=pre, post=post, tpl=tpl, show=show, head=head)


def TEST(wrap=None, pre='', post='', tpl=None, head=''):
    return _bl('test', wrap=wrap, pre=pre, post=post, tpl=tpl, head=head)


def CHECK(wrap=None, pre='', post='', tpl=None, head=''):
    return _bl('check', wrap=wrap, pre=pre, post=post, tpl=tpl, head=head)


def REJECT(code, wrap=None, pre='', post='', tpl=None, head=''):
    return _bl('reject', code=code, wrap=wrap, pre=pre, post=post, tpl=tpl, head=head)


def TRAP(code, wrap=None, pre='', post='', head=''):
    return _bl('trap', code=code, wrap=wrap, pre=pre, post=post, head=head)


# FAIL: the program runs and ends with a failure nobody handled, such as a struct of the lesson (its name) or std.Malformed.
def FAIL(name, wrap=None, pre='', post='', head=''):
    return _bl('fail', code=name, wrap=wrap, pre=pre, post=post, head=head)


def CH(q, options, answer, why, hint, topic, code=None, **chk):
    return _ex('choice', q, why, hint, topic, code=code, options=options, answer=answer, **chk)


def TF(q, answer, why, hint, topic, code=None, **chk):
    return _ex('tf', q, why, hint, topic, code=code, answer=answer, **chk)


def FI(q, blanks, extra, why, hint, topic, code=None, text=None, **chk):
    return _ex('fill', q, why, hint, topic, code=code, text=text, blanks=blanks, extra=extra, **chk)


def OR(q, items, why, hint, topic, code=False, **chk):
    d = _ex('order', q, why, hint, topic, items=items, **chk)
    if code: d['code'] = True
    return d


def MA(q, pairs, why, hint, topic, **chk):
    return _ex('match', q, why, hint, topic, pairs=pairs, **chk)


def CO(q, code, solution, why, hint, topic, expect=None, tests=None, stdin=None, files=None, must=None, **chk):
    """escribir y ejecutar código: code es lo que ya está escrito al empezar (puede ir vacío), solution una solución que
    funciona. Queda bien si no da error, muestra expect (si hay), pasa tests (asserts que se ejecutan después, con lo que
    definió el programa) y cumple cada must, una expresión regular con el mensaje que se muestra si falta.
    stdin: lo que se escribe en cada input(). files: archivos que el programa encuentra al empezar."""
    d = _ex('code', q, why, hint, topic, **chk)
    d['code'] = (code or '').strip('\n')
    d['solution'] = solution.strip('\n')
    if expect is not None: d['expect'] = expect
    if tests: d['tests'] = tests.strip('\n')
    if stdin: d['stdin'] = [str(x) for x in stdin]
    if files: d['files'] = dict(files)
    if must: d['must'] = [{'re': r, 'msg': m} for r, m in must]
    return d


def LI(q, say, options, answer, why, hint, topic, **chk):
    """escuchar: la app dice say en inglés y se elige qué dice o qué significa"""
    return _ex('listen', q, why, hint, topic, say=say, options=options, answer=answer, **chk)


def DI(q, chat, options, answer, why, hint, topic, **chk):
    """completar un diálogo: chat es una lista de (quién, qué dice), con una sola línea ___ que se elige entre las opciones"""
    return _ex('dialog', q, why, hint, topic, chat=[list(x) for x in chat], options=options, answer=answer, **chk)


def TY(q, accept, why, hint, topic, code=None, text=None, say=None, exact=False, **chk):
    """escribir la respuesta: cualquiera de accept vale. Sin exact no importan mayúsculas, tildes, puntuación ni
    contracciones (I'm o I am). Con exact, tal cual (lo que muestra un programa)"""
    d = _ex('type', q, why, hint, topic, code=code, text=text, say=say, accept=list(accept), **chk)
    if exact: d['exact'] = True
    return d


def NU(q, answer, why, hint, topic, unit=None, tol=None, text=None, code=None, **chk):
    """hacer la cuenta y escribir el número. unit: '$', 'US$' o '%'. tol: cuánto se puede alejar (por defecto, 0,1 %)"""
    return _ex('number', q, why, hint, topic, code=code, text=text, answer=answer, unit=unit, tol=tol, **chk)


def CL(q, cats, items, why, hint, topic, **chk):
    """clasificar: cada item es (texto, número del grupo en cats)"""
    return _ex('classify', q, why, hint, topic, cats=list(cats), items=[list(x) for x in items], **chk)


def FX(q, grid, cell, solution, why, hint, topic, fill=None, fmt=None, names=None, hoy=None, must=None, noref=False, vary=True, **chk):
    """escribir una fórmula en la celda cell de la planilla grid. Queda bien si da lo mismo que solution en cada celda
    donde se copia (cell, o todo el rango fill, como si se arrastrara), también con otros datos en la tabla; must son
    expresiones regulares con su mensaje, como en CO. noref deja pasar una fórmula sin celdas. vary=False compara solo
    con los datos de la tabla. ok: otras fórmulas que tienen que valer; no: fórmulas equivocadas típicas que no tienen
    que pasar, cada una sola o como (fórmula, tipo de error: 'value', 'fragile', 'noref', 'must' o 'syntax')"""
    d = _ex('formula', q, why, hint, topic, grid=grid, cell=cell, fill=fill, fmt=fmt, names=names, hoy=hoy, **chk)
    d['solution'] = solution
    if must: d['must'] = [{'re': r, 'msg': m} for r, m in must]
    if noref: d['noref'] = True
    if not vary: d['vary'] = False
    return d


def L(id, title, desc, points, steps, alt):
    return {'id': id, 'title': title, 'desc': desc, 'points': points, 'steps': steps, 'alt': alt}


# ---------- running code ----------
class Limit(Exception):
    pass


def run(code, inputs=None, limit=200000, files=None):
    out, err, _ = run_ns(code, inputs, limit, files)
    return out, err


def run_ns(code, inputs=None, limit=200000, files=None, tests=None, detail=None):
    """runs a program the way a person would see it in a terminal and the way the app runs it: what input() asks and
    what you type also show up, errors go to the same output, and it starts in an empty folder with the files given.
    tests run afterwards with what the program defined. Returns (output, exception name or None, names).
    Loops are cut after 200 000 lines. detail, a dict, gets the phase ('code' or 'tests') and the message of the error."""
    buf = io.StringIO(); feed = list(inputs or [])

    def fake_input(prompt=''):
        buf.write(str(prompt))
        if not feed: raise EOFError('sin datos de entrada')
        v = feed.pop(0); buf.write(v + '\n'); return v

    count = [0]

    def tracer(frame, event, arg):
        if event == 'line':
            count[0] += 1
            if count[0] > limit: raise Limit()
        return tracer

    ns = {'__name__': '__main__', 'input': fake_input}
    err = None
    phase = 'code'
    old = sys.gettrace()
    here = os.getcwd()
    with tempfile.TemporaryDirectory(prefix='sd') as box, contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf), warnings.catch_warnings():
        warnings.simplefilter('ignore')
        os.chdir(box)
        for name, text in (files or {}).items():
            with open(name, 'w', encoding='utf-8') as f:
                f.write(text)
        try:
            compiled = compile(code, '<lección>', 'exec')
            sys.settrace(tracer)
            try:
                exec(compiled, ns)
                if tests:
                    phase = 'tests'; count[0] = 0
                    exec(compile(tests, '<pruebas>', 'exec'), ns)
            finally:
                sys.settrace(old)
        except Limit:
            err = 'BucleInfinito'
        except BaseException as e:  # the programs are our own lessons
            err = type(e).__name__
            if detail is not None: detail['msg'] = str(e)
        finally:
            os.chdir(here)
    if detail is not None: detail['phase'] = phase
    return buf.getvalue(), err, ns
